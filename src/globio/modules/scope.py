from typing import Any, Dict, List, Optional

class GlobioScope:
    """Globio Scope for metrics and analytics."""
    def __init__(self, client: Any):
        self._client = client

    async def track_event(self, event_name: str, properties: Optional[Dict[str, Any]] = None) -> None:
        res = await self._client.request("scope", "/events", method="POST", body={"name": event_name, "properties": properties or {}}, auth=True)
        if not res.success: raise res.error

    async def track_pageview(self, path: str, properties: Optional[Dict[str, Any]] = None) -> None:
        res = await self._client.request("scope", "/pageviews", method="POST", body={"path": path, "properties": properties or {}}, auth=True)
        if not res.success: raise res.error

    async def get_metrics(self, metric_name: str, timeframe: str) -> Dict[str, Any]:
        res = await self._client.request("scope", f"/metrics/{metric_name}?timeframe={timeframe}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def list_funnels(self) -> List[Dict[str, Any]]:
        res = await self._client.request("scope", "/funnels", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def get_funnel(self, funnel_id: str) -> Dict[str, Any]:
        res = await self._client.request("scope", f"/funnels/{funnel_id}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def create_funnel(self, name: str, steps: List[Dict[str, Any]]) -> Dict[str, Any]:
        res = await self._client.request("scope", "/funnels", method="POST", body={"name": name, "steps": steps}, auth=True)
        if not res.success: raise res.error
        return res.data

    async def get_retention(self, cohort_size: int = 30) -> Dict[str, Any]:
        res = await self._client.request("scope", f"/retention?cohort_size={cohort_size}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data
