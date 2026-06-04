from typing import Any, Dict, List, Optional

class GlobioCode:
    """GlobioCode module for serverless functions and hooks."""
    
    def __init__(self, client: Any):
        self._client = client

    async def list_functions(self) -> List[Any]:
        res = await self._client.request("code", "/functions", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def create_function(self, data: Dict[str, Any]) -> Any:
        res = await self._client.request("code", "/functions", method="POST", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def create_hook(self, function_id: str, data: Dict[str, Any]) -> Any:
        res = await self._client.request("code", f"/functions/{function_id}/hooks", method="POST", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def list_hooks(self, function_id: str) -> List[Any]:
        res = await self._client.request("code", f"/functions/{function_id}/hooks", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def get_function(self, function_id: str) -> Any:
        res = await self._client.request("code", f"/functions/{function_id}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def update_function(self, function_id: str, data: Dict[str, Any]) -> Any:
        res = await self._client.request("code", f"/functions/{function_id}", method="PATCH", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def update_hook(self, function_id: str, hook_id: str, data: Dict[str, Any]) -> Any:
        res = await self._client.request("code", f"/functions/{function_id}/hooks/{hook_id}", method="PATCH", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def delete_function(self, function_id: str) -> None:
        res = await self._client.request("code", f"/functions/{function_id}", method="DELETE", auth=True)
        if not res.success: raise res.error

    async def toggle_function(self, function_id: str, active: bool) -> Any:
        res = await self._client.request("code", f"/functions/{function_id}/toggle", method="POST", body={"active": active}, auth=True)
        if not res.success: raise res.error
        return res.data

    async def invoke(self, function_id: str, data: Optional[Dict[str, Any]] = None) -> Any:
        res = await self._client.request("code", f"/functions/{function_id}/invoke", method="POST", body=data or {}, auth=True)
        if not res.success: raise res.error
        return res.data

    async def get_invocations(self, function_id: str) -> List[Any]:
        res = await self._client.request("code", f"/functions/{function_id}/invocations", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data
