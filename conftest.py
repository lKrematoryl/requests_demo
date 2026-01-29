import pytest
from faker import Faker
from loguru import logger

from src.clients.base_client import ApiClient
from src.registry import SchemaRegistry, PayloadRegistry


def pytest_addoption(parser):
    parser.addini("base_url", help="The base URL for the API under test")


@pytest.fixture(scope="session")
def api(request, worker_id):
    base_url = request.config.getini("base_url")

    if not base_url:
        logger.error("CRITICAL: 'base_url' is missing in pytest.ini!")
        pytest.exit("CRITICAL: 'base_url' is missing in pytest.ini!")

    with ApiClient(base_url=base_url) as client:
        yield client


@pytest.fixture
def payload_registry():
    yield PayloadRegistry


@pytest.fixture
def faker():
    yield Faker()


@pytest.fixture
def schema_registry():
    yield SchemaRegistry
