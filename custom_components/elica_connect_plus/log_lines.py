# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Last lines of the log of this integration, in memory only, for the diagnostics."""

import ipaddress
import logging
import re
import traceback
from collections import deque
from collections.abc import Iterable
from datetime import UTC, datetime

from .elica_api import ElicaError

KEPT_LINES = 200
LONGEST_LINE = 2000
# The search of the private data slows down on very long lines: they are cut before it.
LONGEST_KEPT = 3 * LONGEST_LINE
HIDDEN = "**REDACTED**"

# Shapes of what identifies a person, a home or a device, whatever its name.
_SHAPES = re.compile(
    r"""
    [^\s@<>"']{1,64}@[^\s@<>"']{1,255}\.[^\s@<>"',;:]+              # email
    | \beyJ[\w-]+(?:\.[\w-]*)*                                      # signed token
    | \b[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}\b               # UUID
    | \b[0-9a-f]{2}(?:[:-][0-9a-f]{2}){5}\b                         # MAC
    | \b(?=[0-9a-f]*\d)(?=[0-9a-f]*[a-f])[0-9a-f]{12}\b             # MAC without separators
    | \b[0-9a-f]{16,}\b                                             # long hexadecimal number
    | (?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.]*\w)                 # IPv4
    """,
    re.IGNORECASE | re.VERBOSE,
)
_SECRET = re.compile(r"(?<![\w+/=-])[\w+/=-]{20,}(?![\w+/=-])")
_IPV6 = re.compile(r"(?<![\w:])[0-9a-f:]*:[0-9a-f:]*:[0-9a-f:.]*(?![\w:])", re.IGNORECASE)
# The folders of a path can hold the name of a person. Nothing of a path stays, except what comes
# after a folder of the program and the names of the known kinds of file.
_QUOTED_PATH = re.compile(
    r"""(?P<quote>['"])(?P<path>(?:file:|[a-z]:|~)?[/\\]{1,4}[^\s/\\][^\n]*?)(?P=quote)""", re.IGNORECASE
)
# Without quotes nobody knows where it ends: it goes with the rest of the line.
_BARE_PATH = re.compile(
    r"""
    (?: \bfile:[/\\]{1,4} | (?<![\w/\\])(?:[a-z]:|~)[/\\]{1,4} | (?<![\w/\\:~])[/\\]{1,4}
      | (?<=:)[/\\](?![/\\]) | [/\\]{1,4}(?=(?:home|users)[/\\]) )
    (?=[^\s/\\]) (?P<path>[^\n]*)
    """,
    re.IGNORECASE | re.VERBOSE,
)
_PERSONAL = re.compile(r"(?:^|[/\\])(?:home|users)[/\\]", re.IGNORECASE)
_OURS = re.compile(r"(?:^|[/\\])((?:custom_components|site-packages|homeassistant)[/\\].*)$")
_FILE = re.compile(r"[/\\]([\w-]+\.(?:py|js|json|yaml|woff2))$")


# Errors that speak only of names and types of the program, and those of our library.
_OWN_WORDS = (ElicaError, AttributeError, ImportError, NotImplementedError, TimeoutError, TypeError)


def _describe(error: BaseException | None) -> str:
    """Traceback without the words of the errors that can repeat what the cloud sent."""
    parts: list[str] = []
    while error is not None and len(parts) < 5:
        words = f": {error}" if isinstance(error, _OWN_WORDS) else ""
        parts.insert(0, "".join(traceback.format_tb(error.__traceback__)) + type(error).__name__ + words)
        error = error.__cause__ or (None if error.__suppress_context__ else error.__context__)
    return "\n".join(parts)


def _hide_secret(found: re.Match[str]) -> str:
    """A long word that mixes capitals, small letters and digits is not a name."""
    word = found[0]
    mixed = all(any(test(c) for c in word) for test in (str.isupper, str.islower, str.isdigit))
    return HIDDEN if mixed else word


def _hide_ipv6(found: re.Match[str]) -> str:
    # The punctuation of the sentence can follow it.
    for address in (found[0], found[0].rstrip(":."), found[0].lstrip(":")):
        try:
            ipaddress.IPv6Address(address)
        except ValueError:
            # A time, for example.
            continue
        return found[0].replace(address, HIDDEN)
    return found[0]


def _shorten(path: str) -> str:
    """Keep a path from the first folder of the program, or only the name of the file."""
    ours = _OURS.search(path) or _FILE.search(path)
    return HIDDEN if ours is None or _PERSONAL.search(ours[1]) else ours[1]


def _hide_paths(text: str) -> str:
    text = _QUOTED_PATH.sub(lambda m: m["quote"] + _shorten(m["path"]) + m["quote"], text)
    return _BARE_PATH.sub(lambda m: _shorten("/" + m["path"].partition(" ")[0]), text)


def hide(text: str, private: Iterable[str]) -> str:
    """Remove the known private values, then everything that looks like one."""
    for value in sorted(filter(None, private), key=len, reverse=True):
        # Whole words only: a hood called "Hood" must not empty the sentences.
        before = r"(?<!\w)" if value[0].isalnum() else ""
        after = r"(?!\w)" if value[-1].isalnum() else ""
        text = re.sub(before + re.escape(value) + after, HIDDEN, text)
    text = _hide_paths(text)
    text = _SHAPES.sub(HIDDEN, text)
    return _IPV6.sub(_hide_ipv6, _SECRET.sub(_hide_secret, text))


class LastLines(logging.Handler):
    """Keep the lines that the log already takes: it changes no level."""

    def __init__(self) -> None:
        super().__init__()
        self._lines: deque[str] = deque(maxlen=KEPT_LINES)
        # Also of an entry removed or renamed: its lines are still here.
        self._private: set[str] = set()

    def emit(self, record: logging.LogRecord) -> None:
        """Keep a line."""
        try:
            text = record.getMessage()
            if record.exc_info and record.exc_info[1]:
                text += "\n" + _describe(record.exc_info[1])
        except Exception:
            self.handleError(record)
            return
        when = datetime.fromtimestamp(record.created, UTC).isoformat(timespec="milliseconds")
        name = record.name.rpartition(f"{__package__}.")[2]
        line = f"{when} {record.levelname} {name}: {text}"
        if len(line) > LONGEST_KEPT:
            # Never half a word: it could be a private one.
            line = re.sub(r"\S*$", "", line[:LONGEST_KEPT])
        self._lines.append(line)

    def remember(self, private: Iterable[str]) -> set[str]:
        """Note values that must not leave; tell all those seen until now."""
        self._private.update(private)
        return self._private

    def report(self) -> list[str]:
        """Lines without private data, the oldest first."""
        # A cut could leave half of a private value: it comes last.
        return [hide(line, self._private)[:LONGEST_LINE] for line in self._lines.copy()]

    def clear(self) -> None:
        """Forget everything."""
        self._lines.clear()
        self._private.clear()


# One for all the hoods, kept while an entry is reloaded: a fault is often just before that.
LAST_LINES = LastLines()


def start() -> None:
    """Listen to the log of the integration; more than once changes nothing."""
    logging.getLogger(__package__).addHandler(LAST_LINES)
