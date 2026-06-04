"""Globio SDK HTTP client.

Provides the core :class:`GlobioClient` that handles authenticated
requests, session management, and connection lifecycle for the Globio
platform API.
"""

from __future__ import annotations

import httpx
from typing import Any, Dict, Optional

from globio.session import SessionManager
from globio.types import GlobioConfig, GlobioResult


class GlobioClient:
    """Async HTTP client for the Globio platform API.

    Usage::

        async with GlobioClient(GlobioConfig(api_key="...")) as client:
            result = await client.request("doc", "/collections")

    Args:
        config: Client configuration including API key and base URL.
    """

    def __init__(self, config: GlobioConfig) -> None:
        self.config = config
        self.session = SessionManager()
        self._http = httpx.AsyncClient(
            base_url=config.base_url,
            timeout=httpx.Timeout(30.0),
        )

    async def request(
        self,
        service: str,
        path: str,
        method: str = "GET",
        body: Any = None,
        auth: bool = False,
        headers: Optional[Dict[str, str]] = None,
    ) -> GlobioResult[Any]:
        """Send an HTTP request to the Globio API.

        Args:
            service: Service name (e.g., 'id', 'doc').
            path: Endpoint path (e.g., '/auth/me').
            method: HTTP method. Defaults to 'GET'.
            body: Request body to serialize as JSON.
            auth: Whether to include the authorization token.
            headers: Additional HTTP headers to include.

        Returns:
            A ``GlobioResult`` containing the response data or an error.
        """
        import json
        from globio.exceptions import parse_error, GlobioNetworkError

        if headers is None:
            headers = {}

        req_headers = {
            "X-Globio-Key": self.config.api_key,
            **headers,
        }

        content = None
        if body is not None:
            content = json.dumps(body)
            req_headers["Content-Type"] = "application/json"

        if auth:
            if self.session.is_expired() and self.session.get() and self.session.get().refresh_token:
                await self._refresh_session()

            sess = self.session.get()
            if sess:
                req_headers["Authorization"] = f"Bearer {sess.access_token}"

        url = f"/{service}{path}"

        try:
            response = await self._http.request(
                method=method,
                url=url,
                headers=req_headers,
                content=content,
            )
        except httpx.RequestError as e:
            return GlobioResult(success=False, error=GlobioNetworkError(str(e)))

        try:
            response_body = response.json()
        except ValueError:
            response_body = {}

        if not response.is_success:
            return GlobioResult(success=False, error=parse_error(response.status_code, response_body))

        data = response_body.get("data", response_body)
        return GlobioResult(success=True, data=data)
