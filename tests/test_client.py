from globio.client import GlobioClient
from globio.types import GlobioConfig

def test_client_initialization():
    config = GlobioConfig(api_key="test-api-key", base_url="http://test.local")
    client = GlobioClient(config=config)
    assert client.config.api_key == "test-api-key"

import pytest

@pytest.mark.asyncio
async def test_client_request(mocker):
    config = GlobioConfig(api_key="test-api-key", base_url="http://test.local")
    client = GlobioClient(config=config)
    
    # Mock the internal HTTP client
    mock_response = mocker.AsyncMock()
    mock_response.is_success = True
    mock_response.json.return_value = {"data": {"status": "ok"}}
    
    mocker.patch.object(client._http, "request", return_value=mock_response)
    
    response = await client.request("doc", "/test", method="GET")
    assert response.success is True
    assert response.data == {"status": "ok"}
