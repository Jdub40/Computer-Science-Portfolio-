# File Integrity Monitor

AI-assisted Python 3.9+ portfolio prototype. Records SHA-256 hashes and reports added, deleted and modified files.

`python monitor.py baseline ./demo baseline.json`

`python monitor.py check ./demo baseline.json`

Keep the baseline outside the monitored directory and protect it from modification. This is not a real-time monitor. Runtime testing pending.
