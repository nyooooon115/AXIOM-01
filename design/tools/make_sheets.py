# -*- coding: utf-8 -*-
"""Compose the D1-D3 review sheets from the concept renders (plain Python + Pillow, no Blender).

    python design/tools/make_sheets.py --src <render dir with C01/, C02/ ...> --out <dir> [--scores design/concepts/scores.json]

Outputs (simple English file names):
    AXIOM01_D1_silhouettes.png   12 side silhouettes at one common scale (1 m bar)
    AXIOM01_D1_all12.png         12 hero renders with names (and scores when given)
    AXIOM01_D3_top3.png          the 3 finalists: hero + side view + score breakdown
"""
import argparse
import json
import os
from PIL import Image, ImageDraw, ImageFont

BG = (18, 20, 24)
FG = (236, 238, 242)
DIM = (150, 156, 166)
GOLD = (232, 176, 72)
CRIT = [("silhouette", 20), ("originality", 15), ("luxury", 15), ("ornament", 15), ("transform", 10),
        ("vfx", 10), ("avatar_balance", 10), ("brand", 5)]


CRIT_JA = {"silhouette": "シルエット", "originality": "オリジナリティ", "luxury": "高級感",
           "ornament": "装飾造形", "transform": "変形演出", "vfx": "VFX の一貫性",
           "avatar_balance": "アバターとの釣合", "brand": "ブランド"}


def font(size, bold=False):
    for p in ([r"C:\Windows\Fonts\meiryob.ttc"] if bold else []) + [
            r"C:\Windows\Fonts\meiryo.ttc", r"C:\Windows\Fonts\YuGothM.ttc",
            "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except OSError:
                continue
    return ImageFont.load_default()


def load(src):
    items = []
    for d in sorted(os.listdir(src)):
        mp = os.path.join(src, d, "meta.json")
        if os.path.isfile(mp):
            with open(mp, encoding="utf-8") as f:
                m = json.load(f)
            m["_dir"] = os.path.join(src, d)
            items.append(m)
    return items


def img(m, view):
    p = os.path.join(m["_dir"], m.get("images", {}).get(view, ""))
    return Image.open(p) if os.path.isfile(p) else None


TAG = "D1"          # file-name tag, set from --tag (R2 = round 2)
LABEL = "D1"        # title text, set from --label


def sheet_silhouettes(items, out, cols=3):
    ppm = 400.0  # pixels per metre, the same for every concept
    cw, ch = 640, 250
    rows = (len(items) + cols - 1) // cols
    W, H = cols * cw, rows * ch + 70
    im = Image.new("RGB", (W, H), (244, 245, 247))
    dr = ImageDraw.Draw(im)
    dr.text((20, 16), f"AXIOM-01  {LABEL}  SILHOUETTES  (same scale)", font=font(26, True), fill=(20, 22, 26))
    dr.line((W - 20 - ppm, 44, W - 20, 44), fill=(20, 22, 26), width=4)
    dr.text((W - 20 - ppm, 12), "1 m", font=font(20), fill=(20, 22, 26))
    for i, m in enumerate(items):
        s = img(m, "sil")
        cx, cy = (i % cols) * cw, 70 + (i // cols) * ch
        if s is not None:
            st = m["stats"]
            aspect = s.width / s.height
            ortho = max(st["length_m"] * 1.10, st["height_m"] * aspect * 1.25)
            k = ppm / (s.width / ortho)
            s = s.convert("RGBA").resize((max(1, int(s.width * k)), max(1, int(s.height * k))), Image.LANCZOS)
            im.paste(s, (cx + (cw - s.width) // 2, cy + (ch - 34 - s.height) // 2), s)
        dr.text((cx + 14, cy + ch - 34), f'{m["id"]}  {m.get("name", "")}   {m["stats"]["length_m"]:.2f} m',
                font=font(18, True), fill=(20, 22, 26))
        dr.rectangle((cx, cy, cx + cw - 1, cy + ch - 1), outline=(205, 208, 214))
    p = os.path.join(out, f"AXIOM01_{TAG}_silhouettes.png")
    im.save(p)
    return p


def sheet_all(items, scores, out, cols=3):
    tw, th, bar = 640, 360, 84
    rows = (len(items) + cols - 1) // cols
    W, H = cols * tw, rows * (th + bar) + 64
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    dr.text((20, 16), f"AXIOM-01  {LABEL}  {len(items)} CONCEPTS", font=font(26, True), fill=FG)
    for i, m in enumerate(items):
        x, y = (i % cols) * tw, 64 + (i // cols) * (th + bar)
        h = img(m, "hero")
        if h is not None:
            im.paste(h.convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        sc = scores.get(m["id"], {})
        dr.text((x + 12, y + th + 4), f'{m["id"]}  {m.get("name", "")}', font=font(22, True), fill=FG)
        if "total" in sc:
            dr.text((x + tw - 96, y + th + 4), f'{sc["total"]} pt', font=font(22, True), fill=GOLD)
        for j, line in enumerate(wrap(m.get("tagline_ja") or m.get("tagline_en", ""), 40)[:2]):
            dr.text((x + 12, y + th + 34 + j * 21), line, font=font(15), fill=DIM)
    p = os.path.join(out, f"AXIOM01_{TAG}_all12.png")
    im.save(p)
    return p


def sheet_top3(items, scores, top, out, note=""):
    by = {m["id"]: m for m in items}
    hw, hh, sw, sh = 1120, 630, 1120, 364
    tv = 280 if all(img(by[c], "top") is not None for c in top if c in by) else 0   # top-view strip when rendered
    panel = 440
    head = 96 if note else 70
    W, H = hw + panel, head + len(top) * (hh + sh + tv + 24)
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    dr.text((20, 16), f"AXIOM-01  {LABEL}  FINALISTS  (choose one)", font=font(28, True), fill=FG)
    if note:
        dr.text((20, 58), note, font=font(16), fill=DIM)   # own line under the title
    y = head
    for rank, cid in enumerate(top, 1):
        m = by.get(cid)
        if not m:
            continue
        h, s = img(m, "hero"), img(m, "side")
        if h is not None:
            im.paste(h.convert("RGB").resize((hw, hh), Image.LANCZOS), (0, y))
        if s is not None:
            im.paste(s.convert("RGB").resize((sw, sh), Image.LANCZOS), (0, y + hh))
        if tv:
            t = img(m, "top")
            im.paste(t.convert("RGB").resize((sw, tv), Image.LANCZOS), (0, y + hh + sh))
        px = hw + 22
        sc = scores.get(cid, {})
        dr.text((px, y + 6), f"{'ABC'[rank - 1]}  {cid}", font=font(22, True), fill=GOLD)
        dr.text((px, y + 36), m.get("name", ""), font=font(40, True), fill=FG)
        ty = y + 92
        for line in wrap(m.get("tagline_ja", ""), 21):
            dr.text((px, ty), line, font=font(17), fill=FG); ty += 24
        ty += 8
        st = m["stats"]
        dr.text((px, ty), f'{st["length_m"]:.2f} m  x  {st["height_m"]:.2f} m  x  {st["width_m"]:.2f} m', font=font(16), fill=DIM); ty += 30
        if sc:
            dr.text((px, ty), f'TOTAL  {sc.get("total", "-")} / 100', font=font(24, True), fill=GOLD); ty += 38
            for key, mx in CRIT:
                v = sc.get(key)
                if v is None:
                    continue
                dr.text((px, ty), CRIT_JA.get(key, key), font=font(15), fill=DIM)
                dr.rectangle((px + 140, ty + 5, px + 140 + 180, ty + 15), outline=(70, 74, 82))
                dr.rectangle((px + 140, ty + 5, px + 140 + int(180 * v / mx), ty + 15), fill=GOLD)
                dr.text((px + 332, ty), f"{v:g}/{mx}", font=font(15), fill=FG)
                ty += 24
            ty += 8
            for label, key in (("+", "strength_ja"), ("-", "weakness_ja")):
                for j, line in enumerate(wrap(sc.get(key, ""), 20)):
                    dr.text((px, ty), (label + " " if j == 0 else "   ") + line, font=font(15), fill=FG); ty += 22
        y += hh + sh + tv + 24
    p = os.path.join(out, f"AXIOM01_{TAG}_top3.png")
    im.save(p)
    return p


def wrap(text, n):
    return [text[i:i + n] for i in range(0, len(text), n)] if text else []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--scores", default="")
    ap.add_argument("--tag", default="D1", help="file-name tag, e.g. R2")
    ap.add_argument("--label", default="", help="title text, e.g. 'ROUND 2  STREAMLINE'")
    a = ap.parse_args()
    global TAG, LABEL
    TAG, LABEL = a.tag, (a.label or a.tag)
    os.makedirs(a.out, exist_ok=True)
    items = load(a.src)
    scores, top, note = {}, [], ""
    if a.scores and os.path.isfile(a.scores):
        with open(a.scores, encoding="utf-8") as f:
            sj = json.load(f)
        scores = sj.get("scores", {})
        top = sj.get("top3", [])
        note = sj.get("note_ja", "")
    print("concepts:", [m["id"] for m in items])
    print(sheet_silhouettes(items, a.out))
    print(sheet_all(items, scores, a.out))
    if top:
        print(sheet_top3(items, scores, top, a.out, note))


if __name__ == "__main__":
    main()
