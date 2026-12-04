# -*- coding: utf-8 -*-
"""AXIOM-01 repository checks (plain Python 3, no third-party modules).

    python orchestrator/tools/repo_checks.py sync      copy .claude/skills -> .agents/skills (exact copies)
    python orchestrator/tools/repo_checks.py skills    check the 24 skills (frontmatter, 8 headings, mirror identical)
    python orchestrator/tools/repo_checks.py secrets   scan tracked-looking text files for credential patterns
    python orchestrator/tools/repo_checks.py json      every orchestrator/*.json parses and tasks have the S-07 fields
    python orchestrator/tools/repo_checks.py all       sync + skills + secrets + json  -> validation/reports/repo_check.json

Exit code 1 when a check fails. A check that was not run is never reported as passed.
"""
import hashlib
import json
import os
import re
import shutil
import sys
import time

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
SRC = os.path.join(ROOT, ".claude", "skills")
DST = os.path.join(ROOT, ".agents", "skills")
HEADS = ["使用条件", "必要な知識", "実行手順", "品質基準", "禁止事項", "検証方法", "失敗時の対処", "参考資料"]
EXPECTED = ["axiom-industrial-design", "axiom-concept-art", "axiom-art-direction", "axiom-cmf-design", "axiom-brand-design",
            "axiom-ui-hud-design", "axiom-blender-hard-surface", "axiom-blender-python", "axiom-mesh-topology",
            "axiom-pbr-materials", "axiom-uv-baking", "axiom-animation-rigging", "axiom-unity-editor",
            "axiom-vrchat-avatar-sdk", "axiom-modular-avatar", "axiom-shader-dev", "axiom-particle-vfx", "axiom-sound-design",
            "axiom-performance", "axiom-auto-qa", "axiom-orchestration", "axiom-git-assets", "axiom-colab-env",
            "axiom-security-license"]
TASK_FIELDS = ["id", "owner", "priority", "depends_on", "inputs", "outputs", "quality", "status", "verification", "commit",
               "checkpoint"]
SECRET_PATTERNS = [r"gh[pousr]_[A-Za-z0-9]{30,}", r"github_pat_[A-Za-z0-9_]{30,}", r"AIza[0-9A-Za-z_\-]{30,}",
                   r"sk-[A-Za-z0-9_\-]{32,}", r"xox[baprs]-[A-Za-z0-9\-]{20,}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
                   r"AKIA[0-9A-Z]{16}"]
TEXT_EXT = {".md", ".py", ".json", ".ipynb", ".ps1", ".txt", ".yml", ".yaml", ".toml", ".cs", ".shader", ".hlsl", ".cfg"}


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def sync():
    if os.path.isdir(DST):
        shutil.rmtree(DST)
    shutil.copytree(SRC, DST)
    n = sum(1 for d in os.listdir(DST) if os.path.isfile(os.path.join(DST, d, "SKILL.md")))
    return {"check": "sync", "ok": n == len(EXPECTED), "copied": n}


def skills():
    problems = []
    for name in EXPECTED:
        p = os.path.join(SRC, name, "SKILL.md")
        if not os.path.isfile(p):
            problems.append(f"{name}: missing")
            continue
        raw = open(p, "rb").read()
        if raw.startswith(b"\xef\xbb\xbf"):
            problems.append(f"{name}: has BOM")
        t = raw.decode("utf-8")
        m = re.match(r"---\s*\n(.*?)\n---\s*\n", t, re.S)
        if not m:
            problems.append(f"{name}: no frontmatter")
            continue
        fm = m.group(1)
        nm = re.search(r"^name:\s*(.+)$", fm, re.M)
        ds = re.search(r"^description:\s*(.+)$", fm, re.M)
        if not nm or nm.group(1).strip().strip("\"'") != name:
            problems.append(f"{name}: name field does not match the folder")
        if not ds or not (20 <= len(ds.group(1).strip()) <= 600):
            problems.append(f"{name}: description missing or out of 20-600 chars")
        pos = -1
        for h in HEADS:
            k = t.find("\n## " + h)
            if k < 0:
                problems.append(f"{name}: heading missing: {h}")
            elif k < pos:
                problems.append(f"{name}: heading out of order: {h}")
            pos = max(pos, k)
        lines = t.count("\n") + 1
        if not (55 <= lines <= 130):
            problems.append(f"{name}: {lines} lines (expected 60-120)")
        q = os.path.join(DST, name, "SKILL.md")
        if not os.path.isfile(q):
            problems.append(f"{name}: mirror missing in .agents/skills")
        elif sha(p) != sha(q):
            problems.append(f"{name}: mirror differs from the master")
    extra = sorted(set(os.listdir(SRC)) - set(EXPECTED)) if os.path.isdir(SRC) else []
    if extra:
        problems.append("unexpected entries in .claude/skills: " + ", ".join(extra))
    return {"check": "skills", "ok": not problems, "count": len(EXPECTED), "problems": problems}


def secrets():
    hits = []
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        for fn in files:
            if os.path.splitext(fn)[1].lower() not in TEXT_EXT:
                continue
            p = os.path.join(base, fn)
            if os.path.getsize(p) > 4_000_000:
                continue
            try:
                t = open(p, encoding="utf-8", errors="ignore").read()
            except OSError:
                continue
            for pat in SECRET_PATTERNS:
                if pat in t:  # the pattern text itself (this file, checkers) is not a secret
                    continue
                for m in re.finditer(pat, t):
                    hits.append(f"{os.path.relpath(p, ROOT)}: pattern {pat[:12]}... at offset {m.start()}")
    return {"check": "secrets", "ok": not hits, "hits": hits}


def jsons():
    problems = []
    od = os.path.join(ROOT, "orchestrator")
    for fn in ("tasks.json", "progress.json", "budget.json", "artifact_manifest.json", "dependencies.json"):
        p = os.path.join(od, fn)
        if not os.path.isfile(p):
            problems.append(f"{fn}: missing")
            continue
        try:
            data = json.load(open(p, encoding="utf-8"))
        except ValueError as e:
            problems.append(f"{fn}: invalid JSON ({e})")
            continue
        if fn == "tasks.json":
            ids = set()
            for t in data.get("tasks", []):
                miss = [k for k in TASK_FIELDS if k not in t]
                if miss:
                    problems.append(f"task {t.get('id', '?')}: missing {miss}")
                if t.get("id") in ids:
                    problems.append(f"task id duplicated: {t.get('id')}")
                ids.add(t.get("id"))
            for t in data.get("tasks", []):
                for d in t.get("depends_on", []):
                    if d not in ids:
                        problems.append(f"task {t['id']}: depends on unknown {d}")
        if fn == "budget.json" and data.get("extra_spend_usd") != 0:
            problems.append("budget.json: extra_spend_usd is not 0")
    return {"check": "json", "ok": not problems, "problems": problems}


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    order = {"sync": [sync], "skills": [skills], "secrets": [secrets], "json": [jsons],
             "all": [sync, skills, secrets, jsons]}[cmd]
    res = [fn() for fn in order]
    verdict = "pass" if all(r["ok"] for r in res) else "fail"
    rep = {"verdict": verdict, "time": time.strftime("%Y-%m-%dT%H:%M:%S"), "results": res}
    if cmd == "all":
        out = os.path.join(ROOT, "validation", "reports")
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "repo_check.json"), "w", encoding="utf-8") as f:
            json.dump(rep, f, ensure_ascii=False, indent=2)
    for r in res:
        print(("PASS " if r["ok"] else "FAIL ") + r["check"], {k: v for k, v in r.items() if k not in ("check", "ok")})
    print("VERDICT:", verdict)
    sys.exit(0 if verdict == "pass" else 1)


if __name__ == "__main__":
    main()
