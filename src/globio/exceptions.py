"""Globio SDK exception hierarchy and error parsing utilities."""

from __future__ import annotations

from typing import Any, Dict


class GlobioError(Exception):
    """Base exception for all Globio SDK errors.

    Attributes:
        code: Machine-readable error code (e.g. ``'AUTH_FAILED'``).
        message: Human-readable error description.
        status: HTTP status code associated with the error.
    """

    def __init__(self, code: str, message: str, status: int) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.status = status

    def __repr__(self) -> str:
        return f"GlobioError(code={self.code!r}, message={self.message!r}, status={self.status})"


class GlobioNetworkError(GlobioError):
    """Raised when a network-level failure occurs (e.g. connection refused, timeout)."""

    def __init__(self, message: str = "Network request failed") -> None:
        super().__init__(code="NETWORK_ERROR", message=message, status=0)


class GlobioAuthError(GlobioError):
    """Raised when authentication or authorization fails."""

    def __init__(self, message: str = "Authentication failed", status: int = 401) -> None:
        super().__init__(code="AUTH_ERROR", message=message, status=status)


class GlobioValidationError(GlobioError):
    """Raised when request validation fails (e.g. missing fields, bad format)."""

    def __init__(self, message: str = "Validation failed", status: int = 400) -> None:
        super().__init__(code="VALIDATION_ERROR", message=message, status=status)


def parse_error(status: int, body: Dict[str, Any]) -> GlobioError:
    """Parse an API error response into the appropriate ``GlobioError`` subclass.

    Args:
        status: The HTTP status code from the response.
        body: The parsed JSON body from the error response.

    Returns:
        A ``GlobioError`` (or subclass) representing the failure.
    """
    code = str(body.get("code", body.get("error", "UNKNOWN")))
    message = str(body.get("error", body.get("message", "An unknown error occurred")))

    if status in (401, 403):
        return GlobioAuthError(message=message, status=status)

    if status in (400, 422):
        return GlobioValidationError(message=message, status=status)

    return GlobioError(code=code, message=message, status=status)
