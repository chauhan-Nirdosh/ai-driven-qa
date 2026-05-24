from typing import Optional, Dict, Any
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from requests import Response
from api_automation.config.settings import CONFIG
from api_automation.helpers.logger import get_logger

logger = get_logger(__name__)


class BaseApiClient:
    def __init__(self, base_url: str = None, timeout: int = None, retries: int = None, backoff: float = None):
        cfg = CONFIG
        self.base_url = base_url or cfg.get("base_url")
        self.timeout = timeout or cfg.get("timeout", 15)
        self.session = requests.Session()
        r = retries if retries is not None else cfg.get("retries", 2)
        back = backoff if backoff is not None else cfg.get("backoff_factor", 0.3)
        retry_strategy = Retry(
            total=r,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "OPTIONS", "POST", "PUT", "DELETE"],
            backoff_factor=back,
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        self.session.mount("https://", adapter)
        self.session.mount("http://", adapter)

    def _build_url(self, path: str) -> str:
        return f"{self.base_url.rstrip('/')}/{path.lstrip('/')}"

    def request(self, method: str, path: str, **kwargs) -> Response:
        url = self._build_url(path)
        try:
            logger.debug("Request %s %s | kwargs=%s", method, url, kwargs)
            resp = self.session.request(method=method.upper(), url=url, timeout=self.timeout, **kwargs)
            logger.debug("Response %s %s | status=%s", method, url, resp.status_code)
            return resp
        except requests.RequestException as exc:
            logger.exception("HTTP request failed: %s %s", method, url)
            raise

    def get(self, path: str, params: Optional[Dict[str, Any]] = None, **kwargs) -> Response:
        return self.request("GET", path, params=params, **kwargs)

    def post(self, path: str, data: Optional[Dict[str, Any]] = None, json: Optional[Any] = None, **kwargs) -> Response:
        return self.request("POST", path, data=data, json=json, **kwargs)

    def put(self, path: str, data: Optional[Dict[str, Any]] = None, **kwargs) -> Response:
        return self.request("PUT", path, data=data, **kwargs)

    def delete(self, path: str, **kwargs) -> Response:
        return self.request("DELETE", path, **kwargs)
