# ssh-bruteforce-detector

Python log-parsing script that scans Linux SSH authentication logs (`auth.log`) to identify repeated failed login attempts by source IP and flag potential brute-force activity.

## Files
- `detect_bruteforce.py` — Parses SSH failure entries, counts attempts per IP, and alerts on threshold breaches.
- `sample_auth.log` — Sanitized sample SSH log for local testing.

## Usage
```bash
python detect_bruteforce.py
