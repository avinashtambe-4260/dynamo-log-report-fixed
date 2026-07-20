import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def expected_report():
    # recompute expected values from the log so we arent hardcoding
    paths = Counter()
    ips = set()
    total = 0

    for line in LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_report_exists():
    """Criterion 1: /app/report.json should exist when you're done."""
    assert REPORT_PATH.exists(), "missing /app/report.json"


def test_report_schema():
    """Criterion 2: valid JSON with exactly total_requests, unique_ips, top_path."""
    data = json.loads(REPORT_PATH.read_text())
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}
    assert isinstance(data["total_requests"], int)
    assert isinstance(data["unique_ips"], int)
    assert isinstance(data["top_path"], str)


def test_report_values():
    """Criterion 3: values must actually match whats in /app/access.log."""
    data = json.loads(REPORT_PATH.read_text())
    expected = expected_report()
    assert data["total_requests"] == expected["total_requests"]
    assert data["unique_ips"] == expected["unique_ips"]
    assert data["top_path"] == expected["top_path"]
