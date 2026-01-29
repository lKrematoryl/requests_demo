from faker import Faker

from payload_models.auth_payload.auth_request_payload import AuthRequestPayload
from payload_models.payload_base import AuthBaseRequest
from src.payload_factories.base_factory import PayloadFactoryBase
from utils.config import config

faker = Faker()

class AuthPayloadFactory(PayloadFactoryBase):
    """
    Factory class responsible for generating various states of Authentication payloads.

    This class provides helper methods to create valid, corrupted, empty, or  partial payloads for testing the
    API's authentication endpoints.
    """

    @classmethod
    def valid(cls, **overrides) -> AuthRequestPayload:
        """
        Generates a valid authentication payload using the system's default admin credentials.

        By default, this pulls the secure username and password from the configuration.
        Specific fields can be overridden for different users.

        :param overrides: Key-value pairs to overwrite the default valid credentials.
        :return: An initialized AuthRequestPayload containing valid login data.
        """
        defaults = {'username': config.admin_login,
                    'password': config.admin_password}

        return AuthRequestPayload(**defaults)

    @classmethod
    def corrupt(cls, **overrides) -> AuthRequestPayload:
        """
        Generates a payload with random, non-existent credentials.

        Uses the 'Faker' library to generate a random username and password, which ensures the login attempt
        will fail (403/401) during negative testing.

        :param overrides: Key-value pairs to force specific corrupted values.
        :return: An AuthRequestPayload populated with invalid string data (Only admin credentials are considered
        valid in this demo).
        """
        default_corruption = {'username': faker.user_name(),
                              'password': faker.password()}
        return AuthRequestPayload(**default_corruption)

    @classmethod
    def none_values(cls) -> AuthBaseRequest:
        """
        Generates an empty base request where all fields are effectively None/Missing.

        Useful for testing how the API handles missing fields in the JSON body.

        :return: An empty AuthBaseRequest instance (fields are Optional/None).
        """
        return AuthBaseRequest()

    @classmethod
    def empty_values(cls) -> AuthRequestPayload:
        """
        Generates a payload where all fields are present but contain empty strings.

        This tests boundary conditions where the client sends the correct keys but supplies empty values ("").

        :return: An AuthRequestPayload with empty strings for username and password.
        """
        empty_values = {'username': '',
                        'password': ''}
        return AuthRequestPayload(**empty_values)

