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
from datetime import datetime, timedelta
from typing import Any

from homeassistant.components import persistent_notification
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HassJob, HomeAssistant, callback
from homeassistant.exceptions import ConfigEntryAuthFailed
from homeassistant.helpers import update_coordinator
from homeassistant.helpers.event import async_call_later
from homeassistant.helpers.translation import async_get_translations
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
from .pending import Command, HoodCodes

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
# How long the last values are worth once the reads fail: five minutes. A little less, because
# Home Assistant can start the next read a second early and it must not count as in time.
VALUES_TOLERANCE = 295
# The filter comes only from the reads, and changes slowly.
FILTER_TOLERANCE = 3600
# After a refusal of the broker; doubled each time, up to the longest.
LOGIN_PAUSE = 60
LONGEST_LOGIN_PAUSE = 3600
KEPT_MESSAGES = 50
# The hood counts whole minutes: a small difference is not a change of the end of the timer.
TIMER_TOLERANCE = timedelta(seconds=15)
# A read can be a minute away from the live messages.
TIMER_READ_TOLERANCE = timedelta(seconds=90)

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
        # The last word of the cloud about the hood, without waiting to be sure.
        self.hood_seen: bool | None = None
        self.push_active = False
        # One command at a time, in order: fan, lights and timer are the same hood.
        self.sending = asyncio.Lock()
        # Raw messages, in memory only: they leave through the diagnostics, hidden.
        self.messages: deque[tuple[str, Any]] = deque(maxlen=KEPT_MESSAGES)
        self._session = session
        self.codes = HoodCodes()
        self._push: PushClient | None = None
        self._closed = False
        self._renewing = False
        self._refused = False
        self._pause = LOGIN_PAUSE
        self._last_read = 0.0
        self._last_good_read = 0.0
        self._last_message = 0.0
        self._failing_since: float | None = None
        self._timers: dict[str, Callable[[], None]] = {}
        # When the hood will switch the motor off, from the minutes it reports.
        self.timer_end: datetime | None = None
        self._timer_minutes = 0

    async def _async_update_data(self) -> dict[int, int]:
        self._last_read = started = time.monotonic()
        try:
            hood = await self.cloud.device(self.device_id)
        except ElicaAuthError as err:
            raise ConfigEntryAuthFailed(
                translation_domain=DOMAIN,
                translation_key=localized_key("account_refused", self.config_entry.options),
            ) from err
        except ElicaError as err:
            if self.data is not None:
                if self._failing_since is None:
                    self._failing_since = started
                    _LOGGER.info("A read of the hood failed, the last values are kept: %s", err)
                if started - max(self._failing_since, self._last_message) < VALUES_TOLERANCE:
                    return dict(self.codes.reported)
            failure = CloudUnreachable if isinstance(err, ElicaConnectionError) else UpdateFailed
            raise failure(
                translation_domain=DOMAIN,
                translation_key=localized_key("read_failed", self.config_entry.options),
                translation_placeholders={"error": str(err)},
            ) from err
        if self.data is None:
            # The model decides which entities exist: it is read once.
            self.features = Features.resolve(self.config_entry.options, hood.model_index)
            self.codes.auto, self.codes.timer = self.features.auto, self.features.timer
        if self._failing_since is not None:
            self._failing_since = None
            # After a longer fault Home Assistant writes it by itself.
            if self.last_update_success:
                _LOGGER.info("The hood can be read again")
        self._last_good_read = time.monotonic()
        # Without news nothing else would tell the filter that its time is over.
        self._after("filter", FILTER_TOLERANCE, self.async_update_listeners)
        self.hood = hood
        self.codes.read(hood.codes, started)
        if self.features.timer in hood.codes or not self.codes.reported.get(self.features.timer):
            self._note_timer(live=False)
        self._update_notice()
        if self.hood_connected is None and hood.connected:
            # Later reads are not used: they were seen saying "false" with a working hood.
            self._note_hood(True)
        if self.push_active and self.config_entry.options.get(OPT_AGGRESSIVE_KEEPALIVE):
            self._run(self._wake_hood())
        return dict(self.codes.reported)

    def _note_timer(self, *, live: bool) -> None:
        """Follow the countdown of the hood."""
        if (minutes := self.codes.reported.get(self.features.timer, 0)) <= 0:
            self.timer_end = None
            return
        end = dt_util.utcnow().replace(microsecond=0) + timedelta(minutes=minutes)
        tolerance = TIMER_TOLERANCE if live else TIMER_READ_TOLERANCE
        # The same minutes in a later read: an old value of the cloud, not a longer timer.
        repeated = not live and minutes == self._timer_minutes
        self._timer_minutes = minutes
        if self.timer_end is None or (abs(end - self.timer_end) > tolerance and not repeated):
            self.timer_end = end

    @property
    def read_is_recent(self) -> bool:
        """Tell whether what only the reads bring is still worth."""
        return time.monotonic() - self._last_good_read < FILTER_TOLERANCE

    async def _wake_hood(self) -> None:
        """Repeat the current brightness: a command that changes nothing."""
        try:
            async with self.sending:
                # Read here: a command may have been in the queue before this one.
                brightness = self.codes.reported.get(Code.LIGHT)
                if brightness is None or not self.codes.is_certain(Code.LIGHT):
                    return
                await self.cloud.send(self.device_id, {Code.LIGHT: brightness})
        except ElicaError as err:
            _LOGGER.debug("Keep-alive command failed: %s", err)

    # --- commands that wait for the hood

    @callback
    def async_ask(self, codes: dict[int, int]) -> Command:
        """Note a command that is about to be sent."""
        return self.codes.ask(codes)

    @callback
    def async_accepted(self, command: Command) -> None:
        """Give the hood its time, now that the cloud has taken the command."""
        self.codes.accepted(command)
        self._update_notice()
        self._plan_end()

    @callback
    def async_failed(self, command: Command, *, refused: bool) -> None:
        """Take a command back; only a refusal is sure to have had no effect."""
        if refused:
            self.codes.refuse(command)
        else:
            self.codes.abandon(command)
        self._update_notice()
        self._plan_end()

    @callback
    def _plan_end(self) -> None:
        if (end := self.codes.next_end) is not None:
            wait = max(end - time.monotonic(), 0)
            self._after("command", wait, lambda: self._run(self._end_wait()))

    async def _end_wait(self) -> None:
        """Look once more before saying that a command had no effect; never send it again."""
        started = time.monotonic()
        if late := self.codes.overdue():
            await self.async_refresh()
        read = self._last_good_read >= started
        if self._closed:
            return
        # Only the live messages bring the complete state of the hood; a short loss does not count.
        patient = self.push_active or "link" in self._timers
        lost = [c for c in late if self.codes.close(c, read=read, patient=patient)]
        self.async_update_listeners()
        self._plan_end()
        if lost:
            await self._show_notice()

    @property
    def _notice_id(self) -> str:
        return f"{DOMAIN}_{self.config_entry.entry_id}"

    async def _show_notice(self) -> None:
        _LOGGER.warning("The hood did not carry out a command: %s", self.codes.unconfirmed)
        texts = await async_get_translations(
            self.hass, self.hass.config.language, "exceptions", [DOMAIN]
        )
        key = localized_key("command_unconfirmed", self.config_entry.options)
        # It may have been confirmed, or the entry unloaded, in the meantime.
        if self.codes.unconfirmed and not self._closed:
            persistent_notification.async_create(
                self.hass,
                texts[f"component.{DOMAIN}.exceptions.{key}.message"],
                self.config_entry.title,
                self._notice_id,
            )

    @callback
    def _update_notice(self) -> None:
        if not self.codes.unconfirmed:
            persistent_notification.async_dismiss(self.hass, self._notice_id)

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
        persistent_notification.async_dismiss(self.hass, self._notice_id)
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
            for line in describe(self.codes.reported, codes, self.features.codes):
                _LOGGER.info(line)
        lost = self.codes.message(codes)
        if self.features.timer in codes:
            self._note_timer(live=True)
        self._update_notice()
        if lost:
            self._run(self._show_notice())
        self._last_message = time.monotonic()
        self.hood_seen = True
        self._note_hood(True)
        self.async_set_updated_data(dict(self.codes.reported))
        # Every message puts the next read off: do not let it wait forever.
        interval = self.update_interval
        if interval and time.monotonic() - self._last_read > interval.total_seconds():
            self._run(self.async_request_refresh())

    @callback
    def push_hood_connected(self, connected: bool) -> None:
        """Receive a notice about the hood."""
        self.hood_seen = connected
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
        self.hood_seen = None
        self._cancel("hood")
        if self.hood_connected is False:
            self._set_hood_connected(None)
        self.update_interval = READ_WITHOUT_PUSH
        self.codes.hurry()
        self._plan_end()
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
