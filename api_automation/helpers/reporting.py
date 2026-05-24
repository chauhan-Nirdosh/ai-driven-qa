import os
from datetime import datetime
from pathlib import Path


def ensure_reports_dir(base: str = None) -> Path:
    base_path = Path(base) if base else Path.cwd() / "reports"
    base_path.mkdir(parents=True, exist_ok=True)
    return base_path


def report_file_paths(prefix: str = "report") -> dict:
    """Return paths for HTML and JUnit XML reports with timestamp."""
    reports_dir = ensure_reports_dir()
    ts = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
    html_path = reports_dir / f"{prefix}_{ts}.html"
    junit_path = reports_dir / f"{prefix}_{ts}.xml"
    return {"html": str(html_path), "junit": str(junit_path)}


def latest_report(reports_dir: str = None):
    path = Path(reports_dir) if reports_dir else Path.cwd() / "reports"
    if not path.exists():
        return None
    files = sorted(path.glob("*.html"), reverse=True)
    return str(files[0]) if files else None
