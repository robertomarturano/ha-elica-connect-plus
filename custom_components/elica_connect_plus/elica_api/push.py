# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Live state over MQTT."""

import logging
import ssl
from asyncio import AbstractEventLoop
from collections.abc import Callable
from typing import Any, Protocol

import paho.mqtt.client as paho
from paho.mqtt.enums import CallbackAPIVersion

from .auth import MqttCredentials
from .state import parse_push

_LOGGER = logging.getLogger(__name__)

# "Bad user name or password" and "Not authorized", as paho reports them.
_CREDENTIALS_REFUSED = (134, 135)


class PushListener(Protocol):
    """Receiver of the events, always called in the event loop."""

    def push_message(self, content: Any) -> None:
        """A message arrived, before its parts. It may hold private data."""

    def push_state(self, codes: dict[int, int]) -> None:
        """Some codes changed."""

    def push_hood_connected(self, connected: bool) -> None:
        """The cloud lost or found the hood."""

    def push_link_changed(self, up: bool) -> None:
        """Our link with the broker went up or down."""

    def push_auth_rejected(self) -> None:
        """The broker refused the credentials or the subscription."""

    def push_problem(self, problem: str) -> None:
        """The live messages do not arrive."""


class PushClient:
    """Connection of one hood. It is used once: start, then stop."""

    def __init__(
        self,
        host: str,
        port: int,
        credentials: MqttCredentials,
        cuid: str,
        tls_context: ssl.SSLContext,
        loop: AbstractEventLoop,
        listener: PushListener,
        client_factory: Callable[[str], Any] | None = None,
    ) -> None:
        self._address = (host, port)
        self._credentials = credentials
        self._topic = f"v1/device/{cuid}/statusjson"
        self._tls_context = tls_context
        self._loop = loop
        self._listener = listener
        self._make_client = client_factory or self._paho_client
        self._client: Any = None
        self._stopped = False

    @staticmethod
    def _paho_client(client_id: str) -> paho.Client:
        return paho.Client(
            CallbackAPIVersion.VERSION2, client_id=client_id, protocol=paho.MQTTv311
        )

    def start(self) -> None:
        """Connect in the background; paho retries by itself."""
        client = self._make_client(self._credentials.username)
        client.username_pw_set(self._credentials.username, self._credentials.password)
        client.tls_set_context(self._tls_context)
        client.reconnect_delay_set(min_delay=1, max_delay=120)
        client.on_connect = self._on_connect
        client.on_connect_fail = self._on_connect_fail
        client.on_subscribe = self._on_subscribe
        client.on_disconnect = self._on_disconnect
        client.on_message = self._on_message
        self._client = client
        client.connect_async(*self._address, keepalive=60)
        client.loop_start()

    def silence(self) -> None:
        """Drop the events from now on, also those already on their way."""
        self._stopped = True

    def stop(self) -> None:
        """Disconnect and wait for the thread, even a minute: not in the event loop."""
        self.silence()
        client, self._client = self._client, None
        if client is not None:
            client.disconnect()
            client.loop_stop()

    def _deliver(self, callback: Callable[..., None], *args: Any) -> None:
        """Move an event from the paho thread to the event loop."""

        def run() -> None:
            if not self._stopped:
                callback(*args)

        try:
            self._loop.call_soon_threadsafe(run)
        except RuntimeError:
            _LOGGER.debug("Event lost: the event loop is closed")

    def _on_connect(self, client: Any, _userdata: Any, _flags: Any, reason: Any, _props: Any) -> None:
        if not reason.is_failure:
            client.subscribe(self._topic, qos=1)
        elif reason.value in _CREDENTIALS_REFUSED:
            self._deliver(self._listener.push_auth_rejected)
        else:
            self._tell(f"broker not available: {reason}")

    def _on_connect_fail(self, _client: Any, _userdata: Any) -> None:
        self._tell("broker not reachable")

    def _on_subscribe(
        self, _client: Any, _userdata: Any, _mid: Any, reasons: Any, _props: Any
    ) -> None:
        # Only now the messages can arrive.
        if any(reason.is_failure for reason in reasons):
            self._tell("subscription refused")
            # paho would not ask again on a link that is up: a new sign-in does, less and less often.
            self._deliver(self._listener.push_auth_rejected)
        else:
            self._deliver(self._listener.push_link_changed, True)

    def _tell(self, problem: str) -> None:
        self._deliver(self._listener.push_problem, problem)

    def _on_disconnect(self, _client: Any, _userdata: Any, _flags: Any, reason: Any, _props: Any) -> None:
        _LOGGER.debug("Broker link lost: %s", reason)
        self._deliver(self._listener.push_link_changed, False)

    def _on_message(self, _client: Any, _userdata: Any, message: Any) -> None:
        content = parse_push(message.payload)
        if content.content is not None:
            self._deliver(self._listener.push_message, content.content)
        if content.codes:
            self._deliver(self._listener.push_state, content.codes)
        if content.connected is not None:
            self._deliver(self._listener.push_hood_connected, content.connected)
        if content.ignored:
            _LOGGER.debug("Fields ignored in a message: %s", ", ".join(content.ignored))
