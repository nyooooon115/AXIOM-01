# -*- coding: utf-8 -*-
"""AXIOM-01 Phase 0 benchmark (runs the same on the local PC and on Google Colab).

Usage:
    blender --background --factory-startup --python bench_blender.py -- --out <dir> [--label local]

Writes <dir>/bench_<label>.json and small PNG / FBX test outputs.
Every item is measured; an item that fails is recorded as ok=false with the error text.
Nothing here is assumed: a value that could not be read is null.
"""
import bpy
import sys
import os
import json
import time
import platform
import traceback


def _args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    out = "."
    label = "local"
    res = (640, 360)
    samples = 32
    i = 0
    while i < len(argv):
        if argv[i] == "--out":
            out = argv[i + 1]; i += 2
        elif argv[i] == "--label":
            label = argv[i + 1]; i += 2
        elif argv[i] == "--res":
            w, h = argv[i + 1].split("x"); res = (int(w), int(h)); i += 2
        elif argv[i] == "--samples":
            samples = int(argv[i + 1]); i += 2
        else:
            i += 1
    return out, label, res, samples


OUT, LABEL, RES, SAMPLES = _args()
os.makedirs(OUT, exist_ok=True)
R = {
    "label": LABEL,
    "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    "blender_version": bpy.app.version_string,
    "blender_build_hash": bpy.app.build_hash.decode() if isinstance(bpy.app.build_hash, bytes) else str(bpy.app.build_hash),
    "python_version": platform.python_version(),
    "platform": platform.platform(),
    "machine": platform.machine(),
    "cpu_count": os.cpu_count(),
    "background": bpy.app.background,
    "tests": {},
}


def test(name):
    def deco(fn):
        t0 = time.perf_counter()
        try:
            extra = fn() or {}
            R["tests"][name] = {"ok": True, "seconds": round(time.perf_counter() - t0, 3), **extra}
        except Exception as e:  # recorded, never hidden
            R["tests"][name] = {
                "ok": False,
                "seconds": round(time.perf_counter() - t0, 3),
                "error": f"{type(e).__name__}: {e}",
                "trace": traceback.format_exc().splitlines()[-3:],
            }
        print(f"[bench] {name}: {R['tests'][name]}")
        return fn
    return deco


def _mat(name, color, metallic, rough, emission=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*color, 1.0)
    b.inputs["Metallic"].default_value = metallic
    b.inputs["Roughness"].default_value = rough
    if emission:
        b.inputs["Emission Color"].default_value = (*emission, 1.0)
        b.inputs["Emission Strength"].default_value = 6.0
    return m


@test("scene_build")
def _build():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    mats = [
        _mat("ceramic", (0.85, 0.86, 0.88), 0.0, 0.25),
        _mat("titanium", (0.03, 0.03, 0.035), 1.0, 0.35),
        _mat("gold", (1.0, 0.55, 0.12), 1.0, 0.22),
        _mat("glow", (0.0, 0.0, 0.0), 0.0, 0.5, emission=(0.2, 0.7, 1.0)),
    ]
    n = 0
    for i in range(12):
        for j in range(5):
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(i * 0.11 - 0.6, 0.0, j * 0.05))
            o = bpy.context.active_object
            o.scale = (0.05, 0.03 + 0.004 * j, 0.02)
            mod = o.modifiers.new("Bevel", "BEVEL")
            mod.width = 0.004
            mod.segments = 3
            o.data.materials.append(mats[(i + j) % len(mats)])
            n += 1
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.02, depth=1.4, location=(0.0, 0.0, 0.28), rotation=(0.0, 1.5708, 0.0))
    bpy.context.active_object.data.materials.append(mats[1])
    bpy.ops.mesh.primitive_plane_add(size=6.0, location=(0, 0, -0.05))
    bpy.context.active_object.data.materials.append(mats[0])
    # camera + lights
    cam_d = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_d)
    bpy.context.scene.collection.objects.link(cam)
    cam.location = (0.9, -1.6, 0.8)
    tgt = bpy.data.objects.new("tgt", None); bpy.context.scene.collection.objects.link(tgt)
    tgt.location = (0.0, 0.0, 0.1)
    c = cam.constraints.new("TRACK_TO"); c.target = tgt
    bpy.context.scene.camera = cam
    ld = bpy.data.lights.new("key", "AREA"); ld.energy = 300.0; ld.size = 1.5
    l = bpy.data.objects.new("key", ld); bpy.context.scene.collection.objects.link(l)
    l.location = (1.0, -1.0, 2.0)
    c2 = l.constraints.new("TRACK_TO"); c2.target = tgt
    dg = bpy.context.evaluated_depsgraph_get()
    tris = 0
    for o in bpy.context.scene.objects:
        if o.type == "MESH":
            me = o.evaluated_get(dg).to_mesh()
            me.calc_loop_triangles()
            tris += len(me.loop_triangles)
            o.evaluated_get(dg).to_mesh_clear()
    return {"objects": n + 2, "evaluated_triangles": tris}


def _render(engine, path, device=None):
    sc = bpy.context.scene
    sc.render.engine = engine
    sc.render.resolution_x, sc.render.resolution_y = RES
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"
    sc.render.filepath = path
    if engine == "CYCLES":
        sc.cycles.samples = SAMPLES
        sc.cycles.use_denoising = False
        sc.cycles.device = device or "CPU"
    bpy.ops.render.render(write_still=True)
    size = os.path.getsize(path) if os.path.exists(path) else 0
    if size <= 0:
        raise RuntimeError("no PNG written")
    return {"png_bytes": size, "resolution": f"{RES[0]}x{RES[1]}"}


def _eevee_id():
    ids = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
    for cand in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
        if cand in ids:
            return cand, ids
    return None, ids


@test("render_eevee_png")
def _eevee():
    eid, ids = _eevee_id()
    if not eid:
        raise RuntimeError(f"no EEVEE engine id in {ids}")
    r = _render(eid, os.path.join(OUT, f"bench_{LABEL}_eevee.png"))
    r["engine_id"] = eid
    return r


@test("render_workbench_png")
def _wb():
    return _render("BLENDER_WORKBENCH", os.path.join(OUT, f"bench_{LABEL}_workbench.png"))


@test("render_cycles_cpu_png")
def _ccpu():
    r = _render("CYCLES", os.path.join(OUT, f"bench_{LABEL}_cycles_cpu.png"), "CPU")
    r["samples"] = SAMPLES
    return r


@test("cycles_gpu_devices")
def _gpudev():
    prefs = bpy.context.preferences.addons["cycles"].preferences
    found = {}
    for t in ("OPTIX", "CUDA", "HIP", "ONEAPI", "METAL"):
        try:
            prefs.compute_device_type = t
            prefs.get_devices()
            devs = [d.name for d in prefs.devices if d.type == t]
            if devs:
                found[t] = devs
        except Exception:
            pass
    R["gpu_backends"] = found
    return {"backends": found}


@test("render_cycles_gpu_png")
def _cgpu():
    found = R.get("gpu_backends") or {}
    if not found:
        raise RuntimeError("no Cycles GPU backend available")
    prefs = bpy.context.preferences.addons["cycles"].preferences
    order = [t for t in ("OPTIX", "CUDA", "HIP", "ONEAPI", "METAL") if t in found and t != "ONEAPI"] or list(found)
    t = order[0]
    prefs.compute_device_type = t
    prefs.get_devices()
    for d in prefs.devices:
        d.use = (d.type == t)
    r = _render("CYCLES", os.path.join(OUT, f"bench_{LABEL}_cycles_gpu.png"), "GPU")
    r["backend"] = t
    r["devices"] = found[t]
    r["samples"] = SAMPLES
    return r


@test("export_fbx")
def _fbx():
    p = os.path.join(OUT, f"bench_{LABEL}.fbx")
    bpy.ops.export_scene.fbx(filepath=p, use_selection=False, object_types={"MESH"}, use_mesh_modifiers=True,
                             apply_scale_options="FBX_SCALE_UNITS", axis_forward="-Z", axis_up="Y")
    size = os.path.getsize(p)
    if size <= 0:
        raise RuntimeError("no FBX written")
    return {"fbx_bytes": size}


@test("export_glb")
def _glb():
    p = os.path.join(OUT, f"bench_{LABEL}.glb")
    bpy.ops.export_scene.gltf(filepath=p, export_format="GLB")
    return {"glb_bytes": os.path.getsize(p)}


@test("save_blend")
def _save():
    p = os.path.join(OUT, f"bench_{LABEL}.blend")
    bpy.ops.wm.save_as_mainfile(filepath=p, compress=True)
    return {"blend_bytes": os.path.getsize(p)}


with open(os.path.join(OUT, f"bench_{LABEL}.json"), "w", encoding="utf-8") as f:
    json.dump(R, f, ensure_ascii=False, indent=2)
print("[bench] wrote", os.path.join(OUT, f"bench_{LABEL}.json"))
