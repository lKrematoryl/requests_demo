from typing import TYPE_CHECKING

from loguru import logger
from requests import Response
from payload_models.auth_payload.auth_request_payload import AuthRequestPayload

from utils.config import config

if TYPE_CHECKING:
    from src.clients.base_client import ApiClient


class AuthClient:
    """
        Client interface for handling User Authentication.

        This class manages the authentication lifecycle, including logging in, retrieving security tokens, and
        automatically injecting authorization headers into the shared API session for subsequent requests.

        Attributes:
            session (ApiClient): The authenticated session wrapper used for making requests.
            auth_token (str | None): The current authentication token, or None if not logged in previously.
        """
    def __init__(self, session: "ApiClient"):
        self.auth_token = None
        self.session = session

    def login(self, payload: AuthRequestPayload) -> Response:
        """
        Authenticates a user and updates the session with the security token.

        This method sends a POST request to the auth endpoint. If successful, it retrieves the token from the response
        and adds a 'Bearer' Authorization header to the underlying session, allowing future requests to pass
        security checks.

        Args:
            payload (AuthRequestPayload): The strict data model containing
                credentials (username and password).

        Returns:
            Response: The HTTP response object.

        Raises:
            Exception: If the login request fails (non-200 status code).
        """
        response: Response = self.session.post('auth', json=payload.model_dump(mode='json'))

        if not response.ok:
            logger.error(f'Login failed: {response.text}')
            raise Exception('Login failed')

        if response.status_code == 200:
            token: str = response.json().get("token")
            self.auth_token = token
            self.session.headers.update({"Authorization": f"Bearer {self.auth_token}"})

        return response

    def login_as_admin(self) -> Response:
        """
        Helper method to authenticate using the configured Admin credentials.

        Automatically constructs the `AuthRequestPayload` using the username and password defined in the
        project configuration.

        Returns:
            Response: The HTTP response from the underlying `login` call.
        """
        payload: AuthRequestPayload = AuthRequestPayload(username=config.admin_login, password=config.admin_password)
        return self.login(payload)
