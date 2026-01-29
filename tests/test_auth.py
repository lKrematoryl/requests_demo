import pytest_check as check
from requests import Response

from utils.helpers import validate_json_schema
from .preconditions import BaseTest


class TestAuth(BaseTest):

    def test_admin_login(self):
        """
        Attempt to log in as admin user with valid credentials  and verify that the login is successful and
        token present in the response.
        """
        response: Response = self.api.auth_client.login_as_admin()

        check.is_true(response.ok, msg="Login unsuccessful.")
        check.is_in('token', response.text, msg='Token is not present in response body.')

    def test_invalid_admin_login(self):
        """
        Attempt to log in as admin user with invalid credentials. Verify that login unsuccessful,
        token not present in the response and reason is specified in response body.
        :return:
        """
        payload = self.payload.auth.corrupt()
        response: Response = self.api.auth_client.login(payload)

        # This check fails as response returned 200 even at unsuccessful login
        check.is_false(response.ok, msg="Login successful. Expected status code 401")
        check.is_not_in('token', response.text, msg='Login successful, token is present in the response body.')
        check.is_in('reason', response.text, msg='Reason is not present in the response body.')

    def test_admin_login_response_schema(self):
        """
        Validate that the response schema matches the expected schema.
        """
        response: Response = self.api.auth_client.login_as_admin()
        validate_json_schema(self.schema.auth.response, response.json())
