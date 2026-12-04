# -*- coding: utf-8 -*-
"""Static checker for colab/*.ipynb (no third-party imports).

Usage: python validation/check_notebooks.py
Writes validation/reports/notebooks_check.json (top-level "verdict": "pass"|"fail").
Exit code 1 on fail. This only checks structure and syntax; it does NOT run Colab.
"""
import ast
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLAB = os.path.join(ROOT, "colab")
REPORT = os.path.join(ROOT, "validation", "reports", "notebooks_check.json")
EXPECTED = ["setup", "benchmark", "design_preview", "build", "materials",
            "bake", "render", "validate", "export", "resume"]

TOKEN_PATTERNS = [
    ("github_pat", re.compile(r"github_pat_[A-Za-z0-9_]{16,}")),
    ("ghp", re.compile(r"ghp_[A-Za-z0-9]{16,}")),
    ("gho", re.compile(r"gho_[A-Za-z0-9]{16,}")),
    ("google_api_key", re.compile(r"AIza[0-9A-Za-z_\-]{20,}")),
    ("sk", re.compile(r"(?<![A-Za-z0-9])sk-[A-Za-z0-9_\-]{16,}")),
]


def neutralize_magics(src):
    out = []
    for line in src.split("\n"):
        s = line.lstrip()
        if s.startswith("!") or s.startswith("%"):
            out.append(line[:len(line) - len(s)] + "pass")
        else:
            out.append(line)
    return "\n".join(out)


def check_notebook(name):
    path = os.path.join(COLAB, name + ".ipynb")
    errors = []
    info = {"notebook": name, "path": path, "cells": 0, "code_cells": 0, "errors": errors}
    if not os.path.isfile(path):
        errors.append("file missing")
        return info
    try:
        with open(path, "r", encoding="utf-8") as f:
            raw = f.read()
        nb = json.loads(raw)
    except Exception as e:  # noqa: BLE001
        errors.append("invalid JSON: %s" % e)
        return info
    if raw.startswith("﻿"):
        errors.append("BOM present")
    if nb.get("nbformat") != 4:
        errors.append("nbformat != 4")
    minor = nb.get("nbformat_minor")
    if minor not in (4, 5):
        errors.append("nbformat_minor not 4/5: %r" % (minor,))
    md = nb.get("metadata", {})
    if md.get("kernelspec", {}).get("name") != "python3":
        errors.append("kernelspec.name != python3")
    if not md.get("colab", {}).get("name"):
        errors.append("metadata.colab.name missing")
    cells = nb.get("cells")
    if not isinstance(cells, list) or not cells:
        errors.append("no cells")
        return info
    info["cells"] = len(cells)
    ids = set()
    calls_session = False
    for i, c in enumerate(cells):
        tag = "cell %d" % i
        ct = c.get("cell_type")
        if ct not in ("markdown", "code"):
            errors.append("%s: bad cell_type %r" % (tag, ct))
            continue
        if "source" not in c or not isinstance(c["source"], (list, str)):
            errors.append("%s: source missing" % tag)
            continue
        src = "".join(c["source"]) if isinstance(c["source"], list) else c["source"]
        if minor == 5:
            cid = c.get("id")
            if not cid or cid in ids:
                errors.append("%s: id missing or duplicate" % tag)
            ids.add(cid)
        for label, pat in TOKEN_PATTERNS:
            if pat.search(src):
                errors.append("%s: token-like string (%s)" % (tag, label))
        if ct == "code":
            info["code_cells"] += 1
            if c.get("outputs") != []:
                errors.append("%s: outputs not empty" % tag)
            if c.get("execution_count") is not None:
                errors.append("%s: execution_count not null" % tag)
            try:
                ast.parse(neutralize_magics(src))
            except SyntaxError as e:
                errors.append("%s: syntax error line %s: %s" % (tag, e.lineno, e.msg))
            if "ensure_session(" in src:
                calls_session = True
        else:
            if c.get("outputs"):
                errors.append("%s: markdown has outputs" % tag)
    if name != "setup" or True:
        if not calls_session:
            errors.append("no ensure_session() call")
    if not info["code_cells"]:
        errors.append("no code cells")
    return info


def main():
    results = [check_notebook(n) for n in EXPECTED]
    extra = sorted(f[:-6] for f in os.listdir(COLAB) if f.endswith(".ipynb") and f[:-6] not in EXPECTED) \
        if os.path.isdir(COLAB) else []
    verdict = "pass" if all(not r["errors"] for r in results) else "fail"
    print("%-16s %6s %6s  %s" % ("notebook", "cells", "code", "result"))
    for r in results:
        print("%-16s %6d %6d  %s" % (r["notebook"], r["cells"], r["code_cells"],
                                      "OK" if not r["errors"] else "FAIL"))
        for e in r["errors"]:
            print("    - " + e)
    if extra:
        print("note: unexpected extra notebooks: %s" % ", ".join(extra))
    os.makedirs(os.path.dirname(REPORT), exist_ok=True)
    with open(REPORT, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"verdict": verdict, "scope": "static structure/syntax only; not run on Colab",
                   "notebooks": results, "unexpected_extra": extra}, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("VERDICT: %s  (report: %s)" % (verdict, REPORT))
    return 0 if verdict == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
