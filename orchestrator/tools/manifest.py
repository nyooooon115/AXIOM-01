#!/usr/bin/env python3
"""Register artifacts in orchestrator/artifact_manifest.json (path, bytes, sha256, version, producer).

Usage (from the repo root):
  python orchestrator/tools/manifest.py add --version v0.2-D2 --producer claude --task P3-D2 FILE [FILE ...]
  python orchestrator/tools/manifest.py verify

`add` replaces an entry that has the same path. `verify` re-hashes every listed file and
prints one JSON line with verdict pass / fail (missing or changed files are listed).
Only ASCII output so it is safe on any console.
"""
import argparse
import datetime
import hashlib
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MANIFEST = os.path.join(ROOT, "orchestrator", "artifact_manifest.json")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load():
    with open(MANIFEST, "r", encoding="utf-8") as f:
        return json.load(f)


def save(data):
    with open(MANIFEST, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")


def rel(path):
    p = os.path.abspath(path)
    return os.path.relpath(p, ROOT).replace("\\", "/")


def cmd_add(a):
    data = load()
    by_path = {e["path"]: e for e in data["artifacts"]}
    now = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    added = []
    for f in a.files:
        p = os.path.abspath(f)
        if not os.path.isfile(p):
            print(json.dumps({"verdict": "fail", "missing": f}))
            return 1
        e = {
            "path": rel(p),
            "bytes": os.path.getsize(p),
            "sha256": sha256(p),
            "version": a.version,
            "producer": a.producer,
            "task": a.task,
            "recorded": now,
        }
        by_path[e["path"]] = e
        added.append(e["path"])
    data["artifacts"] = sorted(by_path.values(), key=lambda e: e["path"])
    save(data)
    print(json.dumps({"verdict": "pass", "added": added, "total": len(data["artifacts"])}))
    return 0


def cmd_verify(_a):
    data = load()
    missing, changed = [], []
    for e in data["artifacts"]:
        p = os.path.join(ROOT, e["path"])
        if not os.path.isfile(p):
            missing.append(e["path"])
        elif sha256(p) != e["sha256"]:
            changed.append(e["path"])
    ok = not missing and not changed
    print(json.dumps({"verdict": "pass" if ok else "fail", "count": len(data["artifacts"]),
                      "missing": missing, "changed": changed}))
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    a.add_argument("--version", required=True)
    a.add_argument("--producer", required=True)
    a.add_argument("--task", default="")
    a.add_argument("files", nargs="+")
    a.set_defaults(fn=cmd_add)
    v = sub.add_parser("verify")
    v.set_defaults(fn=cmd_verify)
    args = ap.parse_args()
    sys.exit(args.fn(args))


if __name__ == "__main__":
    main()
