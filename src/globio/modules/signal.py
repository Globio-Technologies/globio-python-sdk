from typing import Any, Dict, List, Optional

class GlobioSignal:
    """Signal module for realtime communication."""
    def __init__(self, client: Any, base_url: str = ""):
        self._client = client

    async def connect(self) -> None:
        res = await self._client.request("signal", "/connect", method="POST", auth=True)
        if not res.success: raise res.error

    async def disconnect(self) -> None:
        res = await self._client.request("signal", "/disconnect", method="POST", auth=True)
        if not res.success: raise res.error

    async def subscribe(self, topic: str) -> None:
        res = await self._client.request("signal", "/subscribe", method="POST", body={"topic": topic}, auth=True)
        if not res.success: raise res.error

    async def unsubscribe(self, topic: str) -> None:
        res = await self._client.request("signal", "/unsubscribe", method="POST", body={"topic": topic}, auth=True)
        if not res.success: raise res.error

    async def send(self, topic: str, data: Dict[str, Any]) -> None:
        res = await self._client.request("signal", "/send", method="POST", body={"topic": topic, "data": data}, auth=True)
        if not res.success: raise res.error

    async def send_to_user(self, user_id: str, data: Dict[str, Any]) -> None:
        res = await self._client.request("signal", f"/users/{user_id}/send", method="POST", body={"data": data}, auth=True)
        if not res.success: raise res.error

    async def create_topic(self, name: str) -> Dict[str, Any]:
        res = await self._client.request("signal", "/topics", method="POST", body={"name": name}, auth=True)
        if not res.success: raise res.error
        return res.data

    async def get_topic(self, topic_id: str) -> Dict[str, Any]:
        res = await self._client.request("signal", f"/topics/{topic_id}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def delete_topic(self, topic_id: str) -> None:
        res = await self._client.request("signal", f"/topics/{topic_id}", method="DELETE", auth=True)
        if not res.success: raise res.error

    async def get_subscriptions(self) -> List[str]:
        res = await self._client.request("signal", "/subscriptions", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def list_topics(self) -> List[Dict[str, Any]]:
        res = await self._client.request("signal", "/topics", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data
