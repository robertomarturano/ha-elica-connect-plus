# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""State of one hood: periodic reads joined with the live messages."""

import asyncio
import logging
import time
from collections import deque
from collections.abc import Callable, Coroutine
from datetime import timedelta
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HassJob, HomeAssistant, callback
from homeassistant.exceptions import ConfigEntryAuthFailed
from homeassistant.helpers import update_coordinator
from homeassistant.helpers.event import async_call_later
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from homeassistant.util import dt as dt_util
from homeassistant.util.ssl import client_context

from .const import (
    CONF_DEVICE_ID,
    DEFAULT_MQTT_HOST,
    DEFAULT_MQTT_PORT,
    DOMAIN,
    OPT_AGGRESSIVE_KEEPALIVE,
    OPT_DISCOVERY_MODE,
    OPT_MQTT_HOST,
    OPT_MQTT_PORT,
)
from .discovery import describe
from .elica_api import (
    CloudClient,
    Code,
    ElicaAuthError,
    ElicaConnectionError,
    ElicaError,
    Hood,
    PushClient,
    Session,
)
from .features import Features
from .localization import localized_key

_LOGGER = logging.getLogger(__name__)

# From 2026.12: the loss is logged as information, not as an error.
CloudUnreachable: type[UpdateFailed] = getattr(
    update_coordinator, "UpdateFailedUnreachable", UpdateFailed
)

READ_WITHOUT_PUSH = timedelta(seconds=30)
# The live messages bring the changes: this read is only a check.
READ_WITH_PUSH = timedelta(minutes=5)
# A short loss of the broker does not change the pace of the reads.
PUSH_LOSS_TOLERANCE = 60
# The cloud reports many losses of a few seconds: only a lasting one counts.
HOOD_LOSS_TOLERANCE = 300
# After a refusal of the broker; doubled each time, up to the longest.
LOGIN_PAUSE = 60
LONGEST_LOGIN_PAUSE = 3600
KEPT_MESSAGES = 50

type ElicaConfigEntry = ConfigEntry[ElicaCoordinator]


class ElicaCoordinator(DataUpdateCoordinator[dict[int, int]]):
    """Capability codes of a hood, always complete."""

    config_entry: ElicaConfigEntry
    hood: Hood
    features: Features

    def __init__(
        self, hass: HomeAssistant, entry: ElicaConfigEntry, session: Session, cloud: CloudClient
    ) -> None:
        super().__init__(
            hass, _LOGGER, config_entry=entry, name=DOMAIN, update_interval=READ_WITHOUT_PUSH
        )
        self.device_id: str = entry.data[CONF_DEVICE_ID]
        self.cloud = cloud
        self.hood_connected: bool | None = None
        self.push_active = False
        # One command at a time, in order: fan, lights and timer are the same hood.
        self.sending = asyncio.Lock()
        # Raw messages, in memory only: they leave through the diagnostics, hidden.
        self.messages: deque[tuple[str, Any]] = deque(maxlen=KEPT_MESSAGES)
        self._session = session
        self._codes: dict[int, int] = {}
        self._push: PushClient | None = None
        self._closed = False
        self._renewing = False
        self._refused = False
        self._pause = LOGIN_PAUSE
        self._last_read = 0.0
        self._timers: dict[str, Callable[[], None]] = {}

    async def _async_update_data(self) -> dict[int, int]:
        self._last_read = time.monotonic()
        try:
            hood = await self.cloud.device(self.device_id)
        except ElicaAuthError as err:
            raise ConfigEntryAuthFailed(
                translation_domain=DOMAIN,
                translation_key=localized_key("account_refused", self.config_entry.options),
            ) from err
        except ElicaError as err:
            failure = CloudUnreachable if isinstance(err, ElicaConnectionError) else UpdateFailed
            raise failure(
                translation_domain=DOMAIN,
                translation_key=localized_key("read_failed", self.config_entry.options),
                translation_placeholders={"error": str(err)},
            ) from err
        if self.data is None:
            # The model decides which entities exist: it is read once.
            self.features = Features.resolve(self.config_entry.options, hood.model_index)
        self.hood = hood
        self._codes |= hood.codes
        if self.hood_connected is None and hood.connected:
            # Later reads are not used: they were seen saying "false" with a working hood.
            self._note_hood(True)
        if self.push_active and self.config_entry.options.get(OPT_AGGRESSIVE_KEEPALIVE):
            self._run(self._wake_hood())
        return dict(self._codes)

    async def _wake_hood(self) -> None:
        """Repeat the current brightness: a command that changes nothing."""
        if (brightness := self._codes.get(Code.LIGHT)) is None:
            return
        try:
            async with self.sending:
                await self.cloud.send(self.device_id, {Code.LIGHT: brightness})
        except ElicaError as err:
            _LOGGER.debug("Keep-alive command failed: %s", err)

    # --- background work

    @callback
    def _run(self, work: Coroutine[Any, Any, None]) -> None:
        self.config_entry.async_create_background_task(self.hass, work, DOMAIN)

    @callback
    def _after(self, name: str, seconds: float, action: Callable[[], None]) -> None:
        """Run an action later; one timer for each name."""
        if self._closed:
            return

        @callback
        def run(_now: object) -> None:
            del self._timers[name]
            action()

        self._cancel(name)
        self._timers[name] = async_call_later(
            self.hass, seconds, HassJob(run, cancel_on_shutdown=True)
        )

    @callback
    def _cancel(self, name: str) -> None:
        if cancel := self._timers.pop(name, None):
            cancel()

    # --- link between the hood and the cloud

    @callback
    def _note_hood(self, connected: bool) -> None:
        if connected:
            self._cancel("hood")
            self._set_hood_connected(True)
        elif self.hood_connected is not False and "hood" not in self._timers:
            self._after("hood", HOOD_LOSS_TOLERANCE, lambda: self._set_hood_connected(False))

    @callback
    def _set_hood_connected(self, connected: bool | None) -> None:
        if connected is not self.hood_connected:
            self.hood_connected = connected
            self.async_update_listeners()

    # --- live messages

    @callback
    def async_start_push(self) -> None:
        """Open the MQTT connection; without it the reads stay frequent."""
        credentials = self._session.mqtt_credentials
        if credentials is None or self.hood.cuid is None:
            _LOGGER.warning("The Elica cloud gave no access to the live messages")
            return
        options = self.config_entry.options
        self._push = PushClient(
            options.get(OPT_MQTT_HOST) or DEFAULT_MQTT_HOST,
            options.get(OPT_MQTT_PORT) or DEFAULT_MQTT_PORT,
            credentials,
            self.hood.cuid,
            client_context(),
            self.hass.loop,
            self,
        )
        self._push.start()

    async def async_stop_push(self) -> None:
        """Close the MQTT connection and wait for its thread."""
        push, self._push = self._push, None
        self.push_active = False
        if push is not None:
            push.silence()
            await self.hass.async_add_executor_job(push.stop)

    async def async_shutdown(self) -> None:
        """Release everything when the entry is unloaded."""
        self._closed = True
        for name in list(self._timers):
            self._cancel(name)
        await super().async_shutdown()
        await self.async_stop_push()

    @callback
    def push_message(self, content: Any) -> None:
        """Keep a message while the user looks for codes."""
        if self.config_entry.options.get(OPT_DISCOVERY_MODE):
            self.messages.append((dt_util.utcnow().isoformat(), content))

    @callback
    def push_state(self, codes: dict[int, int]) -> None:
        """Receive changed codes."""
        if self.config_entry.options.get(OPT_DISCOVERY_MODE):
            for line in describe(self._codes, codes, self.features.codes):
                _LOGGER.info(line)
        self._codes |= codes
        self._note_hood(True)
        self.async_set_updated_data(dict(self._codes))
        # Every message puts the next read off: do not let it wait forever.
        interval = self.update_interval
        if interval and time.monotonic() - self._last_read > interval.total_seconds():
            self._run(self.async_request_refresh())

    @callback
    def push_hood_connected(self, connected: bool) -> None:
        """Receive a notice about the hood."""
        self._note_hood(connected)

    @callback
    def push_link_changed(self, up: bool) -> None:
        """Slow the reads down while the live messages arrive."""
        self.push_active = up
        if up:
            self._cancel("link")
            self._pause = LOGIN_PAUSE
            self.update_interval = READ_WITH_PUSH
        elif "link" not in self._timers and self.update_interval != READ_WITHOUT_PUSH:
            self._after("link", PUSH_LOSS_TOLERANCE, self._read_often)

    @callback
    def _read_often(self) -> None:
        # Only a live message can end a loss of the hood: without them it is not known.
        self._cancel("hood")
        if self.hood_connected is False:
            self._set_hood_connected(None)
        self.update_interval = READ_WITHOUT_PUSH
        self._run(self.async_request_refresh())

    @callback
    def push_auth_rejected(self) -> None:
        """Sign in again and open a new connection, less and less often."""
        if self._closed or self._renewing:
            return
        self._refused = True
        if "login" not in self._timers:
            self._renewing = True
            self._run(self._renew_push())

    @callback
    def _end_pause(self) -> None:
        if self._refused:
            self.push_auth_rejected()

    async def _renew_push(self) -> None:
        self._refused = False
        self.push_link_changed(False)
        try:
            await self.async_stop_push()
            await self._session.login()
        except ElicaAuthError:
            self.config_entry.async_start_reauth(self.hass)
            return
        except ElicaError as err:
            _LOGGER.debug("Sign-in for the live messages failed: %s", err)
            self._refused = True
        else:
            if not self._closed:
                self.async_start_push()
        finally:
            self._renewing = False
        self._after("login", self._pause, self._end_pause)
        self._pause = min(self._pause * 2, LONGEST_LOGIN_PAUSE)
