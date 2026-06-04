from typing import Any, Dict, List, Optional

class WriteBatch:
    """A batch of write operations."""

    def __init__(self, client: Any):
        self._client = client
        self._operations: List[Dict[str, Any]] = []

    def set(self, collection: str, doc_id: str, data: Dict[str, Any]) -> 'WriteBatch':
        self._operations.append({
            "type": "set",
            "collection": collection,
            "id": doc_id,
            "data": data
        })
        return self

    def add(self, collection: str, data: Dict[str, Any]) -> 'WriteBatch':
        self._operations.append({
            "type": "add",
            "collection": collection,
            "data": data
        })
        return self

    def delete(self, collection: str, doc_id: str) -> 'WriteBatch':
        self._operations.append({
            "type": "delete",
            "collection": collection,
            "id": doc_id
        })
        return self

    def clear(self) -> None:
        self._operations = []

    def size(self) -> int:
        return len(self._operations)

    async def commit(self) -> Dict[str, Any]:
        if not self._operations:
            return {"results": []}
            
        res = await self._client.request("doc", "/batch", method="POST", body={"operations": self._operations}, auth=True)
        if not res.success: raise res.error
        self.clear()
        return res.data
