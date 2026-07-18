Analyze the web server access log located at `/app/access.log` and produce a summary report in JSON format saved to `/app/report.json`.

### Success Criteria

1. **Output Location:** The final summary report must be written strictly to the file path `/app/report.json` in standard JSON format.
2. **JSON Structure & Keys:** The generated JSON file must contain exactly the following three keys:
   - `"total_requests"`: The total number of HTTP requests parsed from the log file (integer).
   - `"unique_ips"`: The total count of unique client IP addresses found in the log file (integer).
   - `"top_path"`: The most frequently requested HTTP path in the log file (string, e.g. `/index.html`).
3. **Data Accuracy:** The statistics compiled into the report must be mathematically correct and accurately reflect the log entries present inside `/app/access.log`.