import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "report.json was not created"
    with REPORT_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def test_report_is_valid_json():
    """Success criterion 1: Create /app/report.json as valid JSON."""
    load_report()


def test_report_has_exact_required_keys():
    """Success criterion 2: The report contains exactly total_requests, unique_ips, and top_path."""
    report = load_report()
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests_value():
    """Success criterion 3: total_requests equals the number of non-empty log lines in /app/access.log."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips_value():
    """Success criterion 4: unique_ips equals the number of distinct client IP addresses in the log."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path_value():
    """Success criterion 5: top_path equals the most frequently requested path in the log."""
    report = load_report()
    assert report["top_path"] == "/index.html"