# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Errors raised by the Elica library."""


class ElicaError(Exception):
    """Base of every error of this library."""

    # HTTP status, when the cloud answered.
    status: int | None = None


class ElicaAuthError(ElicaError):
    """The account is refused: a new password is needed."""


class ElicaConnectionError(ElicaError):
    """The cloud cannot be reached or is temporarily out of service."""

    def __init__(self, message: str = "", status: int | None = None) -> None:
        super().__init__(message)
        self.status = status


class ElicaLimitError(ElicaConnectionError):
    """The cloud asks for fewer requests."""

    def __init__(self, message: str, retry_after: float | None = None) -> None:
        super().__init__(message, 429)
        self.retry_after = retry_after


class ElicaResponseError(ElicaError):
    """The cloud refused a request or answered something unexpected."""

    def __init__(self, message: str, status: int | None = None) -> None:
        super().__init__(message)
        self.status = status
