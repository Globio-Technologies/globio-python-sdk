from typing import Any, Dict, List, Optional
from ..write_batch import WriteBatch
from ..transaction import Transaction

class GlobioDoc:
    """Document database module for Globio."""

    def __init__(self, client: Any):
        self._client = client

    async def get(self, collection: str, doc_id: str) -> Dict[str, Any]:
        res = await self._client.request("doc", f"/collections/{collection}/documents/{doc_id}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def set(self, collection: str, doc_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        res = await self._client.request("doc", f"/collections/{collection}/documents/{doc_id}", method="PUT", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def add(self, collection: str, data: Dict[str, Any]) -> Dict[str, Any]:
        res = await self._client.request("doc", f"/collections/{collection}/documents", method="POST", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def delete(self, collection: str, doc_id: str) -> None:
        res = await self._client.request("doc", f"/collections/{collection}/documents/{doc_id}", method="DELETE", auth=True)
        if not res.success: raise res.error

    async def query(self, collection: str, q: Dict[str, Any]) -> List[Dict[str, Any]]:
        res = await self._client.request("doc", f"/collections/{collection}/query", method="POST", body=q, auth=True)
        if not res.success: raise res.error
        return res.data.get("documents", [])

    def batch(self) -> WriteBatch:
        return WriteBatch(self._client)

    async def list_collections(self) -> List[Dict[str, Any]]:
        res = await self._client.request("doc", "/collections", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data.get("collections", [])

    async def create_collection(self, name: str, schema: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        payload = {"name": name}
        if schema:
            payload["schema"] = schema
        res = await self._client.request("doc", "/collections", method="POST", body=payload, auth=True)
        if not res.success: raise res.error
        return res.data

    async def list_indexes(self, collection: str) -> List[Dict[str, Any]]:
        res = await self._client.request("doc", f"/collections/{collection}/indexes", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data.get("indexes", [])

    async def create_index(self, collection: str, index: Dict[str, Any]) -> Dict[str, Any]:
        res = await self._client.request("doc", f"/collections/{collection}/indexes", method="POST", body=index, auth=True)
        if not res.success: raise res.error
        return res.data

    def transaction(self) -> Transaction:
        return Transaction(self._client)
