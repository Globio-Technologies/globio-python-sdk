from typing import Any, Dict, List, Optional

class Transaction:
    """A transaction for atomic read and write operations."""

    def __init__(self, client: Any):
        self._client = client
        self._id: Optional[str] = None
        self._operations: List[Dict[str, Any]] = []

    async def get(self, collection: str, doc_id: str) -> Dict[str, Any]:
        if not self._id:
            res = await self._client.request("doc", "/transaction/begin", method="POST", auth=True)
            if not res.success: raise res.error
            self._id = res.data["transactionId"]

        res = await self._client.request("doc", f"/collections/{collection}/documents/{doc_id}?transactionId={self._id}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    def set(self, collection: str, doc_id: str, data: Dict[str, Any]) -> 'Transaction':
        self._operations.append({
            "type": "set",
            "collection": collection,
            "id": doc_id,
            "data": data
        })
        return self

    def delete(self, collection: str, doc_id: str) -> 'Transaction':
        self._operations.append({
            "type": "delete",
            "collection": collection,
            "id": doc_id
        })
        return self

    async def commit(self) -> Dict[str, Any]:
        if not self._id:
            raise ValueError("Transaction has not been started.")

        res = await self._client.request("doc", "/transaction/commit", method="POST", body={"transactionId": self._id, "operations": self._operations}, auth=True)
        if not res.success: raise res.error
        self._id = None
        self._operations = []
        return res.data
