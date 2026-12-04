# -*- coding: utf-8 -*-
"""S01 ZEPHYR — reference concept of round 2 (STREAMLINE) and the worked example for kit v2.

Everything that flows is a Spine: the hull, the two rails, the grip, the stock strut, the scope pod.
Panels, seams and light lines are K.skin patches on those spines, so they follow the surface.
Decorative, non-functional prop: the parts inside the window and between the rails are ornaments.
"""
from axiom_kit import Spine

META = {
    "id": "S01",
    "name": "ZEPHYR",
    "tagline_ja": "流線形の基準機。一本の背筋が銃床から銃口まで通り、後ろ半分は白い涙滴形の船体、前半分は隙間の開いた上下二本のレール",
    "tagline_en": "Streamlined reference: one unbroken top line, a white teardrop hull, and two open rails for the front half",
    "silhouette": "long and low; straight top line; teardrop hull tapering into twin rails with a see-through gap; open thumbhole stock",
    "signature": ["see-through rail gap with six raked bridges", "white shell cut by 30-degree raked seams", "side window over a gold coil core"],
    "transform": "the three white rail fairings slide forward and lift, the bridges fan open; stows flat on the back",
    "vfx": "cyan flow lines run along the waterline; the rail gap goes white-hot at the flash; bridges cool from vermilion to dark copper",
    "real_cues": ["thumbhole precision-rifle stocks (straight comb, open hand hole)", "smooth one-piece polymer shells of bullpup rifles",
                  "frame members above and below the barrel on some 1980s precision rifles"],
    "designer": "Claude (Industrial Design)",
}

AX = 0.085      # centre of the rail gap
TOP = 0.128     # the top line


def build(K):
    # ------------------------------------------------------------------ hull (black titanium body under the white shell)
    hull = Spine([
        (-0.365, 0.098, 0.030, 0.030, 0.016, 3.0, 3.0),
        (-0.300, 0.098, 0.030, 0.028, 0.019, 3.0, 3.0),
        (-0.160, 0.094, 0.034, 0.034, 0.022, 2.8, 2.8),
        (-0.060, 0.086, 0.042, 0.050, 0.027, 2.6, 2.6),
        (0.060, 0.083, 0.045, 0.055, 0.030, 2.6, 2.4),
        (0.200, 0.084, 0.044, 0.050, 0.029, 2.6, 2.4),
        (0.290, 0.084, 0.044, 0.047, 0.026, 2.8, 2.6),
        (0.380, 0.084, 0.044, 0.044, 0.020, 3.2, 3.2),
    ])
    WX0, WX1 = 0.030, 0.180                       # window bay
    K.skin("hull_rear", hull, "titanium", x1=WX0)
    K.skin("hull_front", hull, "titanium", x0=WX1)
    K.skin("bay_roof", hull, "titanium", x0=WX0, x1=WX1, a0=-42, a1=42, off=-0.003, thick=0.003)
    K.skin("bay_floor", hull, "titanium", x0=WX0, x1=WX1, a0=112, a1=248, off=-0.003, thick=0.003)

    # decorative core seen through the window
    K.tube("core_spine", WX0, WX1, 0.008, z=AX, mat="steel")
    K.tube("core_glow", WX0 + 0.004, WX1 - 0.004, 0.0105, z=AX, mat="glow_c", segs=24)
    K.array_x(lambda i, x: K.ring(f"core_coil{i}", x, 0.021, 0.012, 0.013, z=AX, mat="gold", bevel=0.0015), 0.049, 0.028, 5)
    K.skin("glass", hull, "glass", x0=WX0 + 0.001, x1=WX1 - 0.001, a0=42, a1=112, off=-0.0012, thick=0.0012, mirror=True, bevel=0.0)
    K.skin("win_trim_hi", hull, "gold", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=39, a1=43, off=0.0002, thick=0.0012, mirror=True)
    K.skin("win_trim_lo", hull, "gold", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=111, a1=115, off=0.0002, thick=0.0012, mirror=True)

    # ------------------------------------------------------------------ white ceramic shell: three panels, 30-degree raked seams
    S = 0.60                                       # rake of the seams
    K.skin("shell_stock", hull, "ceramic", x0=-0.362, x1=-0.070, a0=-112, a1=112, off=0.0004, thick=0.0028, skew1=S)
    K.skin("shell_roof", hull, "ceramic", x0=-0.064, x1=0.214, a0=-39, a1=39, off=0.0004, thick=0.0028, skew0=S, skew1=S)
    K.skin("shell_cheek_r", hull, "ceramic", x0=-0.064, x1=WX0 - 0.006, a0=43, a1=112, off=0.0004, thick=0.0028, skew0=S, mirror=True)
    K.skin("shell_cheek_f", hull, "ceramic", x0=WX1 + 0.006, x1=0.214, a0=43, a1=112, off=0.0004, thick=0.0028, skew1=S, mirror=True)
    K.skin("shell_nose", hull, "ceramic", x0=0.220, x1=0.376, a0=-112, a1=112, off=0.0004, thick=0.0028, skew0=S, skew1=-0.9)
    # flow lines and marks
    K.skin("waterline", hull, "glow_c", x0=-0.300, x1=0.366, a0=114.5, a1=117.0, off=0.0006, thick=0.0006, mirror=True)
    K.skin("display", hull, "glow_c", x0=-0.215, x1=-0.150, a0=68, a1=98, off=0.0034, mirror=True)
    K.skin("nameplate", hull, "gold", x0=0.236, x1=0.312, a0=84, a1=96, off=0.0034, mirror=True)
    K.skin("belly_keel", hull, "gunmetal", x0=-0.040, x1=0.330, a0=150, a1=210, off=0.0004, thick=0.0020)

    # ------------------------------------------------------------------ twin rails (the top line tapers gently to the muzzle)
    rail_u = Spine([(0.320, 0.116, 0.012, 0.012, 0.0145, 4.0, 4.0), (0.600, 0.1155, 0.0115, 0.0115, 0.0135, 4.0, 4.0),
                    (0.962, 0.1130, 0.0090, 0.0090, 0.0110, 4.0, 4.0)])
    rail_l = Spine([(0.320, 0.054, 0.012, 0.012, 0.0145, 4.0, 4.0), (0.600, 0.0545, 0.0115, 0.0115, 0.0135, 4.0, 4.0),
                    (0.918, 0.0570, 0.0090, 0.0090, 0.0110, 4.0, 4.0)])
    K.skin("rail_upper", rail_u, "titanium", skew1=2.0)
    K.skin("rail_lower", rail_l, "titanium", skew1=-2.0)
    for nm, sp, a_in in (("u", rail_u, 180), ("l", rail_l, 0)):   # gold conductor on the inner faces, light on the flanks
        K.skin(f"conductor_{nm}", sp, "gold", x0=0.392, x1=0.900, a0=a_in - 38, a1=a_in + 38, off=0.0002, thick=0.0012)
        K.skin(f"rail_line_{nm}", sp, "glow_c", x0=0.400, x1=0.890, a0=86, a1=94, off=0.0005, mirror=True)
    # white fairings on the upper rail: the movable armour, three raked segments
    for i, (xa, xb) in enumerate(((0.386, 0.530), (0.536, 0.670), (0.676, 0.790))):
        K.skin(f"fairing{i}", rail_u, "ceramic", x0=xa, x1=xb, a0=-78, a1=78, off=0.0004, thick=0.0024, skew0=-0.9, skew1=-0.9)
    K.skin("fairing_low", rail_l, "ceramic_g", x0=0.386, x1=0.610, a0=102, a1=258, off=0.0004, thick=0.0022, skew0=0.9, skew1=0.9)

    # six raked bridges in the gap (ornament) + emitter at the root + tips
    def bridge(i, x):
        K.prof(f"bridge{i}", [(x, 0.0665), (x + 0.013, 0.0665), (x + 0.035, 0.1040), (x + 0.022, 0.1040)], 0.013,
               mat="silver" if i % 2 == 0 else "steel", bevel=0.0015)
        K.cyl_y(f"bridge{i}_pin", x + 0.0175, AX, 0.0032, 0.017, mat="gold", bevel=0.0, n=14)
    K.array_x(bridge, 0.432, 0.078, 6)
    K.lathe("emitter", [(0.364, 0.0150), (0.388, 0.0115), (0.412, 0.0045)], z=AX, mat="gold", segs=32)
    K.sphere("emitter_core", 0.415, AX, 0.0052, mat="glow_w")
    K.prof("yoke", [(0.356, 0.066), (0.386, 0.066), (0.370, 0.085), (0.386, 0.104), (0.356, 0.104)], 0.030, mat="gunmetal", bevel=0.002)
    K.box("tip_u", 0.926, 0.946, 0.1045, 0.1075, 0.014, mat="gold", bevel=0.0008)
    K.box("tip_l", 0.885, 0.905, 0.0630, 0.0660, 0.014, mat="gold", bevel=0.0008)

    # ------------------------------------------------------------------ fore-end under the rail root (support-hand area)
    fore = Spine([(0.180, 0.030, 0.004, 0.004, 0.008), (0.230, 0.027, 0.012, 0.012, 0.016, 3.0, 3.0),
                  (0.400, 0.028, 0.013, 0.012, 0.0165, 3.0, 3.0), (0.520, 0.036, 0.006, 0.005, 0.010)])
    K.skin("fore_end", fore, "carbon")
    K.array_x(lambda i, x: K.skin(f"gill{i}", fore, "steel", x0=x, x1=x + 0.006, a0=60, a1=120, off=0.0004, thick=0.0012,
                                  skew0=0.6, skew1=0.6, mirror=True), 0.270, 0.020, 7)
    K.prof("fore_pylon", [(0.280, 0.036), (0.380, 0.036), (0.372, 0.046), (0.292, 0.046)], 0.012, mat="titanium", bevel=0.0015)

    # ------------------------------------------------------------------ grip, trigger, guard
    grip = Spine([(-0.012, 0.038, 0.018, 0.020, 0.0150, 3.2, 3.2), (-0.026, -0.010, 0.016, 0.019, 0.0155, 3.2, 3.2),
                  (-0.044, -0.060, 0.016, 0.020, 0.0160, 3.2, 3.2), (-0.054, -0.090, 0.015, 0.019, 0.0150, 3.2, 3.2)])
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "gold", u0=0.93, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.031), (0.104, 0.031), (0.100, -0.020), (0.086, -0.036), (0.014, -0.040),
                     (0.012, -0.033), (0.080, -0.029), (0.092, -0.017), (0.095, 0.024), (0.006, 0.024)], 0.009, mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.038, 0.024), (0.048, 0.024), (0.044, -0.006), (0.036, -0.014), (0.032, -0.010), (0.038, -0.002)], 0.006, mat="gold", bevel=0.001)

    # ------------------------------------------------------------------ AX-K01 magazine prop (shows 5)
    mag = Spine([(0.146, 0.034, 0.026, 0.026, 0.0125, 4.5, 4.5), (0.156, -0.066, 0.025, 0.025, 0.0125, 4.5, 4.5)])
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "gold", u0=0.92, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        K.box(f"mag_pip{i}", 0.146 + i * 0.0016, 0.156 + i * 0.0016, -0.052 + i * 0.015, -0.043 + i * 0.015, 0.0012, y=0.0128,
              mat="glow_a", bevel=0.0, mirror=True)

    # ------------------------------------------------------------------ open thumbhole stock: comb = hull, lower strut, butt pad
    strut = Spine([(-0.070, -0.012, 0.008, 0.008, 0.010, 3.0, 3.0), (-0.200, -0.004, 0.009, 0.009, 0.011, 3.0, 3.0),
                   (-0.362, 0.012, 0.012, 0.012, 0.013, 3.0, 3.0)])
    K.skin("stock_strut", strut, "titanium")
    K.skin("strut_shell", strut, "ceramic", u0=0.18, u1=0.92, a0=-100, a1=100, off=0.0004, thick=0.0022, skew0=0.6, skew1=0.6)
    K.prof("butt", [(-0.360, 0.130), (-0.386, 0.122), (-0.392, 0.010), (-0.380, -0.006), (-0.360, -0.002)], 0.036, mat="polymer", bevel=0.007, seg=3)
    K.prof("grip_web", [(-0.050, 0.036), (-0.024, 0.036), (-0.052, -0.004), (-0.074, -0.004)], 0.016, mat="titanium", bevel=0.003)
    K.rod("stock_stay", (-0.330, 0.0, 0.068), (-0.230, 0.0, 0.004), 0.0030, mat="gold")
    K.skin("cheek_pad", hull, "carbon", x0=-0.300, x1=-0.130, a0=-34, a1=34, off=0.0034, thick=0.0030, skew0=S, skew1=-S)

    # ------------------------------------------------------------------ low scope pod and hologram
    pod = Spine([(-0.010, 0.1300, 0.002, 0.002, 0.004), (0.030, 0.1400, 0.011, 0.010, 0.0135, 3.0, 3.0),
                 (0.100, 0.1420, 0.012, 0.010, 0.0145, 3.0, 3.0), (0.140, 0.1410, 0.010, 0.009, 0.0125, 3.0, 3.0)])
    K.skin("scope_pod", pod, "gunmetal")
    K.ring("scope_lens", 0.141, 0.0095, 0.0060, 0.005, z=0.1415, mat="gold")
    K.rod("hud_arm", (0.140, 0.0, 0.134), (0.196, 0.0, 0.140), 0.0022, mat="titanium")
    K.holo("hud", 0.198, 0.172, 0.070, 0.050)
