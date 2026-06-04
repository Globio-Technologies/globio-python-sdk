"""Globio SDK session management.

Provides in-memory session storage for server-side Python applications.
Unlike the JS SDK which can optionally use ``localStorage``, this
implementation is always in-memory since Python backends have no
browser storage equivalent.
"""

from __future__ import annotations

import time
from typing import Optional

from globio.types import GlobioSession


class SessionManager:
    """Manages the authenticated session lifecycle.

    Stores session data in memory and provides helpers for checking
    expiration and clearing state.

    Attributes:
        _session: The current session, or ``None`` if not authenticated.
    """

    def __init__(self) -> None:
        self._session: Optional[GlobioSession] = None

    def get(self) -> Optional[GlobioSession]:
        """Return the current session, or ``None`` if not set."""
        return self._session

    def set(self, session: GlobioSession) -> None:
        """Store a new session.

        Args:
            session: The authenticated session to store.
        """
        self._session = session

    def clear(self) -> None:
        """Remove the current session."""
        self._session = None

    def is_expired(self) -> bool:
        """Check whether the current access token has expired.

        Returns ``True`` if there is no session or the token expires
        within the next 60 seconds (to allow for clock skew and
        network latency).
        """
        if self._session is None:
            return True
        return time.time() > self._session.expires_at - 60
