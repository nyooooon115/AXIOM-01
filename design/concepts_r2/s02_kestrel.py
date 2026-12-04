# -*- coding: utf-8 -*-
"""S02 KESTREL — round 2 (STREAMLINE). Bird of prey.

The top line is a gentle S: it rises from the butt to a crest at the raised brow over the window,
then falls along the long upper rail whose last 120 mm hooks down like a beak. The lower rail is
about a quarter shorter. Three overlapping swept-back cheek panels sit behind the window like feathers.
Decorative, non-functional prop: everything inside the window and between the rails is ornament.
"""
from axiom_kit import Spine

META = {
    "id": "S02",
    "name": "KESTREL",
    "tagline_ja": "猛禽（チョウゲンボウ）の横顔。窓の上の白い眉から背筋がゆるい S 字で流れ、長い上のレールの先がくちばしのように下へ曲がる",
    "tagline_en": "A bird-of-prey profile: a raised white brow crests the S-curved top line, and the long upper rail hooks down like a beak",
    "silhouette": "long and low; S-curved top line cresting at the brow; upper rail clearly longer with a down-hooked beak tip, lower rail about 25 % shorter; closed white thumbhole stock",
    "signature": ["down-hooked beak tip on the long upper rail", "raised white brow over a slanted side window",
                  "three overlapping swept-back feather panels on each cheek"],
    "transform": "the three feather panels fan back and out like spread wing coverts, the brow lifts 6 mm, the rail fairings slide forward",
    "vfx": "cyan lines run under the feathers and along the rails; the gap between the rails goes white-hot at the flash and cools to vermilion and dark copper along the beak",
    "real_cues": ["swept one-piece polymer shells with no projections (FN F2000 type)",
                  "closed thumbhole stocks of precision rifles", "over/under frame members ahead of the receiver"],
    "designer": "Claude Opus (Industrial Design)",
}

SW = -0.6      # swept-back rake (top edge further to the rear, about 30 degrees)


def build(K):
    # ------------------------------------------------------------------ hull: crest at the brow, belly rising forward,
    # nose closing into the upper rail so the top line runs on without a step
    hull = Spine([
        (-0.372, 0.101, 0.023, 0.026, 0.017, 3.0, 3.0),
        (-0.300, 0.100, 0.025, 0.027, 0.019, 3.0, 3.0),
        (-0.160, 0.097, 0.031, 0.031, 0.023, 2.8, 2.8),
        (-0.040, 0.094, 0.040, 0.040, 0.028, 2.6, 2.6),
        (0.080, 0.093, 0.045, 0.039, 0.031, 2.6, 2.4),
        (0.200, 0.094, 0.039, 0.033, 0.029, 2.6, 2.5),
        (0.300, 0.097, 0.028, 0.029, 0.025, 2.8, 2.6),
        (0.380, 0.102, 0.021, 0.024, 0.020, 3.0, 3.0),
        (0.432, 0.108, 0.012, 0.010, 0.013, 3.4, 3.4),
    ])
    AX = 0.093
    WX0, WX1 = 0.012, 0.168                        # window bay under the brow (ends swept back)
    K.skin("hull_rear", hull, "titanium", x1=WX0, skew1=SW)
    K.skin("hull_front", hull, "titanium", x0=WX1, skew0=SW)
    K.skin("bay_roof", hull, "titanium", x0=WX0, x1=WX1, a0=-60, a1=60, off=-0.003, thick=0.003, skew0=SW, skew1=SW)
    K.skin("bay_floor", hull, "titanium", x0=WX0, x1=WX1, a0=114, a1=246, off=-0.003, thick=0.003, skew0=SW, skew1=SW)

    # decorative core: a cyan "eye" in a gold gimbal, steel spindle, tapering gold discs fore and aft
    CX = 0.090
    K.tube("core_spindle", WX0 + 0.006, WX1 - 0.006, 0.0045, z=AX, mat="steel")
    K.sphere("core_eye", CX, AX, 0.0135, mat="glow_c", n=28)
    K.ring_y("core_gimbal", CX, AX, 0.0245, 0.0205, 0.006, mat="gold", bevel=0.0008)
    K.ring("core_halo", CX, 0.0245, 0.0207, 0.004, z=AX, mat="gold", segs=40)
    for i, (dx, r) in enumerate(((-0.060, 0.0120), (-0.047, 0.0165), (-0.034, 0.0195), (0.034, 0.0195), (0.047, 0.0165), (0.060, 0.0120))):
        K.ring(f"core_disc{i}", CX + dx, r, 0.0046, 0.0026, z=AX, mat="gold" if i % 2 == 0 else "silver", bevel=0.0006)
    K.skin("glass", hull, "glass", x0=WX0 - 0.003, x1=WX1 + 0.003, a0=60, a1=114, off=-0.0012, thick=0.0012,
           skew0=SW, skew1=SW, mirror=True, bevel=0.0)
    K.skin("win_trim_lo", hull, "gold", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=113, a1=116, off=0.0002, thick=0.0012,
           skew0=SW, skew1=SW, mirror=True)

    # ------------------------------------------------------------------ white shell: raised brow (the crest), stock comb, nose
    K.skin("brow", hull, "ceramic", x0=-0.030, x1=0.218, a0=-60, a1=60, off=0.0004, thick=0.0070, skew0=SW, skew1=0.9)
    K.skin("brow_edge", hull, "gold", x0=WX0 - 0.002, x1=WX1 + 0.010, a0=58.5, a1=61.0, off=0.0006, thick=0.0010,
           skew0=SW, skew1=SW, mirror=True)
    K.skin("comb", hull, "ceramic", x0=-0.369, x1=-0.036, a0=-42, a1=42, off=0.0004, thick=0.0028, skew1=SW)
    K.skin("nose", hull, "ceramic", x0=0.224, x1=0.428, a0=-118, a1=118, off=0.0004, thick=0.0028, skew0=SW)
    K.skin("stock_flank", hull, "ceramic", x0=-0.369, x1=-0.296, a0=42, a1=132, off=0.0004, thick=0.0028, skew1=SW, mirror=True)

    # three overlapping swept-back feather panels per cheek (movable armour: they fan out)
    feathers = ((-0.290, -0.140, 0.0004, 40, 132, "ceramic"),
                (-0.222, -0.066, 0.0034, 45, 127, "ceramic_g"),
                (-0.152, 0.004, 0.0064, 50, 121, "ceramic"))
    for i, (xa, xb, of, aa, ab, m) in enumerate(feathers):
        K.skin(f"feather{i}", hull, m, x0=xa, x1=xb, a0=aa, a1=ab, off=of, thick=0.0022, skew0=-1.0, skew1=SW, mirror=True)
        K.skin(f"feather{i}_edge", hull, "gold", x0=xa + 0.002, x1=xa + 0.0045, a0=aa + 4, a1=ab - 4, off=of + 0.0023,
               thick=0.0006, skew0=-1.0, skew1=-1.0, mirror=True)
    # flow lines, display, marks
    K.skin("flow_line", hull, "glow_c", x0=-0.300, x1=0.420, a0=129.0, a1=131.5, off=0.0006, thick=0.0006, mirror=True)
    K.skin("display", hull, "glow_c", x0=-0.356, x1=-0.312, a0=72, a1=100, off=0.0034, skew0=SW, skew1=SW, mirror=True)
    K.skin("nameplate", hull, "gold", x0=0.262, x1=0.330, a0=86, a1=96, off=0.0034, skew0=SW, skew1=SW, mirror=True)
    K.skin("belly_keel", hull, "gunmetal", x0=-0.030, x1=0.200, a0=150, a1=210, off=0.0004, thick=0.0020)

    # ------------------------------------------------------------------ rails: long upper rail with beak, shorter lower rail
    rail_u = Spine([(0.300, 0.1125, 0.0115, 0.0110, 0.0135, 4.0, 4.0), (0.620, 0.1120, 0.0110, 0.0105, 0.0130, 4.0, 4.0),
                    (0.860, 0.1110, 0.0100, 0.0095, 0.0120, 4.0, 4.0), (0.930, 0.1065, 0.0090, 0.0085, 0.0110, 3.6, 3.6),
                    (0.982, 0.0985, 0.0062, 0.0050, 0.0080, 3.0, 3.0), (1.000, 0.0950, 0.0018, 0.0014, 0.0030, 3.0, 3.0)])
    rail_l = Spine([(0.300, 0.0600, 0.0100, 0.0100, 0.0130, 4.0, 4.0), (0.600, 0.0605, 0.0098, 0.0098, 0.0125, 4.0, 4.0),
                    (0.810, 0.0620, 0.0085, 0.0085, 0.0110, 4.0, 4.0)])
    K.skin("rail_upper", rail_u, "titanium")
    K.skin("rail_lower", rail_l, "titanium", skew1=-2.0)
    K.skin("conductor_u", rail_u, "gold", x0=0.440, x1=0.900, a0=142, a1=218, off=0.0002, thick=0.0012)
    K.skin("conductor_l", rail_l, "gold", x0=0.480, x1=0.790, a0=-38, a1=38, off=0.0002, thick=0.0012)
    K.skin("rail_line_u", rail_u, "glow_c", x0=0.440, x1=0.975, a0=84, a1=92, off=0.0005, mirror=True)
    K.skin("rail_line_l", rail_l, "glow_c", x0=0.480, x1=0.780, a0=88, a1=96, off=0.0005, mirror=True)
    # movable fairings on the upper rail: three swept-back segments, the last one rides the beak
    for i, (xa, xb) in enumerate(((0.440, 0.596), (0.604, 0.760), (0.768, 0.950))):
        K.skin(f"fairing{i}", rail_u, "ceramic", x0=xa, x1=xb, a0=-80, a1=80, off=0.0004, thick=0.0024, skew0=SW, skew1=SW)
    K.skin("beak_tip", rail_u, "gunmetal", x0=0.955, x1=1.000, a0=-100, a1=100, off=0.0003, thick=0.0012, skew0=SW)
    K.skin("fairing_low", rail_l, "ceramic_g", x0=0.500, x1=0.700, a0=104, a1=256, off=0.0004, thick=0.0022, skew0=-SW, skew1=-SW)

    # five swept-back bridges in the gap (ornament), gold pins; emitter at the root
    def bridge(i, x):
        K.prof(f"bridge{i}", [(x + 0.021, 0.0690), (x + 0.034, 0.0690), (x + 0.013, 0.1020), (x, 0.1020)], 0.012,
               mat="silver" if i % 2 == 0 else "steel", bevel=0.0015)
        K.cyl_y(f"bridge{i}_pin", x + 0.017, 0.0855, 0.0030, 0.016, mat="gold", bevel=0.0, n=14)
    K.array_x(bridge, 0.470, 0.068, 5)
    K.lathe("emitter", [(0.402, 0.0120), (0.426, 0.0095), (0.446, 0.0040)], z=0.0860, mat="gold", segs=32)
    K.sphere("emitter_core", 0.448, 0.0860, 0.0046, mat="glow_w")
    K.prof("yoke", [(0.380, 0.066), (0.408, 0.068), (0.398, 0.086), (0.408, 0.104), (0.384, 0.106)], 0.022, mat="gunmetal", bevel=0.002)

    # ------------------------------------------------------------------ fore-end: the lower rail grows out of it
    fore = Spine([(0.190, 0.058, 0.004, 0.004, 0.008), (0.240, 0.053, 0.014, 0.013, 0.017, 3.0, 3.0),
                  (0.400, 0.055, 0.013, 0.011, 0.016, 3.0, 3.0), (0.490, 0.059, 0.006, 0.005, 0.011)])
    K.skin("fore_end", fore, "carbon")
    K.array_x(lambda i, x: K.skin(f"gill{i}", fore, "steel", x0=x, x1=x + 0.007, a0=62, a1=118, off=0.0004, thick=0.0012,
                                  skew0=SW, skew1=SW, mirror=True), 0.262, 0.024, 5)

    # ------------------------------------------------------------------ grip, trigger, guard
    grip = Spine([(-0.004, 0.064, 0.018, 0.020, 0.0150, 3.2, 3.2), (-0.016, 0.030, 0.017, 0.019, 0.0152, 3.2, 3.2), (-0.028, -0.012, 0.016, 0.019, 0.0155, 3.2, 3.2),
                  (-0.046, -0.060, 0.016, 0.020, 0.0160, 3.2, 3.2), (-0.058, -0.090, 0.015, 0.019, 0.0150, 3.2, 3.2)])
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "gold", u0=0.93, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.010, 0.060), (0.108, 0.060), (0.104, -0.004), (0.086, -0.022), (0.016, -0.026),
                     (0.014, -0.019), (0.080, -0.015), (0.095, -0.001), (0.099, 0.040), (0.040, 0.040), (0.010, 0.046)], 0.009,
           mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.040, 0.041), (0.050, 0.041), (0.046, 0.008), (0.038, 0.000), (0.034, 0.004), (0.040, 0.012)], 0.006, mat="gold", bevel=0.001)

    # ------------------------------------------------------------------ AX-K01 magazine prop (shows 5)
    mag = Spine([(0.137, 0.064, 0.025, 0.025, 0.0125, 4.5, 4.5), (0.141, 0.040, 0.025, 0.025, 0.0125, 4.5, 4.5), (0.148, -0.010, 0.025, 0.025, 0.0125, 4.5, 4.5),
                 (0.164, -0.064, 0.024, 0.024, 0.0125, 4.5, 4.5)])
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "gold", u0=0.92, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        K.box(f"mag_pip{i}", 0.152 + i * 0.0020, 0.161 + i * 0.0020, -0.050 + i * 0.014, -0.042 + i * 0.014, 0.0012, y=0.0128,
              mat="glow_a", bevel=0.0, mirror=True)

    # ------------------------------------------------------------------ closed white thumbhole stock (one piece with the shell)
    K.prof("stock", [(-0.040, 0.060), (-0.200, 0.072), (-0.362, 0.082), (-0.368, 0.010), (-0.352, -0.008),
                     (-0.300, -0.011), (-0.180, 0.004), (-0.090, 0.020), (-0.052, 0.030)], 0.026, mat="ceramic", bevel=0.006, seg=3,
           holes=[[(-0.076, 0.050), (-0.094, 0.034), (-0.215, 0.025), (-0.296, 0.030), (-0.300, 0.052), (-0.230, 0.060)]])
    K.prof("stock_liner", [(-0.214, 0.0215), (-0.296, 0.0265), (-0.300, 0.0245), (-0.214, 0.0185)], 0.027, mat="gold", bevel=0.0)
    K.prof("butt", [(-0.364, 0.127), (-0.388, 0.120), (-0.394, 0.012), (-0.382, -0.012), (-0.360, -0.012)], 0.034,
           mat="polymer", bevel=0.007, seg=3)
    K.prof("grip_web", [(-0.050, 0.062), (-0.012, 0.062), (-0.040, 0.018), (-0.060, 0.024)], 0.016, mat="titanium", bevel=0.003)

    # ------------------------------------------------------------------ HUD emitter at the front of the brow
    K.rod("hud_arm", (0.206, 0.0, 0.1290), (0.236, 0.0, 0.1400), 0.0022, mat="titanium")
    K.sphere("hud_emitter", 0.237, 0.1405, 0.0034, mat="gold")
    K.holo("hud", 0.240, 0.168, 0.064, 0.046)
