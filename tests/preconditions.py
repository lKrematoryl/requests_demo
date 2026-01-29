import pytest
from faker import Faker

from src.clients.base_client import ApiClient
from src.registry import SchemaRegistry, PayloadRegistry


class BaseTest:
    api: ApiClient
    faker: Faker
    schema: SchemaRegistry
    payload: PayloadRegistry

    @pytest.fixture(autouse=True)
    def setup(self, api, payload_registry, faker, schema_registry):
        self.api = api
        self.faker = faker
        self.schema = schema_registry
        self.payload = payload_registry


class AdminLogin(BaseTest):

    @pytest.fixture(autouse=True)
    def admin_login(self, setup):
        self.api.auth_client.login_as_admin()
