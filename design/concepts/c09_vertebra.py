# -*- coding: utf-8 -*-
"""C09 VERTEBRA — nine white vertebrae along the barrel, black discs between, a gold nerve threading every spine."""
import math
import bpy
from axiom_kit import R, arc, ngon

META = {
    "id": "C09",
    "name": "VERTEBRA",
    "tagline_ja": "銃身に並ぶ9個の白い椎骨と黒いディスク。背の棘を金の神経線が貫き、エラの隙間から光る芯が見える背骨型",
    "tagline_en": "Nine white vertebrae with black discs between, a gold nerve threading every spine, gill slits showing the glowing core",
    "silhouette": "saw-tooth row of back-raked spines over a long segmented barrel whose underside arches up to the muzzle; rounded skull receiver, segmented tail stock",
    "signature": ["repeating white vertebrae with black discs between", "a gold nerve line through all segments", "gill slits that show the core"],
    "transform": "the vertebrae slide apart along the barrel like opening gills to vent, the spines fan backwards",
    "vfx": "light in the disc gaps travels front to back, each vertebra cools separately from white to amber",
    "designer": "Claude Opus (Industrial Design)",
}
AX = 0.080   # barrel axis height
BW = 0.052   # receiver width
N, X0, STEP, L = 9, 0.302, 0.062, 0.056   # vertebrae: count, first start, pitch, length


def rod(K, name, p0, p1, r, mat):
    """Straight tube between two points (the kit has no tilted tube, so it is built along X and turned)."""
    dx, dy, dz = (p1[i] - p0[i] for i in range(3))
    ob = K.tube(name, 0.0, math.sqrt(dx * dx + dy * dy + dz * dz), r, mat=mat, segs=12)
    ob.rotation_euler = (0.0, -math.atan2(dz, math.hypot(dx, dy)), math.atan2(dy, dx))
    ob.location = p0


def zb(x):  # arched underside: rises towards the muzzle
    t = (x - 0.30) / 0.60
    return AX - (0.050 - 0.026 * t * t)


def zt(x):  # top of the vertebra bodies
    return AX + 0.026 - 0.004 * (x - 0.30) / 0.60


def hf(x):  # height of the dorsal spine
    return 0.036 - 0.014 * (x - 0.30) / 0.60


def build(K):
    # ---- receiver frame (black titanium) with the hex viewing bay
    K.prof("frame_rear", [(0.04, 0.030), (0.04, 0.140)] + arc(-0.07, 0.085, 0.055, 90, 270, 10), BW, bevel=0.004)
    K.prof("frame_front", [(0.20, 0.030), (0.262, 0.030), (0.300, 0.040), (0.300, 0.126), (0.27, 0.140), (0.20, 0.140)], BW, bevel=0.004)
    K.box("frame_floor", 0.04, 0.20, 0.030, 0.054, BW, bevel=0.002)
    K.box("frame_roof", 0.04, 0.20, 0.118, 0.140, BW, bevel=0.002)

    # ---- "ganglion" core behind the glass: beaded gold lathe, cyan rings in the valleys, steel guide rods
    CZ = 0.086
    K.lathe("ganglion", [(0.045, 0.008), (0.060, 0.019), (0.075, 0.011), (0.090, 0.021), (0.105, 0.011), (0.120, 0.022),
                         (0.135, 0.011), (0.150, 0.021), (0.165, 0.011), (0.180, 0.019), (0.195, 0.008)], z=CZ, mat="gold", bevel=0.0)
    K.array_x(lambda i, x: K.ring(f"gang_glow{i}", x, 0.0155, 0.010, 0.0035, z=CZ, mat="glow_c", segs=24), 0.075, 0.030, 4)
    for j, z in enumerate((0.062, 0.110)):
        K.tube(f"guide{j}", 0.040, 0.200, 0.0032, z=z, mat="steel", segs=12)
    K.array_x(lambda i, x: K.box(f"post{i}", x - 0.002, x + 0.002, 0.056, 0.116, 0.010, mat="gunmetal", bevel=0.0), 0.0675, 0.030, 5)
    K.prof("glass", [(0.045, 0.070), (0.060, 0.055), (0.185, 0.055), (0.200, 0.070), (0.200, 0.102), (0.185, 0.117), (0.060, 0.117),
                     (0.045, 0.102)], 0.0016, y=0.0250, mat="glass", bevel=0.0, mirror=True)
    K.box("win_lo", 0.058, 0.187, 0.051, 0.057, 0.003, y=0.0268, mat="gold", bevel=0.001, mirror=True)
    K.box("win_hi", 0.058, 0.187, 0.115, 0.121, 0.003, y=0.0268, mat="gold", bevel=0.001, mirror=True)

    # ---- rounded "skull" shell, raised side cheeks (movable), side line, display, plate
    K.prof("shell_top", [(-0.125, 0.130), (0.300, 0.130), (0.300, 0.138), (0.260, 0.152), (0.180, 0.162), (0.080, 0.166),
                         (-0.020, 0.164), (-0.080, 0.156), (-0.112, 0.138)], 0.060, mat="ceramic", bevel=0.007, seg=3)
    K.prof("cheek_rear", [(0.035, 0.040), (0.035, 0.110), (0.021, 0.126)] + arc(-0.065, 0.083, 0.043, 90, 270, 10),
           0.006, y=0.029, mat="carbon", bevel=0.0025, mirror=True)
    K.prof("cheek_front", [(0.205, 0.040), (0.262, 0.040), (0.295, 0.060), (0.295, 0.104), (0.270, 0.124), (0.205, 0.124)], 0.006, y=0.029, mat="ceramic", bevel=0.0025, mirror=True)
    K.box("split", 0.120, 0.1222, 0.130, 0.1665, 0.0605, mat="titanium", bevel=0.0)
    K.box("line", -0.110, 0.290, 0.1360, 0.1385, 0.001, y=0.0302, mat="glow_c", bevel=0.0, mirror=True)
    K.box("disp_bezel", -0.098, -0.034, 0.072, 0.108, 0.002, y=0.0330, mat="gunmetal", bevel=0.0)
    K.box("display", -0.094, -0.038, 0.076, 0.104, 0.0012, y=0.0343, mat="glow_c", bevel=0.0)
    K.box("nameplate", 0.222, 0.282, 0.096, 0.106, 0.0010, y=0.0325, mat="gold", bevel=0.0)

    # ---- grip, guard, trigger
    K.prof("grip", [(-0.050, 0.032), (0.012, 0.032), (0.000, -0.020), (0.006, -0.050), (-0.006, -0.094), (-0.064, -0.094),
                    (-0.074, -0.060), (-0.064, -0.020)], 0.034, mat="polymer", bevel=0.008, seg=3)
    K.box("grip_cap", -0.068, -0.002, -0.101, -0.094, 0.036, mat="gold", bevel=0.002)
    K.prof("guard", [(0.012, 0.030), (0.108, 0.030), (0.108, 0.022), (0.100, -0.026), (0.080, -0.044), (0.018, -0.046),
                     (0.016, -0.038), (0.074, -0.036), (0.092, -0.022), (0.098, 0.022), (0.012, 0.022)], 0.010, mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.040, 0.022), (0.050, 0.022), (0.046, -0.008), (0.038, -0.016), (0.034, -0.012), (0.040, -0.004)], 0.006, mat="gold", bevel=0.001)

    # ---- AX-K01 magazine prop, 5 pips in a ceramic label
    K.prof("mag", [(0.118, 0.030), (0.172, 0.030), (0.172, -0.068), (0.160, -0.080), (0.118, -0.080)], 0.030, mat="gunmetal", bevel=0.004)
    K.box("mag_base", 0.114, 0.176, -0.088, -0.080, 0.033, mat="gold", bevel=0.002)
    K.box("mag_label", 0.130, 0.162, -0.072, 0.012, 0.031, mat="ceramic", bevel=0.001)
    for i in range(5):
        K.box(f"mag_pip{i}", 0.140, 0.152, -0.064 + i * 0.016, -0.056 + i * 0.016, 0.0322, mat="glow_a", bevel=0.0)

    # ---- tail stock: titanium spine, four shrinking tail vertebrae, gold nerve, carbon rib, polymer butt
    K.prof("tail_beam", [(-0.100, 0.124), (-0.340, 0.100), (-0.340, 0.082), (-0.100, 0.104)], 0.018, mat="titanium", bevel=0.003)
    for i, x in enumerate((-0.160, -0.205, -0.250, -0.295)):
        z = 0.112 + (x + 0.118) * 0.0946  # centre line of the tail beam
        K.prof(f"tail{i}", ngon(x, z, 0.024 - 0.002 * i, 8, 22.5), 0.040 - 0.003 * i, mat="ceramic", bevel=0.004)
        K.ring(f"tail_disc{i}", x + 0.0225, 0.015, 0.004, 0.006, z=z + 0.0020, mat="titanium")
    rod(K, "tail_nerve", (-0.330, 0.0, 0.0915 + 0.012), (-0.110, 0.0, 0.1115 + 0.012), 0.0035, "gold")
    K.prof("rib", [(-0.338, -0.010), (-0.280, 0.012), (-0.220, 0.030), (-0.160, 0.042), (-0.104, 0.048), (-0.104, 0.064),
                   (-0.162, 0.058), (-0.224, 0.046), (-0.286, 0.028), (-0.338, 0.008)], 0.020, mat="carbon", bevel=0.003)
    K.prof("butt", [(-0.335, 0.140), (-0.360, 0.136), (-0.372, 0.020), (-0.360, -0.030), (-0.335, -0.024), (-0.342, 0.060)], 0.044, mat="polymer", bevel=0.006, seg=3)
    K.prof("butt_plate", [(-0.372, 0.128), (-0.378, 0.126), (-0.384, 0.020), (-0.376, -0.026), (-0.366, -0.024), (-0.372, 0.020)], 0.046, mat="gold", bevel=0.001)

    # ---- barrel core seen through the gills: gold nerve, then per vertebra a gold coil and a cyan ring
    K.tube("nerve_core", 0.30, 0.86, 0.006, z=AX, mat="gold", segs=16)

    # ---- nine vertebrae: lower body, upper body (gill slit between), back-raked spine, black disc + glow rim
    for i in range(N):
        x0 = X0 + i * STEP
        x1 = x0 + L
        t = (x0 - 0.30) / 0.60
        w = 0.054 - 0.010 * t
        K.prof(f"vb{i}_lo", [(x0, AX - 0.0065), (x1, AX - 0.0065), (x1, zb(x1) + 0.008), (x1 - 0.008, zb(x1)), (x0 + 0.006, zb(x0)),
                             (x0, zb(x0) + 0.006)], w, mat="ceramic", bevel=0.005, seg=2)
        K.prof(f"vb{i}_hi", [(x0, AX + 0.005), (x1, AX + 0.010), (x1, zt(x1) - 0.008), (x1 - 0.008, zt(x1)), (x0, zt(x0))], w, mat="ceramic", bevel=0.005, seg=2)
        h = hf(x0)
        K.prof(f"vb{i}_spine", [(x0 + 0.008, zt(x0) - 0.006), (x0 + 0.042, zt(x0) - 0.006), (x0 + 0.042 - 0.8 * h, zt(x0) + h),
                                (x0 + 0.006 - 0.8 * h, zt(x0) + h)], 0.012, mat="ceramic", bevel=0.003)
        K.ring(f"vb{i}_coil", x0 + 0.016, 0.0105, 0.006, 0.006, z=AX, mat="gold")
        K.ring(f"vb{i}_glow", x0 + 0.036, 0.0095, 0.006, 0.012, z=AX, mat="glow_c", segs=24)
        K.ring(f"disc{i}", x0 - 0.003, 0.0225, 0.0062, 0.0058, z=AX, mat="titanium")
        K.ring(f"disc{i}_rim", x0 - 0.003, 0.0235, 0.0215, 0.0020, z=AX, mat="glow_c", segs=32)
    x_last = X0 + (N - 1) * STEP + L
    h0, h1 = hf(X0), hf(x_last)
    rod(K, "nerve_dorsal", (0.290, 0.0, zt(0.30) + 0.45 * h0), (x_last, 0.0, zt(x_last) + 0.45 * h1), 0.0034, "gold")

    # ---- muzzle head: chamfered ceramic nose, black disc, gold face, glow
    K.ring("disc_head", x_last + 0.003, 0.0215, 0.0062, 0.0058, z=AX, mat="titanium")
    K.lathe("muzzle", [(x_last + 0.006, 0.026), (x_last + 0.050, 0.026), (x_last + 0.072, 0.016)], z=AX, mat="ceramic", bevel=0.005)
    K.ring("muzzle_au", x_last + 0.072, 0.017, 0.008, 0.003, z=AX, mat="gold")
    K.tube("muzzle_glow", x_last + 0.070, x_last + 0.0745, 0.008, z=AX, mat="glow_c", segs=16)
    K.box("muzzle_band", x_last + 0.020, x_last + 0.028, AX - 0.027, AX + 0.027, 0.054, mat="gold", bevel=0.001)

    # ---- hologram projector: raked stalk on the skull, lens, projected plane
    K.prof("hud_stalk", [(-0.040, 0.160), (0.020, 0.164), (0.050, 0.196), (0.030, 0.200)], 0.014, mat="titanium", bevel=0.002)
    K.prof("hud_pod", [(0.026, 0.190), (0.080, 0.190), (0.092, 0.200), (0.080, 0.212), (0.034, 0.212), (0.026, 0.204)], 0.030, mat="ceramic", bevel=0.004)
    K.ring("hud_lens", 0.093, 0.009, 0.005, 0.005, z=0.201, mat="gold")
    K.holo("hud", 0.140, 0.226, 0.080, 0.050)
    for i, (x, z) in enumerate(((-0.100, 0.060), (0.000, 0.045), (0.280, 0.050), (0.280, 0.112))):
        K.cyl_y(f"bolt{i}", x, z, 0.0040, 0.064, mat="steel", bevel=0.0, n=12)
    bpy.context.view_layer.update()
