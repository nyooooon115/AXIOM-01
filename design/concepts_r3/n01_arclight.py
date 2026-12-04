# -*- coding: utf-8 -*-
"""N01 ARCLIGHT — round 3 (NOIR). The reference of the dark, sharp, long-and-low series.

A matte black machined body with flat flanks, one dead-straight top line from butt to muzzle, two box
rails with a see-through gap, and AXIOM's own signature in that gap: seven steel chevrons whose spacing
shrinks towards the muzzle (an "acceleration" rhythm). The stock is a thumbhole frame with a honeycomb web.
Fully original outline; a decorative, non-functional prop. Nothing inside it reproduces a real mechanism.
"""
from axiom_kit import Spine, ngon

META = {
    "id": "N01",
    "name": "ARCLIGHT",
    "tagline_ja": "黒い削り出しの基準形。まっすぐな背筋と上下二本の角レール、隙間には銃口へ向かって間隔が詰まる七つの矢羽根",
    "tagline_en": "The black machined reference: one straight top line, twin box rails, seven chevrons that close up towards the muzzle",
    "silhouette": "long, low and straight; chisel-cut muzzle with the top longest; a serrated belly under the lower rail; thumbhole stock with a honeycomb web",
    "signature": ["seven steel chevrons in the gap with accelerating spacing", "honeycomb (hex-cut) stock web",
                  "one chisel cut through both rail tips"],
    "transform": "the three rail plates slide forward on raked seams and the chevrons tilt upright one after another from the root to the muzzle",
    "vfx": "a cyan line runs along the upper rail; at the flash the chevrons light white-hot in sequence, faster and faster towards the muzzle, then cool to vermilion and dark copper",
    "real_cues": ["matte black coatings with bare machined faces on precision rifles (finish only)",
                  "thumbhole target stocks", "box-section beams above and below a barrel line"],
    "designer": "Claude (director)",
}

TOP = 0.118     # the one top line
S = 0.60        # 30-degree rake for seams
CUT = 0.84      # rake of the chisel cut through both rail tips


def build(K):
    # ------------------------------------------------------------------ body: a machined billet with flat flanks
    body = Spine([
        (-0.110, 0.0960, 0.0220, 0.0200, 0.0170),
        (-0.040, 0.0900, 0.0280, 0.0300, 0.0215),
        (0.060, 0.0860, 0.0320, 0.0360, 0.0230),
        (0.200, 0.0880, 0.0300, 0.0320, 0.0225),
        (0.310, 0.0920, 0.0260, 0.0260, 0.0200),
        (0.352, 0.0930, 0.0250, 0.0240, 0.0185),
    ], p=6.0)
    WX0, WX1 = 0.158, 0.262                        # window bay (ends raked 30 degrees)
    K.skin("body_rear", body, "cerakote", x1=WX0, skew1=S)
    K.skin("body_front", body, "cerakote", x0=WX1, skew0=S)
    K.skin("bay_roof", body, "cerakote", x0=WX0, x1=WX1, a0=-84, a1=84, off=-0.003, thick=0.003, skew0=S, skew1=S)
    K.skin("bay_floor", body, "cerakote", x0=WX0, x1=WX1, a0=96, a1=264, off=-0.003, thick=0.003, skew0=S, skew1=S)
    # decorative core behind the slot window: a cyan bar threaded with five gold hex plates (ornament only)
    CZ = body.point(body.u_at_x(0.21), 90.0)[2]
    K.tube("core_bar", WX0 - 0.004, WX1 + 0.004, 0.0048, z=CZ, mat="glow_c", segs=12)
    K.array_x(lambda i, x: K.ring(f"core_hex{i}", x, 0.0150, 0.0060, 0.0040, z=CZ, mat="gold", segs=6), 0.176, 0.0175, 5)
    K.skin("glass", body, "glass", x0=WX0, x1=WX1, a0=84, a1=96, off=-0.0012, thick=0.0012,
           skew0=S, skew1=S, mirror=True, bevel=0.0)
    K.skin("win_frame", body, "steel", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=81.5, a1=84, off=0.0002, thick=0.0010, skew0=S, skew1=S, mirror=True)

    # flank plates (gunmetal, raked seams), display, thin lines, labels
    K.skin("cheek", body, "gunmetal", x0=-0.030, x1=0.140, a0=76, a1=104, off=0.0004, thick=0.0022, skew0=S, skew1=S, mirror=True)
    K.skin("cheek_front", body, "gunmetal", x0=0.276, x1=0.330, a0=76, a1=104, off=0.0004, thick=0.0022, skew0=S, skew1=S, mirror=True)
    K.skin("top_deck", body, "gunmetal", x0=-0.094, x1=0.336, a0=-22, a1=22, off=0.0003, thick=0.0012, skew0=-S, skew1=S)
    K.skin("display", body, "glow_c", x0=-0.088, x1=-0.052, a0=84, a1=96, off=0.0006, thick=0.0008, skew0=S, skew1=S, mirror=True)
    K.skin("flow_line", body, "glow_c", x0=-0.094, x1=WX0 - 0.012, a0=65.2, a1=66.4, off=0.0005, thick=0.0005, mirror=True)
    K.skin("pin_line", body, "label", x0=-0.094, x1=0.336, a0=113.0, a1=114.0, off=0.0004, thick=0.0005, mirror=True)
    y_lab = -(body.half_width(0.05) + 0.0004 + 0.0022 + 0.0002)
    K.text("lbl_name", "AXIOM-01", 0.010, 0.0885, 0.0080, y_lab, mirror=True)
    K.text("lbl_sub", "KINETIC DEMONSTRATOR  /  PROTOTYPE 01", 0.010, 0.0800, 0.0030, y_lab, mirror=True)
    K.box("lbl_block", -0.018, -0.006, 0.0800, 0.0965, 0.0006, y=y_lab, mat="label", bevel=0.0, mirror=True)

    # ------------------------------------------------------------------ rails: two box beams, one chisel cut through both tips
    rail_u = Spine([(0.330, 0.1050, 0.0130, 0.0130, 0.0115), (0.640, 0.1050, 0.0130, 0.0130, 0.0115),
                    (0.932, 0.1050, 0.0130, 0.0130, 0.0112)], p=7.0)
    rail_l = Spine([(0.330, 0.0520, 0.0105, 0.0105, 0.0105), (0.640, 0.0520, 0.0105, 0.0105, 0.0105),
                    (0.892, 0.0520, 0.0105, 0.0105, 0.0102)], p=7.0)
    XU = 0.929 - CUT * (TOP - 0.1050)             # where the cut plane crosses each rail's centre line
    XL = 0.929 - CUT * (TOP - 0.0520)
    K.skin("rail_upper", rail_u, "titanium", x1=XU, skew1=CUT)
    K.skin("rail_lower", rail_l, "titanium", x1=XL, skew1=CUT)
    K.skin("tip_u", rail_u, "steel", x0=XU - 0.020, x1=XU, a0=0, a1=359.9, off=0.0004, thick=0.0010, skew0=CUT, skew1=CUT)
    K.skin("tip_l", rail_l, "steel", x0=XL - 0.016, x1=XL, a0=0, a1=359.9, off=0.0004, thick=0.0010, skew0=CUT, skew1=CUT)
    K.skin("conductor_u", rail_u, "gold", x0=0.384, x1=0.880, a0=165, a1=195, off=0.0002, thick=0.0010)
    K.skin("conductor_l", rail_l, "gold", x0=0.384, x1=0.846, a0=-15, a1=15, off=0.0002, thick=0.0010)
    K.skin("rail_line", rail_u, "glow_c", x0=0.392, x1=0.900, a0=96.0, a1=97.6, off=0.0005, thick=0.0005, mirror=True)
    # movable armour on the upper rail: three plates with raked seams
    for i, (xa, xb) in enumerate(((0.386, 0.540), (0.548, 0.702), (0.710, 0.858))):
        K.skin(f"rail_plate{i}", rail_u, "gunmetal", x0=xa, x1=xb, a0=-80, a1=80, off=0.0004, thick=0.0028, skew0=-S, skew1=-S)
    y_rail = -(0.0115 + 0.0004 + 0.0028 + 0.0002)
    K.text("lbl_rail", "RAIL A-1", 0.560, 0.1075, 0.0042, y_rail, mirror=True)

    # serrated belly: nine raked fins under the lower rail
    def fin(i, x):
        K.prof(f"fin{i}", [(x, 0.0425), (x + 0.020, 0.0425), (x + 0.0155, 0.0345), (x - 0.0045, 0.0345)], 0.0150,
               mat="gunmetal", bevel=0.0010)
    K.array_x(fin, 0.452, 0.040, 9)

    # yoke at the rail root (raked front) with two steel cross bolts
    K.prof("yoke", [(0.316, 0.0405), (0.350, 0.0405), (0.392, 0.1185), (0.316, 0.1185)], 0.0400, mat="gunmetal", bevel=0.0020)
    K.cyl_y("yoke_bolt_u", 0.340, 0.1050, 0.0038, 0.0430, mat="steel", bevel=0.0, n=6)
    K.cyl_y("yoke_bolt_l", 0.334, 0.0520, 0.0038, 0.0430, mat="steel", bevel=0.0, n=6)

    # AXIOM signature: seven chevrons, spacing x0.8 each step (ornament)
    LT, UB = 0.0625, 0.0920
    MID, D, T = 0.5 * (LT + UB), 0.5 * (UB - LT), 0.0062
    x, step = 0.398, 0.104
    for i in range(7):
        K.prof(f"chev{i}_lo", [(x, LT - 0.001), (x + T, LT - 0.001), (x + T + D, MID), (x + D, MID)], 0.0120, mat="steel", bevel=0.0008)
        K.prof(f"chev{i}_up", [(x + D, MID), (x + T + D, MID), (x + T, UB + 0.001), (x, UB + 0.001)], 0.0120, mat="steel", bevel=0.0008)
        K.cyl_y(f"chev{i}_pin", x + D + 0.5 * T, MID, 0.0024, 0.0160, mat="gold", bevel=0.0, n=12)
        x += step
        step *= 0.8
    K.lathe("emitter", [(0.366, 0.0100), (0.384, 0.0072), (0.400, 0.0016)], z=MID, mat="gold", segs=6)
    K.sphere("emitter_core", 0.397, MID, 0.0036, mat="glow_w", n=16)

    # ------------------------------------------------------------------ fore keel (support-hand rest)
    K.prof("keel", [(0.190, 0.0280), (0.385, 0.0280), (0.400, 0.0440), (0.165, 0.0580)], 0.0340, mat="graphite", bevel=0.0040, seg=3)
    K.array_x(lambda i, x: K.prof(f"keel_groove{i}", [(x, 0.0300), (x + 0.004, 0.0300), (x + 0.012, 0.0440), (x + 0.008, 0.0440)],
                                  0.0350, mat="titanium", bevel=0.0), 0.215, 0.030, 5)

    # ------------------------------------------------------------------ grip, trigger guard, trigger
    grip = Spine([(-0.004, 0.064, 0.0175, 0.0195, 0.0150), (-0.018, 0.010, 0.0165, 0.0195, 0.0155),
                  (-0.036, -0.045, 0.0165, 0.0200, 0.0158), (-0.050, -0.084, 0.0155, 0.0190, 0.0150)], p=3.6)
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "steel", u0=0.95, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.060), (0.100, 0.060), (0.090, 0.006), (0.068, -0.020), (-0.014, -0.024)], 0.0085,
           mat="titanium", bevel=0.0015, holes=[[(0.020, 0.050), (0.088, 0.050), (0.080, 0.008), (0.062, -0.011), (0.008, -0.014)]])
    K.prof("trigger", [(0.036, 0.051), (0.045, 0.051), (0.042, 0.020), (0.034, 0.012), (0.030, 0.016), (0.036, 0.024)], 0.0055, mat="steel", bevel=0.0008)

    # ------------------------------------------------------------------ AX-K01 magazine prop (5 pips), raked 12 degrees
    mag = Spine([(0.126, 0.060, 0.0215, 0.0215, 0.0125), (0.148, -0.044, 0.0215, 0.0215, 0.0125)], p=7.0)
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "steel", u0=0.93, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        z = -0.030 + i * 0.0125
        xc = 0.126 + (0.060 - z) * (0.022 / 0.104) + 0.010
        K.box(f"mag_pip{i}", xc - 0.004, xc + 0.004, z, z + 0.0075, 0.0010, y=0.0131, mat="glow_a", bevel=0.0, mirror=True)
    K.text("lbl_mag", "AX-K01", 0.124, 0.0340, 0.0050, -0.0133, mirror=True)

    # ------------------------------------------------------------------ stock: straight comb, butt pad, thin lower strut, honeycomb web
    comb = Spine([(-0.392, 0.1030, 0.0150, 0.0150, 0.0150), (-0.250, 0.1030, 0.0150, 0.0150, 0.0155),
                  (-0.100, 0.1000, 0.0180, 0.0180, 0.0165)], p=6.0)
    K.skin("comb", comb, "cerakote")
    K.skin("comb_pad", comb, "carbon", x0=-0.340, x1=-0.170, a0=-70, a1=70, off=0.0004, thick=0.0016, skew0=S, skew1=-S)
    strut = Spine([(-0.388, 0.0040, 0.0070, 0.0070, 0.0080), (-0.220, -0.0360, 0.0065, 0.0065, 0.0080),
                   (-0.050, -0.0765, 0.0070, 0.0070, 0.0085)], p=5.0)
    K.skin("strut", strut, "titanium")
    K.prof("web", [(-0.376, 0.0095), (-0.205, -0.0300), (-0.150, 0.0890), (-0.376, 0.0890)], 0.0080, mat="gunmetal", bevel=0.0012,
           holes=[ngon(-0.335, 0.0470, 0.0300, 6), ngon(-0.270, 0.0360, 0.0290, 6), ngon(-0.213, 0.0300, 0.0220, 6)])
    K.prof("butt", [(-0.380, 0.1185), (-0.398, 0.1140), (-0.404, 0.0050), (-0.394, -0.0100), (-0.376, -0.0060)], 0.0300,
           mat="polymer", bevel=0.0050, seg=3)
    K.prof("butt_plate", [(-0.397, 0.1120), (-0.4035, 0.1090), (-0.4085, 0.0600), (-0.4030, 0.0600)], 0.0200, mat="steel", bevel=0.0010)

    # ------------------------------------------------------------------ low sensor pod and hologram (display only)
    pod = Spine([(0.010, 0.1190, 0.0010, 0.0010, 0.0040), (0.040, 0.1270, 0.0085, 0.0080, 0.0120),
                 (0.130, 0.1280, 0.0090, 0.0090, 0.0125), (0.162, 0.1275, 0.0085, 0.0085, 0.0120)], p=6.0)
    K.skin("hud_pod", pod, "gunmetal", skew1=-S)
    K.ring("hud_lens", 0.1615, 0.0068, 0.0044, 0.0030, z=0.1275, mat="steel", segs=6)
    K.ring("hud_eye", 0.1612, 0.0044, 0.0, 0.0020, z=0.1275, mat="glow_c", segs=6)
    # framed flip-up hologram: a low base bar, two thin posts, the plane between them (stays inside the body width)
    K.box("hud_base", 0.170, 0.184, 0.1330, 0.1385, 0.0460, mat="gunmetal", bevel=0.0010)
    K.box("hud_post", 0.1755, 0.1785, 0.1380, 0.1630, 0.0020, y=0.0220, mat="titanium", bevel=0.0, mirror=True)
    K.holo("hud", 0.177, 0.1505, 0.0420, 0.0230)
