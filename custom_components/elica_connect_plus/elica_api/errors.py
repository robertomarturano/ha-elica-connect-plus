"""Errors raised by the Elica library."""


class ElicaError(Exception):
    """Base of every error of this library."""


class ElicaAuthError(ElicaError):
    """The account is refused: a new password is needed."""


class ElicaConnectionError(ElicaError):
    """The cloud cannot be reached or is temporarily out of service."""


class ElicaResponseError(ElicaError):
    """The cloud refused a request or answered something unexpected."""

    def __init__(self, message: str, status: int | None = None) -> None:
        super().__init__(message)
        self.status = status
