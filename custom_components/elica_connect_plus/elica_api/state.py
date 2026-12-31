# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Reading of devices and MQTT messages."""

import json
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any, Self

from .errors import ElicaResponseError

GREASE = "grease"


def _first(raw: Mapping[str, Any], *names: str) -> str | None:
    return next((str(raw[name]) for name in names if raw.get(name) not in (None, "")), None)


def _flag(value: Any) -> bool | None:
    return value if isinstance(value, bool) else None


def parse_codes(raw: Any) -> dict[int, int]:
    """Keep the pairs that are numbers: one bad value must not lose the others."""
    codes: dict[int, int] = {}
    if isinstance(raw, Mapping):
        for code, value in raw.items():
            try:
                codes[int(code)] = int(value)
            except (TypeError, ValueError, OverflowError):
                continue
    return codes


def _whole(value: Any) -> int | None:
    """Keep a number, never a text or a truth value."""
    try:
        return None if isinstance(value, bool | str) else int(value)
    except (TypeError, ValueError, OverflowError):
        return None


@dataclass(frozen=True, slots=True)
class FilterInfo:
    """A filter as the cloud describes it."""

    kind: str | None
    efficiency: int | None
    status: str | None
    last_reset: str | None


@dataclass(frozen=True, slots=True)
class Hood:
    """A hood of the account."""

    id: str
    name: str
    cuid: str | None
    model_index: int | None
    product_code: str | None
    firmware: str | None
    serial_number: str | None
    connected: bool | None
    filters: tuple[FilterInfo, ...]
    codes: dict[int, int]
    raw: Mapping[str, Any] = field(repr=False)

    @classmethod
    def from_api(cls, raw: Any) -> Self:
        """Build a hood from the answer of the cloud."""
        if not isinstance(raw, Mapping):
            raise ElicaResponseError("The cloud did not describe a device")
        identifier = _first(raw, "id", "deviceId", "serialNumber", "serial")
        if identifier is None:
            raise ElicaResponseError("The cloud described a device without identifier")
        configuration = raw.get("configuration")
        index = raw.get("dataModelIdx")
        filters = raw.get("filters")
        return cls(
            id=identifier,
            name=_first(raw, "name", "deviceName", "alias") or "Elica Hood",
            cuid=_first(raw, "cuid", "serialNumber"),
            model_index=index if isinstance(index, int) else None,
            product_code=_first(raw, "prf"),
            firmware=_first(configuration, "revisionInfo") if isinstance(configuration, Mapping) else None,
            serial_number=_first(raw, "serialNumber", "serial"),
            connected=_flag(raw.get("connected")),
            filters=tuple(
                FilterInfo(
                    f.get("type"), _whole(f.get("efficiency")), f.get("status"), f.get("lastReset")
                )
                for f in (filters if isinstance(filters, list) else ())
                if isinstance(f, Mapping)
            ),
            codes=parse_codes(raw.get("dataModel")),
            raw=raw,
        )

    @property
    def grease_filter(self) -> FilterInfo | None:
        """The grease filter; the first one if none has that name."""
        named = (f for f in self.filters if str(f.kind).casefold() == GREASE)
        return next(named, self.filters[0] if self.filters else None)


@dataclass(frozen=True, slots=True)
class PushMessage:
    """Content of an MQTT message."""

    codes: dict[int, int]
    connected: bool | None
    # As received, None if it was not JSON. It may identify the account.
    content: Any = field(repr=False)
    # Names only: the values may identify the account.
    ignored: tuple[str, ...]


def parse_push(payload: bytes) -> PushMessage:
    """Read a message; what is not understood is left out."""
    try:
        content = json.loads(payload)
    except ValueError:
        return PushMessage({}, None, None, ())
    codes: dict[int, int] = {}
    connected: bool | None = None
    ignored: set[str] = set()
    for part in content if isinstance(content, list) else [content]:
        if not isinstance(part, Mapping):
            continue
        codes |= parse_codes(part.get("dataModel"))
        if (flag := _flag(part.get("connected"))) is not None:
            connected = flag
        ignored |= part.keys() - {"dataModel", "connected"}
    return PushMessage(codes, connected, content, tuple(sorted(ignored)))
