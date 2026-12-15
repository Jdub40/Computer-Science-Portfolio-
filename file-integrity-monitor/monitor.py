import argparse
import hashlib
import json
from pathlib import Path

def snapshot(root):
    result = {}
    for p in sorted(root.rglob("*")):
        if p.is_file() and not p.is_symlink():
            with p.open("rb") as f:
                h = hashlib.sha256()
                for chunk in iter(lambda: f.read(65536), b""):
                    h.update(chunk)
            result[str(p.relative_to(root))] = h.hexdigest()
    return result

def compare(old, new):
    return {"added": sorted(new.keys()-old.keys()),
            "deleted": sorted(old.keys()-new.keys()),
            "modified": sorted(k for k in old.keys() & new.keys() if old[k]!=new[k])}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=["baseline","check"])
    p.add_argument("directory", type=Path)
    p.add_argument("baseline", type=Path)
    a = p.parse_args()
    root = a.directory.resolve()
    if not root.is_dir() or a.baseline.resolve().is_relative_to(root):
        p.error("Choose an existing directory and a baseline outside it.")
    current = snapshot(root)
    if a.mode == "baseline":
        with a.baseline.open("x") as f:
            json.dump(current,f,indent=2)
    else:
        changes = compare(json.loads(a.baseline.read_text()),current)
        print(json.dumps(changes,indent=2))
        return int(any(changes.values()))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
