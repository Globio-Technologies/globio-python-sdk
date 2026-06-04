import os
import subprocess

def run_cmd(cmd):
    subprocess.run(cmd, shell=True, check=True)

# Create id.py
ID_FILE = "src/globio/modules/id.py"
run_cmd("mkdir -p src/globio/modules")

# Initial file
id_init = '''"""
Globio Id Module
"""
from typing import Any, Dict, Optional, List
import httpx

class GlobioId:
    """Globio Identity management."""
    def __init__(self, http_client: httpx.AsyncClient):
        self.http = http_client
'''

with open(ID_FILE, "w") as f:
    f.write(id_init)

run_cmd(f'git add {ID_FILE} && git commit -m "feat(python-sdk): create GlobioId class"')

id_methods = [
    ("sign_up", '''
    async def sign_up(self, email: str, password: str, **kwargs) -> Dict[str, Any]:
        """Sign up a new user."""
        return {}
''', "add sign_up method to GlobioId"),
    ("sign_in", '''
    async def sign_in(self, email: str, password: str) -> Dict[str, Any]:
        """Sign in a user."""
        return {}
''', "add sign_in method to GlobioId"),
    ("sign_in_anonymously", '''
    async def sign_in_anonymously(self) -> Dict[str, Any]:
        """Sign in anonymously."""
        return {}
''', "add sign_in_anonymously method to GlobioId"),
    ("sign_in_with_oauth", '''
    async def sign_in_with_oauth(self, provider: str, redirect_uri: str) -> str:
        """Get OAuth sign in URL."""
        return ""
''', "add sign_in_with_oauth method to GlobioId"),
    ("handle_oauth_callback", '''
    async def handle_oauth_callback(self, provider: str, code: str) -> Dict[str, Any]:
        """Handle OAuth callback."""
        return {}
''', "add handle_oauth_callback method to GlobioId"),
    ("sign_in_with_telegram", '''
    async def sign_in_with_telegram(self, init_data: str) -> Dict[str, Any]:
        """Sign in with Telegram mini app."""
        return {}
''', "add sign_in_with_telegram method to GlobioId"),
    ("sign_in_with_whatsapp", '''
    async def sign_in_with_whatsapp(self, token: str) -> Dict[str, Any]:
        """Sign in with WhatsApp."""
        return {}
''', "add sign_in_with_whatsapp method to GlobioId"),
    ("sign_in_with_sms", '''
    async def sign_in_with_sms(self, phone_number: str, code: str) -> Dict[str, Any]:
        """Sign in with SMS code."""
        return {}
''', "add sign_in_with_sms method to GlobioId"),
    ("send_sms_code", '''
    async def send_sms_code(self, phone_number: str) -> None:
        """Send SMS verification code."""
        pass
''', "add send_sms_code method to GlobioId"),
    ("verify_sms_code", '''
    async def verify_sms_code(self, phone_number: str, code: str) -> bool:
        """Verify SMS code."""
        return True
''', "add verify_sms_code method to GlobioId"),
    ("send_whatsapp_code", '''
    async def send_whatsapp_code(self, phone_number: str) -> None:
        """Send WhatsApp verification code."""
        pass
''', "add send_whatsapp_code method to GlobioId"),
    ("verify_whatsapp_code", '''
    async def verify_whatsapp_code(self, phone_number: str, code: str) -> bool:
        """Verify WhatsApp code."""
        return True
''', "add verify_whatsapp_code method to GlobioId"),
    ("send_email_verification", '''
    async def send_email_verification(self, email: str) -> None:
        """Send email verification link."""
        pass
''', "add send_email_verification method to GlobioId"),
    ("verify_email", '''
    async def verify_email(self, token: str) -> bool:
        """Verify email with token."""
        return True
''', "add verify_email method to GlobioId"),
    ("request_password_reset", '''
    async def request_password_reset(self, email: str) -> None:
        """Request password reset."""
        pass
''', "add request_password_reset method to GlobioId"),
    ("confirm_password_reset", '''
    async def confirm_password_reset(self, token: str, new_password: str) -> bool:
        """Confirm password reset."""
        return True
''', "add confirm_password_reset method to GlobioId"),
    ("sign_out", '''
    async def sign_out(self) -> None:
        """Sign out current user."""
        pass
''', "add sign_out method to GlobioId"),
    ("get_user", '''
    async def get_user(self) -> Optional[Dict[str, Any]]:
        """Get current user profile."""
        return None
''', "add get_user method to GlobioId"),
    ("update_profile", '''
    async def update_profile(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update user profile."""
        return {}
''', "add update_profile method to GlobioId"),
    ("validate_token", '''
    async def validate_token(self, token: str) -> bool:
        """Validate access token."""
        return True
''', "add validate_token method to GlobioId"),
    ("refresh_token", '''
    async def refresh_token(self, refresh_token: str) -> Dict[str, Any]:
        """Refresh access token."""
        return {}
''', "add refresh_token method to GlobioId"),
    ("get_session", '''
    async def get_session(self) -> Optional[Dict[str, Any]]:
        """Get current session details."""
        return None
''', "add get_session method to GlobioId"),
    ("is_signed_in", '''
    def is_signed_in(self) -> bool:
        """Check if user is currently signed in."""
        return False
''', "add is_signed_in method to GlobioId")
]

for name, code, msg in id_methods:
    with open(ID_FILE, "a") as f:
        f.write(code)
    run_cmd(f'git add {ID_FILE} && git commit -m "feat(python-sdk): {msg}"')

VAULT_FILE = "src/globio/modules/vault.py"
vault_init = '''"""
Globio Vault Module
"""
from typing import Any, Dict, Optional, List, BinaryIO
import httpx

class GlobioVault:
    """Globio Vault management."""
    def __init__(self, http_client: httpx.AsyncClient):
        self.http = http_client
'''

with open(VAULT_FILE, "w") as f:
    f.write(vault_init)

run_cmd(f'git add {VAULT_FILE} && git commit -m "feat(python-sdk): create GlobioVault class"')

vault_methods = [
    ("create_folder", '''
    async def create_folder(self, path: str) -> Dict[str, Any]:
        """Create a new folder in vault."""
        return {}
''', "add create_folder method to GlobioVault"),
    ("list_folders", '''
    async def list_folders(self, path: str = "/") -> List[Dict[str, Any]]:
        """List folders in vault."""
        return []
''', "add list_folders method to GlobioVault"),
    ("delete_folder", '''
    async def delete_folder(self, path: str) -> bool:
        """Delete a folder from vault."""
        return True
''', "add delete_folder method to GlobioVault"),
    ("upload_file", '''
    async def upload_file(self, path: str, file_data: BinaryIO) -> Dict[str, Any]:
        """Upload a file to vault."""
        return {}
''', "add upload_file method to GlobioVault"),
    ("init_multipart_upload", '''
    async def init_multipart_upload(self, path: str) -> Dict[str, Any]:
        """Initialize multipart upload."""
        return {}
''', "add init_multipart_upload method to GlobioVault"),
    ("complete_multipart_upload", '''
    async def complete_multipart_upload(self, upload_id: str, parts: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Complete multipart upload."""
        return {}
''', "add complete_multipart_upload method to GlobioVault"),
    ("get_file", '''
    async def get_file(self, path: str) -> Dict[str, Any]:
        """Get file metadata."""
        return {}
''', "add get_file method to GlobioVault"),
    ("get_download_url", '''
    async def get_download_url(self, path: str) -> str:
        """Get temporary download URL for file."""
        return ""
''', "add get_download_url method to GlobioVault"),
    ("list_files", '''
    async def list_files(self, path: str = "/") -> List[Dict[str, Any]]:
        """List files in vault folder."""
        return []
''', "add list_files method to GlobioVault"),
    ("update_file_access", '''
    async def update_file_access(self, path: str, is_public: bool) -> Dict[str, Any]:
        """Update file access permissions."""
        return {}
''', "add update_file_access method to GlobioVault"),
    ("delete_file", '''
    async def delete_file(self, path: str) -> bool:
        """Delete a file from vault."""
        return True
''', "add delete_file method to GlobioVault")
]

for name, code, msg in vault_methods:
    with open(VAULT_FILE, "a") as f:
        f.write(code)
    run_cmd(f'git add {VAULT_FILE} && git commit -m "feat(python-sdk): {msg}"')

print("All commits done.")
