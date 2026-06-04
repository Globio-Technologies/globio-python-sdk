import pytest
from globio.modules.id import GlobioId
from globio.types import GlobioResult

@pytest.mark.asyncio
async def test_id_sign_in(mocker, globio_client):
    auth = GlobioId(globio_client)
    
    mock_result = GlobioResult(success=True, data={"token": "fake-token", "user": {"id": "1"}})
    mocker.patch.object(globio_client, "request", return_value=mock_result)
    
    result = await auth.sign_in("test@example.com", "password")
    
    assert result["token"] == "fake-token"
    assert result["user"]["id"] == "1"
    globio_client.request.assert_called_once_with(
        "id", "/auth/signin", method="POST", body={"email": "test@example.com", "password": "password"}
    )
