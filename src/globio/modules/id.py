from typing import Any, Dict, Optional, List

class GlobioId:
    """Globio Identity management."""
    def __init__(self, client: Any):
        self._client = client

    async def sign_up(self, email: str, password: str, **kwargs) -> Dict[str, Any]:
        res = await self._client.request("id", "/auth/signup", method="POST", body={"email": email, "password": password, **kwargs})
        if not res.success: raise res.error
        return res.data

    async def sign_in(self, email: str, password: str) -> Dict[str, Any]:
        res = await self._client.request("id", "/auth/signin", method="POST", body={"email": email, "password": password})
        if not res.success: raise res.error
        return res.data

    async def sign_in_anonymously(self) -> Dict[str, Any]:
        res = await self._client.request("id", "/auth/anonymous", method="POST")
        if not res.success: raise res.error
        return res.data

    async def sign_in_with_oauth(self, provider: str, redirect_uri: str) -> str:
        res = await self._client.request("id", f"/auth/oauth/{provider}/url", method="POST", body={"redirect_uri": redirect_uri})
        if not res.success: raise res.error
        return res.data.get("url", "")

    async def handle_oauth_callback(self, provider: str, code: str) -> Dict[str, Any]:
        res = await self._client.request("id", f"/auth/oauth/{provider}/callback", method="POST", body={"code": code})
        if not res.success: raise res.error
        return res.data

    async def sign_in_with_telegram(self, init_data: str) -> Dict[str, Any]:
        res = await self._client.request("id", "/auth/telegram", method="POST", body={"init_data": init_data})
        if not res.success: raise res.error
        return res.data

    async def sign_in_with_whatsapp(self, token: str) -> Dict[str, Any]:
        res = await self._client.request("id", "/auth/whatsapp", method="POST", body={"token": token})
        if not res.success: raise res.error
        return res.data

    async def sign_in_with_sms(self, phone_number: str, code: str) -> Dict[str, Any]:
        res = await self._client.request("id", "/auth/sms/verify", method="POST", body={"phone_number": phone_number, "code": code})
        if not res.success: raise res.error
        return res.data

    async def send_sms_code(self, phone_number: str) -> None:
        res = await self._client.request("id", "/auth/sms/send", method="POST", body={"phone_number": phone_number})
        if not res.success: raise res.error

    async def verify_sms_code(self, phone_number: str, code: str) -> bool:
        res = await self._client.request("id", "/auth/sms/verify", method="POST", body={"phone_number": phone_number, "code": code})
        if not res.success: raise res.error
        return True

    async def send_whatsapp_code(self, phone_number: str) -> None:
        res = await self._client.request("id", "/auth/whatsapp/send", method="POST", body={"phone_number": phone_number})
        if not res.success: raise res.error

    async def verify_whatsapp_code(self, phone_number: str, code: str) -> bool:
        res = await self._client.request("id", "/auth/whatsapp/verify", method="POST", body={"phone_number": phone_number, "code": code})
        if not res.success: raise res.error
        return True

    async def send_email_verification(self, email: str) -> None:
        res = await self._client.request("id", "/auth/email/send", method="POST", body={"email": email})
        if not res.success: raise res.error

    async def verify_email(self, token: str) -> bool:
        res = await self._client.request("id", "/auth/email/verify", method="POST", body={"token": token})
        if not res.success: raise res.error
        return True

    async def request_password_reset(self, email: str) -> None:
        res = await self._client.request("id", "/auth/password/reset", method="POST", body={"email": email})
        if not res.success: raise res.error

    async def confirm_password_reset(self, token: str, new_password: str) -> bool:
        res = await self._client.request("id", "/auth/password/confirm", method="POST", body={"token": token, "new_password": new_password})
        if not res.success: raise res.error
        return True

    async def sign_out(self) -> None:
        res = await self._client.request("id", "/auth/signout", method="POST", auth=True)
        if not res.success: raise res.error

    async def get_user(self) -> Optional[Dict[str, Any]]:
        res = await self._client.request("id", "/auth/me", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    async def update_profile(self, data: Dict[str, Any]) -> Dict[str, Any]:
        res = await self._client.request("id", "/auth/me", method="PATCH", body=data, auth=True)
        if not res.success: raise res.error
        return res.data

    async def validate_token(self, token: str) -> bool:
        res = await self._client.request("id", "/auth/validate", method="POST", body={"token": token})
        if not res.success: raise res.error
        return True

    async def refresh_token(self, refresh_token: str) -> Dict[str, Any]:
        res = await self._client.request("id", "/auth/refresh", method="POST", body={"refresh_token": refresh_token})
        if not res.success: raise res.error
        return res.data

    async def get_session(self) -> Optional[Dict[str, Any]]:
        res = await self._client.request("id", "/auth/session", method="GET", auth=True)
        if not res.success: raise res.error
        return res.data

    def is_signed_in(self) -> bool:
        sess = self._client.session.get()
        return sess is not None
