import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "report.json must be created at /app/report.json"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_total_requests():
    """Verifies success criterion 1: total_requests counts all non-empty log lines."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Verifies success criterion 2: unique_ips counts distinct client IP addresses."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Verifies success criterion 3: top_path is the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"


def test_report_has_expected_keys():
    """Verifies success criterion 4: report uses the required JSON fields."""
    report = load_report()
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}