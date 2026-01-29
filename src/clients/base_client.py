import os
from typing import Any
from urllib.parse import urljoin

from requests import Session, Response
from requests.adapters import HTTPAdapter
from urllib3 import Retry
from src.clients.auth_client import AuthClient
from src.clients.booking_client import BookingClient


class _BaseClient(Session):
    def __init__(self,
                 base_url: str,
                 headers: dict[str, Any] = None,
                 retries: int = 3,
                 backoff_factor: float = 1.0,
                 timeout: tuple[int | float, int | float] = (3, 5),
                 status_forcelist=(500, 502, 503, 504)):
        super().__init__()
        self.base_url = base_url
        self.timeout = timeout

        if headers:
            self.headers.update(headers)

        retry_strategy = Retry(total=retries,
                               backoff_factor=backoff_factor,
                               status_forcelist=status_forcelist,
                               allowed_methods=["HEAD", "GET", "OPTIONS"],
                               raise_on_status=False)

        adapter = HTTPAdapter(max_retries=retry_strategy)
        self.mount("http://", adapter)
        self.mount("https://", adapter)

    def request(self, method: str, url: str, *args, **kwargs) -> Response:
        joined_url = urljoin(self.base_url, url) if self.base_url else url
        kwargs.setdefault('timeout', self.timeout)

        return super().request(method, joined_url, *args, **kwargs)


class ApiClient(_BaseClient):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.auth_client = AuthClient(self)
        self.booking_client = BookingClient(self)

