# -*- coding: utf-8 -*-
"""N10 SPLITTER — round 3 (NOIR).

Side-by-side. The two rails lie left and right, so the gap is seen from above. The body is a flat, wide slab whose
plan is a faceted arrowhead split down the middle: two chamfered halves with swept-back barbs, a centre slot between
them with a cyan line on its floor and a top viewing window over the core. In the side view the whole thing is one
thin straight blade. The split continues into the stock as twin booms. Fully original outline; a decorative,
non-functional prop.
"""
import math
from axiom_kit import Spine, R

META = {
    "id": "N10",
    "name": "SPLITTER",
    "tagline_ja": "左右に並んだレールと、上から見ると矢じり形の平たい胴体。真ん中の溝が銃床から銃口まで一本に通る",
    "tagline_en": "Side-by-side rails and a flat arrowhead body split by one centre slot that runs from the stock to the muzzle",
    "silhouette": "side view: one thin straight blade; top view: a faceted arrowhead with swept-back barbs, split down the middle, two prongs as rails, twin-boom stock",
    "signature": ["faceted arrowhead plan with swept-back barbs (seen from above)",
                  "one centre slot from stock to muzzle: twin booms, the slot with its cyan floor line and top window, the gap between the rails",
                  "prong tips that turn inwards (seen from above)"],
    "transform": "the top plates of both halves slide forward on 45-degree seams and the two halves part sideways by a few millimetres, widening the centre slot; the twin booms of the stock follow",
    "vfx": "the cyan line runs along the slot floor and on along the filament between the rails; at the flash the prong tips glow white-hot, then cool to vermilion and dark copper",
    "real_cues": ["faceted plan forms of low-observable aircraft (outline idea only)",
                  "matte black coatings with bare machined faces (finish only)"],
    "designer": "Claude Opus (Industrial Design)",
}

TOP = 0.118
ZB, ZT = 0.058, 0.118          # body slab bottom / top (60 mm)
ZM = 0.5 * (ZB + ZT)
YR = 0.022                     # rail centre lines
ZR = 0.090
SLOT = 0.0085                  # half width of the centre slot
TAN = 0.022 / 0.510            # plan slope of the leading edge


def plan(K, name, pts, z0, z1, mat, bevel=0.0015, seg=2, side=-1):
    """Plate whose outline pts [(x, y_abs)] is drawn in the TOP view, z0..z1 thick.
    side = -1: camera side (-Y); +1: far side."""
    ob = K.prof(name, [(x, -side * y) for x, y in pts], z1 - z0, mat=mat, bevel=bevel, seg=seg)
    K.place(ob, rot=(90.0, 0.0, 0.0), move=(0.0, 0.0, 0.5 * (z0 + z1)))
    return ob


def both(K, name, pts, z0, z1, mat, **kw):
    plan(K, name, pts, z0, z1, mat, side=-1, **kw)
    plan(K, name + "_R", pts, z0, z1, mat, side=1, **kw)


def edge_y(x):
    """Half width of the leading edge (outer flank) at x."""
    return 0.054 - (x + 0.110) * TAN


def build(K):
    # ------------------------------------------------------------------ the split arrowhead: two chamfered halves + centre block
    HALF = [(-0.110, 0.054), (0.400, 0.032), (0.400, SLOT), (-0.040, SLOT)]
    both(K, "half", HALF, ZB, ZT, "cerakote", bevel=0.0055, seg=3)
    K.box("centre_block", -0.125, -0.020, ZB + 0.002, ZT, 0.048, mat="cerakote", bevel=0.0045)
    K.box("slot_floor", -0.024, 0.404, ZB + 0.004, 0.0860, 2 * SLOT + 0.002, mat="graphite", bevel=0.0)
    K.box("slot_line", -0.018, 0.398, 0.0860, 0.0868, 0.0030, mat="glow_c", bevel=0.0)
    # top armour plates with 45-degree seams (seen from above), gunmetal; one steel edge strip on each barb
    both(K, "plate_a", [(-0.012, 0.0120), (0.150, 0.0120), (0.170, 0.0320), (0.008, 0.0320)], ZT - 0.0005, ZT + 0.0020, "gunmetal", bevel=0.0006)
    both(K, "plate_b", [(0.176, 0.0120), (0.352, 0.0120), (0.368, 0.0280), (0.192, 0.0280)], ZT - 0.0005, ZT + 0.0020, "gunmetal", bevel=0.0006)
    both(K, "barb_edge", [(-0.104, 0.0500), (-0.044, 0.0130), (-0.036, 0.0130), (-0.096, 0.0500)], ZT - 0.0005, ZT + 0.0012, "steel", bevel=0.0)

    # top viewing window over the slot: glass cover, steel frame, decorative core (cyan bar threaded with gold hex rings)
    WX0, WX1 = 0.120, 0.250
    K.box("glass", WX0, WX1, ZT - 0.0030, ZT - 0.0010, 2 * SLOT + 0.004, mat="glass", bevel=0.0)
    both(K, "win_frame_a", [(WX0 - 0.010, 0.0), (WX0, 0.0), (WX0 + 0.012, 0.0125), (WX0 + 0.002, 0.0125)], ZT - 0.0010, ZT + 0.0012, "steel", bevel=0.0004)
    both(K, "win_frame_b", [(WX1, 0.0), (WX1 + 0.010, 0.0), (WX1 + 0.022, 0.0125), (WX1 + 0.012, 0.0125)], ZT - 0.0010, ZT + 0.0012, "steel", bevel=0.0004)
    K.tube("core_bar", WX0 - 0.006, WX1 + 0.006, 0.0040, z=0.1000, mat="glow_c", segs=12)
    K.array_x(lambda i, x: K.ring(f"core_hex{i}", x, 0.0080, 0.0050, 0.0035, z=0.1000, mat="gold", segs=6), 0.140, 0.022, 5)

    # flank details on the slanted leading edges: cyan line, white pin line, display, labels (turned to follow the edge)
    ang = math.degrees(math.atan(TAN))
    for sd in (-1, 1):
        def on_edge(ob, x):
            K.place(ob, rot=(0.0, 0.0, -sd * ang), about=(x, sd * edge_y(x), 0.0))
        x0, x1 = -0.090, 0.380
        xm = 0.5 * (x0 + x1)
        on_edge(K.prof(f"flank_line{sd}", R(x0, x1, 0.0990, 0.1003), 0.0008, y=sd * (edge_y(xm) + 0.0003), mat="glow_c", bevel=0.0), xm)
        on_edge(K.prof(f"pin_line{sd}", R(x0, x1, 0.0700, 0.0708), 0.0008, y=sd * (edge_y(xm) + 0.0003), mat="label", bevel=0.0), xm)
        on_edge(K.prof(f"display{sd}", R(-0.070, -0.036, 0.0780, 0.0920), 0.0010, y=sd * (edge_y(-0.053) + 0.0004), mat="glow_c", bevel=0.0), -0.053)
        on_edge(K.prof(f"lbl_block{sd}", R(-0.020, -0.008, 0.0780, 0.0950), 0.0008, y=sd * (edge_y(-0.014) + 0.0003), mat="label", bevel=0.0), -0.014)
        on_edge(K.text(f"lbl_name{sd}", "AXIOM-01", 0.000, 0.0870, 0.0080, sd * (edge_y(0.030) + 0.0004)), 0.030)
        on_edge(K.text(f"lbl_sub{sd}", "KINETIC DEMONSTRATOR  /  PROTOTYPE 10", 0.000, 0.0790, 0.0030, sd * (edge_y(0.040) + 0.0004)), 0.040)

    # ------------------------------------------------------------------ rails: side by side, thin blades in the side view
    rail = Spine([(0.360, ZR, 0.0160, 0.0160, 0.0100), (0.900, ZR, 0.0160, 0.0160, 0.0100)], p=7.0)
    K.skin("rail", rail, "titanium", x1=0.886, y=YR, mirror=True, na=64)
    K.skin("conductor", rail, "gold", x0=0.452, x1=0.860, a0=80, a1=100, off=0.0002, thick=0.0010, y=YR, mirror=True)
    K.skin("rail_line", rail, "glow_c", x0=0.452, x1=0.870, a0=-0.15, a1=0.15, off=0.0005, thick=0.0005, y=YR, mirror=True)
    for i, (xa, xb) in enumerate(((0.470, 0.640), (0.652, 0.822))):
        K.skin(f"rail_plate{i}", rail, "gunmetal", x0=xa, x1=xb, a0=232, a1=308, off=0.0004, thick=0.0026, skew0=-1.0, skew1=-1.0,
               y=YR, mirror=True)
    y_rail = -(YR + 0.0100 + 0.0004 + 0.0026 + 0.0002)
    K.text("lbl_rail", "RAIL 10", 0.490, 0.0870, 0.0045, y_rail, mirror=True)
    # prong tips turning inwards (seen from above), bare steel
    both(K, "prong", [(0.878, 0.0118), (0.878, 0.0322), (0.902, 0.0322), (0.948, 0.0150), (0.940, 0.0118)], ZR - 0.0150, ZR + 0.0150,
         "steel", bevel=0.0015)
    # nose collars where the rails leave the halves (raked 45 degrees in the side view)
    K.prof("collar", [(0.384, ZB), (0.404, ZB), (0.464, ZT), (0.384, ZT)], 0.0250, y=0.0210, mat="steel", bevel=0.0018, mirror=True)
    # gap: a cyan filament on the centre line held by three small steel bridges (spacing opens towards the muzzle)
    K.tube("filament", 0.404, 0.872, 0.0018, z=ZR, mat="glow_c", segs=16)
    for i, xb in enumerate((0.520, 0.640, 0.800)):
        K.box(f"bridge{i}", xb, xb + 0.010, ZR - 0.0030, ZR + 0.0030, 2 * YR, mat="steel", bevel=0.0008)
        K.cyl_y(f"bridge{i}_pin", xb + 0.005, ZR, 0.0030, 0.0080, mat="gold", bevel=0.0, n=12)
    K.sphere("node", 0.874, ZR, 0.0036, mat="glow_w", n=16)

    # fore keel (support-hand rest)
    K.prof("keel", [(0.190, 0.0360), (0.330, 0.0360), (0.360, 0.0600), (0.170, 0.0600)], 0.0300, mat="graphite", bevel=0.0035, seg=3)

    # ------------------------------------------------------------------ grip, trigger guard, trigger
    grip = Spine([(-0.004, 0.064, 0.0175, 0.0195, 0.0150), (-0.018, 0.010, 0.0165, 0.0195, 0.0155),
                  (-0.036, -0.045, 0.0165, 0.0200, 0.0158), (-0.050, -0.084, 0.0155, 0.0190, 0.0150)], p=3.6)
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "steel", u0=0.95, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.060), (0.100, 0.060), (0.090, 0.006), (0.068, -0.020), (-0.014, -0.024)], 0.0085,
           mat="titanium", bevel=0.0015, holes=[[(0.020, 0.050), (0.088, 0.050), (0.080, 0.008), (0.062, -0.011), (0.008, -0.014)]])
    K.prof("trigger", [(0.036, 0.051), (0.045, 0.051), (0.042, 0.020), (0.034, 0.012), (0.030, 0.016), (0.036, 0.024)], 0.0055, mat="steel", bevel=0.0008)

    # ------------------------------------------------------------------ AX-K01 magazine prop (5 pips)
    mag = Spine([(0.126, 0.060, 0.0215, 0.0215, 0.0125), (0.148, -0.044, 0.0215, 0.0215, 0.0125)], p=7.0)
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "steel", u0=0.93, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        z = -0.030 + i * 0.0125
        xc = 0.126 + (0.060 - z) * (0.022 / 0.104) + 0.010
        K.box(f"mag_pip{i}", xc - 0.004, xc + 0.004, z, z + 0.0075, 0.0010, y=0.0131, mat="glow_a", bevel=0.0, mirror=True)
    K.text("lbl_mag", "AX-K01", 0.124, 0.0340, 0.0050, -0.0133, mirror=True)

    # ------------------------------------------------------------------ stock: twin booms (the slot continues), butt, one lower strut
    boom = Spine([(-0.392, 0.1040, 0.0140, 0.0140, 0.0075), (-0.110, 0.1040, 0.0140, 0.0140, 0.0075)], p=6.0)
    K.skin("boom", boom, "cerakote", y=0.0160, mirror=True, na=48)
    K.skin("boom_pad", boom, "carbon", x0=-0.330, x1=-0.160, a0=-60, a1=60, off=0.0004, thick=0.0014, skew0=1.0, skew1=-1.0,
           y=0.0160, mirror=True)
    K.skin("boom_line", boom, "glow_c", x0=-0.330, x1=-0.130, a0=88.5, a1=90.5, off=0.0004, thick=0.0005, y=0.0160, mirror=True)
    strut = Spine([(-0.386, 0.0060, 0.0070, 0.0070, 0.0085), (-0.052, -0.0770, 0.0070, 0.0070, 0.0085)], p=5.0)
    K.skin("strut", strut, "titanium", na=40)
    K.box("tie", -0.250, -0.236, 0.0920, 0.1100, 0.0250, mat="steel", bevel=0.0008)
    K.prof("butt", [(-0.380, 0.1180), (-0.398, 0.1130), (-0.404, 0.0050), (-0.394, -0.0100), (-0.376, -0.0060)], 0.0480,
           mat="polymer", bevel=0.0050, seg=3)
    K.prof("butt_plate", [(-0.397, 0.1110), (-0.4035, 0.1080), (-0.4085, 0.0600), (-0.4030, 0.0600)], 0.0300, mat="steel", bevel=0.0010)
    K.prof("butt_web", [(-0.380, 0.0920), (-0.330, 0.0920), (-0.376, 0.0200)], 0.0100, mat="gunmetal", bevel=0.0010)

    # ------------------------------------------------------------------ low sensor pod on the centre block and hologram (display only)
    pod = Spine([(-0.120, 0.1190, 0.0010, 0.0010, 0.0040), (-0.096, 0.1250, 0.0070, 0.0070, 0.0110),
                 (-0.040, 0.1255, 0.0075, 0.0075, 0.0115), (-0.022, 0.1255, 0.0070, 0.0070, 0.0110)], p=6.0)
    K.skin("hud_pod", pod, "gunmetal", skew1=-0.6)
    K.ring("hud_lens", -0.0225, 0.0060, 0.0038, 0.0030, z=0.1252, mat="steel", segs=6)
    K.ring("hud_eye", -0.0228, 0.0038, 0.0, 0.0020, z=0.1252, mat="glow_c", segs=6)
    K.rod("hud_arm", (-0.040, 0.0, 0.1310), (0.000, 0.0, 0.1460), 0.0018, mat="titanium")
    K.holo("hud", 0.002, 0.1630, 0.0520, 0.0340)
