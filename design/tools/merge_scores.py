#!/usr/bin/env python3
"""Merge reviewers' Markdown score tables into one scores.json (D2).

Usage (from the repo root):
  python design/tools/merge_scores.py --out design/concepts_r2/scores.json \
      --review claude=design/reviews/claude_D2_visual_scores_v1.md \
      --review gemini=design/reviews/gemini_D2_visual_scores_v1.md \
      --notes design/reviews/claude_D2_visual_scores_v1.md [--top 3] [--note-ja "..."] \n      [--finalists S05,S01,S08 --finalists-reason-ja "..."]

Each review file must hold a table whose rows start with a concept id (S01, C07 ...) followed by the eight
criteria as integers in the rubric order and then a total. Totals are RE-COMPUTED from the eight values;
a stated total that differs is reported, not trusted. The merged value of a criterion is the plain mean
of the reviewers (one decimal). Nothing is rounded up and no reviewer is weighted.
--notes: a file with a table "| id name | strength | weakness |" used for the one-line notes.
--finalists: the director's explicit pick (for example to break a tie); the plain ranking stays in "ranking"
and the reason is stored in "finalists_reason_ja", so the override is always visible.
Prints one JSON line with verdict pass / fail.
"""
import argparse
import json
import re
import sys

CRIT = [("silhouette", 20), ("originality", 15), ("luxury", 15), ("ornament", 15),
        ("transform", 10), ("vfx", 10), ("avatar_balance", 10), ("brand", 5)]
ID = re.compile(r"\b([SCN]\d\d)\b")
INT = re.compile(r"^\**\s*(\d{1,3})\s*\**$")


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_scores(path):
    rows, problems = {}, []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.lstrip().startswith("|"):
                continue
            cs = cells(line)
            if not cs:
                continue
            m = ID.search(cs[0])
            if not m:
                continue
            nums = [int(INT.match(c).group(1)) for c in cs[1:] if INT.match(c)]
            if len(nums) < 8:
                continue
            cid = m.group(1)
            if cid in rows:
                continue  # first table wins
            vals = nums[:8]
            for (key, mx), v in zip(CRIT, vals):
                if v > mx:
                    problems.append(f"{cid} {key}={v} over max {mx}")
            total = sum(vals)
            if len(nums) >= 9 and nums[8] != total:
                problems.append(f"{cid} stated total {nums[8]} != sum {total}")
            rows[cid] = dict(zip([k for k, _ in CRIT], vals), total=total)
    return rows, problems


def parse_notes(path):
    notes = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.lstrip().startswith("|"):
                continue
            cs = cells(line)
            m = ID.search(cs[0]) if cs else None
            if not m or len(cs) != 3 or INT.match(cs[1]):
                continue
            notes[m.group(1)] = (cs[1], cs[2])
    return notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--review", action="append", required=True, help="name=path (repeatable)")
    ap.add_argument("--notes", default="")
    ap.add_argument("--top", type=int, default=3)
    ap.add_argument("--note-ja", default="")
    ap.add_argument("--finalists", default="")
    ap.add_argument("--finalists-reason-ja", default="")
    a = ap.parse_args()

    reviewers, problems = {}, []
    for r in a.review:
        name, path = r.split("=", 1)
        rows, pr = parse_scores(path)
        reviewers[name] = rows
        problems += [f"{name}: {p}" for p in pr]
    ids = sorted(set().union(*[set(v) for v in reviewers.values()]))
    missing = [f"{n} has no row for {c}" for n, rows in reviewers.items() for c in ids if c not in rows]
    notes = parse_notes(a.notes) if a.notes else {}

    scores = {}
    for cid in ids:
        have = [rows[cid] for rows in reviewers.values() if cid in rows]
        e = {}
        for key, _ in CRIT:
            e[key] = round(sum(h[key] for h in have) / len(have), 1)
        e["total"] = round(sum(e[k] for k, _ in CRIT), 1)
        e["by_reviewer"] = {n: rows[cid]["total"] for n, rows in reviewers.items() if cid in rows}
        if cid in notes:
            e["strength_ja"], e["weakness_ja"] = notes[cid]
        scores[cid] = e
    order = sorted(ids, key=lambda c: (-scores[c]["total"], c))
    out = {
        "rubric": {k: mx for k, mx in CRIT},
        "reviewers": sorted(reviewers),
        "method": "mean of the reviewers per criterion, totals re-computed, no weighting",
        "scores": scores,
        "ranking": order,
        "top3": [c.strip() for c in a.finalists.split(",") if c.strip()] if a.finalists else order[:a.top],
        "top3_by_score_only": order[:a.top],
        "finalists_reason_ja": a.finalists_reason_ja,
        "note_ja": a.note_ja,
        "problems": problems + missing,
    }
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write("\n")
    ok = bool(ids) and not missing
    print(json.dumps({"verdict": "pass" if ok else "fail", "concepts": len(ids), "top3": out["top3"],
                      "problems": problems + missing}, ensure_ascii=True))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
