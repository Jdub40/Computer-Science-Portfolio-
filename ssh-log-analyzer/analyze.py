import argparse
import collections
import ipaddress
import json
import re

def analyze(lines, threshold=5):
    counts = collections.Counter()
    for line in lines:
        match = re.search(r"Failed password for (?:invalid user )?\S+ from (\S+) port \d+", line)
        if match:
            try:
                counts[str(ipaddress.ip_address(match.group(1)))] += 1
            except ValueError:
                continue
    return {"failed_attempts":sum(counts.values()),"sources":dict(counts),
            "alerts":[{"source":ip,"attempts":n} for ip,n in counts.most_common() if n>=threshold]}

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("log")
    p.add_argument("--threshold",type=int,default=5)
    a=p.parse_args()
    if a.threshold<1:
        p.error("Threshold must be positive")
    with open(a.log,encoding="utf-8",errors="replace") as f:
        print(json.dumps(analyze(f,a.threshold),indent=2))
