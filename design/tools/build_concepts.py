# -*- coding: utf-8 -*-
"""Build and render AXIOM-01 concept blockouts (headless Blender; same on local PC and Colab).

    blender --background --factory-startup --python design/tools/build_concepts.py -- \
        --concepts all|c01,c05 --out <dir> [--views hero,side,sil] [--quality preview|draft|final] [--save-blend]
        [--dir design/concepts_r2]      (folder with the concept files; default design/concepts = round 1)
        [--bg-lift 3.5]                 (brightens the studio background; use it for dark models such as round 3)
        [--exposure -0.8]               (Cycles exposure in EV; negative keeps black paint black)

Per concept it writes <out>/<id>/<id>_<view>.png and <out>/<id>/meta.json (dimensions, triangles, CMF split).
A concept that fails to build is reported in <out>/build_report.json with the error; nothing is hidden.
"""
import bpy
import sys
import os
import json
import time
import glob
import importlib.util
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
CONCEPT_DIR = os.path.normpath(os.path.join(HERE, "..", "concepts"))
sys.path.insert(0, HERE)
import axiom_kit as ak  # noqa: E402

RES = {"hero": (1280, 720), "rear": (1280, 720), "low": (1280, 720), "side": (1600, 520), "top": (1600, 400),
       "sil": (1600, 520)}
PREVIEW_SCALE = 0.6


def parse():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    a = {"concepts": "all", "out": "concept_out", "views": "hero,side,sil", "quality": "preview", "save_blend": False}
    i = 0
    while i < len(argv):
        k = argv[i]
        if k == "--save-blend":
            a["save_blend"] = True; i += 1
        elif k.startswith("--") and i + 1 < len(argv):
            a[k[2:].replace("-", "_")] = argv[i + 1]; i += 2
        else:
            i += 1
    return a


def load(path):
    spec = importlib.util.spec_from_file_location(os.path.splitext(os.path.basename(path))[0], path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    a = parse()
    cdir = a.get("dir") or CONCEPT_DIR
    if not os.path.isabs(cdir):
        cdir = os.path.normpath(os.path.join(HERE, "..", "..", cdir))
    files = sorted(glob.glob(os.path.join(cdir, "[a-z][0-9][0-9]_*.py")))
    if a["concepts"] != "all":
        want = {c.strip().lower() for c in a["concepts"].split(",")}
        files = [f for f in files if os.path.basename(f)[:3].lower() in want]
    os.makedirs(a["out"], exist_ok=True)
    report = {"quality": a["quality"], "blender": bpy.app.version_string, "started": time.strftime("%Y-%m-%dT%H:%M:%S"),
              "concepts": []}
    views = [v.strip() for v in a["views"].split(",") if v.strip()]
    ak.EXPOSURE = float(a.get("exposure", 0.0))
    for f in files:
        cid = os.path.basename(f)[:3].upper()
        t0 = time.perf_counter()
        entry = {"id": cid, "file": os.path.basename(f), "ok": False}
        try:
            ak.reset_scene()
            mod = load(f)
            K = ak.Kit(cid)
            mod.build(K)
            st = ak.stats(K.parts)
            d = os.path.join(a["out"], cid)
            os.makedirs(d, exist_ok=True)
            ak.setup_studio(K.parts)
            lift = float(a.get("bg_lift", 1.0))
            if lift != 1.0:   # dark models need a lighter backdrop to keep their outline readable
                for n in bpy.context.scene.world.node_tree.nodes:
                    if n.type == "VALTORGB":
                        for e in n.color_ramp.elements:
                            e.color = (*[min(1.0, c * lift) for c in e.color[:3]], 1.0)
            imgs = {}
            for v in views:
                q = "sil" if v == "sil" else a["quality"]
                cam_view = "side" if v == "sil" else v
                w, h = RES.get(v, (1280, 720))
                if a["quality"] == "preview" and v != "sil":
                    w, h = int(w * PREVIEW_SCALE), int(h * PREVIEW_SCALE)
                floor = bpy.data.objects.get("floor")
                if floor:
                    floor.hide_render = v in ("sil", "side", "top")
                cam = ak.make_camera(f"cam_{v}", K.parts, cam_view, w / h)
                p = os.path.join(d, f"{cid}_{v}.png")
                ak.render(p, cam, q, (w, h))
                imgs[v] = os.path.basename(p)
            meta = dict(getattr(mod, "META", {}))
            meta.update({"id": cid, "stats": st, "images": imgs, "quality": a["quality"]})
            with open(os.path.join(d, "meta.json"), "w", encoding="utf-8") as fp:
                json.dump(meta, fp, ensure_ascii=False, indent=2)
            if a["save_blend"]:
                bpy.ops.wm.save_as_mainfile(filepath=os.path.join(d, f"{cid}_blockout.blend"), compress=True)
            entry.update({"ok": True, "name": meta.get("name"), "stats": st})
        except Exception as e:
            entry["error"] = f"{type(e).__name__}: {e}"
            entry["trace"] = traceback.format_exc().splitlines()[-4:]
        entry["seconds"] = round(time.perf_counter() - t0, 2)
        print("[concept]", json.dumps(entry, ensure_ascii=False))
        report["concepts"].append(entry)
    report["verdict"] = "pass" if report["concepts"] and all(c["ok"] for c in report["concepts"]) else "fail"
    with open(os.path.join(a["out"], "build_report.json"), "w", encoding="utf-8") as fp:
        json.dump(report, fp, ensure_ascii=False, indent=2)
    print("[concept] verdict", report["verdict"], "->", os.path.join(a["out"], "build_report.json"))
    if report["verdict"] != "pass":
        sys.exit(1)


main()
