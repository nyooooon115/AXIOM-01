# -*- coding: utf-8 -*-
"""N09 COILSPINE - round 3 (NOIR). The ring stack.

Two slim rails are only an outer frame. Between them runs a thin glowing centre rod that carries ten
hexagonal rings (axis along X); the rings shrink towards the muzzle, stay inside the gap height and stand
proud of the rails' width so they read from the hero view. Each ring is held to the rod by three fine
spokes and lined with gold. The rod ends in a solid muzzle bulkhead with a glowing hex eye. The stock is a
single straight backbone tube with three hex collars and a hanging butt plate. Ornament only.
Fully original; a decorative, non-functional prop.
"""
import math
from axiom_kit import Spine

META = {
    "id": "N09",
    "name": "COILSPINE",
    "tagline_ja": "二本の細いレールの間に光る芯棒。六角の輪が十個、銃口へ向かって小さくなる。銃床も一本の背骨",
    "tagline_en": "A glowing rod between two slim rails carries ten hex rings that shrink towards the muzzle; a single backbone stock",
    "silhouette": "slim body, two thin rails with a row of hexagons in the gap (tallest at the root), a solid muzzle bulkhead; a single straight backbone stock with a hanging butt plate and open space under it",
    "signature": ["tapering stack of ten hex rings on a glowing rod (gold-lined, three spokes each)",
                  "single backbone stock tube with three hex collars and a hanging butt plate",
                  "solid muzzle bulkhead with a glowing hex eye where the rod ends"],
    "transform": "the rings turn 30 degrees one after another from the root to the muzzle; the two rail sleeves slide forward on raked seams",
    "vfx": "the rod glows cyan; at the flash a white-hot pulse runs through the rings from the largest to the smallest and the hex eye flares",
    "real_cues": ["stacked ring magnets in physics demonstrators (stacking idea only)", "skeleton stocks built from one tube",
                  "matte black coatings with bare machined steel"],
    "designer": "Claude Opus (Industrial Design)",
}

S = 0.60        # 30-degree rake
GM = 0.081      # centre of the gap
TOP = 0.116


def build(K):
    # ------------------------------------------------------------------ body: slim machined billet
    body = Spine([
        (-0.110, 0.0880, 0.0240, 0.0220, 0.0190),
        (-0.040, 0.0860, 0.0300, 0.0320, 0.0230),
        (0.120, 0.0860, 0.0300, 0.0350, 0.0240),
        (0.250, 0.0870, 0.0290, 0.0340, 0.0220),
        (0.300, 0.0870, 0.0280, 0.0340, 0.0200),
    ], p=6.0)
    WX0, WX1 = 0.130, 0.228
    K.skin("body_rear", body, "cerakote", x1=WX0, skew1=S)
    K.skin("body_front", body, "cerakote", x0=WX1, skew0=S, skew1=S)
    K.skin("bay_roof", body, "cerakote", x0=WX0, x1=WX1, a0=-84, a1=84, off=-0.004, thick=0.004, skew0=S, skew1=S)
    K.skin("bay_floor", body, "cerakote", x0=WX0, x1=WX1, a0=96, a1=264, off=-0.004, thick=0.004, skew0=S, skew1=S)
    K.skin("glass", body, "glass", x0=WX0, x1=WX1, a0=84, a1=96, off=-0.0012, thick=0.0012, skew0=S, skew1=S, mirror=True, bevel=0.0)
    K.skin("win_frame", body, "steel", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=81.5, a1=84, off=0.0002, thick=0.0010, skew0=S, skew1=S, mirror=True)
    K.skin("win_frame_b", body, "steel", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=96, a1=98.5, off=0.0002, thick=0.0010, skew0=S, skew1=S, mirror=True)
    # decorative core: a short preview of the ring stack (three gold hex rings on a cyan bar)
    CZ = body.point(body.u_at_x(0.18), 90.0)[2]
    K.tube("core_bar", WX0 - 0.006, WX1 + 0.006, 0.0040, z=CZ, mat="glow_c", segs=16)
    for i, (x, r) in enumerate(((0.154, 0.0150), (0.179, 0.0130), (0.204, 0.0110))):
        K.ring(f"core_ring{i}", x, r, 0.0038, 0.0050, z=CZ, mat="gold", segs=6)

    # flank armour, top deck, display, lines, labels
    K.skin("cheek", body, "gunmetal", x0=-0.030, x1=0.112, a0=74, a1=106, off=0.0004, thick=0.0022, skew0=S, skew1=S, mirror=True)
    K.skin("cheek_front", body, "gunmetal", x0=0.244, x1=0.288, a0=74, a1=106, off=0.0004, thick=0.0022, skew0=S, skew1=S, mirror=True)
    K.skin("top_deck", body, "graphite", x0=-0.094, x1=0.292, a0=-24, a1=24, off=0.0003, thick=0.0012, skew0=-S, skew1=S)
    K.skin("display", body, "glow_c", x0=-0.090, x1=-0.056, a0=84, a1=96, off=0.0006, thick=0.0008, skew0=S, skew1=S, mirror=True)
    K.skin("flow_line", body, "glow_c", x0=-0.094, x1=WX0 - 0.012, a0=63.0, a1=64.4, off=0.0005, thick=0.0005, mirror=True)
    K.skin("pin_line", body, "label", x0=-0.094, x1=0.292, a0=116.0, a1=117.0, off=0.0004, thick=0.0005, mirror=True)
    y_lab = -(body.half_width(0.04) + 0.0004 + 0.0022 + 0.0002)
    K.text("lbl_name", "AXIOM-01", 0.000, 0.0880, 0.0078, y_lab, mirror=True)
    K.text("lbl_sub", "KINETIC DEMONSTRATOR", 0.000, 0.0805, 0.0029, y_lab, mirror=True)

    # ------------------------------------------------------------------ two slim rails (outer frame)
    rail_u = Spine([(0.170, 0.1080, 0.0080, 0.0080, 0.0100), (0.600, 0.1080, 0.0080, 0.0080, 0.0100),
                    (0.930, 0.1080, 0.0080, 0.0080, 0.0098)], p=7.0)
    rail_l = Spine([(0.170, 0.0540, 0.0080, 0.0080, 0.0100), (0.600, 0.0540, 0.0080, 0.0080, 0.0100),
                    (0.930, 0.0540, 0.0080, 0.0080, 0.0098)], p=7.0)
    TIP = (0.922, TOP)
    XU = TIP[0] - S * (TIP[1] - 0.1080)
    XL = TIP[0] - S * (TIP[1] - 0.0540)
    K.skin("rail_upper", rail_u, "titanium", x1=XU, skew1=S)
    K.skin("rail_lower", rail_l, "titanium", x1=XL, skew1=S)
    K.skin("tip_u", rail_u, "steel", x0=XU - 0.030, x1=XU, a0=0, a1=359.9, off=0.0004, thick=0.0010, skew0=S, skew1=S)
    K.skin("tip_l", rail_l, "steel", x0=XL - 0.026, x1=XL, a0=0, a1=359.9, off=0.0004, thick=0.0010, skew0=S, skew1=S)
    K.skin("conductor_u", rail_u, "gold", x0=0.320, x1=0.800, a0=168, a1=192, off=0.0002, thick=0.0010)
    K.skin("conductor_l", rail_l, "gold", x0=0.320, x1=0.800, a0=-12, a1=12, off=0.0002, thick=0.0010)
    K.prof("rail_line", [(0.330, 0.1038), (0.880, 0.1038), (0.880, 0.1050), (0.330, 0.1050)], 0.0006, y=-0.0103, mat="glow_c", bevel=0.0, mirror=True)
    for i, (xa, xb) in enumerate(((0.318, 0.540), (0.552, 0.790))):
        K.skin(f"rail_sleeve{i}", rail_u, "gunmetal", x0=xa, x1=xb, a0=-80, a1=80, off=0.0004, thick=0.0024, skew0=-S, skew1=-S)
        K.skin(f"rail_sleeve_l{i}", rail_l, "gunmetal", x0=xa - 0.010, x1=xb - 0.040, a0=100, a1=260, off=0.0004, thick=0.0024,
               skew0=-S, skew1=-S)
    K.text("lbl_rail", "RAIL 10", 0.420, 0.1060, 0.0040, -(0.0100 + 0.0004 + 0.0024 + 0.0002), mirror=True)

    # ------------------------------------------------------------------ the ring stack on the glowing rod (ornament)
    XB0 = 0.818                                    # muzzle bulkhead
    K.tube("rod", 0.290, XB0 + 0.006, 0.0028, z=GM, mat="glow_c", segs=16)
    x, step = 0.350, 0.0550
    for i in range(10):      # spacing AND size shrink towards the muzzle (a tightening coil)
        ro = 0.0215 - 0.0009 * i
        ri = ro - 0.0046
        t = 0.0110 - 0.0004 * i
        K.ring(f"hexring{i}", x, ro, ri, t, z=GM, mat="steel", segs=6, bevel=0.0006)
        K.ring(f"hexliner{i}", x, ri + 0.0003, ri - 0.0011, t * 0.50, z=GM, mat="gold", segs=6)
        rs = 0.866 * (ri - 0.0011) + 0.0004
        for k, a in enumerate((90.0, 210.0, 330.0)):
            c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
            K.rod(f"spoke{i}_{k}", (x, 0.0020 * c, GM + 0.0020 * s_), (x, rs * c, GM + rs * s_), 0.0008, mat="steel", n=8)
        x += step
        step -= 0.0022
    # muzzle bulkhead with the hex eye
    K.prof("bulkhead", [(XB0, 0.0470), (XB0 + 0.030, 0.0470), (XB0 + 0.0408, 0.1150), (XB0 + 0.0108, 0.1150)], 0.0300,
           mat="gunmetal", bevel=0.0020, seg=3)
    XE = XB0 + (0.0108 / 0.068) * (GM - 0.047)       # rear face of the bulkhead at the rod height
    K.ring("eye_rim", XE - 0.0004, 0.0090, 0.0052, 0.0020, z=GM, mat="steel", segs=6)
    K.ring("eye", XE - 0.0002, 0.0052, 0.0, 0.0016, z=GM, mat="glow_w", segs=6)
    K.cyl_y("bulk_pin_u", XB0 + 0.0290, 0.1060, 0.0030, 0.0340, mat="gold", bevel=0.0, n=6)
    K.cyl_y("bulk_pin_l", XB0 + 0.0170, 0.0560, 0.0030, 0.0340, mat="gold", bevel=0.0, n=6)
    # rod root: gold emitter collar at the body front
    K.lathe("rod_root", [(0.282, 0.0090), (0.300, 0.0070), (0.316, 0.0032)], z=GM, mat="gold", segs=6)

    # support-hand rest under the lower rail
    K.prof("fore_rest", [(0.300, 0.0475), (0.470, 0.0475), (0.452, 0.0300), (0.318, 0.0300)], 0.0280, mat="graphite", bevel=0.0035, seg=3)

    # ------------------------------------------------------------------ grip, trigger guard, trigger
    grip = Spine([(-0.004, 0.064, 0.0175, 0.0195, 0.0150), (-0.018, 0.010, 0.0165, 0.0195, 0.0155),
                  (-0.036, -0.045, 0.0165, 0.0200, 0.0158), (-0.050, -0.084, 0.0155, 0.0190, 0.0150)], p=3.6)
    K.skin("grip", grip, "polymer", na=48)
    K.skin("grip_cap", grip, "steel", u0=0.95, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.060), (0.100, 0.060), (0.090, 0.006), (0.068, -0.020), (-0.014, -0.024)], 0.0085,
           mat="titanium", bevel=0.0015, seg=3, holes=[[(0.020, 0.050), (0.088, 0.050), (0.080, 0.008), (0.062, -0.011), (0.008, -0.014)]])
    K.prof("trigger", [(0.036, 0.052), (0.045, 0.052), (0.042, 0.020), (0.034, 0.012), (0.030, 0.016), (0.036, 0.024)], 0.0055,
           mat="steel", bevel=0.0008)

    # ------------------------------------------------------------------ AX-K01 magazine prop (5 pips)
    mag = Spine([(0.126, 0.062, 0.0215, 0.0215, 0.0125), (0.148, -0.044, 0.0215, 0.0215, 0.0125)], p=7.0)
    K.skin("mag", mag, "gunmetal", na=48)
    K.skin("mag_base", mag, "steel", u0=0.93, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        z = -0.030 + i * 0.0125
        xc = 0.126 + (0.062 - z) * (0.022 / 0.106) + 0.010
        K.box(f"mag_pip{i}", xc - 0.004, xc + 0.004, z, z + 0.0075, 0.0010, y=0.0131, mat="glow_a", bevel=0.0, mirror=True)
    K.text("lbl_mag", "AX-K01", 0.124, 0.0340, 0.0050, -0.0133, mirror=True)

    # ------------------------------------------------------------------ backbone stock: one straight tube, three hex collars, hanging butt
    spine = Spine([(-0.386, 0.0960, 0.0160, 0.0160, 0.0140), (-0.250, 0.0960, 0.0160, 0.0160, 0.0145),
                   (-0.096, 0.0965, 0.0170, 0.0170, 0.0155)], p=6.0)
    K.skin("backbone", spine, "cerakote")
    K.skin("backbone_pad", spine, "carbon", x0=-0.370, x1=-0.130, a0=-60, a1=60, off=0.0003, thick=0.0012, skew0=S, skew1=-S)
    for i, x in enumerate((-0.322, -0.244, -0.170)):
        K.ring(f"collar{i}", x, 0.0245, 0.0172, 0.0100, z=0.0960, mat="gunmetal", segs=6, bevel=0.0008)
        K.ring(f"collar_s{i}", x, 0.0250, 0.0230, 0.0020, z=0.0960, mat="steel", segs=6)
    K.prof("butt", [(-0.376, 0.1150), (-0.394, 0.1120), (-0.402, 0.0000), (-0.392, -0.0130), (-0.374, -0.0090), (-0.370, 0.0780)],
           0.0360, mat="polymer", bevel=0.0040, seg=3)
    K.prof("butt_strip", [(-0.3955, 0.1000), (-0.4020, 0.0980), (-0.4070, 0.0300), (-0.4010, 0.0300)], 0.0200, mat="steel", bevel=0.0008)
    K.prof("butt_web", [(-0.372, 0.0790), (-0.330, 0.0820), (-0.330, 0.0880), (-0.372, 0.0880)], 0.0120, mat="titanium", bevel=0.0010)
    K.text("lbl_motto", "PROVEN, NOT PROMISED.", -0.300, 0.0930, 0.0030, -(0.0145 + 0.0002), mirror=True)

    # ------------------------------------------------------------------ hex-tube sensor pod (display light) + hologram
    PZ = TOP + 0.866 * 0.0105 - 0.0020
    K.tube("hud_pod", 0.000, 0.120, 0.0105, z=PZ, mat="gunmetal", segs=6, bevel=0.0008)
    K.ring("hud_lens", 0.1205, 0.0090, 0.0055, 0.0030, z=PZ, mat="steel", segs=6)
    K.ring("hud_eye", 0.1210, 0.0055, 0.0, 0.0020, z=PZ, mat="glow_c", segs=6)
    K.ring("hud_band", 0.030, 0.0112, 0.0095, 0.0060, z=PZ, mat="steel", segs=6)
    K.rod("hud_arm", (0.110, 0.0, PZ + 0.0080), (0.136, 0.0, 0.1480), 0.0018, mat="titanium")
    K.holo("hud", 0.138, 0.1660, 0.0560, 0.0380)
