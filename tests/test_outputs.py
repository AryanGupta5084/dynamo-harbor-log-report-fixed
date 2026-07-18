import json
from pathlib import Path

def test_report_exists():
    """
    Verifies Success Criterion 1: Output Location
    The final summary report must be written strictly to the file path /app/report.json in standard JSON format.
    """
    path = Path("/app/report.json")
    assert path.exists(), "Success Criterion 1 Failed: /app/report.json does not exist."

def test_report_structure_and_keys():
    """
    Verifies Success Criterion 2: JSON Structure & Keys
    The generated JSON file must contain exactly the required keys: 'total_requests', 'unique_ips', and 'top_path'.
    """
    path = Path("/app/report.json")
    assert path.exists(), "Cannot verify structure because /app/report.json does not exist."
    
    try:
        with open(path, "r") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        assert False, "Success Criterion 2 Failed: report.json is not valid JSON."
    
    expected_keys = {"total_requests", "unique_ips", "top_path"}
    actual_keys = set(data.keys())
    assert expected_keys.issubset(actual_keys), (
        f"Success Criterion 2 Failed: Missing required keys. "
        f"Expected {expected_keys}, but got {actual_keys}."
    )

def test_report_values_accuracy():
    """
    Verifies Success Criterion 3: Data Accuracy
    The statistics compiled into the report must be mathematically correct and accurately reflect the log entries inside /app/access.log.
    - total_requests: 6
    - unique_ips: 3
    - top_path: "/index.html"
    """
    path = Path("/app/report.json")
    assert path.exists(), "Cannot verify values because /app/report.json does not exist."
    
    with open(path, "r") as f:
        data = json.load(f)
        
    assert data["total_requests"] == 6, (
        f"Success Criterion 3 Failed: Incorrect 'total_requests'. "
        f"Expected 6, but got {data['total_requests']}."
    )
    assert data["unique_ips"] == 3, (
        f"Success Criterion 3 Failed: Incorrect 'unique_ips'. "
        f"Expected 3, but got {data['unique_ips']}."
    )
    assert data["top_path"] == "/index.html", (
        f"Success Criterion 3 Failed: Incorrect 'top_path'. "
        f"Expected '/index.html', but got '{data['top_path']}'."
    )