# SSH Log Analyzer

AI-assisted Python 3 prototype. Counts OpenSSH failed-password messages by IP and flags sources exceeding a configurable count.

`python analyze.py sample.log --threshold 5`

Counts apply to the entire supplied file, not a rolling time window. Alerts are indicators, not proof of an attack. Runtime testing pending.
