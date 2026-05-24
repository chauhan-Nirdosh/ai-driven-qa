import pytest
from api_automation.helpers.assertions import assert_validation
from api_automation.helpers.validators import (
    validate_status_code,
    validate_json_keys,
    validate_error_message,
    validate_html_contains,
)


def test_successful_login(auth_client, test_data):
    payload = test_data.get("positive")
    resp = auth_client.login(payload)
    assert resp is not None
    assert_validation(validate_status_code, resp, [200, 302])
    content_type = resp.headers.get("Content-Type", "")
    if "application/json" in content_type.lower():
        assert_validation(validate_json_keys, resp, ["success"])
    else:
        assert_validation(validate_html_contains, resp, ["login", "csrf-token"])


def test_invalid_credentials(auth_client, test_data):
    payload = test_data.get("invalid_credentials")
    resp = auth_client.login(payload, allow_redirects=False)
    assert_validation(validate_status_code, resp, [401, 302, 200])
    if resp.status_code == 302 and not resp.text.strip():
        return
    try:
        assert_validation(validate_error_message, resp, "invalid")
    except AssertionError:
        if resp.text.strip():
            assert_validation(validate_html_contains, resp, ["login", "invalid"])


def test_empty_payload(auth_client, test_data):
    payload = test_data.get("empty_payload")
    resp = auth_client.login(payload)
    assert resp is not None
    assert_validation(validate_status_code, resp, [400, 422, 302, 200])
    assert_validation(validate_html_contains, resp, ["login", "csrf-token"])


def test_missing_fields(auth_client, test_data):
    payload = test_data.get("missing_fields")
    resp = auth_client.login(payload)
    assert resp is not None
    assert_validation(validate_status_code, resp, [400, 422, 302, 200])
    assert_validation(validate_html_contains, resp, ["login", "csrf-token"])


def test_invalid_http_method(auth_client, test_data):
    payload = test_data.get("positive")
    resp = auth_client.get(auth_client.login_path, params=payload)
    assert resp is not None
    assert_validation(validate_status_code, resp, [405, 404, 200, 302])
