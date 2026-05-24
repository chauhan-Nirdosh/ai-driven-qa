from typing import Dict, Any, Optional
from api_automation.clients.base_client import BaseApiClient
from api_automation.config.settings import CONFIG
from api_automation.helpers.logger import get_logger

logger = get_logger(__name__)


class AuthClient(BaseApiClient):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.login_path = CONFIG.get("login_path")

    def login(self, payload: Dict[str, Any], allow_redirects: bool = True) -> object:
        try:
            headers = CONFIG.get("default_headers") or {}
            resp = self.post(self.login_path, data=payload, headers=headers, allow_redirects=allow_redirects)
            return resp
        except Exception as exc:
            logger.exception("Login request failed")
            raise

    def validate_login_session(self, response, cookie_names: Optional[list] = None) -> bool:
        cookie_names = cookie_names or ["laravel_session", "sessionid", "PHPSESSID"]
        try:
            for c in cookie_names:
                if c in response.cookies:
                    return True
            return False
        except Exception:
            return False
