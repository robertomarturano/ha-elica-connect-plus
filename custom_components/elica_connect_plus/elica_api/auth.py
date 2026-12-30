# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Account session: access token and MQTT credentials."""

import asyncio
import base64
import json
import time
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any

import aiohttp

from .errors import ElicaAuthError, ElicaConnectionError, ElicaLimitError, ElicaResponseError

BASE_URL = "https://cloudprod.elica.com/eiot-api/v1"

# Constants of the vendor's application, the same for every user.
_APPLICATION = (
    "eiot-app",
    "VqwG1KTB77UeROu",
)
_APPLICATION_UUID = "c48d13c2352cc536"

_REQUEST_TIMEOUT = aiohttp.ClientTimeout(total=20)
_RENEW_BEFORE_END = 120
# Errors of a sign-in that speak of the account; the others are faults (RFC 6749, 5.2).
_ACCOUNT_ERRORS = ("invalid_grant", "access_denied", "unauthorized")


@dataclass(frozen=True, slots=True)
class MqttCredentials:
    """User of the message broker."""

    username: str
    password: str = field(repr=False)


def _claims(token: str) -> Mapping[str, Any]:
    """Content of a JWT, empty when the token has another form."""
    try:
        body = token.split(".")[1]
        claims = json.loads(base64.urlsafe_b64decode(body + "=" * (-len(body) % 4)))
    except (IndexError, ValueError):
        return {}
    return claims if isinstance(claims, Mapping) else {}


def _is_refusal(status: int, text: str) -> bool:
    """Tell a refused account from a fault: also a filter in between answers 400 or 403."""
    if status not in (400, 403):
        return status == 401
    try:
        answer = json.loads(text)
    except ValueError:
        return False
    return isinstance(answer, Mapping) and answer.get("error") in _ACCOUNT_ERRORS


def _seconds(value: str | None) -> float | None:
    """Pause asked by the cloud; the form with a date is not used."""
    return float(value) if value and value.isascii() and value.isdigit() else None


class Session:
    """Keeps one account signed in."""

    def __init__(self, http: aiohttp.ClientSession, email: str, password: str) -> None:
        self._http = http
        self._email = email
        self._password = password
        self._lock = asyncio.Lock()
        self._token: str | None = None
        self._refresh_token: str | None = None
        self._valid_until: float | None = None
        self.mqtt_credentials: MqttCredentials | None = None

    async def request(
        self,
        method: str,
        path: str,
        *,
        headers: Mapping[str, str] | None = None,
        data: Mapping[str, str] | None = None,
        json_body: Any = None,
    ) -> tuple[int, str]:
        """Send one request; return status and text."""
        try:
            async with self._http.request(
                method,
                BASE_URL + path,
                headers=headers,
                data=data,
                json=json_body,
                timeout=_REQUEST_TIMEOUT,
            ) as reply:
                status, text = reply.status, await reply.text()
                pause = _seconds(reply.headers.get("Retry-After"))
        except (aiohttp.ClientError, TimeoutError, UnicodeDecodeError) as err:
            raise ElicaConnectionError(f"Elica cloud not reachable: {type(err).__name__}") from err
        if status == 429:
            raise ElicaLimitError("Too many requests for the Elica cloud (HTTP 429)", pause)
        if status >= 500:
            raise ElicaConnectionError(f"Elica cloud out of service (HTTP {status})", status)
        return status, text

    async def login(self) -> None:
        """Sign in with the password."""
        async with self._lock:
            await self._login()

    async def token(self) -> str:
        """Token valid for the next request."""
        async with self._lock:
            if self._token is None:
                await self._login()
            elif self._valid_until is not None and time.time() > self._valid_until - _RENEW_BEFORE_END:
                await self._renew()
            assert self._token is not None
            return self._token

    async def renew(self, refused: str) -> str:
        """Replace a refused token, unless another request already did it."""
        async with self._lock:
            if self._token is None or self._token == refused:
                await self._renew()
            assert self._token is not None
            return self._token

    async def _login(self) -> None:
        await self._grant(
            grant_type="password",
            username=self._email,
            password=self._password,
            scope="default",
        )

    async def _renew(self) -> None:
        if self._refresh_token is not None:
            refresh_token, self._refresh_token = self._refresh_token, None
            try:
                await self._grant(grant_type="refresh_token", refresh_token=refresh_token)
            except (ElicaAuthError, ElicaResponseError):
                pass
            else:
                if self.mqtt_credentials is not None:
                    return
        await self._login()

    async def _grant(self, **form: str) -> None:
        basic = base64.b64encode(":".join(_APPLICATION).encode()).decode()
        status, text = await self.request(
            "POST",
            "/oauth/token",
            headers={"Authorization": f"Basic {basic}"},
            data={**form, "app_uuid": _APPLICATION_UUID},
        )
        if _is_refusal(status, text):
            raise ElicaAuthError("The Elica account was refused")
        answer = decode(status, text)
        token = answer.get("access_token") if isinstance(answer, Mapping) else None
        if not isinstance(token, str) or not token:
            raise ElicaResponseError("The sign-in answer has no token", status)
        claims = _claims(token)
        end, refresh_token = claims.get("exp"), answer.get("refresh_token")
        username, password = claims.get("mqtt_usr"), claims.get("mqtt_psw")
        self._token = token
        self._valid_until = float(end) if isinstance(end, int | float) else None
        self._refresh_token = refresh_token if isinstance(refresh_token, str) else None
        self.mqtt_credentials = (
            MqttCredentials(str(username), str(password)) if username and password else None
        )


def decode(status: int, text: str) -> Any:
    """JSON of a successful answer."""
    if status >= 300:
        raise ElicaResponseError(f"Request refused (HTTP {status})", status)
    try:
        return json.loads(text)
    except ValueError as err:
        raise ElicaResponseError("The answer is not JSON", status) from err
