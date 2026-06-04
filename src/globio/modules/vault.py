from typing import Any, Dict, Optional, List, BinaryIO
import base64

class GlobioVault:
    """Globio Vault management."""
    def __init__(self, client: Any):
        self._client = client

    async def create_folder(self, path: str) -> Dict[str, Any]:
        res = await self._client.request("vault", "/folders", method="POST", body={"path": path}, auth=True)
        if not res.success: raise res.error
        return res.data

    async def list_folders(self, path: str = "/") -> List[Dict[str, Any]]:
        res = await self._client.request("vault", f"/folders?path={path}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def delete_folder(self, path: str) -> bool:
        res = await self._client.request("vault", "/folders", method="DELETE", body={"path": path}, auth=True)
        if not res.success: raise res.error
        return True

    async def upload_file(self, path: str, file_data: BinaryIO) -> Dict[str, Any]:
        content = base64.b64encode(file_data.read()).decode('utf-8')
        res = await self._client.request("vault", "/files/upload", method="POST", body={"path": path, "data": content}, auth=True)
        if not res.success: raise res.error
        return res.data

    async def init_multipart_upload(self, path: str) -> Dict[str, Any]:
        res = await self._client.request("vault", "/files/multipart/init", method="POST", body={"path": path}, auth=True)
        if not res.success: raise res.error
        return res.data

    async def complete_multipart_upload(self, upload_id: str, parts: List[Dict[str, Any]]) -> Dict[str, Any]:
        res = await self._client.request("vault", "/files/multipart/complete", method="POST", body={"upload_id": upload_id, "parts": parts}, auth=True)
        if not res.success: raise res.error
        return res.data

    async def get_file(self, path: str) -> Dict[str, Any]:
        res = await self._client.request("vault", f"/files/metadata?path={path}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def get_download_url(self, path: str) -> str:
        res = await self._client.request("vault", f"/files/download-url?path={path}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data.get("url", "")

    async def list_files(self, path: str = "/") -> List[Dict[str, Any]]:
        res = await self._client.request("vault", f"/files?path={path}", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def update_file_access(self, path: str, is_public: bool) -> Dict[str, Any]:
        res = await self._client.request("vault", "/files/access", method="PATCH", body={"path": path, "is_public": is_public}, auth=True)
        if not res.success: raise res.error
        return res.data

    async def delete_file(self, path: str) -> bool:
        res = await self._client.request("vault", "/files", method="DELETE", body={"path": path}, auth=True)
        if not res.success: raise res.error
        return True
