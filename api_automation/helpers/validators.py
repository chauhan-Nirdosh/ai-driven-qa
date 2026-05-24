from typing import Any, Dict
import json


class ValidationError(Exception):
    pass


def validate_status_code(response, expected: int | list[int]):
    try:
        codes = expected if isinstance(expected, list) else [expected]
        if response.status_code not in codes:
            raise ValidationError(f"Unexpected status code: {response.status_code}, expected: {codes}")
        return True
    except Exception as exc:
        raise


def validate_json_keys(response, required_keys: list[str]):
    try:
        payload = response.json()
    except Exception:
        raise ValidationError("Response is not valid JSON")
    missing = [k for k in required_keys if k not in payload]
    if missing:
        raise ValidationError(f"Missing keys in response JSON: {missing}")
    return True


def validate_error_message(response, expected_message: str):
    try:
        payload = response.json()
        msg = payload.get("message") or payload.get("error") or payload.get("msg")
        if not msg:
            raise ValidationError("No error message found in JSON response")
        if expected_message.lower() not in str(msg).lower():
            raise ValidationError(f"Error message mismatch. Found: {msg}")
        return True
    except Exception:
        text = response.text or ""
        if expected_message.lower() not in text.lower():
            raise ValidationError("Error message mismatch in response text")
        return True


def validate_html_contains(response, expected_phrases: list[str]) -> bool:
    body = (response.text or "").lower()
    if not body:
        raise ValidationError("Response body is empty")
    missing = [phrase for phrase in expected_phrases if phrase.lower() not in body]
    if missing:
        raise ValidationError(f"HTML response missing expected content: {missing}")
    return True


def validate_session_cookie(response, cookie_names: list[str]) -> bool:
    cookies = response.cookies
    for name in cookie_names:
        if name in cookies:
            return True
    raise ValidationError(f"None of expected session cookies present: {cookie_names}")
