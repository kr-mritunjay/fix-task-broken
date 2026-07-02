Parse the Apache-style access log at `/app/access.log` and write a JSON report to `/app/report.json`.

Report must satisfy all of the following success criteria:

1. Create `/app/report.json` as valid JSON.
2. The JSON object must contain exactly these keys: `total_requests`, `unique_ips`, and `top_path`.
3. `total_requests` must equal the number of non-empty log lines in `/app/access.log`.
4. `unique_ips` must equal the number of distinct client IP addresses in the log (the first whitespace-delimited field of each line).
5. `top_path` must equal the most frequently requested request path found in the HTTP request portion of the log.

For the provided log file, the correct report is:

{
"total_requests": 6,
"unique_ips": 3,
"top_path": "/index.html"
}
