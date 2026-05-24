#!/usr/bin/env python3
import subprocess
import sys
from api_automation.helpers.reporting import report_file_paths, ensure_reports_dir


def main():
    ensure_reports_dir()
    paths = report_file_paths(prefix="login_tests")
    html = paths["html"]
    junit = paths["junit"]
    args = [
        "pytest",
        "api_automation/tests",
        "-q",
        f"--html={html}",
        "--self-contained-html",
        f"--junitxml={junit}",
    ]
    try:
        ret = subprocess.run(args, check=False)
        sys.exit(ret.returncode)
    except KeyboardInterrupt:
        print("Execution interrupted")
        sys.exit(1)


if __name__ == "__main__":
    main()
