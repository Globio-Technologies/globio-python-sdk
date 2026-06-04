from typing import Any, Dict, List, Optional

class GlobioPulse:
    """Pulse module for configuration and feature flags."""
    def __init__(self, client: Any, base_url: str = ""):
        self._client = client

    async def list_environments(self) -> List[str]:
        res = await self._client.request("pulse", "/environments", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def create_environment(self, name: str) -> Dict[str, Any]:
        res = await self._client.request("pulse", "/environments", method="POST", body={"name": name}, auth=True)
        if not res.success: raise res.error
        return res.data

    async def get_configs(self) -> Dict[str, Any]:
        res = await self._client.request("pulse", "/configs", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def set_config(self, key: str, value: Any) -> Dict[str, Any]:
        res = await self._client.request("pulse", "/configs", method="POST", body={"key": key, "value": value}, auth=True)
        if not res.success: raise res.error
        return res.data

    async def delete_config(self, key: str) -> None:
        res = await self._client.request("pulse", f"/configs/{key}", method="DELETE", auth=True)
        if not res.success: raise res.error

    async def get_flags(self) -> Dict[str, bool]:
        res = await self._client.request("pulse", "/flags", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def set_flag(self, key: str, value: bool) -> Dict[str, Any]:
        res = await self._client.request("pulse", "/flags", method="POST", body={"key": key, "value": value}, auth=True)
        if not res.success: raise res.error
        return res.data

    async def delete_flag(self, key: str) -> None:
        res = await self._client.request("pulse", f"/flags/{key}", method="DELETE", auth=True)
        if not res.success: raise res.error

    async def evaluate_flag(self, key: str, context: Dict[str, Any]) -> bool:
        res = await self._client.request("pulse", f"/flags/{key}/evaluate", method="POST", body={"context": context}, auth=True)
        if not res.success: raise res.error
        return res.data.get("enabled", False)

    async def get_all(self) -> Dict[str, Any]:
        res = await self._client.request("pulse", "/all", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def get_config(self, key: str) -> Any:
        res = await self._client.request("pulse", f"/configs/{key}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data.get("value")

    async def is_enabled(self, key: str) -> bool:
        res = await self._client.request("pulse", f"/flags/{key}/enabled", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data.get("enabled", False)
