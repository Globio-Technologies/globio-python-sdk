from typing import Any, Dict, List, Optional

class GlobioMart:
    """GlobioMart module for managing economy, currencies, catalogs, and items."""
    
    def __init__(self, client: Any):
        self._client = client

    async def list_currencies(self) -> List[Any]:
        res = await self._client.request("mart", "/currencies", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def create_currency(self, data: Dict[str, Any]) -> Any:
        res = await self._client.request("mart", "/currencies", method="POST", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def delete_currency(self, currency_id: str) -> None:
        res = await self._client.request("mart", f"/currencies/{currency_id}", method="DELETE", auth=True)
        if not res.success: raise res.error

    async def list_catalogs(self) -> List[Any]:
        res = await self._client.request("mart", "/catalogs", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def create_catalog(self, data: Dict[str, Any]) -> Any:
        res = await self._client.request("mart", "/catalogs", method="POST", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def list_items(self, catalog_id: str) -> List[Any]:
        res = await self._client.request("mart", f"/catalogs/{catalog_id}/items", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def create_item(self, catalog_id: str, data: Dict[str, Any]) -> Any:
        res = await self._client.request("mart", f"/catalogs/{catalog_id}/items", method="POST", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def get_item(self, item_id: str) -> Any:
        res = await self._client.request("mart", f"/items/{item_id}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def get_wallet(self, user_id: str) -> List[Any]:
        res = await self._client.request("mart", f"/wallets/{user_id}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def get_wallet_by_currency(self, user_id: str, currency_id: str) -> Any:
        res = await self._client.request("mart", f"/wallets/{user_id}/{currency_id}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def purchase(self, data: Dict[str, Any]) -> Any:
        res = await self._client.request("mart", "/purchase", method="POST", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def get_inventory(self, user_id: str) -> List[Any]:
        res = await self._client.request("mart", f"/inventory/{user_id}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def list_transactions(self, user_id: str) -> List[Any]:
        res = await self._client.request("mart", f"/transactions/{user_id}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def create_payment_intent(self, data: Dict[str, Any]) -> Any:
        res = await self._client.request("mart", "/payments/intent", method="POST", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def validate_receipt(self, data: Dict[str, Any]) -> Any:
        res = await self._client.request("mart", "/payments/validate", method="POST", body=data, auth=True)
        if not res.success: raise res.error
        return res.data
