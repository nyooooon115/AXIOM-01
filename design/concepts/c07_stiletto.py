# -*- coding: utf-8 -*-
"""C07 STILETTO — pistol-size white body, a needle barrel hung from a slim pylon by three stays, one gold line."""
import math
from axiom_kit import R

META = {
    "id": "C07",
    "name": "STILETTO",
    "tagline_ja": "拳銃ほどの白い本体から針のような銃身が伸び、細い塔から3本の支え線で吊られる。銃床から銃口まで1本の金の線",
    "tagline_en": "Pistol-size white body, a needle barrel held by three fine stays from a slim pylon, one unbroken gold line",
    "silhouette": "lightest of the set: small calm receiver, long needle barrel, cable-stayed pylon triangle, open folding wire stock",
    "signature": ["one unbroken gold line from stock to muzzle", "tiny diamond jewel window with a faceted gold gem", "large calm white surfaces"],
    "transform": "the barrel telescopes to about 60 percent (three sections), the cowl slides back, the wire stock folds",
    "vfx": "a single hair-thin white trail and a small ring pulse at the muzzle",
    "designer": "Claude Opus (Industrial Design)",
}

ZB = 0.1125                                         # barrel axis = height of the gold line
G = 0.0016                                          # half height of the gold line
SECT = ((0.205, 0.460, 0.0090), (0.460, 0.720, 0.0075), (0.720, 0.970, 0.0060))  # telescoping sections
XC, ZC, HW, HH = 0.075, 0.075, 0.026, 0.015         # diamond jewel window (30-degree facets)


def bar(p0, p1, t):
    dx, dz = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dz)
    nx, nz = -dz / L * t * 0.5, dx / L * t * 0.5
    return [(p0[0] + nx, p0[1] + nz), (p1[0] + nx, p1[1] + nz), (p1[0] - nx, p1[1] - nz), (p0[0] - nx, p0[1] - nz)]


def build(K):
    L_, T_, R_, B_ = (XC - HW, ZC), (XC, ZC + HH), (XC + HW, ZC), (XC, ZC - HH)

    # ---- calm white body in two halves around the diamond window, sliding cowl above a dark gap
    K.prof("body_rear", [(-0.10, 0.030), (XC, 0.030), B_, L_, T_, (XC, 0.122), (-0.075, 0.122), (-0.10, 0.097)], 0.036, mat="ceramic", bevel=0.006, seg=3)
    K.prof("body_front", [(XC, 0.030), (0.185, 0.030), (0.205, 0.050), (0.205, 0.122), (XC, 0.122), T_, R_, B_], 0.036, mat="ceramic", bevel=0.006, seg=3)
    K.box("cowl_gap", -0.088, 0.200, 0.1205, 0.1250, 0.030, mat="titanium", bevel=0.0)
    K.prof("cowl", [(-0.092, 0.1245), (0.195, 0.1245), (0.215, 0.134), (0.205, 0.146), (-0.060, 0.146), (-0.092, 0.135)], 0.034, mat="ceramic", bevel=0.006, seg=3)
    K.array_x(lambda i, x: K.box(f"cowl_vent{i}", x, x + 0.004, 0.1440, 0.1466, 0.020, mat="titanium", bevel=0.0), -0.045, 0.012, 5)
    K.box("keel", -0.06, 0.18, 0.026, 0.031, 0.022, mat="titanium", bevel=0.001)
    K.box("hairline", -0.06, 0.17, 0.040, 0.0412, 0.0006, y=0.0181, mat="glow_c", bevel=0.0, mirror=True)
    K.box("display", -0.070, -0.040, 0.129, 0.139, 0.0012, y=0.0172, mat="glow_c", bevel=0.0, mirror=True)
    for i, (x, z) in enumerate(((-0.075, 0.050), (0.180, 0.050))):
        K.cyl_y(f"bolt{i}", x, z, 0.0030, 0.0372, mat="silver", bevel=0.0, n=12)

    # ---- the jewel: diamond glass, gold bezel, faceted gold gem on a glowing axis (ornament)
    K.prof("glass", [L_, B_, R_, T_], 0.0014, y=0.0172, mat="glass", bevel=0.0, mirror=True)
    for j, (p, q) in enumerate(((L_, T_), (T_, R_), (R_, B_), (B_, L_))):
        K.prof(f"bezel{j}", bar(p, q, 0.003), 0.002, y=0.0186, mat="gold", bevel=0.0, mirror=True)
    K.lathe("gem", [(0.060, 0.003), (0.067, 0.0085), (0.083, 0.0085), (0.090, 0.003)], z=ZC, mat="gold", segs=8)
    K.tube("gem_axis", 0.050, 0.100, 0.0018, z=ZC, mat="steel", segs=12)
    K.ring("gem_glow", XC, 0.0095, 0.0078, 0.002, z=ZC, mat="glow_w", segs=24)
    for j, (sx, sz) in enumerate(((-1, 1), (1, 1), (1, -1), (-1, -1))):
        K.prof(f"gem_prong{j}", bar((XC + sx * 0.007, ZC + sz * 0.0075), (XC + sx * 0.012, ZC + sz * 0.0095), 0.0015), 0.003, mat="silver", bevel=0.0)

    # ---- the one gold line: band through the body, then along every barrel section
    K.box("gold_body", -0.0855, 0.206, ZB - G, ZB + G, 0.0006, y=0.0182, mat="gold", bevel=0.0, mirror=True)
    K.lathe("nose", [(0.203, 0.0135), (0.215, 0.0135), (0.232, 0.0098)], z=ZB, mat="ceramic_g", segs=32)
    K.prof("gold_nose", R(0.215, 0.232, ZB - G, ZB + G), 0.03, mat="gold", bevel=0.0, taper=(0.0278, 0.0204))
    K.box("gold_collar", 0.205, 0.215, ZB - G, ZB + G, 0.0278, mat="gold", bevel=0.0)

    # ---- needle barrel: three telescoping silver sections, joint collars, gold band, nine dark ticks
    for i, (x0, x1, r) in enumerate(SECT):
        K.tube(f"barrel{i}", x0, x1, r, z=ZB, mat="silver", segs=32)
        K.box(f"gold_barrel{i}", x0, x1, ZB - G, ZB + G, 0.0006, y=r + 0.0001, mat="gold", bevel=0.0, mirror=True)
    for i, x in enumerate((0.460, 0.720)):
        r = SECT[i][2]
        K.ring(f"joint{i}", x, r + 0.0025, r - 0.001, 0.010, z=ZB, mat="titanium", segs=32, bevel=0.0)
        K.box(f"gold_joint{i}", x - 0.0052, x + 0.0052, ZB - G, ZB + G, 0.0006, y=r + 0.0027, mat="gold", bevel=0.0, mirror=True)
    for i in range(9):
        x = 0.25 + i * 0.08
        r = next(s[2] for s in SECT if s[0] <= x < s[1])
        K.ring(f"tick{i}", x, r + 0.0012, r - 0.0005, 0.003, z=ZB, mat="titanium", segs=24, a0=200, a1=340)
    K.lathe("tip", [(0.970, 0.0060), (0.990, 0.0042), (1.004, 0.0016)], z=ZB, mat="silver", segs=32)
    K.ring("pulse_ring", 0.982, 0.0085, 0.0058, 0.0025, z=ZB, mat="glow_w", segs=32)

    # ---- pylon with the hologram projector, three fine stays down to collar saddles
    K.prof("pylon", [(0.138, 0.146), (0.170, 0.146), (0.190, 0.240), (0.158, 0.240)], 0.010, mat="ceramic", bevel=0.002)
    K.prof("pylon_line", bar((0.150, 0.150), (0.168, 0.234), 0.0015), 0.0006, y=0.0053, mat="glow_c", bevel=0.0, mirror=True)
    K.prof("pod", [(0.150, 0.236), (0.195, 0.236), (0.201, 0.245), (0.193, 0.254), (0.150, 0.254), (0.146, 0.246)], 0.018, mat="gunmetal", bevel=0.002)
    K.ring("lens", 0.201, 0.0062, 0.0035, 0.004, z=0.245, mat="silver")
    K.holo("hud", 0.236, 0.268, 0.054, 0.036)
    K.cyl_y("stay_pin", 0.186, 0.226, 0.0032, 0.016, mat="silver", bevel=0.0, n=12)
    for i, x in enumerate((0.40, 0.64, 0.88)):
        r = next(s[2] for s in SECT if s[0] <= x < s[1])
        K.ring(f"saddle{i}", x, r + 0.0035, r - 0.0005, 0.008, z=ZB, mat="titanium", segs=24, a0=15, a1=165)
        K.prof(f"stay{i}", bar((0.186, 0.226), (x, ZB + r + 0.003), 0.0024), 0.0024, mat="steel", bevel=0.0)

    # ---- slim grip with white side panels, wire guard, trigger
    K.prof("grip", [(-0.048, 0.032), (0.008, 0.032), (-0.010, -0.085), (-0.064, -0.085), (-0.074, -0.062)], 0.032, mat="polymer", bevel=0.007, seg=3)
    K.prof("grip_panel", [(-0.040, 0.020), (0.000, 0.020), (-0.012, -0.060), (-0.052, -0.060)], 0.004, y=0.0165, mat="ceramic", bevel=0.0015, mirror=True)
    K.box("grip_cap", -0.068, -0.008, -0.091, -0.085, 0.033, mat="silver", bevel=0.002)
    K.prof("guard", [(0.008, 0.030), (0.090, 0.030), (0.090, 0.024), (0.084, -0.030), (0.072, -0.040), (0.018, -0.044),
                     (0.014, -0.039), (0.068, -0.035), (0.078, -0.027), (0.084, 0.024), (0.008, 0.024)], 0.006, mat="silver", bevel=0.001)
    K.prof("trigger", [(0.036, 0.024), (0.045, 0.024), (0.042, -0.006), (0.035, -0.013), (0.031, -0.010), (0.036, -0.003)], 0.005, mat="gold", bevel=0.0008)

    # ---- AX-K01 magazine prop, raked 12 degrees, 5 pips on a diagonal
    K.prof("mag", [(0.104, 0.030), (0.150, 0.030), (0.169, -0.060), (0.123, -0.060)], 0.024, mat="gunmetal", bevel=0.003)
    K.prof("mag_base", [(0.120, -0.059), (0.172, -0.059), (0.175, -0.068), (0.122, -0.068)], 0.026, mat="titanium", bevel=0.0015)
    for i in range(5):
        zc = -0.046 + i * 0.014
        xc = 0.137 + (0.030 - zc) * 0.2126
        K.box(f"mag_pip{i}", xc - 0.004, xc + 0.004, zc - 0.004, zc + 0.004, 0.0248, mat="glow_a", bevel=0.0)

    # ---- folding wire stock: gold top wire (start of the line), silver lower wire and brace, slim butt
    K.tube("wire_top", -0.355, -0.083, 0.0032, z=ZB, mat="gold", segs=16)
    K.prof("wire_low", bar((-0.074, -0.060), (-0.355, 0.000), 0.006), 0.006, mat="silver", bevel=0.0015)
    K.prof("wire_brace", bar((-0.110, 0.110), (-0.244, -0.024), 0.005), 0.005, mat="silver", bevel=0.0012)
    K.cyl_y("fold_hinge", -0.074, -0.060, 0.0065, 0.014, mat="titanium", bevel=0.0008, n=16)
    K.prof("cheek_pad", [(-0.28, 0.1162), (-0.16, 0.1162), (-0.16, 0.1235), (-0.268, 0.1265), (-0.28, 0.1240)], 0.020, mat="carbon", bevel=0.002)
    for i, x in enumerate((-0.27, -0.17)):
        K.box(f"pad_clip{i}", x, x + 0.008, 0.1080, 0.1170, 0.010, mat="silver", bevel=0.0008)
    K.prof("butt", [(-0.352, 0.124), (-0.366, 0.122), (-0.374, 0.000), (-0.364, -0.020), (-0.352, -0.016)], 0.034, mat="ceramic", bevel=0.005, seg=3)
    K.prof("butt_pad", [(-0.366, 0.118), (-0.372, 0.117), (-0.380, 0.004), (-0.373, 0.000)], 0.030, mat="polymer", bevel=0.002)
