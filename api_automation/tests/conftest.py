import pytest
import yaml
from pathlib import Path
from api_automation.config.settings import CONFIG
from api_automation.helpers.logger import get_logger
from api_automation.clients.auth_client import AuthClient


@pytest.fixture(scope="session")
def config():
    return CONFIG


@pytest.fixture(scope="session")
def logger():
    return get_logger("tests")


@pytest.fixture(scope="session")
def auth_client():
    client = AuthClient()
    return client


@pytest.fixture(scope="session")
def test_data():
    base = Path(__file__).resolve().parents[1]
    data_file = base / "data" / "login_test_data.yaml"
    with open(data_file, "r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    return data
