# -*- coding: utf-8 -*-
"""C12 HELIX — double-helix rails: a white and a gold ribbon spiral around a glowing glass core, drum receiver."""
from axiom_kit import R

META = {
    "id": "C12",
    "name": "HELIX",
    "tagline_ja": "光るガラスの芯を白と金の二重らせんが包む、12案で最も装飾的な一本。平らな面を持たない円筒の機体",
    "tagline_en": "A white and a gold ribbon twist around a glowing glass core; drum receiver, no flat barrel faces",
    "silhouette": "slim round barrel wrapped in a double helix, fat finned drum receiver, arched skeleton stock",
    "signature": ["white and gold ribbons twisting around a glowing glass core", "drum receiver with radial fins", "no flat barrel faces"],
    "transform": "the two drum shells part at the top seam and the ribbons unwind, widening their pitch",
    "vfx": "light spirals along the ribbons towards the muzzle, the glass core fades slowly to amber",
    "designer": "Claude Opus (Industrial Design)",
}

AX = 0.078          # barrel / drum axis height
X0, X1 = 0.282, 0.985   # helix run
DX, DA = 0.0125, 19.0   # station spacing (m) and phase advance per station (deg)


def build(K):
    # ---- drum receiver: rear cap, split ceramic shells (movable armour), display
    K.lathe("drum_rear", [(-0.072, 0.018), (-0.068, 0.031), (-0.060, 0.040), (0.060, 0.040)], z=AX, mat="ceramic_g", segs=48, bevel=0.002)
    for i, (a0, a1) in enumerate(((22.0, 88.0), (92.0, 158.0))):
        K.revolve(f"shell{i}", [(-0.052, 0.0415), (0.052, 0.0415), (0.052, 0.0475), (-0.052, 0.0475)], z=AX, a0=a0, a1=a1, segs=16, mat="ceramic")
    K.revolve("shell_seam", [(-0.050, 0.0400), (0.050, 0.0400), (0.050, 0.0440), (-0.050, 0.0440)], z=AX, a0=88.5, a1=91.5, segs=2, mat="gold")
    K.box("disp_bezel", -0.034, 0.034, AX - 0.016, AX + 0.010, 0.003, y=-0.0405, mat="silver", bevel=0.001)
    K.box("display", -0.030, 0.030, AX - 0.012, AX + 0.006, 0.0012, y=-0.0425, mat="glow_c", bevel=0.0)
    K.ring("drum_glowring", 0.057, 0.0412, 0.036, 0.002, z=AX, mat="glow_c", segs=48)

    # ---- drum viewing band: glass ring with a gold disc stack, rods and a white-hot core
    K.tube("drum_glass", 0.060, 0.160, 0.040, 0.0375, z=AX, mat="glass", segs=48)
    for i, x in enumerate((0.061, 0.159)):
        K.ring(f"band_ring{i}", x, 0.0425, 0.0372, 0.005, z=AX, mat="gold")
    K.tube("drum_core", 0.060, 0.160, 0.008, z=AX, mat="glow_w", segs=20)
    for i in range(5):
        x = 0.072 + 0.019 * i
        K.lathe(f"disc{i}", [(x - 0.003, 0.009), (x - 0.0015, 0.031), (x + 0.0015, 0.031), (x + 0.003, 0.009)], z=AX,
                mat="gold" if i % 2 == 0 else "silver", segs=32)
        if i < 4:
            K.ring(f"disc_halo{i}", x + 0.0095, 0.0215, 0.0195, 0.0015, z=AX, mat="glow_c", segs=32)
    for i, (dy, dz) in enumerate(((0.0, 0.025), (0.0217, -0.0125), (-0.0217, -0.0125))):
        K.tube(f"rod{i}", 0.062, 0.158, 0.0022, z=AX + dz, y=dy, mat="gold", segs=12)

    # ---- drum front: seven radial ring fins and a 45 deg nose cone
    K.lathe("drum_front", [(0.160, 0.038), (0.262, 0.038)], z=AX, mat="titanium", segs=48)
    K.array_x(lambda i, x: K.ring(f"fin{i}", x, 0.047, 0.0370, 0.004, z=AX, mat="titanium", bevel=0.0008), 0.170, 0.0150, 7)
    K.lathe("nose", [(0.262, 0.040), (0.280, 0.022), (0.290, 0.020)], z=AX, mat="ceramic", segs=48, bevel=0.0)

    # ---- barrel: glass core tube, glowing filament and gold coils inside
    K.tube("core_glass", 0.270, 0.995, 0.016, 0.0140, z=AX, mat="glass", segs=32)
    K.tube("core_glow", 0.285, 0.990, 0.0055, z=AX, mat="glow_c", segs=16)
    K.array_x(lambda i, x: K.ring(f"coil{i}", x, 0.0125, 0.0070, 0.004, z=AX, mat="gold", segs=24), 0.340, 0.1200, 6)

    # ---- the double helix: two ribbons 180 deg apart (white ceramic + gold), built from short partial rings
    n = int((X1 - X0) / DX)
    for i in range(n):
        x = X0 + i * DX
        ph = 90.0 + DA * i
        # white ribbon: wide and proud; gold ribbon: narrower and sunk 1.5 mm (two readable layers)
        K.revolve(f"rib_w{i}", [(x, 0.0245), (x + DX + 0.005, 0.0245), (x + DX + 0.005, 0.0325), (x, 0.0325)],
                  z=AX, a0=ph, a1=ph + DA + 14.0, segs=4, mat="ceramic")
        K.revolve(f"rib_g{i}", [(x, 0.0255), (x + DX + 0.001, 0.0255), (x + DX + 0.001, 0.0305), (x, 0.0305)],
                  z=AX, a0=ph + 180.0, a1=ph + 180.0 + DA + 6.0, segs=4, mat="gold")

    # ---- five collars tie ribbons to the core (rhythm), each with a spoke disc and a cyan line
    for i in range(5):
        x = 0.400 + 0.120 * i
        K.ring(f"collar{i}", x, 0.0390, 0.0320, 0.010, z=AX, mat="gunmetal", bevel=0.001)
        K.ring(f"collar_line{i}", x, 0.0394, 0.0380, 0.0016, z=AX, mat="glow_c", segs=40)
        K.ring(f"spoke{i}", x, 0.0330, 0.0158, 0.004, z=AX, mat="titanium")

    # ---- muzzle: ceramic crown with 45 deg chamfer, gold ring and bore glow
    K.ring("muzzle_root", 0.986, 0.036, 0.0158, 0.004, z=AX, mat="gold")
    K.lathe("muzzle", [(0.988, 0.036), (1.000, 0.042), (1.022, 0.042), (1.040, 0.024)], z=AX, mat="ceramic", segs=48, bevel=0.0)
    K.ring("crown", 1.041, 0.024, 0.012, 0.003, z=AX, mat="gold")
    K.lathe("bore", [(1.032, 0.012), (1.042, 0.012)], z=AX, mat="glow_c", segs=24)

    # ---- lower cradle frame (black titanium) joins drum, grip and magazine
    K.prof("cradle", [(-0.075, 0.020), (0.165, 0.020), (0.215, 0.050), (0.215, 0.062), (-0.060, 0.062), (-0.075, 0.048)], 0.036,
           mat="titanium", bevel=0.003)
    K.box("cradle_line", -0.060, 0.170, 0.0300, 0.0312, 0.0010, y=0.0185, mat="glow_c", bevel=0.0, mirror=True)
    for i, x in enumerate((-0.050, 0.190)):
        K.cyl_y(f"bolt{i}", x, 0.040, 0.0040, 0.040, mat="steel", bevel=0.0, n=12)

    # ---- grip (12 deg rake, rounded heel), guard, trigger
    K.prof("grip", [(-0.046, 0.022), (0.012, 0.022), (-0.012, -0.090), (-0.030, -0.098), (-0.064, -0.098), (-0.074, -0.088)],
           0.034, mat="polymer", bevel=0.008, seg=3)
    K.box("grip_cap", -0.070, -0.016, -0.104, -0.097, 0.030, mat="gold", bevel=0.002)
    K.prof("guard", [(0.012, 0.022), (0.100, 0.022), (0.096, -0.028), (0.084, -0.042), (0.020, -0.046),
                     (0.014, -0.038), (0.078, -0.034), (0.087, -0.024), (0.090, 0.022)], 0.010, mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.040, 0.020), (0.050, 0.020), (0.045, -0.008), (0.037, -0.016), (0.033, -0.012), (0.039, -0.004)], 0.006, mat="gold", bevel=0.001)

    # ---- AX-K01 magazine prop (display shows 5)
    K.prof("mag", [(0.108, 0.022), (0.152, 0.022), (0.156, -0.076), (0.114, -0.076)], 0.026, mat="gunmetal", bevel=0.004)
    K.box("mag_base", 0.108, 0.160, -0.084, -0.076, 0.029, mat="gold", bevel=0.002)
    for i in range(5):
        K.box(f"mag_pip{i}", 0.124, 0.144, -0.064 + i * 0.016, -0.055 + i * 0.016, 0.0272, mat="glow_a", bevel=0.0)

    # ---- arched skeleton stock: ceramic spar, curved titanium strut, polymer butt
    K.prof("spar", [(-0.050, 0.112), (-0.050, 0.062), (-0.070, 0.068), (-0.120, 0.082), (-0.180, 0.088), (-0.240, 0.086), (-0.300, 0.080),
                    (-0.312, 0.104), (-0.300, 0.116), (-0.100, 0.116)], 0.032, mat="ceramic", bevel=0.006, seg=3)
    K.prof("strut", [(-0.300, -0.016), (-0.250, -0.004), (-0.200, 0.018), (-0.155, 0.048), (-0.112, 0.083),
                     (-0.130, 0.084), (-0.168, 0.058), (-0.210, 0.031), (-0.255, 0.010), (-0.300, -0.002)], 0.018, mat="titanium", bevel=0.003)
    K.prof("butt", [(-0.300, 0.124), (-0.318, 0.122), (-0.328, 0.108), (-0.328, -0.004), (-0.318, -0.018), (-0.300, -0.020)],
           0.040, mat="polymer", bevel=0.006, seg=3)
    K.box("cheek", -0.270, -0.110, 0.116, 0.124, 0.028, mat="carbon", bevel=0.003)
    K.prof("spar_inlay", [(-0.075, 0.094), (-0.280, 0.094), (-0.286, 0.100), (-0.080, 0.100)], 0.0012, y=0.0163, mat="gold", bevel=0.0, mirror=True)
    K.box("spar_line", -0.270, -0.090, 0.1055, 0.1067, 0.0010, y=0.0163, mat="glow_c", bevel=0.0, mirror=True)

    # ---- hologram projector riding on the drum shells
    K.prof("holo_pod", [(-0.030, 0.124), (0.040, 0.124), (0.040, 0.140), (0.028, 0.148), (-0.018, 0.148), (-0.030, 0.138)], 0.026,
           mat="gunmetal", bevel=0.004)
    K.ring("holo_lens", 0.042, 0.009, 0.005, 0.005, z=0.136, mat="gold")
    K.prof("holo_arm", [(0.040, 0.126), (0.095, 0.126), (0.095, 0.132), (0.040, 0.134)], 0.010, mat="titanium", bevel=0.001)
    K.holo("hud", 0.093, 0.160, 0.066, 0.046)
