# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Devices and commands over REST."""

import json
import logging
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from .auth import Session, decode
from .errors import ElicaResponseError
from .state import Hood

_LOGGER = logging.getLogger(__name__)

# How long the cloud waits for the hood, in milliseconds.
_COMMAND_TIMEOUT = 30000


@dataclass(frozen=True, slots=True)
class CommandAnswer:
    """What the cloud says about a command it has taken; None is what it leaves out."""

    status: int
    acknowledged: bool | None = None
    timedout: bool | None = None
    running: bool | None = None

    @classmethod
    def read(cls, status: int, text: str) -> CommandAnswer:
        """Take the known fields; any other content is not an error, the command has gone."""
        try:
            answer = json.loads(text)
        except ValueError:
            answer = None
        if not isinstance(answer, Mapping):
            return cls(status)
        known = (answer.get(name) for name in ("acknowledged", "timedout", "running"))
        return cls(status, *(value if isinstance(value, bool) else None for value in known))


class CloudClient:
    """REST side of the Elica cloud."""

    def __init__(self, session: Session) -> None:
        self._session = session

    async def devices(self) -> list[Hood]:
        """Hoods of the account."""
        answer = decode(*await self._send("GET", "/devices"))
        if isinstance(answer, Mapping):
            answer = answer.get("devices", answer.get("data"))
        if not isinstance(answer, list):
            raise ElicaResponseError("The cloud did not list the devices")
        hoods = []
        for raw in answer:
            try:
                hoods.append(Hood.from_api(raw))
            except ElicaResponseError as err:
                _LOGGER.debug("Device skipped: %s", err)
        return hoods

    async def device(self, device_id: str) -> Hood:
        """Current state of a hood."""
        return Hood.from_api(decode(*await self._send("GET", f"/devices/{device_id}")))

    async def send(self, device_id: str, codes: Mapping[int, int]) -> CommandAnswer:
        """Send codes to a hood. Never repeated: it may have been executed."""
        status, text = await self._send(
            "POST",
            f"/devices/{device_id}/commands",
            {
                "async": True,
                "capabilities": {str(int(code)): value for code, value in codes.items()},
                "name": "capabilities",
                "timeout": _COMMAND_TIMEOUT,
                "type": "Hood",
            },
        )
        if status >= 300:
            raise ElicaResponseError(f"Command refused (HTTP {status})", status)
        return CommandAnswer.read(status, text)

    async def set_timer(self, device_id: str, minutes: int) -> CommandAnswer:
        """Switch the motor off after some minutes; 0 cancels. Writing the code does not last."""
        status, text = await self._send("POST", f"/devices/{device_id}/fanTimeout?timeout={minutes}")
        if status >= 300:
            raise ElicaResponseError(f"Timer refused (HTTP {status})", status)
        return CommandAnswer.read(status, text)

    async def _send(self, method: str, path: str, body: Any = None) -> tuple[int, str]:
        token = await self._session.token()
        status, text = await self._request(method, path, token, body)
        if status == 401:
            # Refused before being executed: safe to send again with a new token.
            token = await self._session.renew(token)
            status, text = await self._request(method, path, token, body)
        if status == 401:
            # Only the password tells a refused account from a fault of the cloud.
            await self._session.login()
            status, text = await self._request(method, path, await self._session.token(), body)
        return status, text

    async def _request(self, method: str, path: str, token: str, body: Any) -> tuple[int, str]:
        headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
        return await self._session.request(
            method, path, headers=headers, json_body=body
        )
