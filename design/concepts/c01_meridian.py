# -*- coding: utf-8 -*-
"""C01 MERIDIAN — the reference concept (also the worked example for the concept kit)."""
from axiom_kit import R

META = {
    "id": "C01",
    "name": "MERIDIAN",
    "tagline_ja": "開放式ツインレールの基準機。白い上殻・黒い骨格・金の導体を素直に重ねた王道シルエット",
    "tagline_en": "Open twin-rail reference design: white upper shell over a black frame with gold conductors",
    "silhouette": "long straight twin rail, low receiver, skeleton stock",
    "signature": ["open rail gap showing the gold conductor", "side viewing window over the ring core", "six white rail clamps"],
    "transform": "rail clamps slide apart and the upper shell lifts to vent; stows flat on the back",
    "vfx": "cyan conductor line goes white-hot at the flash, clamps stay red while cooling",
    "designer": "Claude (Industrial Design)",
}


def build(K):
    AX = 0.085  # height of the barrel axis

    # ---- receiver frame (black titanium) with an open bay for the viewing window
    K.prof("frame_rear", [(-0.13, 0.030), (0.02, 0.030), (0.02, 0.122), (-0.09, 0.122), (-0.13, 0.100)], 0.042, mat="titanium", bevel=0.004)
    K.prof("frame_front", [(0.16, 0.030), (0.27, 0.030), (0.30, 0.050), (0.30, 0.112), (0.26, 0.122), (0.16, 0.122)], 0.042, mat="titanium", bevel=0.004)
    K.box("frame_floor", 0.02, 0.16, 0.030, 0.050, 0.042, mat="titanium", bevel=0.002)
    K.box("frame_roof", 0.02, 0.16, 0.100, 0.122, 0.042, mat="titanium", bevel=0.002)

    # ---- decorative core seen through the window (fictional ornament)
    K.tube("core_spine", 0.022, 0.158, 0.010, z=0.075, mat="steel")
    K.tube("core_glow", 0.026, 0.154, 0.0125, z=0.075, mat="glow_c", segs=24)
    K.array_x(lambda i, x: K.ring(f"core_coil{i}", x, 0.020, 0.012, 0.012, z=0.075, mat="gold", bevel=0.0015), 0.040, 0.025, 5)
    K.box("glass", 0.02, 0.16, 0.050, 0.100, 0.0018, y=0.0218, mat="glass", bevel=0.0, mirror=True)
    K.box("win_frame_lo", 0.018, 0.162, 0.046, 0.052, 0.003, y=0.0235, mat="gold", bevel=0.001, mirror=True)
    K.box("win_frame_hi", 0.018, 0.162, 0.098, 0.104, 0.003, y=0.0235, mat="gold", bevel=0.001, mirror=True)

    # ---- white ceramic shell: raked top cover + cheek panels either side of the window
    K.prof("shell_top", [(-0.11, 0.108), (0.20, 0.108), (0.27, 0.120), (0.27, 0.146), (0.225, 0.158), (-0.05, 0.158), (-0.11, 0.138)],
           0.058, mat="ceramic", bevel=0.006, seg=3)
    K.prof("cheek_rear", [(-0.105, 0.046), (0.012, 0.046), (0.012, 0.104), (-0.075, 0.104), (-0.105, 0.086)], 0.007, y=0.0245, mat="ceramic", bevel=0.0025, mirror=True)
    K.prof("cheek_front", [(0.168, 0.046), (0.262, 0.046), (0.285, 0.062), (0.285, 0.104), (0.168, 0.104)], 0.007, y=0.0245, mat="ceramic", bevel=0.0025, mirror=True)
    for i, x in enumerate((-0.020, 0.090, 0.180)):  # panel split lines
        K.box(f"split{i}", x, x + 0.0022, 0.108, 0.1585, 0.0588, mat="titanium", bevel=0.0)
    K.box("line", -0.04, 0.20, 0.1325, 0.1350, 0.0594, mat="glow_c", bevel=0.0)
    K.box("display", -0.090, -0.040, 0.112, 0.132, 0.0012, y=0.0296, mat="glow_c", bevel=0.0)
    K.box("nameplate", 0.060, 0.130, 0.140, 0.150, 0.0010, y=0.0294, mat="gold", bevel=0.0)

    # ---- grip, trigger, guard
    K.prof("grip", [(-0.045, 0.032), (0.012, 0.032), (-0.004, -0.092), (-0.068, -0.092), (-0.078, -0.070)], 0.034, mat="polymer", bevel=0.008, seg=3)
    K.box("grip_cap", -0.072, -0.002, -0.099, -0.092, 0.036, mat="gold", bevel=0.002)
    K.prof("guard", [(0.012, 0.030), (0.105, 0.030), (0.105, 0.022), (0.098, -0.030), (0.085, -0.040), (0.020, -0.046),
                     (0.016, -0.038), (0.080, -0.033), (0.090, -0.026), (0.096, 0.022), (0.012, 0.022)], 0.010, mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.040, 0.022), (0.050, 0.022), (0.046, -0.008), (0.038, -0.016), (0.034, -0.012), (0.040, -0.004)], 0.006, mat="gold", bevel=0.001)

    # ---- AX-K01 magazine prop (display shows 5)
    K.prof("mag", [(0.118, 0.030), (0.172, 0.030), (0.182, -0.078), (0.128, -0.078)], 0.028, mat="gunmetal", bevel=0.004)
    K.box("mag_base", 0.125, 0.187, -0.086, -0.078, 0.031, mat="gold", bevel=0.002)
    for i in range(5):
        K.box(f"mag_pip{i}", 0.140 + i * 0.0010, 0.150 + i * 0.0010, -0.062 + i * 0.016, -0.052 + i * 0.016, 0.0292, mat="glow_a", bevel=0.0)

    # ---- skeleton stock
    K.prof("stock_beam", [(-0.09, 0.122), (-0.12, 0.130), (-0.34, 0.130), (-0.34, 0.106), (-0.13, 0.100)], 0.030, mat="ceramic", bevel=0.004)
    K.box("cheek_rest", -0.30, -0.16, 0.130, 0.142, 0.034, mat="carbon", bevel=0.004)
    K.prof("butt", [(-0.34, 0.138), (-0.372, 0.132), (-0.380, 0.000), (-0.360, -0.030), (-0.340, -0.022)], 0.040, mat="polymer", bevel=0.006, seg=3)
    K.prof("stock_strut", [(-0.345, -0.018), (-0.345, 0.004), (-0.125, 0.052), (-0.125, 0.032)], 0.016, mat="titanium", bevel=0.003)
    K.prof("stock_brace", [(-0.335, 0.106), (-0.323, 0.106), (-0.213, 0.036), (-0.225, 0.034)], 0.006, mat="gold", bevel=0.001)

    # ---- open twin rail with the gold conductor in the gap
    K.box("rail_top", 0.27, 0.84, 0.104, 0.124, 0.028, mat="titanium", bevel=0.003)
    K.box("rail_bot", 0.27, 0.84, 0.046, 0.066, 0.028, mat="titanium", bevel=0.003)
    K.box("rail_face_top", 0.30, 0.83, 0.098, 0.104, 0.022, mat="steel", bevel=0.001)
    K.box("rail_face_bot", 0.30, 0.83, 0.066, 0.072, 0.022, mat="steel", bevel=0.001)
    K.box("conductor", 0.29, 0.82, 0.078, 0.092, 0.008, mat="gold", bevel=0.0015)
    K.box("conductor_line", 0.29, 0.82, 0.0835, 0.0865, 0.011, mat="glow_c", bevel=0.0)

    def clamp(i, x):
        K.box(f"clamp{i}", x - 0.011, x + 0.011, 0.036, 0.134, 0.006, y=0.0175, mat="ceramic", bevel=0.002, mirror=True)
        K.box(f"clamp{i}_top", x - 0.011, x + 0.011, 0.124, 0.134, 0.041, mat="ceramic", bevel=0.002)
        K.box(f"clamp{i}_bot", x - 0.011, x + 0.011, 0.036, 0.046, 0.041, mat="ceramic", bevel=0.002)
        K.cyl_y(f"clamp{i}_pin", x, AX, 0.0045, 0.044, mat="gold", bevel=0.0, n=16)
    K.array_x(clamp, 0.335, 0.092, 6)
    K.prof("shroud", [(0.27, 0.124), (0.50, 0.124), (0.53, 0.134), (0.50, 0.146), (0.27, 0.146)], 0.034, mat="ceramic", bevel=0.004)

    # ---- heat fins under the front half, muzzle block
    K.box("fin_carrier", 0.59, 0.80, 0.040, 0.046, 0.024, mat="titanium", bevel=0.001)
    K.array_x(lambda i, x: K.box(f"fin{i}", x, x + 0.007, 0.012, 0.042, 0.030, mat="steel", bevel=0.001), 0.600, 0.022, 9)
    K.prof("muzzle", [(0.83, 0.040), (0.875, 0.040), (0.89, 0.055), (0.89, 0.115), (0.875, 0.130), (0.83, 0.130)], 0.040, mat="ceramic", bevel=0.005, seg=3)
    K.box("muzzle_face", 0.888, 0.894, 0.060, 0.110, 0.030, mat="gold", bevel=0.001)

    # ---- hologram scope: rail, projector pod, lens ring, projected plane
    K.box("scope_rail", -0.02, 0.19, 0.158, 0.166, 0.022, mat="titanium", bevel=0.002)
    K.prof("scope_pod", [(0.00, 0.166), (0.085, 0.166), (0.085, 0.186), (0.070, 0.196), (0.012, 0.196), (0.00, 0.186)], 0.030, mat="gunmetal", bevel=0.004)
    K.ring("scope_lens", 0.088, 0.011, 0.007, 0.006, z=0.181, mat="gold")
    K.prof("scope_arm", [(0.085, 0.168), (0.140, 0.168), (0.140, 0.174), (0.085, 0.178)], 0.012, mat="titanium", bevel=0.001)
    K.holo("hud", 0.137, 0.203, 0.070, 0.050)

    # ---- capacitor pair under the front of the receiver (industrial prototype flavour)
    K.tube("cap", 0.190, 0.275, 0.0125, z=0.014, y=0.0145, mat="steel", bevel=0.0015, mirror=True)
    K.tube("cap_end", 0.275, 0.283, 0.0100, z=0.014, y=0.0145, mat="gold", mirror=True)
    for i, (x, z) in enumerate(((-0.10, 0.060), (0.00, 0.040), (0.28, 0.040), (0.245, 0.112))):
        K.cyl_y(f"bolt{i}", x, z, 0.0040, 0.052, mat="steel", bevel=0.0, n=12)
