# Skill: Enterprise API Automation — Login Validation

## Metadata

- Name: Enterprise API Automation — Login Validation
- Version: 1.0.0
- Author: Senior API Automation Engineer
- Created: 2026-05-24
- Language: Python

## Purpose

This skill provides a reproducible, enterprise-grade API automation framework focused on authentication validation for The Testing Academy platform. It includes modular clients, reusable utilities, structured test data, and Pytest integration.

## Capabilities

- Execute positive and negative login tests
- Validate HTTP status codes, JSON response structure, error messages, and session cookies
- Reusable `BaseApiClient` supporting retries and timeouts
- Centralized configuration via YAML
- Structured logging with rotating files
- Pytest fixtures for client and test data

## Inputs

- `api_automation/config/config.yaml` — runtime configuration
- `api_automation/data/login_test_data.yaml` — test payloads

## Outputs

- Test results via Pytest
- Log files under `logs/api_automation.log`

## Recommended Usage

1. Install dependencies from `api_automation/requirements.txt`.
2. Update `config.yaml` if needed.
3. Run `pytest -q` from repository root.

## Limitations & Notes

- This framework targets API-level automation only (no UI).
- Token/captcha based flows may require additional handling (mocking or secure secret injection).

## Extension Points

- Add new service clients in `api_automation/clients`.
- Add schema validation using `jsonschema` for stricter response checks.
- Integrate CI (GitHub Actions) to run tests on push/PR.
