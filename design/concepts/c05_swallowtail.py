# -*- coding: utf-8 -*-
"""C05 SWALLOWTAIL — forked tuning-fork barrel: two unequal white prongs, gold inner faces, an open gap."""
import math
from axiom_kit import R, arc

META = {
    "id": "C05",
    "name": "SWALLOWTAIL",
    "tagline_ja": "長短二本の白い叉が開いた音叉型。叉の内側は金、先端は燕の尾のように外へ跳ね上がる",
    "tagline_en": "Tuning-fork twin prongs of unequal length with gold inner faces and swallow-tail tips",
    "silhouette": "two separate prongs (upper long, lower short) with a wide see-through gap, flared swallow-tail tips, swept thumbhole stock",
    "signature": ["open gap you can see through", "gold inner faces with facing emitter studs", "unequal prong lengths with flared tips"],
    "transform": "prongs open like scissors by a few degrees around the gold pivot; prong armour plates lift",
    "vfx": "arcs jump stud to stud across the gap, residual current crawls on the gold faces",
    "designer": "Claude Opus (Industrial Design)",
}

UP = (0.33, 0.87, 0.040, 0.026)   # upper prong x0, x1, width rear, width front
LO = (0.33, 0.66, 0.040, 0.028)   # lower prong


def bar(p0, p1, t):
    """Side-view strip of thickness t from p0 to p1 (raked struts, slanted trims)."""
    dx, dz = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dz)
    nx, nz = -dz / L * t * 0.5, dx / L * t * 0.5
    return [(p0[0] + nx, p0[1] + nz), (p1[0] + nx, p1[1] + nz), (p1[0] - nx, p1[1] - nz), (p0[0] - nx, p0[1] - nz)]


def build(K):
    def w_at(p, x):
        return p[2] + (p[3] - p[2]) * (x - p[0]) / (p[1] - p[0])

    def band(name, pts, p, mat, extra=0.0008, bevel=0.0):
        """Strip wrapped around a tapered prong (shows on both sides)."""
        xs = [q[0] for q in pts]
        K.prof(name, pts, 0.04, mat=mat, bevel=bevel, taper=(w_at(p, min(xs)) + extra, w_at(p, max(xs)) + extra))

    # ---- receiver frame (black titanium) around a raked 78-degree viewing window
    K.prof("frame_rear", [(-0.125, 0.030), (0.040, 0.030), (0.040, 0.052), (0.054, 0.118), (0.054, 0.140), (-0.085, 0.140), (-0.125, 0.112)], 0.040, mat="titanium", bevel=0.003)
    K.prof("frame_front", [(0.170, 0.030), (0.225, 0.030), (0.225, 0.140), (0.184, 0.140), (0.184, 0.118), (0.170, 0.052)], 0.040, mat="titanium", bevel=0.003)
    K.box("frame_floor", 0.040, 0.170, 0.030, 0.052, 0.040, mat="titanium", bevel=0.002)
    K.box("frame_roof", 0.054, 0.184, 0.118, 0.140, 0.040, mat="titanium", bevel=0.002)
    K.prof("glass", [(0.040, 0.052), (0.170, 0.052), (0.184, 0.118), (0.054, 0.118)], 0.0016, y=0.0205, mat="glass", bevel=0.0, mirror=True)
    K.box("trim_lo", 0.037, 0.172, 0.0485, 0.0525, 0.003, y=0.0245, mat="gold", bevel=0.0008, mirror=True)
    K.box("trim_hi", 0.052, 0.187, 0.1175, 0.1215, 0.003, y=0.0245, mat="gold", bevel=0.0008, mirror=True)
    K.prof("trim_r", bar((0.039, 0.049), (0.054, 0.121), 0.004), 0.003, y=0.0245, mat="gold", bevel=0.0008, mirror=True)
    K.prof("trim_f", bar((0.170, 0.049), (0.185, 0.121), 0.004), 0.003, y=0.0245, mat="gold", bevel=0.0008, mirror=True)

    # ---- resonator core behind the glass: glow bar, seven gold tines, steel discs (ornament)
    K.tube("core_glow", 0.048, 0.172, 0.0065, z=0.085, mat="glow_c", segs=24)
    K.array_x(lambda i, x: K.box(f"tine{i}", x, x + 0.006, 0.085 - (0.024 if i % 2 else 0.019), 0.085 + (0.024 if i % 2 else 0.019),
                                 0.018, mat="gold", bevel=0.001), 0.062, 0.0175, 7)
    K.array_x(lambda i, x: K.ring(f"core_disc{i}", x, 0.0125, 0.0068, 0.004, z=0.085, mat="steel", segs=32), 0.0745, 0.0175, 6)
    K.lathe("core_cap", [(0.044, 0.004), (0.050, 0.010), (0.056, 0.010)], z=0.085, mat="gold", segs=24)

    # ---- white ceramic: top shell, cheeks, split lines, line, display
    K.prof("shell_top", [(-0.10, 0.138), (0.25, 0.138), (0.31, 0.150), (0.31, 0.160), (0.28, 0.176), (-0.05, 0.176), (-0.10, 0.158)],
           0.054, mat="ceramic", bevel=0.006, seg=3)
    K.prof("cheek_rear", [(-0.112, 0.040), (0.0375, 0.040), (0.0553, 0.124), (-0.084, 0.124), (-0.112, 0.096)], 0.007, y=0.0235, mat="ceramic", bevel=0.0025, mirror=True)
    K.prof("cheek_front", [(0.176, 0.036), (0.29, 0.036), (0.30, 0.046), (0.30, 0.128), (0.1955, 0.128)], 0.006, y=0.025, mat="ceramic_g", bevel=0.002, mirror=True)
    for i, x in enumerate((0.020, 0.150)):
        K.box(f"split{i}", x, x + 0.002, 0.138, 0.1765, 0.0548, mat="titanium", bevel=0.0)
    K.box("shell_line", -0.04, 0.24, 0.1600, 0.1618, 0.0008, y=0.0272, mat="glow_c", bevel=0.0, mirror=True)
    K.prof("cheek_inset", [(-0.095, 0.060), (-0.020, 0.060), (-0.012, 0.074), (-0.012, 0.106), (-0.085, 0.106), (-0.095, 0.096)], 0.002, y=0.0275, mat="ceramic_g", bevel=0.0006, mirror=True)
    for i in range(3):
        K.prof(f"cheek_vent{i}", bar((-0.080 + i * 0.020, 0.068), (-0.072 + i * 0.020, 0.098), 0.004), 0.0012, y=0.0287, mat="titanium", bevel=0.0, mirror=True)
    K.box("display", -0.088, -0.046, 0.143, 0.156, 0.0012, y=0.0276, mat="glow_c", bevel=0.0, mirror=True)
    K.box("nameplate", 0.060, 0.130, 0.164, 0.171, 0.0010, y=0.0275, mat="gold", bevel=0.0)

    # ---- black root yoke: the fork crotch, gold pivot and emitter cone
    K.prof("yoke", [(0.215, 0.024), (0.36, 0.024), (0.36, 0.054)] + arc(0.34, 0.083, 0.029, -90, -270, 10) + [(0.36, 0.112), (0.36, 0.150), (0.215, 0.150)],
           0.046, mat="titanium", bevel=0.003)
    K.box("yoke_band_lo", 0.322, 0.328, 0.024, 0.050, 0.0012, y=0.0233, mat="gold", bevel=0.0, mirror=True)
    K.box("yoke_band_hi", 0.322, 0.328, 0.116, 0.150, 0.0012, y=0.0233, mat="gold", bevel=0.0, mirror=True)
    for i in range(2):
        K.prof(f"cheek_slot{i}", bar((0.222 + i * 0.022, 0.056), (0.236 + i * 0.022, 0.110), 0.005), 0.0012, y=0.0284, mat="titanium", bevel=0.0, mirror=True)
    K.lathe("emitter", [(0.312, 0.011), (0.326, 0.011), (0.338, 0.007), (0.348, 0.0015)], z=0.083, mat="gold", segs=24)
    K.ring("emitter_glow", 0.330, 0.0115, 0.0085, 0.003, z=0.083, mat="glow_c", segs=24)
    K.cyl_y("pivot", 0.300, 0.131, 0.0065, 0.058, mat="gold", bevel=0.0008, n=20)

    # ---- upper prong (long): white body, gold inner face, flared tip, spine, slots, raised armour
    K.prof("prong_up", [(0.33, 0.112), (0.79, 0.112), (0.87, 0.192), (0.70, 0.156), (0.33, 0.156)], 0.04, mat="ceramic", bevel=0.005, seg=3, taper=UP[2:])
    band("face_up", R(0.34, 0.785, 0.106, 0.1125), UP, "gold", extra=-0.007, bevel=0.001)
    K.prof("face_up_tip", bar((0.792, 0.110), (0.850, 0.168), 0.006), 0.024, mat="gold", bevel=0.001)
    K.prof("tip_up", [(0.84, 0.162), (0.87, 0.192), (0.84, 0.1857)], 0.028, mat="gold", bevel=0.0008)
    K.prof("spine_up", [(0.36, 0.154), (0.66, 0.154), (0.66, 0.1615), (0.38, 0.1625), (0.36, 0.160)], 0.014, mat="titanium", bevel=0.002)
    for i in range(5):
        x = 0.56 + i * 0.044
        band(f"slot_up{i}", [(x, 0.120), (x + 0.008, 0.120), (x + 0.0131, 0.144), (x + 0.0051, 0.144)], UP, "titanium")
    band("line_up", R(0.53, 0.78, 0.1488, 0.1506), UP, "glow_c", extra=0.001)
    K.prof("armour_up", [(0.345, 0.116), (0.53, 0.116), (0.53, 0.136), (0.515, 0.151), (0.345, 0.151)], 0.005, y=0.0215, mat="ceramic_g", bevel=0.002, mirror=True)
    K.cyl_y("armour_pin", 0.356, 0.1335, 0.0035, 0.050, mat="steel", bevel=0.0, n=12)

    # ---- lower prong (short): flared down-swept tip, gold face, slots, line, heat fins
    K.prof("prong_lo", [(0.33, 0.022), (0.52, 0.022), (0.66, -0.006), (0.60, 0.054), (0.33, 0.054)], 0.04, mat="ceramic", bevel=0.005, seg=3, taper=LO[2:])
    band("face_lo", R(0.34, 0.596, 0.0535, 0.060), LO, "gold", extra=-0.007, bevel=0.001)
    K.prof("face_lo_tip", bar((0.602, 0.0561), (0.640, 0.0181), 0.006), 0.026, mat="gold", bevel=0.001)
    K.prof("tip_lo", [(0.63, 0.024), (0.66, -0.006), (0.63, 0.000)], 0.0305, mat="gold", bevel=0.0008)
    for i in range(3):
        x = 0.39 + i * 0.040
        band(f"slot_lo{i}", [(x, 0.028), (x + 0.008, 0.028), (x + 0.0123, 0.048), (x + 0.0043, 0.048)], LO, "titanium")
    band("line_lo", R(0.36, 0.585, 0.0495, 0.0512), LO, "glow_c", extra=0.001)
    K.box("fin_carrier", 0.37, 0.48, 0.017, 0.024, 0.022, mat="titanium", bevel=0.001)
    K.array_x(lambda i, x: K.box(f"fin{i}", x, x + 0.006, 0.009, 0.020, 0.028, mat="steel", bevel=0.001), 0.378, 0.022, 5)

    # ---- facing emitter studs across the gap (7 above, 4 below), glowing tips
    for i in range(7):
        x = 0.38 + i * 0.062
        K.box(f"stud_up{i}", x - 0.005, x + 0.005, 0.1005, 0.1065, 0.014, mat="titanium", bevel=0.001)
        K.box(f"stud_up{i}_tip", x - 0.003, x + 0.003, 0.0985, 0.1007, 0.008, mat="glow_c", bevel=0.0)
    for i in range(4):
        x = 0.38 + i * 0.062
        K.box(f"stud_lo{i}", x - 0.005, x + 0.005, 0.059, 0.065, 0.014, mat="titanium", bevel=0.001)
        K.box(f"stud_lo{i}_tip", x - 0.003, x + 0.003, 0.0648, 0.0670, 0.008, mat="glow_c", bevel=0.0)

    # ---- grip, guard, trigger
    K.prof("grip", [(-0.048, 0.032), (0.010, 0.032), (-0.010, -0.090), (-0.072, -0.090), (-0.080, -0.066)], 0.034, mat="polymer", bevel=0.008, seg=3)
    K.box("grip_cap", -0.076, -0.006, -0.097, -0.090, 0.036, mat="gold", bevel=0.002)
    K.prof("guard", [(0.010, 0.030), (0.098, 0.030), (0.098, 0.022), (0.090, -0.032), (0.074, -0.044), (0.020, -0.046),
                     (0.014, -0.040), (0.070, -0.036), (0.084, -0.028), (0.090, 0.022), (0.010, 0.022)], 0.010, mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.038, 0.022), (0.048, 0.022), (0.044, -0.008), (0.036, -0.016), (0.032, -0.012), (0.038, -0.004)], 0.006, mat="gold", bevel=0.001)

    # ---- AX-K01 magazine prop, vertical 5-pip display
    K.prof("mag", [(0.112, 0.030), (0.166, 0.030), (0.176, -0.068), (0.124, -0.074)], 0.028, mat="gunmetal", bevel=0.004)
    K.prof("mag_base", [(0.118, -0.072), (0.181, -0.066), (0.183, -0.077), (0.120, -0.084)], 0.031, mat="gold", bevel=0.002)
    K.box("mag_label", 0.118, 0.164, 0.008, 0.020, 0.0288, mat="ceramic", bevel=0.0)
    for i in range(5):
        zc = -0.054 + i * 0.0135
        xc = 0.141 + (0.030 - zc) * 0.10
        K.box(f"mag_pip{i}", xc - 0.005, xc + 0.005, zc - 0.004, zc + 0.004, 0.0292, mat="glow_a", bevel=0.0)

    # ---- swept thumbhole stock: ceramic beam, carbon rest, titanium strut, butt
    K.prof("stock_top", [(-0.105, 0.112), (-0.115, 0.142), (-0.17, 0.150), (-0.355, 0.124), (-0.365, 0.104), (-0.17, 0.120)], 0.030, mat="ceramic", bevel=0.005, seg=3)
    K.prof("cheek_rest", [(-0.165, 0.147), (-0.30, 0.128), (-0.30, 0.139), (-0.18, 0.157), (-0.165, 0.155)], 0.034, mat="carbon", bevel=0.004)
    K.prof("stock_strut", bar((-0.072, -0.088), (-0.352, -0.030), 0.014), 0.016, mat="titanium", bevel=0.003)
    K.prof("strut_line", bar((-0.100, -0.0745), (-0.330, -0.0255), 0.002), 0.0006, y=0.0083, mat="glow_c", bevel=0.0, mirror=True)
    K.prof("butt", [(-0.350, 0.130), (-0.372, 0.126), (-0.384, 0.000), (-0.372, -0.044), (-0.350, -0.040)], 0.040, mat="polymer", bevel=0.006, seg=3)
    K.box("butt_plate", -0.356, -0.350, -0.036, 0.124, 0.0015, y=0.0203, mat="gold", bevel=0.0, mirror=True)

    # ---- hologram scope: rail, projector pod, lens ring, arm, projected plane
    K.box("scope_rail", 0.00, 0.16, 0.176, 0.182, 0.020, mat="titanium", bevel=0.002)
    K.prof("scope_pod", [(0.01, 0.182), (0.09, 0.182), (0.09, 0.198), (0.078, 0.206), (0.022, 0.206), (0.01, 0.196)], 0.028, mat="gunmetal", bevel=0.004)
    K.ring("scope_lens", 0.093, 0.010, 0.006, 0.006, z=0.194, mat="gold")
    K.prof("scope_arm", [(0.09, 0.183), (0.150, 0.183), (0.150, 0.189), (0.09, 0.192)], 0.010, mat="titanium", bevel=0.001)
    K.holo("hud", 0.149, 0.214, 0.064, 0.044)

    for i, (x, z) in enumerate(((-0.10, 0.060), (0.00, 0.040), (0.20, 0.040), (0.245, 0.135))):
        K.cyl_y(f"bolt{i}", x, z, 0.0038, 0.050 if i < 3 else 0.056, mat="steel", bevel=0.0, n=12)
