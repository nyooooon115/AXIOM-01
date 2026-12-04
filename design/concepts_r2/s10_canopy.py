# -*- coding: utf-8 -*-
"""S10 CANOPY — round 2 (STREAMLINE). Fighter canopy.

A low white hull whose top line carries one smooth bubble: a 260 mm teardrop glass canopy sitting ON the hull
over a top opening, with the decorative gold coil core under it (seen from above and, above the hull line,
from the sides). The HUD projects from the canopy's front frame. The front 40 % is two open rails; the upper
one wears a single full-length white fairing. Decorative, non-functional prop.
"""
from axiom_kit import Spine

META = {
    "id": "S10",
    "name": "CANOPY",
    "tagline_ja": "低い白い胴体の背中に戦闘機の風防のような涙滴形のガラスが載り、その下の金色のコイルが上からも横からも見え、風防の前枠からホログラムが浮かぶ形です",
    "tagline_en": "A low white hull with a fighter-style teardrop glass canopy on its back; the gold coil core shows through it and the HUD rises from the canopy's front frame",
    "silhouette": "long and low; the top line rises into one smooth glass bubble over the middle and runs on into the white upper rail; open twin rails for the front 40 %; open thumbhole stock",
    "signature": ["260 mm teardrop glass canopy on top over a gold coil core", "HUD rising from the canopy's front frame",
                  "one full-length white fairing over the upper rail"],
    "transform": "the two white cheek panels beside the canopy slide back along their 30-degree seams and the canopy lifts 12 mm on its frame; the rail fairing slides forward",
    "vfx": "the coil core under the canopy breathes cyan; cyan flow lines along the waterline and the lower rail; the rail gap goes white-hot at the flash and cools vermilion to dark copper",
    "real_cues": ["optics faired into the shell (integrated sight housings of bullpup rifles)", "fighter bubble canopies",
                  "thumbhole precision-rifle stocks"],
    "designer": "Claude Opus (Industrial Design)",
}

S = 0.60
AXZ = 0.090        # coil core axis


def build(K):
    # ------------------------------------------------------------------ low hull
    hull = Spine([
        (-0.385, 0.082, 0.024, 0.030, 0.017, 3.0, 3.0),
        (-0.300, 0.082, 0.023, 0.028, 0.020, 3.0, 3.0),
        (-0.150, 0.080, 0.023, 0.030, 0.025, 2.8, 2.8),
        (0.040, 0.078, 0.024, 0.034, 0.031, 2.6, 2.6),
        (0.180, 0.078, 0.023, 0.032, 0.030, 2.6, 2.6),
        (0.300, 0.079, 0.021, 0.026, 0.024, 2.8, 2.8),
        (0.400, 0.080, 0.020, 0.022, 0.019, 3.0, 3.0),
        (0.432, 0.080, 0.019, 0.021, 0.016, 3.2, 3.2),
    ])
    BX0, BX1 = 0.015, 0.185                        # top opening under the canopy (the glass is wider and longer)
    OA = 50                                        # opening half-angle
    K.skin("hull_rear", hull, "titanium", x1=BX0)
    K.skin("hull_front", hull, "titanium", x0=BX1, skew1=0.9)
    K.skin("bay_tub", hull, "titanium", x0=BX0, x1=BX1, a0=OA, a1=360 - OA, off=-0.003, thick=0.003)

    # decorative core in the bay: coil stack rises above the hull line, under the glass
    K.tube("core_spine", BX0 - 0.006, BX1 + 0.006, 0.0060, z=AXZ, mat="steel")
    K.tube("core_glow", BX0 + 0.004, BX1 - 0.004, 0.0085, z=AXZ, mat="glow_c", segs=24)
    K.array_x(lambda i, x: K.ring(f"core_coil{i}", x, 0.0175 if i % 3 else 0.0195, 0.0095, 0.009, z=AXZ, mat="gold",
                                  bevel=0.0010), 0.025, 0.0225, 7)
    K.prof("core_cradle", [(BX0 + 0.004, 0.062), (BX1 - 0.004, 0.062), (BX1 - 0.016, 0.080), (BX0 + 0.016, 0.080)],
           0.010, mat="gunmetal", bevel=0.0015)

    # the canopy: its own teardrop spine, blunt front (windscreen), long tail; wider than the opening so its
    # teardrop outline (not the opening) is what the top view shows. Its widest line sits on the hull flank.
    can = Spine([
        (-0.062, 0.0960, 0.001, 0.001, 0.003, 2.2, 2.2),
        (-0.005, 0.0940, 0.016, 0.010, 0.022, 2.2, 2.2),
        (0.060, 0.0930, 0.031, 0.012, 0.0285, 2.2, 2.2),
        (0.135, 0.0930, 0.036, 0.012, 0.0300, 2.2, 2.2),
        (0.188, 0.0930, 0.028, 0.012, 0.0265, 2.2, 2.2),
        (0.216, 0.0930, 0.006, 0.006, 0.0100, 2.2, 2.2),
    ])
    K.skin("canopy", can, "glass", bevel=0.0)
    K.skin("canopy_bow", can, "titanium", x0=0.190, x1=0.197, a0=-96, a1=96, off=0.0004, thick=0.0018, skew0=-S, skew1=-S)
    K.skin("canopy_bow_gold", can, "gold", x0=0.197, x1=0.200, a0=-92, a1=92, off=0.0004, thick=0.0008, skew0=-S, skew1=-S)
    K.skin("sill", hull, "titanium", x0=BX0 - 0.004, x1=BX1 + 0.004, a0=OA - 4, a1=OA + 3, off=0.0004, thick=0.0020, mirror=True)
    K.skin("sill_gold", hull, "gold", x0=BX0 + 0.004, x1=BX1 - 0.004, a0=OA - 5.5, a1=OA - 3.5, off=0.0005, thick=0.0010, mirror=True)

    # ------------------------------------------------------------------ white shell + movable cheek armour
    K.skin("shell_stock", hull, "ceramic", x0=-0.382, x1=0.006, a0=-118, a1=118, off=0.0004, thick=0.0028, skew1=-S)
    K.skin("cheek_a", hull, "ceramic", x0=0.012, x1=0.095, a0=63, a1=118, off=0.0004, thick=0.0028, skew0=-S, skew1=S, mirror=True)
    K.skin("cheek_b", hull, "ceramic", x0=0.101, x1=0.212, a0=63, a1=118, off=0.0004, thick=0.0028, skew0=S, skew1=S, mirror=True)
    # canopy base rim: traces the teardrop outline in the top view
    K.skin("canopy_rim", can, "titanium", u0=0.02, u1=0.97, a0=82, a1=92, off=0.0002, thick=0.0014, mirror=True)
    K.skin("canopy_rim_gold", can, "gold", u0=0.05, u1=0.93, a0=78.5, a1=81, off=0.0003, thick=0.0008, mirror=True)
    K.skin("shell_nose", hull, "ceramic", x0=0.218, x1=0.426, a0=-118, a1=118, off=0.0004, thick=0.0028, skew0=S, skew1=0.9)
    K.skin("cheek_pad", hull, "carbon", x0=-0.300, x1=-0.140, a0=-30, a1=30, off=0.0034, thick=0.0028, skew0=S, skew1=-S)
    K.skin("belly_keel", hull, "gunmetal", x0=-0.030, x1=0.420, a0=150, a1=210, off=0.0004, thick=0.0020)
    K.skin("waterline", hull, "glow_c", x0=-0.300, x1=0.418, a0=120, a1=122.5, off=0.0006, thick=0.0006, mirror=True)
    K.skin("display_frame", hull, "titanium", x0=-0.244, x1=-0.160, a0=66, a1=106, off=0.0030, thick=0.0004, skew0=S, skew1=S, mirror=True)
    K.skin("display", hull, "glow_c", x0=-0.239, x1=-0.165, a0=70, a1=102, off=0.0036, skew0=S, skew1=S, mirror=True)
    K.skin("nameplate", hull, "gold", x0=0.270, x1=0.330, a0=88, a1=96, off=0.0034, mirror=True)

    # ------------------------------------------------------------------ twin rails (front 40 %), seven raked bridges
    ru = Spine([(0.380, 0.0910, 0.0080, 0.0080, 0.0115, 4.0, 4.0), (0.650, 0.0905, 0.0078, 0.0078, 0.0110, 4.0, 4.0),
                (0.950, 0.0895, 0.0070, 0.0070, 0.0095, 4.0, 4.0)])
    rl = Spine([(0.380, 0.0555, 0.0075, 0.0075, 0.0110, 4.0, 4.0), (0.650, 0.0560, 0.0070, 0.0070, 0.0100, 4.0, 4.0),
                (0.905, 0.0575, 0.0065, 0.0065, 0.0090, 4.0, 4.0)])
    K.skin("rail_upper", ru, "titanium", skew1=2.0)
    K.skin("rail_lower", rl, "titanium", skew1=2.0)
    K.skin("rail_fairing", ru, "ceramic", x0=0.430, x1=0.920, a0=-112, a1=112, off=0.0004, thick=0.0024, skew0=S, skew1=1.2)
    K.skin("cond_u", ru, "gold", x0=0.440, x1=0.925, a0=145, a1=215, off=0.0002, thick=0.0010)
    K.skin("cond_l", rl, "gold", x0=0.440, x1=0.880, a0=-35, a1=35, off=0.0002, thick=0.0010)
    K.skin("rail_line_l", rl, "glow_c", x0=0.440, x1=0.880, a0=86, a1=94, off=0.0005, mirror=True)
    K.skin("fairing_line", ru, "glow_c", x0=0.460, x1=0.900, a0=111, a1=113, off=0.0030, thick=0.0005, mirror=True)

    def bridge(i, x):
        K.prof(f"bridge{i}", [(x, 0.0620), (x + 0.010, 0.0620), (x + 0.0225, 0.0840), (x + 0.0125, 0.0840)], 0.012,
               mat="silver" if i % 2 == 0 else "steel", bevel=0.0012)
    K.array_x(bridge, 0.462, 0.064, 7)
    K.sphere("emitter_core", 0.438, 0.073, 0.0050, mat="glow_w")
    K.lathe("emitter", [(0.420, 0.0105), (0.436, 0.0080), (0.448, 0.0030)], z=0.073, mat="gold", segs=28)
    K.prof("tip_u", [(0.928, 0.0835), (0.938, 0.0835), (0.954, 0.0990), (0.944, 0.0990)], 0.019, mat="gold", bevel=0.0008)
    K.prof("tip_l", [(0.884, 0.0500), (0.893, 0.0500), (0.906, 0.0630), (0.897, 0.0630)], 0.017, mat="gold", bevel=0.0008)

    # ------------------------------------------------------------------ fore-end (support hand)
    fore = Spine([(0.210, 0.044, 0.004, 0.004, 0.008), (0.260, 0.040, 0.011, 0.011, 0.0155, 3.0, 3.0),
                  (0.420, 0.042, 0.011, 0.010, 0.0155, 3.0, 3.0), (0.520, 0.048, 0.005, 0.004, 0.009)])
    K.skin("fore_end", fore, "carbon")
    K.array_x(lambda i, x: K.skin(f"gill{i}", fore, "steel", x0=x, x1=x + 0.006, a0=60, a1=120, off=0.0004, thick=0.0012,
                                  skew0=S, skew1=S, mirror=True), 0.290, 0.022, 5)

    # ------------------------------------------------------------------ grip, guard, trigger
    grip = Spine([(-0.012, 0.050, 0.018, 0.020, 0.0150, 3.2, 3.2), (-0.026, 0.000, 0.016, 0.019, 0.0155, 3.2, 3.2),
                  (-0.044, -0.052, 0.016, 0.020, 0.0160, 3.2, 3.2), (-0.054, -0.084, 0.015, 0.019, 0.0150, 3.2, 3.2)])
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "gold", u0=0.93, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.047), (0.104, 0.047), (0.100, -0.008), (0.086, -0.024), (0.014, -0.028),
                     (0.012, -0.021), (0.080, -0.017), (0.092, -0.005), (0.095, 0.040), (0.006, 0.040)], 0.009, mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.038, 0.040), (0.048, 0.040), (0.044, 0.006), (0.036, -0.002), (0.032, 0.002), (0.038, 0.010)], 0.006, mat="gold", bevel=0.001)

    # AX-K01 magazine prop (5 light pips)
    mag = Spine([(0.142, 0.050, 0.025, 0.025, 0.0125, 4.5, 4.5), (0.152, -0.052, 0.024, 0.024, 0.0125, 4.5, 4.5)])
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "gold", u0=0.92, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        K.box(f"mag_pip{i}", 0.143 + i * 0.0016, 0.152 + i * 0.0016, -0.038 + i * 0.015, -0.029 + i * 0.015, 0.0012, y=0.0128,
              mat="glow_a", bevel=0.0, mirror=True)

    # ------------------------------------------------------------------ open thumbhole stock
    strut = Spine([(-0.070, 0.004, 0.008, 0.008, 0.010, 3.0, 3.0), (-0.200, 0.008, 0.009, 0.009, 0.011, 3.0, 3.0),
                   (-0.362, 0.020, 0.012, 0.012, 0.013, 3.0, 3.0)])
    K.skin("stock_strut", strut, "titanium")
    K.skin("strut_shell", strut, "ceramic", u0=0.18, u1=0.92, a0=-100, a1=100, off=0.0004, thick=0.0022, skew0=S, skew1=S)
    K.prof("grip_web", [(-0.050, 0.050), (-0.024, 0.050), (-0.052, 0.010), (-0.074, 0.010)], 0.016, mat="titanium", bevel=0.003)
    K.prof("butt", [(-0.360, 0.108), (-0.386, 0.102), (-0.392, 0.018), (-0.380, 0.002), (-0.360, 0.006)], 0.036,
           mat="polymer", bevel=0.007, seg=3)
    K.rod("stock_stay", (-0.330, 0.0, 0.060), (-0.240, 0.0, 0.016), 0.0028, mat="gold")

    # ------------------------------------------------------------------ HUD from the canopy's front frame
    K.rod("hud_arm_l", (0.196, -0.010, 0.112), (0.232, -0.012, 0.128), 0.0016, mat="titanium")
    K.rod("hud_arm_r", (0.196, 0.010, 0.112), (0.232, 0.012, 0.128), 0.0016, mat="titanium")
    K.box("hud_lens", 0.229, 0.236, 0.126, 0.130, 0.030, mat="gold", bevel=0.0006)
    K.holo("hud", 0.240, 0.146, 0.066, 0.034)
