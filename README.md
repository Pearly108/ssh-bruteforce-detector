# SSH Brute-Force Log Detector

A Python script that parses Linux `auth.log` entries to count failed SSH login attempts per IP address and flags potential brute-force attacks exceeding a set threshold.

## What's Inside
- `detect_bruteforce.py` — Regex-based log parser and alert script using Python's `re` and `collections.Counter`.
- `sample_auth.log` — Fictional SSH login log data for safe local testing.

## How to Run
```bash
python detect_bruteforce.py
