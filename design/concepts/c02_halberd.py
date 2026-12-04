# -*- coding: utf-8 -*-
"""C02 HALBERD — bullpup body behind the grip, long slim barrel under a tall white dorsal blade."""
from axiom_kit import R

META = {
    "id": "C02",
    "name": "HALBERD",
    "tagline_ja": "グリップの後ろに本体を収めたブルパップ。細長い銃身に白い背びれの刃が銃口まで細く伸びる、矛槍のシルエット",
    "tagline_en": "Bullpup body behind the grip, a slim barrel crowned by one tall white blade fin that tapers to the muzzle",
    "silhouette": "grip set forward, deep body mass in the stock, long slim barrel under a 45-degree rising, 12-degree falling dorsal blade",
    "signature": ["one continuous ceramic blade of five vanes along the top", "core window in the stock behind the grip", "gold edge along the blade spine"],
    "transform": "the blade splits at its four seams and the five vanes fan upward on their gold pivots",
    "vfx": "heat climbs the gold blade edge from muzzle to stock; the vane seams glow amber while cooling",
    "designer": "Claude Opus (Industrial Design)",
}

AX = 0.085          # barrel axis height
ZB = 0.114          # underside of the blade (top of the spine rail)


def top(x):
    """Blade spine: 45 deg rise, short crest, 12 deg fall to the tip at x = 0.883."""
    if x <= 0.203:
        return ZB + (x - 0.079)
    if x <= 0.300:
        return 0.238
    return 0.238 - (x - 0.300) * 0.2126


def blade_w(x):
    return 0.017 - 0.009 * max(0.0, min(1.0, (x - 0.079) / 0.804))


def top_line(xa, xb):
    xs = [xb] + [k for k in (0.300, 0.203) if xa < k < xb] + [xa]
    return [(x, top(x)) for x in xs]


def build(K):
    # ---- stock body (black titanium) framed around the core window bay x -0.33..-0.15
    K.prof("body_front", [(-0.150, -0.050), (-0.120, -0.050), (-0.103, 0.030), (0.060, 0.030), (0.100, 0.052),
                          (0.100, 0.110), (0.085, 0.125), (-0.150, 0.125)], 0.050, mat="titanium", bevel=0.004)
    K.prof("body_rear", [(-0.330, -0.050), (-0.330, 0.125), (-0.400, 0.125), (-0.430, 0.105), (-0.430, -0.030),
                         (-0.410, -0.050)], 0.050, mat="titanium", bevel=0.004)
    K.box("bay_floor", -0.330, -0.150, -0.050, -0.026, 0.050, mat="titanium", bevel=0.003)
    K.box("bay_roof", -0.330, -0.150, 0.098, 0.125, 0.050, mat="titanium", bevel=0.003)
    K.prof("butt", [(-0.430, 0.128), (-0.447, 0.122), (-0.456, -0.035), (-0.442, -0.056), (-0.430, -0.050)],
           0.054, mat="polymer", bevel=0.006, seg=3)

    # ---- decorative core behind the stock window (gold + glow, fictional ornament)
    CZ = 0.036
    K.tube("core_spine", -0.326, -0.154, 0.009, z=CZ, mat="steel")
    K.tube("core_glow", -0.322, -0.158, 0.0115, z=CZ, mat="glow_c", segs=24)
    K.array_x(lambda i, x: K.ring(f"core_coil{i}", x, 0.020 if i % 2 else 0.017, 0.0125, 0.009, z=CZ, mat="gold", bevel=0.001),
              -0.312, 0.0235, 7)
    for i, z in enumerate((CZ + 0.040, CZ - 0.040)):
        K.tube(f"core_bus{i}", -0.328, -0.152, 0.0035, z=z, mat="gold", segs=16)
        K.array_x(lambda j, x, z=z, i=i: K.box(f"core_post{i}_{j}", x - 0.002, x + 0.002, min(z, CZ), max(z, CZ), 0.004,
                                                mat="gold", bevel=0.0), -0.300, 0.047, 4)
    K.box("glass", -0.330, -0.150, -0.026, 0.098, 0.0018, y=0.0238, mat="glass", bevel=0.0, mirror=True)
    K.box("win_trim_lo", -0.332, -0.148, -0.030, -0.024, 0.003, y=0.0255, mat="gold", bevel=0.001, mirror=True)
    K.box("win_trim_hi", -0.332, -0.148, 0.096, 0.102, 0.003, y=0.0255, mat="gold", bevel=0.001, mirror=True)

    # ---- white shell on the stock: top cover with cheek rest, rear cheek panels, front cheek panels
    K.prof("stock_cover", [(-0.425, 0.118), (0.060, 0.118), (0.090, 0.130), (0.072, 0.142), (-0.300, 0.152),
                           (-0.395, 0.152), (-0.425, 0.140)], 0.058, mat="ceramic", bevel=0.006, seg=3)
    K.prof("cheek_rear", [(-0.418, -0.030), (-0.345, -0.030), (-0.345, 0.098), (-0.392, 0.098), (-0.418, 0.080)],
           0.006, y=0.0265, mat="ceramic", bevel=0.0025, mirror=True)
    K.prof("cheek_front", [(-0.138, -0.030), (-0.124, -0.030), (-0.104, 0.050), (-0.030, 0.050), (-0.030, 0.100),
                           (-0.120, 0.100), (-0.138, 0.082)], 0.006, y=0.0265, mat="carbon", bevel=0.0025, mirror=True)
    K.prof("nose_panel", [(-0.016, 0.046), (0.048, 0.046), (0.084, 0.064), (0.084, 0.100), (-0.016, 0.100)],
           0.006, y=0.0265, mat="ceramic_g", bevel=0.0025, mirror=True)
    K.box("line", -0.415, 0.080, 0.1065, 0.1085, 0.0010, y=0.0254, mat="glow_c", bevel=0.0, mirror=True)
    K.box("display", -0.415, -0.360, 0.040, 0.075, 0.0012, y=0.0309, mat="glow_c", bevel=0.0)
    K.box("display_frame", -0.419, -0.356, 0.036, 0.079, 0.0010, y=0.0303, mat="gunmetal", bevel=0.0)
    K.array_x(lambda i, x: K.prof(f"louver{i}", [(x, -0.020), (x + 0.005, -0.020), (x + 0.005 + 0.010, 0.026), (x + 0.010, 0.026)],
                                  0.0014, y=0.0299, mat="gunmetal", bevel=0.0, mirror=True), -0.413, 0.0125, 5)
    K.box("nameplate", -0.080, 0.000, 0.084, 0.094, 0.0010, y=0.0300, mat="gold", bevel=0.0)

    # ---- grip (forward), guard, trigger
    K.prof("grip", [(-0.052, 0.032), (0.010, 0.032), (-0.008, -0.090), (-0.066, -0.096), (-0.076, -0.076)],
           0.034, mat="polymer", bevel=0.008, seg=3)
    K.box("grip_cap", -0.072, -0.004, -0.103, -0.094, 0.036, mat="gold", bevel=0.002)
    K.prof("guard", [(0.010, 0.032), (0.100, 0.032), (0.100, 0.024), (0.094, -0.030), (0.082, -0.040), (0.016, -0.044),
                     (0.013, -0.036), (0.076, -0.032), (0.086, -0.024), (0.091, 0.024), (0.010, 0.024)],
           0.010, mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.036, 0.024), (0.046, 0.024), (0.042, -0.008), (0.034, -0.016), (0.030, -0.012), (0.036, -0.004)],
           0.006, mat="gold", bevel=0.001)

    # ---- AX-K01 magazine prop behind the grip (bullpup), display shows 5
    K.prof("mag", [(-0.262, -0.050), (-0.192, -0.050), (-0.204, -0.134), (-0.270, -0.134)], 0.030, mat="gunmetal", bevel=0.004)
    K.box("mag_base", -0.277, -0.198, -0.143, -0.134, 0.033, mat="gold", bevel=0.002)
    for i in range(5):
        K.box(f"mag_pip{i}", -0.245 - i * 0.0026, -0.232 - i * 0.0026, -0.123 + i * 0.013, -0.115 + i * 0.013, 0.0308,
              mat="glow_a", bevel=0.0)

    # ---- slim barrel, spine rail under the blade, collars, lower handguard and fins
    K.lathe("barrel", [(0.095, 0.0195), (0.330, 0.0195), (0.345, 0.016), (0.860, 0.016)], z=AX, mat="gunmetal")
    K.prof("spine_rail", [(0.075, 0.100), (0.872, 0.100), (0.880, ZB), (0.070, ZB)], 0.018, mat="titanium", bevel=0.002)
    K.box("spine_glow", 0.100, 0.865, 0.1055, 0.1075, 0.0010, y=0.0094, mat="glow_c", bevel=0.0, mirror=True)
    K.array_x(lambda i, x: (K.ring(f"collar{i}", x, 0.0215, 0.0158, 0.010, z=AX, mat="titanium", bevel=0.001),
                            K.ring(f"collar{i}_au", x, 0.0222, 0.0210, 0.0022, z=AX, mat="gold")), 0.380, 0.075, 7)
    K.prof("handguard", [(0.098, 0.034), (0.270, 0.034), (0.322, 0.064), (0.322, 0.072), (0.098, 0.074)],
           0.046, mat="ceramic_g", bevel=0.005, seg=3)
    K.prof("fin_carrier", [(0.340, 0.060), (0.600, 0.060), (0.600, 0.068), (0.330, 0.072)], 0.020, mat="titanium", bevel=0.001)
    K.array_x(lambda i, x: K.prof(f"fin{i}", [(x, 0.062), (x + 0.008, 0.062), (x + 0.008, 0.050 + i * 0.0015), (x, 0.046 + i * 0.0015)],
                                  0.026, mat="steel", bevel=0.0008), 0.350, 0.0275, 9)
    K.lathe("muzzle", [(0.852, 0.020), (0.858, 0.0245), (0.878, 0.0245), (0.888, 0.018), (0.888, 0.011)], z=AX,
            mat="ceramic_g", bevel=0.0)
    K.ring("muzzle_face", 0.889, 0.016, 0.008, 0.002, z=AX, mat="gold")

    # ---- the dorsal blade: five ceramic vanes split by deep seams (movable armour), gold spine edge
    xs = [0.079, 0.240, 0.400, 0.555, 0.705, 0.883]
    g = 0.003
    for i in range(5):
        xa, xb = xs[i] + (g if i else 0.0), xs[i + 1] - (g if i < 4 else 0.0)
        tl = top_line(xa, xb)
        if i < 4:  # AXIOM notch: 45 deg cut on the top-front corner of each vane
            n = 0.010
            tl = [(xb, top(xb) - n), (xb - n, top(xb - n))] + tl[1:]
            pts = [(xa, ZB), (xb, ZB)] + tl
        else:
            pts = [(xa, ZB), (xb, ZB)] + tl[1:]
        K.prof(f"vane{i}", pts, blade_w(xa), mat="ceramic", bevel=0.005, seg=3, taper=(blade_w(xa), blade_w(xb)))
        e0, e1 = xa + 0.004, (xb - 0.012 if i < 4 else xb - 0.020)
        edge = top_line(e0, e1)
        K.prof(f"edge{i}", [(x, z + 0.0035) for x, z in reversed(edge)] + [(x, z - 0.001) for x, z in edge],
               0.0045, mat="gold", bevel=0.0008)
        K.cyl_y(f"pivot{i}", xa + 0.012, ZB + 0.010, 0.0042, blade_w(xa) + 0.004, mat="gold", bevel=0.0, n=16)
        ia, ib = xa + 0.026, xb - 0.024
        if top(ib) - 0.026 > ZB + 0.030:  # dark raised inlay on the vane flank
            it = top_line(ia, ib)
            K.prof(f"inlay{i}", [(ia, ZB + 0.012), (ib, ZB + 0.012)] + [(x, z - 0.026) for x, z in it], 0.0014,
                   y=blade_w((ia + ib) / 2) / 2 + 0.0004, mat="gunmetal", bevel=0.0, mirror=True)

    # ---- hologram sight: projector on the stock cover, projected plane ahead of it
    K.box("hud_rail", -0.110, 0.030, 0.150, 0.157, 0.022, mat="titanium", bevel=0.002)
    K.prof("hud_pod", [(-0.095, 0.157), (-0.020, 0.157), (-0.020, 0.176), (-0.032, 0.186), (-0.083, 0.186), (-0.095, 0.176)],
           0.030, mat="gunmetal", bevel=0.004)
    K.ring("hud_lens", -0.018, 0.010, 0.006, 0.005, z=0.1715, mat="gold")
    K.prof("hud_arm", [(-0.020, 0.158), (0.034, 0.158), (0.034, 0.164), (-0.020, 0.168)], 0.010, mat="titanium", bevel=0.001)
    K.holo("hud", 0.032, 0.197, 0.064, 0.046)

    # ---- bolts
    for i, (x, z) in enumerate(((-0.400, 0.000), (-0.360, 0.100), (-0.120, 0.000), (0.075, 0.090), (-0.050, 0.060))):
        K.cyl_y(f"bolt{i}", x, z, 0.0038, 0.0565, mat="steel", bevel=0.0, n=12)
