import pytest
from globio.client import GlobioClient
from globio.types import GlobioConfig

@pytest.fixture
def globio_client():
    config = GlobioConfig(api_key="test-api-key", base_url="http://test.local")
    return GlobioClient(config=config)
