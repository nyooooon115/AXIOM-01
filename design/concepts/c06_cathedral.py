# -*- coding: utf-8 -*-
"""C06 CATHEDRAL — a crest of 13 white organ-pipe vanes with gold pointed tips over a slim black barrel."""
import math
from axiom_kit import R, arc, ngon

META = {
    "id": "C06",
    "name": "CATHEDRAL",
    "tagline_ja": "細い黒の銃身の上に、パイプオルガンのように高さの揃った13枚の白い冷却ベーンが立つ。尖頭アーチと薔薇窓の聖堂型",
    "tagline_en": "Thirteen white organ-pipe cooling vanes with gold pointed tips over a slim black barrel, gothic arcade and rose window",
    "silhouette": "tallest of the set: a crest of vertical vanes whose heights form an arc, see-through arcade below, straight slim barrel, flying-buttress stock",
    "signature": ["13 white vanes with gold pointed-arch tips", "pointed-arch arcade cut-outs between the vanes", "rose window over a gold rotor"],
    "transform": "vanes rise in sequence from front to back; the three skirt armour plates slide down to vent",
    "vfx": "vanes go white then red from the tips downward, steam drifts out of the arches",
    "designer": "Claude Opus (Industrial Design)",
}

XC, ZC = 0.095, 0.088      # rose window centre
AX = 0.088                 # barrel axis


def bar(p0, p1, t):
    dx, dz = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dz)
    nx, nz = -dz / L * t * 0.5, dx / L * t * 0.5
    return [(p0[0] + nx, p0[1] + nz), (p1[0] + nx, p1[1] + nz), (p1[0] - nx, p1[1] - nz), (p0[0] - nx, p0[1] - nz)]


def annulus_halves(cx, cz, r0, r1, n=12):
    """Two half-rings (a ring in the side plane, built without a hole)."""
    return [arc(cx, cz, r1, 0, 180, n) + arc(cx, cz, r0, 180, 0, n), arc(cx, cz, r1, 180, 360, n) + arc(cx, cz, r0, 360, 180, n)]


def build(K):
    # ---- receiver frame (black titanium) split around a round rose window
    K.prof("frame_rear", [(-0.125, 0.030), (XC, 0.030)] + arc(XC, ZC, 0.040, -90, -270, 12) + [(XC, 0.150), (-0.085, 0.150), (-0.125, 0.115)], 0.040, mat="titanium", bevel=0.003)
    K.prof("frame_front", [(XC, 0.030), (0.215, 0.030), (0.25, 0.050), (0.25, 0.140), (0.23, 0.150), (XC, 0.150)] + arc(XC, ZC, 0.040, 90, -90, 12), 0.040, mat="titanium", bevel=0.003)
    K.prof("glass", ngon(XC, ZC, 0.041, 24), 0.0016, y=0.0205, mat="glass", bevel=0.0, mirror=True)
    for j, half in enumerate(annulus_halves(XC, ZC, 0.040, 0.046)):
        K.prof(f"rose_ring{j}", half, 0.003, y=0.0235, mat="gold", bevel=0.0006, mirror=True)
    K.prof("cheek_rear", arc(XC, ZC, 0.048, -90, -270, 12) + [(-0.080, 0.136), (-0.112, 0.104), (-0.112, 0.040)], 0.007, y=0.0235, mat="ceramic", bevel=0.0025, mirror=True)
    K.prof("cheek_front", [(0.240, 0.040), (0.240, 0.124), (0.228, 0.136)] + arc(XC, ZC, 0.048, 90, -90, 12), 0.007, y=0.0235, mat="ceramic_g", bevel=0.0025, mirror=True)

    for i in range(3):  # lancet slots on the rear cheek
        x = -0.088 + i * 0.022
        K.prof(f"lancet{i}", [(x, 0.060), (x + 0.010, 0.060)] + arc(x, 0.100, 0.010, 0, 60, 4) + arc(x + 0.010, 0.100, 0.010, 120, 180, 4)[1:], 0.0012, y=0.0276, mat="titanium", bevel=0.0, mirror=True)

    # ---- rose core: steel rotor, eight gold petals, gold hub, glow ring and axis (ornament)
    K.cyl_y("rotor", XC, ZC, 0.031, 0.004, mat="steel", bevel=0.0005, n=40)
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        p0 = (XC + 0.010 * math.cos(a), ZC + 0.010 * math.sin(a))
        p1 = (XC + 0.028 * math.cos(a), ZC + 0.028 * math.sin(a))
        K.prof(f"petal{k}", [p0, (XC + 0.019 * math.cos(a + 0.30), ZC + 0.019 * math.sin(a + 0.30)), p1,
                             (XC + 0.019 * math.cos(a - 0.30), ZC + 0.019 * math.sin(a - 0.30))], 0.010, mat="gold", bevel=0.0008)
    K.cyl_y("hub", XC, ZC, 0.0085, 0.018, mat="gold", bevel=0.001, n=24)
    for j, half in enumerate(annulus_halves(XC, ZC, 0.0325, 0.0350, 10)):
        K.prof(f"core_glow{j}", half, 0.003, mat="glow_c", bevel=0.0)
    K.tube("core_axis", 0.050, 0.140, 0.0028, z=ZC, mat="glow_c", segs=16)

    # ---- ceramic top shell, glow line, display, splits
    K.prof("shell_top", [(-0.10, 0.142), (0.24, 0.142), (0.27, 0.150), (0.27, 0.160), (0.25, 0.172), (-0.05, 0.172), (-0.10, 0.160)], 0.052, mat="ceramic", bevel=0.006, seg=3)
    K.box("shell_line", -0.04, 0.22, 0.1600, 0.1618, 0.0008, y=0.0262, mat="glow_c", bevel=0.0, mirror=True)
    K.box("display", -0.088, -0.046, 0.146, 0.157, 0.0012, y=0.0266, mat="glow_c", bevel=0.0, mirror=True)
    K.box("nameplate", 0.040, 0.120, 0.1635, 0.1695, 0.0010, y=0.0265, mat="gold", bevel=0.0)
    for i, x in enumerate((0.000, 0.170)):
        K.box(f"split{i}", x, x + 0.002, 0.142, 0.1725, 0.0528, mat="titanium", bevel=0.0)

    # ---- slim black barrel, gold rings, ceramic muzzle crown
    K.lathe("barrel", [(0.24, 0.020), (0.27, 0.020), (0.28, 0.016), (0.95, 0.016)], z=AX, mat="titanium", segs=40, bevel=0.0)
    K.array_x(lambda i, x: K.ring(f"barrel_ring{i}", x, 0.0185, 0.0155, 0.005, z=AX, mat="gold", segs=32), 0.850, 0.030, 3)
    K.lathe("muzzle", [(0.935, 0.019), (0.950, 0.024), (0.982, 0.024), (0.994, 0.019)], z=AX, mat="ceramic", segs=40, bevel=0.0)
    K.ring("muzzle_face", 0.995, 0.017, 0.008, 0.003, z=AX, mat="gold", segs=32)
    K.tube("muzzle_glow", 0.990, 0.997, 0.008, 0.005, z=AX, mat="glow_c", segs=24)

    # ---- crest carrier: spine, web, three sliding skirt armour plates with a glow edge
    K.prof("crest_base", [(0.255, 0.132), (0.81, 0.132), (0.828, 0.150), (0.255, 0.150)], 0.054, mat="titanium", bevel=0.003)
    K.prof("web", [(0.26, 0.098), (0.80, 0.098), (0.81, 0.132), (0.26, 0.132)], 0.012, mat="gunmetal", bevel=0.002)
    for i, (x0, x1) in enumerate(((0.28, 0.44), (0.446, 0.60), (0.606, 0.78))):
        K.prof(f"skirt{i}", [(x0, 0.101), (x1 - 0.012, 0.101), (x1, 0.113), (x1, 0.129), (x0, 0.129)], 0.005, y=0.0095, mat="ceramic_g", bevel=0.0015, mirror=True)
    K.box("skirt_line", 0.28, 0.78, 0.1245, 0.1260, 0.0008, y=0.0124, mat="glow_c", bevel=0.0, mirror=True)
    K.prof("narthex", [(0.19, 0.150), (0.272, 0.150), (0.272, 0.262), (0.205, 0.195), (0.19, 0.172)], 0.040, mat="gunmetal", bevel=0.003)
    K.prof("narthex_line", [(0.212, 0.186), (0.270, 0.244), (0.270, 0.247), (0.212, 0.189)], 0.0006, y=0.0203, mat="glow_c", bevel=0.0, mirror=True)

    # ---- 13 organ-pipe vanes: heights on an arc, gold pointed-arch tips, gothic arcade between
    N, X0, STEP, T = 13, 0.272, 0.041, 0.017
    xs = [X0 + i * STEP for i in range(N)]
    zt = [0.212 + 0.098 * math.sqrt(max(0.0, 1.0 - ((i - 4.5) / 8.0) ** 2)) for i in range(N)]
    for i, (x, z) in enumerate(zip(xs, zt)):
        K.box(f"vane{i}", x, x + T, 0.148, z, 0.046, mat="ceramic", bevel=0.003)
        K.prof(f"vane{i}_tip", [(x, z - 0.010), (x + T, z - 0.010)] + arc(x, z, T, 0, 60, 4) + arc(x + T, z, T, 120, 180, 4)[1:], 0.048, mat="gold", bevel=0.0008)
    SPRING, TOP = 0.178, 0.214
    for i in range(N - 1):
        xa, xb = xs[i] + T, xs[i + 1]
        s = xb - xa
        K.prof(f"arch{i}", arc(xb, SPRING, s, 180, 120, 4) + arc(xa, SPRING, s, 60, 0, 4)[1:] + [(xb, TOP), (xa, TOP)], 0.030, mat="titanium", bevel=0.001)
    K.box("string_course", 0.262, xs[-1] + T, 0.214, 0.2172, 0.034, mat="gold", bevel=0.0)

    # ---- grip, guard, trigger
    K.prof("grip", [(-0.048, 0.032), (0.010, 0.032), (-0.010, -0.090), (-0.072, -0.090), (-0.080, -0.066)], 0.034, mat="polymer", bevel=0.008, seg=3)
    K.box("grip_cap", -0.094, -0.006, -0.098, -0.090, 0.036, mat="gold", bevel=0.002)
    K.prof("guard", [(0.010, 0.030), (0.098, 0.030), (0.098, 0.022), (0.090, -0.032), (0.074, -0.044), (0.020, -0.046),
                     (0.014, -0.040), (0.070, -0.036), (0.084, -0.028), (0.090, 0.022), (0.010, 0.022)], 0.010, mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.038, 0.022), (0.048, 0.022), (0.044, -0.008), (0.036, -0.016), (0.032, -0.012), (0.038, -0.004)], 0.006, mat="gold", bevel=0.001)

    # ---- AX-K01 magazine prop, 5 pips in a row
    K.prof("mag", [(0.114, 0.030), (0.170, 0.030), (0.180, -0.064), (0.126, -0.070)], 0.028, mat="gunmetal", bevel=0.004)
    K.prof("mag_base", [(0.120, -0.068), (0.185, -0.062), (0.187, -0.073), (0.122, -0.080)], 0.031, mat="gold", bevel=0.002)
    K.box("mag_label", 0.120, 0.172, -0.030, -0.010, 0.0288, mat="ceramic", bevel=0.0)
    for i in range(5):
        x = 0.130 + i * 0.0095
        K.box(f"mag_pip{i}", x, x + 0.006, -0.046, -0.038, 0.0292, mat="glow_a", bevel=0.0)

    # ---- flying-buttress stock: ceramic beam, carbon rest, curved titanium rib, tall butt
    K.prof("stock_beam", [(-0.105, 0.118), (-0.12, 0.150), (-0.17, 0.156), (-0.345, 0.142), (-0.345, 0.110), (-0.17, 0.122)], 0.032, mat="ceramic", bevel=0.005, seg=3)
    K.prof("cheek_rest", [(-0.175, 0.153), (-0.31, 0.140), (-0.31, 0.149), (-0.19, 0.162), (-0.175, 0.161)], 0.034, mat="carbon", bevel=0.004)
    K.prof("buttress", arc(-0.08, 0.165, 0.262, 268, 193, 14) + arc(-0.08, 0.165, 0.248, 193, 268, 14), 0.016, mat="titanium", bevel=0.003)
    K.prof("buttress_line", arc(-0.08, 0.165, 0.2555, 262, 198, 12) + arc(-0.08, 0.165, 0.2540, 198, 262, 12), 0.0006, y=0.0083, mat="glow_a", bevel=0.0, mirror=True)
    K.prof("butt", [(-0.345, 0.150), (-0.372, 0.146), (-0.386, 0.000), (-0.372, -0.040), (-0.345, -0.036)], 0.042, mat="polymer", bevel=0.006, seg=3)
    K.box("butt_plate", -0.351, -0.345, -0.032, 0.144, 0.0015, y=0.0212, mat="gold", bevel=0.0, mirror=True)

    # ---- hologram projector at the rear of the shell, projected HUD plane
    K.box("scope_rail", -0.07, 0.06, 0.172, 0.178, 0.020, mat="titanium", bevel=0.002)
    K.prof("scope_pod", [(-0.06, 0.178), (0.02, 0.178), (0.02, 0.192), (0.008, 0.200), (-0.048, 0.200), (-0.06, 0.190)], 0.028, mat="gunmetal", bevel=0.004)
    K.ring("scope_lens", 0.023, 0.009, 0.0055, 0.006, z=0.189, mat="gold")
    K.prof("scope_arm", [(0.02, 0.179), (0.090, 0.179), (0.090, 0.185), (0.02, 0.188)], 0.010, mat="titanium", bevel=0.001)
    K.holo("hud", 0.089, 0.212, 0.066, 0.046)

    for i, (x, z) in enumerate(((-0.10, 0.060), (0.00, 0.040), (0.20, 0.040), (0.215, 0.125))):
        K.cyl_y(f"bolt{i}", x, z, 0.0038, 0.050, mat="steel", bevel=0.0, n=12)
