# -*- coding: utf-8 -*-
"""S05 ORCA — round 2 (STREAMLINE). Bullpup monocoque in orca two-tone.

The mass, the window/core and the magazine sit BEHIND the grip; the front 55 % is two long slim rails.
Black titanium back, white ceramic belly, split along one flowing waterline that rises towards the muzzle
(the reverse of the other concepts). The upper rail stays black, the lower rail wears the white belly.
Every raked line leans back like the low swept dorsal fin (the scope pod).
Decorative, non-functional prop: the parts inside the window and between the rails are ornaments.
"""
from axiom_kit import Spine

META = {
    "id": "S05",
    "name": "ORCA",
    "tagline_ja": "シャチのような白黒ツートンのブルパップ型。重さと窓とマガジンをグリップの後ろへ集め、前の半分以上は細い二本のレールだけにした、背びれ付きの流線形です",
    "tagline_en": "Orca two-tone bullpup: black back, white belly, all the mass behind the grip and long open rails ahead of it, crowned by a swept dorsal fin",
    "silhouette": "short deep teardrop body behind the grip, long slim twin rails ahead (55 %); a low swept-back dorsal fin; D-loop thumbhole between grip and magazine; tall flat butt",
    "signature": ["one flowing waterline: black titanium back over a white ceramic belly that carries on along the lower rail",
                  "swept-back dorsal fin scope pod with a round sensor eye",
                  "swept window behind the grip over a glowing heart framed by six gold rings"],
    "transform": "the two white belly plates behind the window drop open along their raked seams and the dorsal fin tilts up; stows flat on the back",
    "vfx": "a cyan line runs along the waterline from butt to muzzle; the rail gap glows white at the flash; heat fades along the lower rail from pale peach to dark copper",
    "real_cues": ["bullpup layouts that put the magazine behind the grip and the weight to the rear",
                  "thumbhole loop of 1980s precision bullpups", "smooth one-piece two-tone polymer shells"],
    "designer": "Claude Opus (Industrial Design)",
}

S = -0.60       # every raked line leans back (about 30 degrees), like the fin
AXU = 0.110     # upper rail centre
AXL = 0.058     # lower rail centre


def build(K):
    # ------------------------------------------------------------------ monocoque hull (black titanium back)
    hull = Spine([
        (-0.372, 0.058, 0.064, 0.060, 0.022, 3.2, 3.2),
        (-0.330, 0.060, 0.066, 0.062, 0.029, 3.0, 3.0),
        (-0.200, 0.064, 0.062, 0.060, 0.036, 2.8, 2.8),
        (-0.060, 0.072, 0.054, 0.048, 0.034, 2.7, 2.7),
        (0.080, 0.082, 0.043, 0.036, 0.029, 2.7, 2.7),
        (0.200, 0.087, 0.037, 0.031, 0.025, 2.9, 2.9),
        (0.300, 0.088, 0.033, 0.028, 0.021, 3.0, 3.0),
        (0.336, 0.088, 0.030, 0.026, 0.019, 3.2, 3.2),
    ])
    WX0, WX1 = -0.262, -0.098                     # window bay, behind the grip
    WA0, WA1 = 55, 118                            # window angles (camera side, mirrored)
    K.skin("hull_rear", hull, "titanium", x1=WX0, skew1=S)
    K.skin("hull_front", hull, "titanium", x0=WX1, skew0=S)
    K.skin("bay_roof", hull, "titanium", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=-WA0, a1=WA0, off=-0.003, thick=0.003, skew0=S, skew1=S)
    K.skin("bay_floor", hull, "titanium", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=WA1, a1=360 - WA1, off=-0.003, thick=0.003, skew0=S, skew1=S)

    # decorative heart seen through the window: glowing sphere framed by six gold rings on a steel spine
    AX = 0.068
    XC = 0.5 * (WX0 + WX1) - 0.004
    K.tube("core_spine", WX0 + 0.010, WX1 - 0.010, 0.0060, z=AX, mat="steel", segs=24)
    K.tube("core_glow", WX0 + 0.016, WX1 - 0.016, 0.0085, z=AX, mat="glow_c", segs=24)
    K.sphere("core_heart", XC, AX, 0.0145, mat="glow_c", n=32)
    K.ring("core_halo", XC, 0.0205, 0.0175, 0.0035, z=AX, mat="gold", segs=40)
    for i, (dx, r) in enumerate(((-0.054, 0.016), (-0.036, 0.020), (-0.018, 0.024), (0.018, 0.024), (0.036, 0.020), (0.054, 0.016))):
        K.ring(f"core_ring{i}", XC + dx, r, r - 0.0045, 0.0065, z=AX, mat="gold", segs=36, bevel=0.0008)
    K.skin("glass", hull, "glass", x0=WX0 - 0.003, x1=WX1 + 0.003, a0=WA0, a1=WA1, off=-0.0012, thick=0.0012,
           mirror=True, bevel=0.0, skew0=S, skew1=S)
    K.skin("win_trim_hi", hull, "gold", x0=WX0 - 0.002, x1=WX1 + 0.002, a0=WA0 - 3, a1=WA0 + 1, off=0.0002, thick=0.0012,
           mirror=True, skew0=S, skew1=S)
    K.skin("win_trim_lo", hull, "gold", x0=WX0 - 0.002, x1=WX1 + 0.002, a0=WA1 - 1, a1=WA1 + 3, off=0.0002, thick=0.0012,
           mirror=True, skew0=S, skew1=S)

    # ------------------------------------------------------------------ white ceramic belly (the movable armour = the two rear plates)
    B0, B1 = 86, 274
    K.skin("belly_butt", hull, "ceramic", x0=-0.368, x1=-0.322, a0=B0, a1=B1, off=0.0004, thick=0.0028, skew1=S)
    K.skin("belly_plate_a", hull, "ceramic", x0=-0.316, x1=WX0 - 0.005, a0=B0, a1=B1, off=0.0004, thick=0.0028, skew0=S, skew1=S)
    K.skin("belly_bay", hull, "ceramic", x0=WX0 - 0.002, x1=WX1 + 0.002, a0=WA1 + 4, a1=360 - WA1 - 4, off=0.0004, thick=0.0028,
           skew0=S, skew1=S)
    K.skin("belly_plate_b", hull, "ceramic", x0=WX1 + 0.005, x1=-0.030, a0=B0, a1=B1, off=0.0004, thick=0.0028, skew0=S, skew1=S)
    K.skin("belly_front", hull, "ceramic", x0=-0.024, x1=0.322, a0=B0, a1=B1, off=0.0004, thick=0.0028, skew0=S, skew1=-1.2)
    # orca eye patch: one swept white flash on the black flank ahead of the grip
    K.skin("eye_patch", hull, "ceramic", x0=0.070, x1=0.196, a0=48, a1=79, off=0.0004, thick=0.0022, skew0=-1.5, skew1=S, mirror=True)

    # flow lines and marks
    for nm, xa, xb in (("r", -0.360, WX0 - 0.008), ("f", WX1 + 0.008, 0.318)):
        K.skin(f"waterline_{nm}", hull, "glow_c", x0=xa, x1=xb, a0=81.5, a1=84.0, off=0.0006, thick=0.0006, mirror=True, skew0=S, skew1=S)
    K.skin("display", hull, "glow_c", x0=-0.346, x1=-0.292, a0=50, a1=74, off=0.0016, skew0=S, skew1=S)
    K.skin("display_rim", hull, "gold", x0=-0.350, x1=-0.288, a0=47, a1=77, off=0.0004, thick=0.0006, skew0=S, skew1=S)
    K.skin("nameplate", hull, "gold", x0=0.226, x1=0.300, a0=72, a1=84, off=0.0006, thick=0.0008, mirror=True, skew0=S, skew1=S)
    K.array_x(lambda i, x: K.skin(f"grip_rib{i}", hull, "gunmetal", x0=x, x1=x + 0.007, a0=150, a1=210, off=0.0034,
                                  thick=0.0016, skew0=S, skew1=S), 0.120, 0.030, 5)

    # ------------------------------------------------------------------ twin rails: black upper (the back), white-shelled lower (the belly)
    rail_u = Spine([(0.270, AXU, 0.012, 0.010, 0.0105, 4.0, 4.0), (0.600, AXU - 0.001, 0.0115, 0.0098, 0.0100, 4.0, 4.0),
                    (0.955, AXU - 0.003, 0.0100, 0.0085, 0.0085, 4.0, 4.0)])
    rail_l = Spine([(0.270, AXL, 0.010, 0.012, 0.0105, 4.0, 4.0), (0.600, AXL + 0.001, 0.0098, 0.0115, 0.0100, 4.0, 4.0),
                    (0.924, AXL + 0.003, 0.0085, 0.0100, 0.0085, 4.0, 4.0)])
    K.skin("rail_upper", rail_u, "titanium", skew1=0.6)
    K.skin("rail_lower", rail_l, "titanium", skew1=0.6)
    K.skin("conductor_u", rail_u, "gold", x0=0.350, x1=0.900, a0=145, a1=215, off=0.0002, thick=0.0012)
    K.skin("conductor_l", rail_l, "gold", x0=0.350, x1=0.880, a0=-35, a1=35, off=0.0002, thick=0.0012)
    K.skin("rail_line_u", rail_u, "glow_c", x0=0.350, x1=0.930, a0=88, a1=94, off=0.0005, mirror=True)
    # white belly shell on the lower rail: three raked segments
    for i, (xa, xb) in enumerate(((0.340, 0.520), (0.528, 0.700), (0.708, 0.860))):
        K.skin(f"rail_shell{i}", rail_l, "ceramic", x0=xa, x1=xb, a0=55, a1=305, off=0.0004, thick=0.0024, skew0=S, skew1=S)
    K.skin("rail_waterline_l", rail_l, "glow_c", x0=0.340, x1=0.900, a0=50, a1=54, off=0.0008, thick=0.0006, mirror=True)
    # tips: gold bands that follow the 30-degree muzzle cut
    K.skin("tip_u", rail_u, "gold", x0=0.918, x1=0.930, a0=0, a1=359.9, off=0.0006, thick=0.0010, skew0=0.6, skew1=0.6)
    K.skin("tip_l", rail_l, "gold", x0=0.887, x1=0.899, a0=0, a1=359.9, off=0.0006, thick=0.0010, skew0=0.6, skew1=0.6)

    # seven bridges raked back 30 degrees (ornament), gold pins
    def bridge(i, x):
        K.prof(f"bridge{i}", [(x, 0.0655), (x + 0.010, 0.0655), (x - 0.011, 0.1025), (x - 0.021, 0.1025)], 0.011,
               mat="silver", bevel=0.0012)
        K.cyl_y(f"bridge{i}_pin", x - 0.0055, 0.084, 0.0026, 0.015, mat="gold", bevel=0.0, n=12)
    K.array_x(bridge, 0.405, 0.074, 7)
    K.lathe("emitter", [(0.320, 0.0140), (0.344, 0.0100), (0.368, 0.0040)], z=0.084, mat="gold", segs=32)
    K.sphere("emitter_core", 0.370, 0.084, 0.0048, mat="glow_w")

    # ------------------------------------------------------------------ low swept-back dorsal fin = scope pod
    fin = [(0.092, 0.1185), (0.040, 0.1305), (0.000, 0.1420), (-0.034, 0.1535), (-0.050, 0.1572), (-0.062, 0.1555),
           (-0.074, 0.1430), (-0.096, 0.1210)]
    K.prof("dorsal_fin", fin, 0.016, mat="gunmetal", bevel=0.0035, seg=3, taper=(0.016, 0.006))
    K.prof("fin_edge", [(0.090, 0.1192), (0.040, 0.1312), (0.000, 0.1428), (-0.040, 0.1555), (-0.044, 0.1530),
                        (-0.004, 0.1408), (0.036, 0.1290), (0.082, 0.1176)], 0.0136, mat="gold", bevel=0.0006, taper=(0.0140, 0.0068))
    K.ring_y("fin_eye_ring", -0.046, 0.1410, 0.0068, 0.0046, 0.0150, mat="gold", bevel=0.0005)
    K.cyl_y("fin_eye", -0.046, 0.1410, 0.0047, 0.0140, mat="glow_c", bevel=0.0, n=24)
    K.rod("hud_arm", (0.060, 0.0, 0.128), (0.132, 0.0, 0.150), 0.0020, mat="titanium")
    K.holo("hud", 0.134, 0.164, 0.066, 0.044)

    # ------------------------------------------------------------------ grip, trigger, guard
    grip = Spine([(-0.010, 0.034, 0.018, 0.020, 0.0150, 3.2, 3.2), (-0.024, -0.010, 0.016, 0.019, 0.0155, 3.2, 3.2),
                  (-0.040, -0.058, 0.016, 0.020, 0.0160, 3.2, 3.2), (-0.050, -0.088, 0.015, 0.019, 0.0150, 3.2, 3.2)])
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "gold", u0=0.93, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.008, 0.040), (0.100, 0.046), (0.098, -0.012), (0.084, -0.030), (0.016, -0.036),
                     (0.014, -0.029), (0.078, -0.024), (0.090, -0.010), (0.091, 0.038), (0.008, 0.033)], 0.009, mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.036, 0.034), (0.046, 0.034), (0.043, 0.000), (0.035, -0.010), (0.031, -0.006), (0.037, 0.004)],
           0.006, mat="gold", bevel=0.001)

    # ------------------------------------------------------------------ D-loop thumbhole: grip -> heel bar -> magwell (behind the grip)
    well = Spine([(-0.136, 0.034, 0.029, 0.029, 0.0175, 3.4, 3.4), (-0.132, -0.004, 0.028, 0.028, 0.0170, 3.4, 3.4),
                  (-0.130, -0.022, 0.027, 0.027, 0.0165, 3.6, 3.6)])
    K.skin("magwell", well, "ceramic")
    K.skin("magwell_lip", well, "gold", u0=0.90, u1=1.0, a0=0, a1=359.9, off=0.0004, thick=0.0010)
    heel = Spine([(-0.044, -0.084, 0.008, 0.008, 0.0105, 3.0, 3.0), (-0.086, -0.064, 0.008, 0.008, 0.0100, 3.0, 3.0),
                  (-0.112, -0.022, 0.008, 0.008, 0.0100, 3.0, 3.0)])
    K.skin("heel_bar", heel, "titanium")
    K.skin("heel_line", heel, "glow_c", u0=0.15, u1=0.85, a0=86, a1=94, off=0.0005, mirror=True)

    # AX-K01 magazine prop (shows 5), drops out of the magwell behind the grip
    mag = Spine([(-0.132, 0.000, 0.0245, 0.0245, 0.0125, 4.5, 4.5), (-0.124, -0.082, 0.0240, 0.0240, 0.0125, 4.5, 4.5)])
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "gold", u0=0.92, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        z0 = -0.072 + i * 0.0105
        xc = -0.132 + 0.008 * (-z0) / 0.082          # magazine centre at this height
        K.box(f"mag_pip{i}", xc - 0.006, xc + 0.006, z0, z0 + 0.0062, 0.0012, y=0.0128, mat="glow_a", bevel=0.0, mirror=True)

    # ------------------------------------------------------------------ butt pad (tall, flat, 12 degrees)
    K.prof("butt", [(-0.364, 0.125), (-0.382, 0.123), (-0.392, 0.110), (-0.388, 0.004), (-0.380, -0.006), (-0.364, -0.004)],
           0.040, mat="polymer", bevel=0.007, seg=3)
    K.prof("butt_line", [(-0.389, 0.020), (-0.393, 0.020), (-0.393, 0.094), (-0.389, 0.094)], 0.004, mat="gold", bevel=0.0)
