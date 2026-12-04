# -*- coding: utf-8 -*-
"""S11 KATANA — round 2 (STREAMLINE). The rail sword: the thinnest of the 12.

The upper rail is a thick straight spine (mune); the lower rail is a thin white edge that sweeps
up to meet it at the raked tip (kissaki), so the see-through gap narrows to nothing at the muzzle.
A round gold guard (tsuba) sits at the rail root; the hull is a wrapped handle with crossing cords
and gold diamond inlays; the stock is a slim comb plus two thin wires.
Outline only: a decorative, non-functional prop. Nothing inside it reproduces a real mechanism.
"""
from axiom_kit import Spine

META = {
    "id": "S11",
    "name": "KATANA",
    "tagline_ja": "刀の形の試作機。上は太くまっすぐな峰、下は白い細い刃が先端へ反り上がって峰と合わさり、根元に丸い金の鍔、胴は菱形の金の象嵌が並ぶ柄巻き",
    "tagline_en": "The rail sword: a straight black spine, a thin white edge that sweeps up to meet it at the tip, a round gold guard and a cord-wrapped handle",
    "silhouette": "the thinnest of the 12; one straight top line from butt to tip; the gap between the rails tapers from 30 mm to nothing at a raked point; a round guard at the rail root; slim comb with an open wire stock",
    "signature": ["gap that narrows to nothing at a sword-like raked tip", "round gold guard ring at the rail root",
                  "cord-wrapped handle with gold diamond inlays"],
    "transform": "the three spine plates slide forward and lift on raked seams, the white edge drops 6 mm and the bridges stand upright; the guard ring turns 45 degrees",
    "vfx": "a cyan line runs along the spine; at the flash the narrowing gap fills white-hot from root to tip like a temper line, then cools along the edge from vermilion to dark copper",
    "real_cues": ["Japanese sword proportions: straight spine, curved edge meeting at a raked point, round guard, wrapped handle (outline only)",
                  "skeletal wire stocks of light precision rifles", "slim one-piece receiver shells with no projections"],
    "designer": "Claude Opus (Industrial Design)",
}

TOP = 0.122     # the one top line
S = 0.60        # 30-degree rake for seams and bay ends


def build(K):
    # ------------------------------------------------------------------ hull = handle (tsuka), comb flows out of it to the butt
    hull = Spine([
        (-0.386, 0.1115, 0.0105, 0.0100, 0.0100, 3.0, 3.0),
        (-0.260, 0.1110, 0.0110, 0.0110, 0.0110, 3.0, 3.0),
        (-0.150, 0.1030, 0.0190, 0.0220, 0.0165, 2.8, 2.8),
        (-0.050, 0.0920, 0.0300, 0.0350, 0.0205, 2.8, 2.6),
        (0.040, 0.0900, 0.0320, 0.0360, 0.0215, 2.8, 2.6),
        (0.200, 0.0920, 0.0300, 0.0310, 0.0205, 2.8, 2.6),
        (0.300, 0.0950, 0.0270, 0.0260, 0.0185, 3.0, 2.8),
        (0.338, 0.0960, 0.0230, 0.0200, 0.0150, 3.0, 3.0),
    ])
    WX0, WX1 = 0.150, 0.268                       # window bay (ends raked 30 degrees)
    K.skin("hull_rear", hull, "titanium", x1=WX0, skew1=S)
    K.skin("hull_front", hull, "titanium", x0=WX1, skew0=S)
    K.skin("bay_roof", hull, "titanium", x0=WX0, x1=WX1, a0=-46, a1=46, off=-0.003, thick=0.003, skew0=S, skew1=S)
    K.skin("bay_floor", hull, "titanium", x0=WX0, x1=WX1, a0=116, a1=244, off=-0.003, thick=0.003, skew0=S, skew1=S)

    # decorative core: a cyan spindle threaded with gold diamond plates (ornament)
    CZ = hull.point(hull.u_at_x(0.21), 90.0)[2]
    K.lathe("core_spindle", [(WX0 + 0.004, 0.003), (0.180, 0.0085), (0.240, 0.0085), (WX1 - 0.002, 0.003)], z=CZ, mat="glow_c", segs=24)
    K.tube("core_axle", WX0 - 0.004, WX1 + 0.004, 0.0040, z=CZ, mat="steel", segs=16)
    K.array_x(lambda i, x: K.ring(f"core_hishi{i}", x, 0.0170 - 0.0015 * abs(i - 2), 0.0105, 0.0035, z=CZ, mat="gold", segs=4),
              0.169, 0.020, 5)
    K.skin("glass", hull, "glass", x0=WX0, x1=WX1, a0=46, a1=116, off=-0.0012, thick=0.0012,
           skew0=S, skew1=S, mirror=True, bevel=0.0)
    K.skin("win_trim_hi", hull, "gold", x0=WX0 + 0.002, x1=WX1 + 0.002, a0=43, a1=46, off=0.0002, thick=0.0010, skew0=S, skew1=S, mirror=True)

    # ------------------------------------------------------------------ the handle wrap: crossing cords, gold diamonds between them
    PITCH = 0.034
    for i in range(7):
        x = -0.118 + PITCH * i
        K.skin(f"cord_a{i}", hull, "gunmetal", x0=x, x1=x + 0.0085, a0=26, a1=116, off=0.0004, thick=0.0011, skew0=0.9, skew1=0.9, bevel=0.0004)
        K.skin(f"cord_b{i}", hull, "gunmetal", x0=x, x1=x + 0.0085, a0=26, a1=116, off=0.0016, thick=0.0011, skew0=-0.9, skew1=-0.9, bevel=0.0004)
    for i in range(6):
        xc = -0.118 + 0.00425 + PITCH * (i + 0.5)
        px, py, pz = hull.point(hull.u_at_x(xc), 90.0)
        K.prof(f"hishi{i}", [(xc - 0.0070, pz), (xc, pz + 0.0095), (xc + 0.0070, pz), (xc, pz - 0.0095)], 0.0012,
               y=py - 0.0007, mat="gold", bevel=0.0, mirror=True)

    # ------------------------------------------------------------------ the one white edge, glow lines, display
    K.skin("edge_white", hull, "ceramic", x0=-0.372, x1=0.326, a0=119, a1=143, off=0.0004, thick=0.0016, skew0=-S, skew1=S, mirror=True)
    K.skin("flow_line", hull, "glow_c", x0=-0.300, x1=WX0 - 0.012, a0=111, a1=113.5, off=0.0005, thick=0.0005, mirror=True)
    K.skin("display", hull, "glow_c", x0=-0.212, x1=-0.170, a0=64, a1=100, off=0.0010, thick=0.0010, skew0=S, skew1=S, mirror=True)
    K.skin("comb_pad", hull, "carbon", x0=-0.330, x1=-0.170, a0=-40, a1=40, off=0.0004, thick=0.0016, skew0=S, skew1=-S)

    # ------------------------------------------------------------------ rails: thick straight spine (mune) + thin edge sweeping up to the tip
    rail_u = Spine([(0.326, 0.1090, 0.0130, 0.0130, 0.0100, 4.0, 4.0), (0.650, 0.1090, 0.0128, 0.0128, 0.0098, 4.0, 4.0),
                    (0.952, 0.1085, 0.0115, 0.0115, 0.0090, 4.0, 4.0)])
    rail_l = Spine([(0.326, 0.0600, 0.0058, 0.0058, 0.0068, 3.0, 3.0), (0.600, 0.0610, 0.0056, 0.0056, 0.0066, 3.0, 3.0),
                    (0.800, 0.0675, 0.0052, 0.0052, 0.0062, 3.0, 3.0), (0.890, 0.0790, 0.0048, 0.0048, 0.0058, 3.0, 3.0),
                    (0.934, 0.0985, 0.0038, 0.0038, 0.0048, 3.0, 3.0)])
    K.skin("rail_spine", rail_u, "titanium", skew1=2.0)
    K.skin("rail_edge", rail_l, "titanium")
    K.skin("boshi", rail_u, "ceramic", x0=0.896, x1=0.952, a0=104, a1=256, off=0.0004, thick=0.0012, skew0=0.6, skew1=2.0)
    K.skin("edge_white_rail", rail_l, "ceramic", x0=0.360, x1=0.926, a0=100, a1=260, off=0.0004, thick=0.0014)
    K.skin("conductor_u", rail_u, "gold", x0=0.372, x1=0.880, a0=162, a1=198, off=0.0002, thick=0.0010)
    K.skin("conductor_l", rail_l, "gold", x0=0.372, x1=0.880, a0=-24, a1=24, off=0.0002, thick=0.0010)
    K.skin("spine_line", rail_u, "glow_c", x0=0.372, x1=0.930, a0=89.3, a1=90.7, off=0.0005, thick=0.0005, mirror=True)
    # movable armour on the spine: three plates with raked (30 deg) seams
    for i, (xa, xb) in enumerate(((0.378, 0.544), (0.551, 0.710), (0.717, 0.856))):
        K.skin(f"spine_plate{i}", rail_u, "gunmetal", x0=xa, x1=xb, a0=-70, a1=70, off=0.0004, thick=0.0030, skew0=-0.6, skew1=-0.6)

    # habaki collars + guard (tsuba) at the rail root
    K.skin("habaki_u", rail_u, "gold", x0=0.338, x1=0.360, off=0.0006, thick=0.0012, a0=0, a1=359.9, skew0=0.3, skew1=0.3)
    K.skin("habaki_l", rail_l, "gold", x0=0.338, x1=0.352, off=0.0006, thick=0.0012, a0=0, a1=359.9, skew0=0.3, skew1=0.3)
    GZ = 0.0895
    K.ring("tsuba_face", 0.332, 0.0315, 0.0, 0.0050, z=GZ, mat="gunmetal", segs=48)
    K.ring("tsuba_rim", 0.332, 0.0340, 0.0305, 0.0064, z=GZ, mat="gold", segs=48)
    K.ring("seppa", 0.3255, 0.0235, 0.0170, 0.0030, z=GZ, mat="gold", segs=40)

    # bridges in the gap: seven 30-degree struts that shorten as the gap closes (ornament), gold pins
    def bridge(i, x):
        lt = rail_l.top(x) - 0.001
        ub = rail_u.belly(x) + 0.001
        h = ub - lt
        K.prof(f"bridge{i}", [(x, lt), (x + 0.010, lt), (x + 0.010 + 0.6 * h, ub), (x + 0.6 * h, ub)], 0.0090,
               mat="gunmetal", bevel=0.0012)
        K.cyl_y(f"bridge{i}_pin", x + 0.005 + 0.3 * h, 0.5 * (lt + ub), 0.0026, 0.0130, mat="gold", bevel=0.0, n=12)
    K.array_x(bridge, 0.402, 0.064, 7)
    K.lathe("emitter", [(0.364, 0.0100), (0.384, 0.0070), (0.402, 0.0015)], z=0.0800, mat="gold", segs=4)
    K.sphere("emitter_core", 0.398, 0.0800, 0.0038, mat="glow_w", n=16)

    # ------------------------------------------------------------------ grip, trigger guard, trigger
    grip = Spine([(-0.004, 0.062, 0.0175, 0.0190, 0.0145, 3.2, 3.2), (-0.018, 0.010, 0.0160, 0.0190, 0.0150, 3.2, 3.2),
                  (-0.036, -0.045, 0.0160, 0.0195, 0.0155, 3.2, 3.2), (-0.048, -0.082, 0.0150, 0.0185, 0.0145, 3.2, 3.2)])
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "gold", u0=0.94, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.060), (0.098, 0.060), (0.088, 0.004), (0.066, -0.022), (-0.014, -0.026)], 0.0085,
           mat="titanium", bevel=0.0015, holes=[[(0.020, 0.050), (0.086, 0.050), (0.078, 0.006), (0.060, -0.013), (0.008, -0.016)]])
    K.prof("trigger", [(0.036, 0.051), (0.045, 0.051), (0.042, 0.020), (0.034, 0.012), (0.030, 0.016), (0.036, 0.024)], 0.0055, mat="gold", bevel=0.0008)

    # ------------------------------------------------------------------ AX-K01 magazine prop (5 pips), raked 12 degrees
    mag = Spine([(0.124, 0.062, 0.0210, 0.0210, 0.0120, 4.5, 4.5), (0.146, -0.044, 0.0210, 0.0210, 0.0120, 4.5, 4.5)])
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "gold", u0=0.93, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        z = -0.030 + i * 0.014
        xc = 0.124 + (0.062 - z) * (0.022 / 0.106)
        K.box(f"mag_pip{i}", xc - 0.005, xc + 0.005, z, z + 0.0085, 0.0012, y=0.0127, mat="glow_a", bevel=0.0, mirror=True)

    # ------------------------------------------------------------------ minimal wire stock + butt pad with gold kashira cap
    # two thin wires that sag like a cord from the grip heel and rise into the butt toe (thumbhole = comb / wires / grip)
    wire = Spine([(-0.036, -0.040, 0.0034, 0.0034, 0.0034, 2.0, 2.0), (-0.140, -0.034, 0.0034, 0.0034, 0.0034, 2.0, 2.0),
                  (-0.280, -0.010, 0.0034, 0.0034, 0.0034, 2.0, 2.0), (-0.384, 0.016, 0.0034, 0.0034, 0.0034, 2.0, 2.0)])
    K.skin("wire", wire, "titanium", y=0.0080, mirror=True)
    K.skin("wire_sleeve", wire, "gunmetal", x0=-0.300, x1=-0.262, a0=0, a1=359.9, off=0.0006, thick=0.0010, y=0.0080, mirror=True)
    K.prof("butt", [(-0.372, 0.124), (-0.392, 0.120), (-0.400, 0.012), (-0.390, -0.004), (-0.372, 0.000)], 0.028,
           mat="polymer", bevel=0.006, seg=3)
    K.prof("kashira", [(-0.392, 0.121), (-0.398, 0.118), (-0.404, 0.064), (-0.398, 0.064)], 0.018, mat="gold", bevel=0.0012)

    # ------------------------------------------------------------------ flush HUD pod and hologram
    pod = Spine([(0.020, 0.1200, 0.001, 0.001, 0.002), (0.050, 0.1235, 0.0060, 0.0050, 0.0090, 3.0, 3.0),
                 (0.100, 0.1240, 0.0065, 0.0050, 0.0095, 3.0, 3.0), (0.118, 0.1235, 0.0055, 0.0045, 0.0085, 3.0, 3.0)])
    K.skin("hud_pod", pod, "gunmetal")
    K.ring("hud_lens", 0.1185, 0.0050, 0.0030, 0.003, z=0.1238, mat="gold", segs=24)
    K.rod("hud_arm", (0.112, 0.0, 0.127), (0.150, 0.0, 0.146), 0.0018, mat="titanium")
    K.holo("hud", 0.152, 0.168, 0.060, 0.044)
