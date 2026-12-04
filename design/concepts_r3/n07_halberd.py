# -*- coding: utf-8 -*-
"""N07 HALBERD — round 3 (NOIR).

An asymmetric lance. The upper rail runs the full length as one long lance that ends in a diamond-section steel
point; the lower rail stops at about half the rail length and ends in an angular under-slung pack: a faceted fin
carrying two staggered rows of hex cells (an ornament that only looks like a capacitor bank). So the see-through gap
exists only in the rear half of the rails and the front quarter is one bare lance. Solid chamfered slab stock.
Fully original outline; a decorative, non-functional prop.
"""
from axiom_kit import Spine, ngon

META = {
    "id": "N07",
    "name": "HALBERD",
    "tagline_ja": "上のレールだけが槍のように先まで伸び、下のレールは途中で六角セルの箱に変わる非対称の形",
    "tagline_en": "An asymmetric lance: the upper rail runs to a bare diamond point, the lower rail ends half-way in a faceted hex-cell pack",
    "silhouette": "long and low; one bare lance for the front quarter; a faceted pack hangs under the middle of the rails like an axe head; solid chamfered slab stock",
    "signature": ["bare lance with a diamond-section steel point (the only single-rail muzzle)",
                  "under-slung faceted pack with two staggered rows of hex cells (ornament)",
                  "trapezoid window with a diamond-ring core"],
    "transform": "the lance side plates slide forward on 45-degree seams and the pack's cover plates part on their raked seams to show the hex cells, which light one by one from the rear",
    "vfx": "the hex cells fill cyan row by row; at the flash a white-hot line runs from the pack along the bare lance to its point, then cools to vermilion and dark copper",
    "real_cues": ["pole-arm proportions (a long shaft with a head hung on one side) as an outline idea only",
                  "battery / capacitor cell packs in hexagonal close packing (ornament)",
                  "matte black coatings with bare machined faces (finish only)"],
    "designer": "Claude Opus (Industrial Design)",
}

TOP = 0.118
S = 0.60        # 30-degree rake
D = 1.00        # 45-degree rake
ZU, ZL = 0.105, 0.052


def build(K):
    # ------------------------------------------------------------------ body: billet with a belly that rises towards the rails
    body = Spine([
        (-0.110, 0.0950, 0.0230, 0.0210, 0.0190),
        (-0.040, 0.0890, 0.0290, 0.0310, 0.0240),
        (0.080, 0.0850, 0.0330, 0.0410, 0.0290),
        (0.250, 0.0890, 0.0290, 0.0340, 0.0275),
        (0.370, 0.0920, 0.0260, 0.0290, 0.0240),
    ], p=6.0)
    WX0, WX1 = 0.150, 0.262
    XN = 0.350
    K.skin("body_rear", body, "cerakote", x1=WX0, skew1=-D)
    K.skin("body_front", body, "cerakote", x0=WX1, x1=XN, skew0=D, skew1=S)
    K.skin("bay_roof", body, "cerakote", x0=WX0, x1=WX1, a0=-84, a1=84, off=-0.003, thick=0.003, skew0=-D, skew1=D)
    K.skin("bay_floor", body, "cerakote", x0=WX0, x1=WX1, a0=96, a1=264, off=-0.003, thick=0.003, skew0=-D, skew1=D)
    CZ = body.point(body.u_at_x(0.206), 90.0)[2]
    K.tube("core_bar", WX0 - 0.012, WX1 + 0.012, 0.0045, z=CZ, mat="glow_c", segs=12)
    K.array_x(lambda i, x: K.ring(f"core_dia{i}", x, 0.0150 - 0.0016 * i, 0.0062, 0.0040, z=CZ, mat="gold", segs=4), 0.170, 0.022, 4)
    K.skin("glass", body, "glass", x0=WX0, x1=WX1, a0=84, a1=96, off=-0.0012, thick=0.0012, skew0=-D, skew1=D, mirror=True, bevel=0.0)
    K.skin("win_frame", body, "steel", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=81.5, a1=84, off=0.0002, thick=0.0010, skew0=-D, skew1=D, mirror=True)

    K.skin("cheek", body, "gunmetal", x0=-0.030, x1=0.136, a0=74, a1=106, off=0.0004, thick=0.0022, skew0=-S, skew1=-D, mirror=True)
    K.skin("cheek_front", body, "gunmetal", x0=0.278, x1=0.334, a0=74, a1=106, off=0.0004, thick=0.0022, skew0=D, skew1=S, mirror=True)
    K.skin("top_deck", body, "graphite", x0=-0.094, x1=0.340, a0=-22, a1=22, off=0.0003, thick=0.0012, skew0=-S, skew1=S)
    K.skin("display", body, "glow_c", x0=-0.088, x1=-0.052, a0=84, a1=96, off=0.0006, thick=0.0008, skew0=S, skew1=S, mirror=True)
    K.skin("flow_line", body, "glow_c", x0=-0.094, x1=0.320, a0=116.0, a1=117.2, off=0.0005, thick=0.0005, mirror=True)
    K.skin("pin_line", body, "label", x0=-0.094, x1=0.130, a0=64.0, a1=65.0, off=0.0004, thick=0.0005, mirror=True)
    y_lab = -(body.half_width(0.05) + 0.0004 + 0.0022 + 0.0002)
    K.text("lbl_name", "AXIOM-01", 0.010, 0.0880, 0.0080, y_lab, mirror=True)
    K.text("lbl_sub", "KINETIC DEMONSTRATOR  /  PROTOTYPE 07", 0.010, 0.0795, 0.0030, y_lab, mirror=True)
    K.box("lbl_block", -0.018, -0.006, 0.0795, 0.0960, 0.0006, y=y_lab, mat="label", bevel=0.0, mirror=True)

    # ------------------------------------------------------------------ the lance: full length, tapering to a diamond point
    lance = Spine([
        (0.300, ZU, 0.0130, 0.0130, 0.0105, 7.0, 7.0),
        (0.700, ZU, 0.0130, 0.0130, 0.0105, 7.0, 7.0),
        (0.880, 0.1080, 0.0100, 0.0085, 0.0080, 3.0, 3.0),
        (0.978, 0.1150, 0.0020, 0.0015, 0.0015, 1.5, 1.5),
    ], p=7.0)
    K.skin("lance", lance, "titanium")
    K.skin("lance_point", lance, "steel", x0=0.842, x1=0.978, a0=0, a1=359.9, off=0.0004, thick=0.0010, skew0=-D)
    K.skin("lance_line", lance, "glow_c", x0=0.380, x1=0.836, a0=95.0, a1=96.6, off=0.0005, thick=0.0005, mirror=True)
    K.skin("lance_gold", lance, "gold", x0=0.372, x1=0.500, a0=160, a1=200, off=0.0002, thick=0.0010)
    K.skin("lance_spine", lance, "steel", x0=0.380, x1=0.842, a0=-20, a1=20, off=0.0003, thick=0.0008, skew0=-D, skew1=-D)
    # movable armour on the lance: two side plates per side with 45-degree seams
    for i, (xa, xb) in enumerate(((0.392, 0.548), (0.560, 0.716))):
        K.skin(f"lance_plate{i}", lance, "gunmetal", x0=xa, x1=xb, a0=22, a1=118, off=0.0004, thick=0.0026,
               skew0=-D, skew1=-D, mirror=True)
    y_l = -(0.0105 + 0.0004 + 0.0026 + 0.0002)
    K.text("lbl_rail", "RAIL 07", 0.420, ZU - 0.0050, 0.0045, y_l, mirror=True)

    # ------------------------------------------------------------------ lower rail: stops half-way inside the pack
    rail_l = Spine([(0.300, ZL, 0.0110, 0.0110, 0.0095), (0.640, ZL, 0.0110, 0.0110, 0.0095)], p=7.0)
    K.skin("rail_lower", rail_l, "titanium", x1=0.612)
    K.skin("lower_gold", rail_l, "gold", x0=0.372, x1=0.500, a0=-20, a1=20, off=0.0002, thick=0.0010)

    # gap ornament: one upright steel diamond spacer with a gold pin, and the emitter at the gap root
    K.prof("spacer", [(0.432, 0.0780), (0.446, 0.0640), (0.460, 0.0780), (0.446, 0.0920)], 0.0130, mat="steel", bevel=0.0008)
    K.prof("spacer_up", [(0.441, 0.0915), (0.451, 0.0915), (0.451, 0.0935), (0.441, 0.0935)], 0.0060, mat="steel", bevel=0.0)
    K.prof("spacer_dn", [(0.441, 0.0625), (0.451, 0.0625), (0.451, 0.0645), (0.441, 0.0645)], 0.0060, mat="steel", bevel=0.0)
    K.cyl_y("spacer_pin", 0.446, 0.0780, 0.0030, 0.0170, mat="gold", bevel=0.0, n=12)
    MID = 0.5 * (ZU - 0.013 + ZL + 0.011)
    K.lathe("emitter", [(0.356, 0.0090), (0.374, 0.0066), (0.390, 0.0016)], z=MID, mat="gold", segs=6)
    K.sphere("emitter_core", 0.387, MID, 0.0034, mat="glow_w", n=16)

    # ------------------------------------------------------------------ the pack: faceted fin hung under the rails, hex cells (ornament)
    PK = [(0.500, 0.0670), (0.672, 0.0670), (0.692, 0.0500), (0.644, 0.0080), (0.560, 0.0080), (0.500, 0.0300), (0.476, 0.0520)]
    K.prof("pack", PK, 0.0340, mat="graphite", bevel=0.0035, seg=2)
    cells = [(0.530 + 0.024 * i, 0.0480) for i in range(6)] + [(0.566 + 0.024 * i, 0.0275) for i in range(4)]
    inner = [(0.508, 0.0610), (0.666, 0.0610), (0.682, 0.0490), (0.640, 0.0135), (0.564, 0.0135), (0.510, 0.0330), (0.488, 0.0510)]
    K.prof("pack_cover", inner, 0.0016, y=0.0174, mat="gunmetal", bevel=0.0004, mirror=True,
           holes=[ngon(cx, cz, 0.0088, 6, 30.0) for cx, cz in cells])
    for k, (cx, cz) in enumerate(cells):
        K.prof(f"cell{k}", ngon(cx, cz, 0.0072, 6, 30.0), 0.0010, y=0.0172, mat="gold", bevel=0.0, mirror=True)
        K.prof(f"cell{k}_glow", ngon(cx, cz, 0.0034, 6, 30.0), 0.0010, y=0.0180, mat="glow_c", bevel=0.0, mirror=True)
    # raked seam plate on the pack's nose and a steel keel edge
    K.prof("pack_nose", [(0.650, 0.0660), (0.674, 0.0660), (0.692, 0.0500), (0.646, 0.0090), (0.624, 0.0090)], 0.0360,
           mat="gunmetal", bevel=0.0015)
    K.prof("pack_keel", [(0.562, 0.0060), (0.640, 0.0060), (0.644, 0.0095), (0.560, 0.0095)], 0.0120, mat="steel", bevel=0.0006)
    K.text("lbl_pack", "AXIOM-01", 0.532, 0.0130, 0.0032, -0.0187, mirror=True)

    # rail yoke: raked collar where the lance and the lower rail leave the body
    K.prof("yoke", [(0.296, 0.0380), (0.336, 0.0380), (0.380, 0.1180), (0.296, 0.1180)], 0.0420, mat="gunmetal", bevel=0.0020)
    K.cyl_y("yoke_bolt_u", 0.352, ZU, 0.0036, 0.0440, mat="steel", bevel=0.0, n=6)
    K.cyl_y("yoke_bolt_l", 0.322, ZL, 0.0036, 0.0440, mat="steel", bevel=0.0, n=6)

    # ------------------------------------------------------------------ grip, trigger guard, trigger
    grip = Spine([(-0.004, 0.064, 0.0175, 0.0195, 0.0150), (-0.018, 0.010, 0.0165, 0.0195, 0.0155),
                  (-0.036, -0.045, 0.0165, 0.0200, 0.0158), (-0.050, -0.084, 0.0155, 0.0190, 0.0150)], p=3.6)
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "steel", u0=0.95, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.056), (0.100, 0.056), (0.090, 0.006), (0.068, -0.020), (-0.014, -0.024)], 0.0085,
           mat="titanium", bevel=0.0015, holes=[[(0.020, 0.046), (0.088, 0.046), (0.080, 0.008), (0.062, -0.011), (0.008, -0.014)]])
    K.prof("trigger", [(0.036, 0.047), (0.045, 0.047), (0.042, 0.020), (0.034, 0.012), (0.030, 0.016), (0.036, 0.024)], 0.0055, mat="steel", bevel=0.0008)

    # ------------------------------------------------------------------ AX-K01 magazine prop (5 pips)
    mag = Spine([(0.126, 0.056, 0.0215, 0.0215, 0.0125), (0.148, -0.044, 0.0215, 0.0215, 0.0125)], p=7.0)
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "steel", u0=0.93, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        z = -0.030 + i * 0.0125
        xc = 0.126 + (0.056 - z) * (0.022 / 0.100) + 0.010
        K.box(f"mag_pip{i}", xc - 0.004, xc + 0.004, z, z + 0.0075, 0.0010, y=0.0131, mat="glow_a", bevel=0.0, mirror=True)
    K.text("lbl_mag", "AX-K01", 0.124, 0.0300, 0.0050, -0.0133, mirror=True)

    # ------------------------------------------------------------------ stock: one solid chamfered slab, raked toe, cheek riser
    SLAB = [(-0.398, 0.1180), (-0.096, 0.1180), (-0.096, 0.0700), (-0.150, 0.0560), (-0.392, -0.0060), (-0.404, 0.0060)]
    K.prof("stock", SLAB, 0.0300, mat="cerakote", bevel=0.0040, seg=2)
    K.prof("cheek_riser", [(-0.330, 0.1182), (-0.150, 0.1182), (-0.170, 0.0900), (-0.300, 0.0900)], 0.0328, mat="gunmetal", bevel=0.0012)
    K.prof("stock_rib", [(-0.360, 0.0300), (-0.200, 0.0720), (-0.196, 0.0760), (-0.364, 0.0340)], 0.0316, mat="graphite", bevel=0.0006)
    K.prof("butt", [(-0.396, 0.1180), (-0.410, 0.1140), (-0.414, 0.0080), (-0.402, -0.0070), (-0.394, 0.0000)], 0.0320,
           mat="polymer", bevel=0.0040, seg=3)
    K.prof("butt_plate", [(-0.4110, 0.1100), (-0.4165, 0.1070), (-0.4185, 0.0620), (-0.4130, 0.0620)], 0.0200, mat="steel", bevel=0.0010)
    K.text("lbl_motto", "PROVEN, NOT PROMISED.", -0.290, 0.0960, 0.0034, -0.0166, mirror=True)

    # ------------------------------------------------------------------ low wedge sensor pod and hologram (display only)
    pod = Spine([(0.000, 0.1190, 0.0010, 0.0010, 0.0040), (0.034, 0.1260, 0.0075, 0.0075, 0.0105),
                 (0.140, 0.1265, 0.0080, 0.0080, 0.0110), (0.170, 0.1265, 0.0075, 0.0075, 0.0105)], p=6.0)
    K.skin("hud_pod", pod, "gunmetal", skew1=D)
    K.ring("hud_lens", 0.1640, 0.0062, 0.0040, 0.0030, z=0.1262, mat="steel", segs=4)
    K.ring("hud_eye", 0.1636, 0.0040, 0.0, 0.0020, z=0.1262, mat="glow_c", segs=4)
    K.rod("hud_arm", (0.140, 0.0, 0.1330), (0.186, 0.0, 0.1490), 0.0018, mat="titanium")
    K.holo("hud", 0.188, 0.1660, 0.0560, 0.0360)
