from typing import Any, Dict, List, Optional

class GlobioBrain:
    """GlobioBrain module for AI agents, conversations, and moderation."""
    
    def __init__(self, client: Any):
        self._client = client

    async def chat(self, data: Dict[str, Any]) -> Any:
        res = await self._client.request("brain", "/chat", method="POST", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def moderate(self, data: Dict[str, Any]) -> Any:
        res = await self._client.request("brain", "/moderate", method="POST", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def list_providers(self) -> List[Any]:
        res = await self._client.request("brain", "/providers", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def upsert_provider(self, data: Dict[str, Any]) -> Any:
        res = await self._client.request("brain", "/providers", method="PUT", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def delete_provider(self, provider_id: str) -> None:
        res = await self._client.request("brain", f"/providers/{provider_id}", method="DELETE", auth=True)
        if not res.success: raise res.error

    async def list_agents(self) -> List[Any]:
        res = await self._client.request("brain", "/agents", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def create_agent(self, data: Dict[str, Any]) -> Any:
        res = await self._client.request("brain", "/agents", method="POST", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def get_agent(self, agent_id: str) -> Any:
        res = await self._client.request("brain", f"/agents/{agent_id}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def update_agent(self, agent_id: str, data: Dict[str, Any]) -> Any:
        res = await self._client.request("brain", f"/agents/{agent_id}", method="PATCH", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def delete_agent(self, agent_id: str) -> None:
        res = await self._client.request("brain", f"/agents/{agent_id}", method="DELETE", auth=True)
        if not res.success: raise res.error

    async def get_conversation(self, conversation_id: str) -> Any:
        res = await self._client.request("brain", f"/conversations/{conversation_id}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def clear_conversation(self, conversation_id: str) -> None:
        res = await self._client.request("brain", f"/conversations/{conversation_id}", method="DELETE", auth=True)
        if not res.success: raise res.error

    async def list_moderation_logs(self) -> List[Any]:
        res = await self._client.request("brain", "/moderation", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data
