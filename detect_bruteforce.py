import re
from collections import Counter

LOG_FILE = "sample_auth.log"
THRESHOLD = 5

failed_ips = Counter()
ip_pattern = re.compile(r"Failed password.*from (\d+\.\d+\.\d+\.\d+)")

with open(LOG_FILE, "r") as file:
    for line in file:
        match = ip_pattern.search(line)
        if match:
            ip = match.group(1)
            failed_ips[ip] += 1

print("=== SSH Failed Login Summary ===")
for ip, count in failed_ips.most_common():
    status = "ALERT: Possible brute-force" if count >= THRESHOLD else "OK"
    print(f"{ip} -> {count} failed attempts [{status}]")