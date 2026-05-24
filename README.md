# API Automation Framework — Login Authentication

Enterprise-grade API automation framework for authentication validation against The Testing Academy platform.

## Project Overview

- Target: https://courses.thetestingacademy.com/
- Focus: Login API automation and validation (positive & negative scenarios)
- Stack: Python, Requests, Pytest, PyYAML

## Repository Structure

- api_automation/
  - config/ — `config.yaml`, `settings.py`
  - clients/ — `base_client.py`, `auth_client.py`
  - helpers/ — `logger.py`, `validators.py`, `assertions.py`
  - data/ — `login_test_data.yaml`
  - tests/ — `conftest.py`, `test_login_api.py`
  - pytest.ini
  - requirements.txt

## Prerequisites

- Python 3.9+
- Recommended virtual environment

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r api_automation/requirements.txt
```

## Run Tests

From the project root:

```bash
pytest -q
```

Or target the tests folder explicitly:

```bash
pytest api_automation/tests -q
```

## Configuration

Edit `api_automation/config/config.yaml` to change `base_url`, timeouts, retries, or default headers.

## Adding Tests

- Add new endpoint clients under `api_automation/clients`.
- Add fixtures to `api_automation/tests/conftest.py` as needed.
- Add test data to `api_automation/data` and reference in tests.

## Logging

Logs are written to `logs/api_automation.log` when tests are executed.

## Reports

You can generate HTML and JUnit XML test reports using `pytest-html` and pytest's `--junitxml` option. Examples (PowerShell):

```powershell
$ts = (Get-Date -Format "yyyyMMddTHHmmss")
pytest --html="reports/login_tests_${ts}.html" --self-contained-html --junitxml="reports/login_tests_${ts}.xml" -q
```

Or run without activating the venv:

```powershell
.venv\Scripts\python.exe -m pytest --html=reports/report.html --self-contained-html --junitxml=reports/report.xml -q
```

Notes:
- Use `--self-contained-html` to embed assets into a single portable HTML file.
- The `reports/` directory is a good place to store generated reports.

Allure (recommended alternative):

Allure provides rich, interactive test reports and integrates with pytest via the `allure-pytest` plugin. Installing the Allure Python plugin is added to `api_automation/requirements.txt`.

Run tests to collect Allure results:

```powershell
pytest --alluredir=reports/allure-results -q
```

To view results locally you need the Allure Commandline tool (separate system installation). Example installation options (Windows):

```powershell
# Chocolatey
choco install allure.commandline -y

# Scoop
scoop install allure
```

Serve or generate the HTML report:

```powershell
# Serve an interactive report (opens browser)
allure serve reports/allure-results

# Or generate static HTML into `reports/allure-report`
allure generate reports/allure-results -o reports/allure-report --clean
```

Notes:
- Keeping the pytest-html examples above ensures existing flows are not disturbed — Allure is optional and can be used alongside the existing commands.
- If you want, I can update CI scripts or add a convenience script (`make`/PowerShell) to produce Allure reports automatically.

## Contact

Senior API Automation Engineer — Project owner
