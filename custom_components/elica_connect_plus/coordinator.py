# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""State of one hood: periodic reads joined with the live messages."""

import asyncio
import logging
import time
from collections import deque
from collections.abc import Callable, Coroutine, Iterable, Iterator
from contextlib import contextmanager
from datetime import datetime, timedelta
from typing import Any

from homeassistant.components import persistent_notification
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_EMAIL, CONF_PASSWORD
from homeassistant.core import HassJob, HomeAssistant, callback
from homeassistant.exceptions import ConfigEntryAuthFailed, HomeAssistantError
from homeassistant.helpers import update_coordinator
from homeassistant.helpers.event import async_call_later
from homeassistant.helpers.translation import async_get_translations
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from homeassistant.util import dt as dt_util
from homeassistant.util.ssl import client_context

from .const import (
    CONF_DEVICE_ID,
    CONF_DEVICE_NAME,
    CONF_MODEL_INDEX,
    DEFAULT_MQTT_HOST,
    DEFAULT_MQTT_PORT,
    DOMAIN,
    OPT_DISCOVERY_MODE,
    OPT_MQTT_HOST,
    OPT_MQTT_PORT,
)
from .counters import Counters
from .discovery import describe
from .elica_api import (
    CloudClient,
    Code,
    CommandAnswer,
    ElicaAuthError,
    ElicaConnectionError,
    ElicaError,
    ElicaLimitError,
    ElicaResponseError,
    Hood,
    PushClient,
    Session,
    is_auto,
)
from .events import Events
from .features import Features
from .localization import localized_key
from .log_lines import LAST_LINES
from .pending import Command, CommandRecord, HoodCodes
from .timer_keeper import TimerKeeper

_LOGGER = logging.getLogger(__name__)

# From 2026.12: the loss is logged as information, not as an error.
CloudUnreachable: type[UpdateFailed] = getattr(
    update_coordinator, "UpdateFailedUnreachable", UpdateFailed
)

READ_WITHOUT_PUSH = timedelta(seconds=30)
# The live messages bring the changes: this read is only a check.
READ_WITH_PUSH = timedelta(minutes=5)
# The cloud asked for fewer requests: the pause is doubled each time, up to this one.
LONGEST_READ_PAUSE = timedelta(minutes=30)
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
KEPT_COMMANDS = 50
# How long a command waits for a hood that has just left the cloud: usually it is back sooner.
RETURN_TIME = 30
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
        # The last notice alone: a message with the state also says that the hood is there.
        self._last_notice: bool | None = None
        self.push_active = False
        # One command at a time, in order: fan, lights and timer are the same hood.
        self.sending = asyncio.Lock()
        # Raw messages, in memory only: they leave through the diagnostics, hidden.
        self.messages: deque[tuple[str, Any]] = deque(maxlen=KEPT_MESSAGES)
        # The last commands: what was asked, what the cloud answered, how they ended.
        self.commands: deque[CommandRecord] = deque(maxlen=KEPT_COMMANDS)
        self.counters = Counters()
        self.events = Events()
        self._session = session
        self.codes = HoodCodes()
        self._push: PushClient | None = None
        self._closed = False
        self._renewing = False
        self._refused = False
        self._pause = LOGIN_PAUSE
        self._lost_at = 0.0
        self._last_sign = 0.0
        # Command that waits for the hood to come back, and the codes that a newer one can replace.
        self._return: asyncio.Future[bool] | None = None
        self._return_codes: frozenset[int] = frozenset()
        self._reads_are_slow = False
        self._was_up = False
        self._told = False
        self._read_pause = timedelta(0)
        self._last_read = 0.0
        self._last_good_read = 0.0
        # The last read with the state of the hood, and since when the reads come without it.
        self._last_state_read = 0.0
        self._stateless_since: float | None = None
        # The entities were chosen without knowing the model.
        self._model_unknown = False
        self._last_message = 0.0
        self._failing_since: float | None = None
        self._timers: dict[str, Callable[[], None]] = {}
        # When the hood will switch the motor off, from the minutes it reports.
        self.timer_end: datetime | None = None
        self._timer_minutes = 0
        # A new speed clears the timer: its entity sets it again.
        self.timer_keeper = TimerKeeper()
        self.set_timer_again: Callable[[int], Coroutine[Any, Any, None]] | None = None

    async def _async_update_data(self) -> dict[int, int]:
        self._last_read = started = time.monotonic()
        # Home Assistant writes the title of the entry in the log: it can change at any time.
        LAST_LINES.remember(self.private_values)
        try:
            hood = await self.cloud.device(self.device_id)
        except ElicaAuthError as err:
            raise ConfigEntryAuthFailed(
                translation_domain=DOMAIN,
                translation_key=localized_key("account_refused", self.config_entry.options),
            ) from err
        except ElicaError as err:
            self.counters.add("failed_reads")
            self.events.add(failed_read=type(err).__name__, status=err.status)
            if isinstance(err, ElicaLimitError):
                self._slow_down(err.retry_after)
            if self.data is not None:
                if self._failing_since is None:
                    self._failing_since = started
                    _LOGGER.info("A read of the hood failed, the last values are kept: %s", err)
                if started - max(self._failing_since, self._last_message) < VALUES_TOLERANCE:
                    self._watch_values()
                    return dict(self.codes.reported)
            raise self._failure(err) from err
        self._cancel("values")
        if self._read_pause:
            self._read_pause = timedelta(0)
            self._set_pace()
        if self.data is None:
            # The model decides which entities exist: it is read once.
            index = self._index_of(hood)
            self._model_unknown = index is None
            self.features = Features.resolve(self.config_entry.options, index)
            self.codes.auto, self.codes.timer = self.features.auto, self.features.timer
        silent_since = self._failing_since or started
        if self._failing_since is not None:
            self._failing_since = None
            self.events.add(read="again")
            # After a longer fault Home Assistant writes it by itself.
            if self.last_update_success:
                _LOGGER.info("The hood can be read again")
        self._last_good_read = time.monotonic()
        if hood.codes:
            self._last_state_read = self._last_good_read
            self._stateless_since = None
        elif self._stateless_since is None:
            self._stateless_since = silent_since
        # Without news nothing else would tell the filter that its time is over.
        self._after("filter", FILTER_TOLERANCE, self.async_update_listeners)
        self.hood = hood
        before = dict(self.codes.reported)
        self.codes.read(hood.codes, started)
        # What the read has changed: the hood may have reported something newer meanwhile.
        self.events.add_codes("read", self.codes.reported, before, self.features.air_quality)
        if before.get(self.features.timer) and not self.codes.reported.get(self.features.timer):
            self.timer_keeper.timer_at_zero()
        self._note_model(hood)
        if self.features.timer in hood.codes or not self.codes.reported.get(self.features.timer):
            self._note_timer(live=False)
        self._update_notice()
        self._keep_timer()
        if self.hood_connected is None and hood.connected:
            # Later reads are not used: they were seen saying "false" with a working hood.
            self._note_hood(True)
        return dict(self.codes.reported)

    @property
    def model_index(self) -> int | None:
        """Model of the hood, if it was ever told."""
        return self._index_of(self.hood)

    def _index_of(self, hood: Hood) -> int | None:
        """Model in the answer of the cloud, or the last one it told."""
        if hood.model_index is not None:
            return hood.model_index
        known: int | None = self.config_entry.data.get(CONF_MODEL_INDEX)
        return known

    @callback
    def _note_model(self, hood: Hood) -> None:
        """Remember the model; one that comes late can add functions, which need a new start."""
        entry, index = self.config_entry, hood.model_index
        if index is None:
            return
        if entry.data.get(CONF_MODEL_INDEX) != index:
            self.hass.config_entries.async_update_entry(
                entry, data={**entry.data, CONF_MODEL_INDEX: index}
            )
        if not self._model_unknown or self.codes.is_busy or self.sending.locked():
            return
        # Remembered by now: the next start knows it, so this happens once.
        self._model_unknown = False
        if Features.resolve(entry.options, index) != self.features:
            _LOGGER.info("The model of the hood is known now, the integration starts again")
            self.hass.config_entries.async_schedule_reload(entry.entry_id)

    def _failure(self, err: ElicaError) -> UpdateFailed:
        failure = CloudUnreachable if isinstance(err, ElicaConnectionError) else UpdateFailed
        return failure(
            translation_domain=DOMAIN,
            translation_key=localized_key("read_failed", self.config_entry.options),
            translation_placeholders={"error": str(err)},
        )

    @callback
    def _watch_values(self) -> None:
        """End the last values in time also when the next read is too far."""
        if self._read_pause > READ_WITH_PUSH:
            since = max(self._failing_since or 0, self._last_message)
            self._after("values", since + VALUES_TOLERANCE - time.monotonic(), self._end_values)

    @callback
    def _end_values(self) -> None:
        self.async_set_update_error(self._failure(ElicaLimitError("the reads are paused")))

    def _slow_down(self, asked: float | None) -> None:
        """Read less often, as the cloud asks."""
        pace = self.update_interval or READ_WITHOUT_PUSH
        pause = max(pace * 2, timedelta(seconds=min(asked or 0, LONGEST_READ_PAUSE.total_seconds())))
        self._read_pause = min(pause, LONGEST_READ_PAUSE)
        self._set_pace()

    def _set_pace(self) -> None:
        pace = READ_WITH_PUSH if self._reads_are_slow else READ_WITHOUT_PUSH
        self.update_interval = max(pace, self._read_pause)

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

    @contextmanager
    def changing_speed(self, *, running: bool) -> Iterator[None]:
        """Send a new speed without losing the timer that runs."""
        self.timer_keeper.begin(self._timer_end_asked() if running else None)
        # Without an answer the hood may have changed speed: only a sure refusal counts.
        done = True
        try:
            yield
        except HomeAssistantError as err:
            cause = err.__cause__
            done = isinstance(cause, ElicaError) and not (
                isinstance(cause, ElicaAuthError)
                or (isinstance(cause, ElicaResponseError) and cause.status is not None)
            )
            raise
        finally:
            self.timer_keeper.finish(done=done)
            self._keep_timer()

    @contextmanager
    def stopping_motor(self) -> Iterator[None]:
        """The timer goes with the motor, but only if the motor is really switched off."""
        with self.changing_speed(running=True):
            yield
            self.forget_timer()

    @callback
    def forget_timer(self) -> None:
        """Somebody has chosen something else."""
        self.timer_keeper.forget()
        persistent_notification.async_dismiss(self.hass, self._timer_notice_id)

    def _timer_end_asked(self) -> datetime | None:
        """End of the timer that runs, or of the one that waits for the hood."""
        if (minutes := self.codes.waiting.get(self.features.timer)) is None:
            told = self.timer_end
        elif minutes and (asked := self.codes.asked_at(self.features.timer)) is not None:
            waited = timedelta(seconds=time.monotonic() - asked)
            told = dt_util.utcnow() - waited + timedelta(minutes=minutes)
        else:
            return None
        return self.timer_keeper.first_end(told) if told else None

    @callback
    def _keep_timer(self) -> None:
        """Set the timer again if a new speed has cleared it."""
        if self._closed or self.set_timer_again is None:
            return
        if minutes := self.timer_keeper.minutes_due(dt_util.utcnow()):
            self.counters.add("timers_set_again")
            self.events.add(timer_set_again=minutes)
            self._run(self.set_timer_again(minutes))

    async def async_tell_timer_lost(self) -> None:
        """Say that the motor may not stop by itself any more."""
        code = self.features.timer
        await self._notify(
            self._timer_notice_id,
            "timer_not_kept",
            # Not if it runs all the same, or if somebody has chosen something else.
            lambda: self.timer_keeper.is_wanted and not self.codes.shown(code),
        )

    @property
    def private_values(self) -> set[str]:
        """What identifies the account and the hood: it must not leave with the diagnostics."""
        entry, data = self.config_entry, self.config_entry.data
        mqtt = self._session.mqtt_credentials
        found = [
            entry.title, data[CONF_EMAIL], data[CONF_PASSWORD],
            data[CONF_DEVICE_ID], data[CONF_DEVICE_NAME],
        ]
        # A failed first read leaves no hood.
        if self.data is not None:
            hood = self.hood
            found += [hood.id, hood.name, hood.cuid, hood.serial_number]
        if mqtt:
            found += [mqtt.username, mqtt.password]
        return {str(value) for value in found if value}

    @property
    def closed(self) -> bool:
        """Tell whether the entry has been unloaded."""
        return self._closed

    @property
    def state_is_recent(self) -> bool:
        """Tell whether the values of the hood are still worth, when the reads come without them."""
        if self._stateless_since is None or not self.codes.reported:
            return True
        return time.monotonic() - max(self._stateless_since, self._last_message) < VALUES_TOLERANCE

    @property
    def last_times(self) -> dict[str, str | None]:
        """When the cloud and the hood were last heard, for the diagnostics."""
        now, clock = dt_util.utcnow(), time.monotonic()
        found = {"last_good_read": self._last_good_read, "last_message": self._last_message}
        return {
            name: (now - timedelta(seconds=clock - when)).isoformat() if when else None
            for name, when in found.items()
        }

    @property
    def read_is_recent(self) -> bool:
        """Tell whether what only the reads bring is still worth."""
        return time.monotonic() - self._last_good_read < FILTER_TOLERANCE

    # --- commands that wait for the hood

    @callback
    def async_ask(self, codes: dict[int, int]) -> Command:
        """Note a command that is about to be sent."""
        command = self.codes.ask(codes)
        self.commands.append(command.record)
        if self._return_codes.intersection(command.codes):
            # The older one is not worth waiting for any more.
            self._end_return()
        return command

    def return_end(self, begun: float) -> float:
        """Until when a command begun at that time can wait for the hood."""
        since = min(begun, self._lost_at) if self.hood_seen is False else begun
        return since + RETURN_TIME

    async def async_wait_return(
        self, end: float, codes: Iterable[int] = (), since: float | None = None
    ) -> bool:
        """Wait for a sign of the hood; tell whether it came. One command at a time, in its turn.

        A newer command for the same codes ends the wait; a sign after `since` is enough.
        """
        if since is not None and self._last_sign > since and self.hood_seen and not self._closed:
            return True
        wait = end - time.monotonic()
        if self._closed or not self.push_active or wait <= 0:
            return False
        back: asyncio.Future[bool] = self.hass.loop.create_future()
        self._return = back
        self._return_codes = frozenset(codes)
        self._after("return", wait, self._end_return)
        try:
            return await back
        finally:
            self._cancel("return")
            self._return, self._return_codes = None, frozenset()

    @callback
    def _end_return(self, *, hood_back: bool = False) -> None:
        if self._return is not None and not self._return.done():
            self._return.set_result(hood_back)

    @callback
    def note_answer(self, command: Command, answer: CommandAnswer | None, status: int | None) -> None:
        """Keep what the cloud said about a command, for the diagnostics."""
        command.record.answers.append({
            "time": dt_util.utcnow().isoformat(),
            "status": answer.status if answer else status,
            "acknowledged": answer.acknowledged if answer else None,
            "timedout": answer.timedout if answer else None,
            "running": answer.running if answer else None,
        })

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
        late = self.codes.overdue()
        if late and not self._read_pause:
            await self.async_refresh()
        read = self._last_state_read >= started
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

    @property
    def _timer_notice_id(self) -> str:
        return f"{self._notice_id}_timer"

    async def _notify(
        self, notice_id: str, text: str, wanted: Callable[[], object]
    ) -> None:
        texts = await async_get_translations(
            self.hass, self.hass.config.language, "exceptions", [DOMAIN]
        )
        key = localized_key(text, self.config_entry.options)
        # Things may have changed, or the entry been unloaded, in the meantime.
        if wanted() and not self._closed:
            persistent_notification.async_create(
                self.hass,
                texts[f"component.{DOMAIN}.exceptions.{key}.message"],
                self.config_entry.title,
                notice_id,
            )

    async def _show_notice(self) -> None:
        self.counters.add("lost_commands")
        _LOGGER.warning("The hood did not carry out a command: %s", self.codes.unconfirmed)
        await self._notify(
            self._notice_id, "command_unconfirmed", lambda: self.codes.unconfirmed
        )

    @callback
    def _update_notice(self) -> None:
        if not self.codes.unconfirmed:
            persistent_notification.async_dismiss(self.hass, self._notice_id)
        reported = self.codes.reported
        still = not reported.get(Code.FAN_SPEED, 1) and not is_auto(
            reported.get(Code.FAN_MODE), self.codes.auto
        )
        if still or reported.get(self.codes.timer):
            # The motor has stopped, or a timer runs again.
            persistent_notification.async_dismiss(self.hass, self._timer_notice_id)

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
        self._end_return()
        for notice_id in (self._notice_id, self._timer_notice_id):
            persistent_notification.async_dismiss(self.hass, notice_id)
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
        self.events.add_codes("message", codes, self.codes.reported, self.features.air_quality)
        lost = self.codes.message(codes)
        if self.features.timer in codes:
            if not codes[self.features.timer]:
                self.timer_keeper.timer_at_zero()
            self._note_timer(live=True)
        self._update_notice()
        if lost:
            self._run(self._show_notice())
        self._last_message = time.monotonic()
        self._watch_values()
        self._note_link(connected=True)
        self.async_set_updated_data(dict(self.codes.reported))
        self._keep_timer()
        # Every message puts the next read off: do not let it wait forever.
        interval = self.update_interval
        if interval and time.monotonic() - self._last_read > interval.total_seconds():
            self._run(self.async_request_refresh())

    @callback
    def push_hood_connected(self, connected: bool) -> None:
        """Receive a notice about the hood."""
        self.events.add(hood_connected=connected)
        if connected and self._last_notice:
            # Of some disconnections the cloud tells only the end.
            self.counters.add("hood_disconnections")
        self._last_notice = connected
        self._note_link(connected=connected)

    @callback
    def _note_link(self, *, connected: bool) -> None:
        if not connected and self.hood_seen is not False:
            self._lost_at = time.monotonic()
            self.counters.add("hood_disconnections")
        self.hood_seen = connected
        if connected:
            self._last_sign = time.monotonic()
            self._end_return(hood_back=True)
        self._note_hood(connected)

    @callback
    def push_link_changed(self, up: bool) -> None:
        """Slow the reads down while the live messages arrive."""
        was_active, self.push_active = self.push_active, up
        if was_active != up:
            self.events.add(live_messages=up)
        if was_active and not up:
            self.counters.add("link_losses")
            self._last_notice = None  # The next one may be only the state.
        if up:
            self._cancel("link")
            self._pause = LOGIN_PAUSE
            self._reads_are_slow = True
            self._set_pace()
            if self._told:
                self._told = False
                _LOGGER.info("The live messages of the hood arrive again")
            if self._was_up and not was_active:
                self._read_after_loss()
            self._was_up = True
        elif "link" not in self._timers and self._reads_are_slow:
            self._after("link", PUSH_LOSS_TOLERANCE, self._read_often)

    @callback
    def _read_after_loss(self) -> None:
        """The messages sent in the meantime will not come any more."""
        if self.hood_seen is False:
            self.hood_seen = None
        if not self._read_pause:
            self._run(self.async_request_refresh())

    @callback
    def _read_often(self) -> None:
        # Only a live message can end a loss of the hood: without them it is not known.
        self.hood_seen = None
        self._cancel("hood")
        if self.hood_connected is False:
            self._set_hood_connected(None)
        self._reads_are_slow = False
        self._set_pace()
        self.codes.hurry()
        self._plan_end()
        if not self._read_pause:
            self._run(self.async_request_refresh())

    @callback
    def push_problem(self, problem: str) -> None:
        """Say once that the live messages do not arrive."""
        level = logging.DEBUG if self._told else logging.WARNING
        self._told = True
        _LOGGER.log(level, "No live messages, the hood is read every 30 seconds: %s", problem)

    @callback
    def push_auth_rejected(self) -> None:
        """Sign in again and open a new connection, less and less often."""
        if self._closed or self._renewing:
            return
        if "login" in self._timers:
            # Just signed in: it is not an old password of the broker.
            self.push_problem("access refused after a new sign-in")
        self._refused = True
        self.events.add(live_messages="refused")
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
            self.events.add(failed_sign_in=type(err).__name__, status=err.status)
            self._refused = True
        else:
            if not self._closed:
                self.async_start_push()
        finally:
            self._renewing = False
        self._after("login", self._pause, self._end_pause)
        self._pause = min(self._pause * 2, LONGEST_LOGIN_PAUSE)
