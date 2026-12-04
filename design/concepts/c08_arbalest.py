# -*- coding: utf-8 -*-
"""C08 ARBALEST — compact white body, strong front crosspiece, two carbon capacitor limbs spread sideways."""
import math
import bpy
from axiom_kit import R, ngon

META = {
    "id": "C08",
    "name": "ARBALEST",
    "tagline_ja": "前方の十字架から左右へ広がる2本のカーボン製コンデンサー肢。金のケーブルが本体へ張り渡される、上から見て一番幅の広い一台",
    "tagline_en": "Two carbon capacitor limbs spread from a strong front crosspiece, gold cables strung back to a compact white body",
    "silhouette": "compact tall receiver, short fluted barrel through a tall front crosspiece; wide recurved limbs in the top view",
    "signature": ["carbon limbs with gold cables", "widest top view of the set", "limb tips with small glowing nodes"],
    "transform": "limbs swing back on the gold root hinges and lie flat along the body; riser armour slides forward",
    "vfx": "current runs along the gold cables from the body to the tips, the tip nodes flash white then cool to amber",
    "designer": "Claude Opus (Industrial Design)",
}
AX = 0.095   # barrel axis height
BW = 0.056   # receiver width


def plan(K, name, pts, t, z, mat, bevel=0.002, mirror=True):
    """Top-view outline [(x, y)] with thickness t in Z (the kit only extrudes side views, so the part is turned)."""
    for s, nm in ((1, name), (-1, name + "_R"))[: 2 if mirror else 1]:
        ob = K.prof(nm, [(x, s * y) for x, y in pts], t, mat=mat, bevel=bevel)
        ob.rotation_euler = (-math.pi / 2, 0.0, 0.0)
        ob.location = (0.0, 0.0, z)


def rod(K, name, p0, p1, r, mat, mirror=True):
    """Straight cable between two 3D points (built along X, then turned into place)."""
    for s, nm in ((1, name), (-1, name + "_R"))[: 2 if mirror else 1]:
        dx, dy, dz = p1[0] - p0[0], s * (p1[1] - p0[1]), p1[2] - p0[2]
        ob = K.tube(nm, 0.0, math.sqrt(dx * dx + dy * dy + dz * dz), r, mat=mat, segs=12)
        ob.rotation_euler = (0.0, -math.atan2(dz, math.hypot(dx, dy)), math.atan2(dy, dx))
        ob.location = (p0[0], s * p0[1], p0[2])


def limb_pts(s0, s1, k=1.0, edge=None, n=8):
    """Recurved limb in the top view: root at the riser face, tip swept back."""
    st = [s0 + (s1 - s0) * i / n for i in range(n + 1)]
    c = [(0.600 + 0.030 * s - 0.150 * s * s, 0.043 + 0.257 * s, (0.034 - 0.020 * s) * k) for s in st]
    if edge:  # thin strip just behind the front edge
        return [(x + hw, y) for x, y, hw in c] + [(x + hw - edge, y) for x, y, hw in reversed(c)]
    return [(x + hw, y) for x, y, hw in c] + [(x - hw, y) for x, y, hw in reversed(c)]


def build(K):
    # ---- receiver frame (black titanium), open bay for the window
    K.prof("frame_rear", [(-0.12, 0.030), (0.05, 0.030), (0.05, 0.150), (-0.07, 0.150), (-0.12, 0.120)], BW, bevel=0.004)
    K.prof("frame_front", [(0.20, 0.030), (0.29, 0.030), (0.33, 0.054), (0.33, 0.140), (0.30, 0.150), (0.20, 0.150)], BW, bevel=0.004)
    K.box("frame_floor", 0.05, 0.20, 0.030, 0.058, BW, bevel=0.002)
    K.box("frame_roof", 0.05, 0.20, 0.128, 0.150, BW, bevel=0.002)

    # ---- capacitor-stack core behind the glass (ornament): spine, cyan glow, 7 gold discs, bus bars
    K.tube("core_spine", 0.052, 0.198, 0.0075, z=AX, mat="steel")
    K.tube("core_glow", 0.056, 0.194, 0.0105, z=AX, mat="glow_c", segs=24)
    K.array_x(lambda i, x: K.ring(f"core_disc{i}", x, 0.024, 0.0105, 0.007, z=AX, mat="gold", bevel=0.001), 0.066, 0.0195, 7)
    K.array_x(lambda i, x: K.ring(f"core_sp{i}", x, 0.017, 0.0105, 0.004, z=AX, mat="gunmetal"), 0.0757, 0.0195, 6)
    K.box("bus_a", 0.053, 0.058, 0.060, 0.126, 0.040, mat="gold", bevel=0.0)
    K.box("bus_b", 0.192, 0.197, 0.060, 0.126, 0.040, mat="gold", bevel=0.0)
    K.prof("glass", [(0.05, 0.058), (0.185, 0.058), (0.20, 0.073), (0.20, 0.128), (0.05, 0.128)], 0.0018, y=0.027, mat="glass", bevel=0.0, mirror=True)
    K.box("win_lo", 0.047, 0.203, 0.054, 0.061, 0.003, y=0.029, mat="gold", bevel=0.001, mirror=True)
    K.box("win_hi", 0.047, 0.203, 0.125, 0.132, 0.003, y=0.029, mat="gold", bevel=0.001, mirror=True)

    # ---- white shell: raked top cover, raised side cheeks (movable), grey skirt under the window
    K.prof("shell_top", [(-0.125, 0.142), (0.24, 0.142), (0.33, 0.146), (0.33, 0.152), (0.27, 0.186), (0.05, 0.194),
                         (-0.06, 0.194), (-0.125, 0.168)], 0.064, mat="ceramic", bevel=0.006, seg=3)
    K.prof("shell_keel", [(-0.10, 0.192), (0.04, 0.192), (0.06, 0.200), (-0.07, 0.200)], 0.020, mat="carbon", bevel=0.002)
    K.prof("cheek_rear", [(-0.115, 0.040), (0.040, 0.040), (0.040, 0.136), (-0.075, 0.136), (-0.115, 0.110)], 0.006, y=0.031, mat="ceramic", bevel=0.0025, mirror=True)
    K.prof("cheek_front", [(0.210, 0.040), (0.285, 0.040), (0.320, 0.062), (0.320, 0.136), (0.210, 0.136)], 0.006, y=0.031, mat="ceramic", bevel=0.0025, mirror=True)
    K.prof("skirt", [(0.045, 0.031), (0.205, 0.031), (0.205, 0.046), (0.060, 0.050), (0.045, 0.044)], 0.005, y=0.0305, mat="ceramic_g", bevel=0.0015, mirror=True)
    for i, x in enumerate((0.055, 0.200)):  # split lines in the top cover
        K.box(f"split{i}", x, x + 0.0022, 0.142, 0.1945, 0.0646, mat="titanium", bevel=0.0)
    K.box("line", -0.02, 0.30, 0.1600, 0.1625, 0.001, y=0.0322, mat="glow_c", bevel=0.0, mirror=True)
    K.box("disp_bezel", -0.099, -0.041, 0.094, 0.126, 0.002, y=0.0345, mat="gunmetal", bevel=0.0, mirror=False)
    K.box("display", -0.095, -0.045, 0.098, 0.122, 0.0012, y=0.0358, mat="glow_c", bevel=0.0)
    K.box("nameplate", 0.230, 0.290, 0.110, 0.120, 0.0010, y=0.0345, mat="gold", bevel=0.0)

    # ---- grip, guard, trigger
    K.prof("grip", [(-0.048, 0.032), (0.014, 0.032), (0.004, -0.040), (0.010, -0.060), (-0.002, -0.098), (-0.070, -0.098),
                    (-0.082, -0.074)], 0.034, mat="polymer", bevel=0.008, seg=3)
    K.box("grip_cap", -0.074, 0.002, -0.105, -0.098, 0.036, mat="gold", bevel=0.002)
    K.prof("guard", [(0.014, 0.030), (0.110, 0.030), (0.110, 0.022), (0.092, -0.034), (0.022, -0.048), (0.018, -0.040),
                     (0.084, -0.028), (0.100, 0.022), (0.014, 0.022)], 0.010, mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.042, 0.022), (0.052, 0.022), (0.048, -0.010), (0.038, -0.018), (0.035, -0.012), (0.042, -0.004)], 0.006, mat="gold", bevel=0.001)

    # ---- AX-K01 magazine prop (5-pip display)
    K.prof("mag", [(0.120, 0.030), (0.176, 0.030), (0.188, -0.072), (0.132, -0.072)], 0.030, mat="gunmetal", bevel=0.004)
    K.box("mag_base", 0.126, 0.194, -0.080, -0.072, 0.033, mat="gold", bevel=0.002)
    for i in range(5):
        K.box(f"mag_pip{i}", 0.146 - i * 0.0018, 0.162 - i * 0.0018, -0.060 + i * 0.015, -0.052 + i * 0.015, 0.0312, mat="glow_a", bevel=0.0)

    # ---- stock: solid crossbow-style wedge (ceramic), raised carbon side inlays, gold strip, polymer butt
    K.prof("stock", [(-0.115, 0.176), (-0.15, 0.172), (-0.33, 0.152), (-0.33, -0.004), (-0.300, -0.016), (-0.200, 0.028),
                     (-0.125, 0.064), (-0.115, 0.080)], 0.040, mat="ceramic", bevel=0.006, seg=3)
    K.prof("stock_inlay", [(-0.300, 0.128), (-0.160, 0.146), (-0.135, 0.120), (-0.135, 0.084), (-0.205, 0.050), (-0.300, 0.012)],
           0.004, y=0.0215, mat="carbon", bevel=0.0015, mirror=True)
    K.prof("stock_au", [(-0.300, 0.136), (-0.160, 0.153), (-0.157, 0.150), (-0.300, 0.133)], 0.0015, y=0.0205, mat="gold", bevel=0.0, mirror=True)
    K.prof("stock_glow", [(-0.290, 0.020), (-0.210, 0.054), (-0.212, 0.057), (-0.290, 0.023)], 0.001, y=0.0240, mat="glow_c", bevel=0.0, mirror=True)
    K.prof("cheek_pad", [(-0.30, 0.152), (-0.16, 0.167), (-0.16, 0.180), (-0.30, 0.165)], 0.034, mat="carbon", bevel=0.003)
    K.prof("butt", [(-0.33, 0.164), (-0.360, 0.160), (-0.372, 0.040), (-0.360, -0.035), (-0.330, -0.030)], 0.044, mat="polymer", bevel=0.006, seg=3)
    K.prof("butt_plate", [(-0.372, 0.150), (-0.378, 0.148), (-0.384, 0.040), (-0.376, -0.030), (-0.366, -0.028), (-0.372, 0.040)], 0.046, mat="titanium", bevel=0.001)

    # ---- barrel: titanium tube, ceramic fore-shroud with 5 vents, carbon under-rail, 5 collars, muzzle
    K.tube("barrel", 0.33, 0.86, 0.019, z=AX, mat="titanium")
    K.box("barrel_line", 0.66, 0.84, AX - 0.0015, AX + 0.0015, 0.001, y=0.0192, mat="glow_c", bevel=0.0, mirror=True)
    K.prof("shroud", [(0.33, 0.104), (0.52, 0.104), (0.545, 0.112), (0.545, 0.130), (0.50, 0.138), (0.33, 0.146)], 0.044, mat="ceramic", bevel=0.005, seg=3)
    K.array_x(lambda i, x: K.prof(f"vent{i}", [(x, 0.112), (x + 0.008, 0.112), (x + 0.012, 0.126), (x + 0.004, 0.126)], 0.0448, mat="titanium", bevel=0.0), 0.355, 0.030, 5)
    K.prof("under_rail", [(0.33, 0.058), (0.545, 0.058), (0.545, 0.078), (0.36, 0.080), (0.33, 0.070)], 0.030, mat="carbon", bevel=0.003)
    K.box("rail_gold", 0.36, 0.54, 0.0545, 0.0585, 0.012, mat="gold", bevel=0.0)

    def collar(i, x):
        K.ring(f"collar{i}", x, 0.027, 0.019, 0.013, z=AX, mat="ceramic", bevel=0.002)
        K.ring(f"collar{i}_au", x + 0.0095, 0.0235, 0.019, 0.003, z=AX, mat="gold")
    K.array_x(collar, 0.680, 0.034, 5)
    K.lathe("muzzle", [(0.84, 0.024), (0.85, 0.031), (0.885, 0.031), (0.905, 0.016)], z=AX, mat="ceramic", bevel=0.004)
    K.ring("muzzle_au", 0.905, 0.018, 0.009, 0.003, z=AX, mat="gold")
    K.tube("muzzle_glow", 0.902, 0.908, 0.009, z=AX, mat="glow_c", segs=16)

    # ---- front crosspiece (riser): gunmetal core, ceramic armour upper / grey lower (split = movable), gold pivot
    K.prof("riser", [(0.545, 0.030), (0.625, 0.030), (0.655, 0.055), (0.655, 0.150), (0.630, 0.172), (0.565, 0.172), (0.545, 0.152)],
           0.086, mat="gunmetal", bevel=0.004)
    K.prof("riser_arm_hi", [(0.552, 0.110), (0.640, 0.110), (0.648, 0.118), (0.648, 0.150), (0.628, 0.166), (0.552, 0.166)], 0.007, y=0.046, mat="ceramic", bevel=0.0025, mirror=True)
    K.prof("riser_arm_lo", [(0.552, 0.036), (0.618, 0.036), (0.646, 0.058), (0.646, 0.080), (0.552, 0.080)], 0.007, y=0.046, mat="ceramic_g", bevel=0.0025, mirror=True)
    K.prof("riser_crown", [(0.560, 0.170), (0.632, 0.170), (0.640, 0.178), (0.574, 0.184)], 0.060, mat="gold", bevel=0.002)
    K.cyl_y("pivot", 0.600, AX, 0.013, 0.104, mat="gold", bevel=0.001)
    K.cyl_y("pivot_glow", 0.600, AX, 0.006, 0.108, mat="glow_c", bevel=0.0, n=16)

    # ---- limbs (both sides): carbon arm, ceramic armour cap, cyan edge line, gold root hinge, tip pulley + glowing node
    plan(K, "limb", limb_pts(0.0, 1.0), 0.016, AX, "carbon", bevel=0.003)
    plan(K, "limb_cap", limb_pts(0.10, 0.78, k=0.62), 0.005, AX + 0.0105, "ceramic", bevel=0.0015)
    plan(K, "limb_cap2", limb_pts(0.10, 0.70, k=0.55), 0.005, AX - 0.0105, "ceramic_g", bevel=0.0015)
    plan(K, "limb_line", limb_pts(0.12, 0.95, edge=0.004), 0.0172, AX, "glow_c", bevel=0.0)
    plan(K, "limb_hinge", ngon(0.600, 0.054, 0.013, 20), 0.032, AX, "gold", bevel=0.001)
    plan(K, "tip_pulley", ngon(0.480, 0.300, 0.017, 20), 0.028, AX, "gold", bevel=0.001)
    plan(K, "tip_cap", ngon(0.480, 0.300, 0.020, 6, 30), 0.005, AX + 0.0165, "titanium", bevel=0.001)
    plan(K, "tip_node", ngon(0.480, 0.300, 0.0075, 16), 0.040, AX, "glow_w", bevel=0.0)

    # ---- gold tension cables: tips back to the anchor bosses on the receiver, plus a thin cyan current line
    K.cyl_y("anchor", 0.255, AX, 0.011, 0.078, mat="gold", bevel=0.001)
    for j, dz in enumerate((0.009, -0.009)):
        rod(K, f"cable{j}", (0.483, 0.284, AX + dz), (0.255, 0.036, AX + dz), 0.0024, "gold")
    rod(K, "cable_glow", (0.483, 0.284, AX), (0.255, 0.036, AX), 0.0012, "glow_c")

    # ---- hologram projector on the top cover
    K.box("scope_rail", 0.07, 0.20, 0.186, 0.198, 0.022, mat="titanium", bevel=0.002)
    K.prof("scope_pod", [(0.080, 0.198), (0.160, 0.198), (0.170, 0.210), (0.156, 0.224), (0.092, 0.224), (0.080, 0.214)], 0.032, mat="gunmetal", bevel=0.004)
    K.ring("scope_lens", 0.171, 0.010, 0.006, 0.005, z=0.211, mat="gold")
    K.prof("scope_arm", [(0.160, 0.200), (0.215, 0.204), (0.215, 0.210), (0.165, 0.208)], 0.010, mat="titanium", bevel=0.001)
    K.holo("hud", 0.215, 0.244, 0.090, 0.056)
    K.holo("hud_strip", 0.217, 0.210, 0.050, 0.010)

    for i, (x, z) in enumerate(((-0.10, 0.060), (0.00, 0.045), (0.29, 0.045), (0.30, 0.130))):
        K.cyl_y(f"bolt{i}", x, z, 0.0040, 0.070, mat="steel", bevel=0.0, n=12)
    bpy.context.view_layer.update()
