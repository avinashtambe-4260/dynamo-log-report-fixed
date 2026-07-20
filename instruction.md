Theres an Apache-style access log at `/app/access.log`. Parse it and write a small JSON summary to `/app/report.json`.

1. `/app/report.json` should exist when you're done.
2. It must be valid JSON with exactly these keys: `total_requests` (int — count of non-empty log lines), `unique_ips` (int — distinct client IPs from the first field), and `top_path` (string — the request path that showed up the most).
3. Those three values have to actually match whats in `/app/access.log` — dont just invent numbers.
