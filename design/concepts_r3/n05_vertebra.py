# -*- coding: utf-8 -*-
"""N05 VERTEBRA — round 3 (NOIR). The comb.

Two parallel box rails are joined by nineteen thin upright fins, like a heat sink or a spine. Seen from
the side the gap reads as a fine comb with daylight between the fins; seen from above the fins' depth
swells and shrinks in one wave (widest at the middle of the rails). A cyan glow bar runs through the
comb. The muzzle is closed by a raked steel end frame, the stock is one solid sweeping slab with a
single raked slot. Fully original; a decorative, non-functional prop.
"""
import math
from axiom_kit import Spine

META = {
    "id": "N05",
    "name": "VERTEBRA",
    "tagline_ja": "背骨のくし。上下のレールを十九枚の薄い板がつなぎ、上から見ると板の奥行きが波を描く",
    "tagline_en": "The comb: nineteen thin upright fins tie the rails, and their depth swells in one wave seen from above",
    "silhouette": "a tall straight ladder-comb in front (fine daylight slits) closed by a raked end frame; a solid black body and a solid sweeping slab stock with one raked slot",
    "signature": ["19 thin upright fins with a wave envelope (widest mid-rail, standing proud of the rails)",
                  "closed muzzle: a raked steel end frame ties both rail tips",
                  "a mini comb of gold fins on the core inside the window"],
    "transform": "the fins fan open from the root to the muzzle like a ruffled spine while the two upper-rail plates slide forward on raked seams",
    "vfx": "the cyan bar inside the comb lights; at the flash a white wave runs through the fins from root to tip, then they cool to vermilion",
    "real_cues": ["heat-sink fin stacks", "box-section beams above and below a line", "matte black coatings (finish only)"],
    "designer": "Claude Opus (Industrial Design)",
}

TOP = 0.124
S = 0.60


def build(K):
    # ------------------------------------------------------------------ body: a low black box with flat flanks
    body = Spine([
        (-0.125, 0.0860, 0.0380, 0.0380, 0.0230),
        (-0.020, 0.0810, 0.0430, 0.0450, 0.0255),
        (0.180, 0.0820, 0.0420, 0.0440, 0.0250),
        (0.375, 0.0830, 0.0410, 0.0430, 0.0200),
    ], p=7.0)
    WX0, WX1 = 0.165, 0.275
    K.skin("body_rear", body, "cerakote", x1=WX0, skew1=S, na=48)
    K.skin("body_front", body, "cerakote", x0=WX1, skew0=S, skew1=-S, na=48)
    K.skin("bay_roof", body, "cerakote", x0=WX0 - 0.006, x1=WX1 + 0.006, a0=-87, a1=87, off=-0.0035, thick=0.0034, skew0=S, skew1=S)
    K.skin("bay_floor", body, "cerakote", x0=WX0 - 0.006, x1=WX1 + 0.006, a0=93, a1=267, off=-0.0035, thick=0.0034, skew0=S, skew1=S)
    CZ = body.point(body.u_at_x(0.22), 90.0)[2]
    # decorative core: a cyan bar carrying a mini comb of seven gold fins (ornament only)
    K.tube("core_bar", WX0 - 0.006, WX1 + 0.006, 0.0040, z=CZ, mat="glow_c", segs=12)
    for i in range(7):
        x = 0.184 + i * 0.012
        d = 0.012 + 0.008 * math.sin(math.pi * (i + 0.5) / 7)
        K.box(f"core_fin{i}", x, x + 0.0018, CZ - 0.011, CZ + 0.011, d, mat="gold", bevel=0.0003)
    K.skin("glass", body, "glass", x0=WX0 - 0.002, x1=WX1 + 0.002, a0=85, a1=95, off=-0.0012, thick=0.0012,
           skew0=S, skew1=S, mirror=True, bevel=0.0)
    K.skin("win_frame_u", body, "steel", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=84, a1=86, off=0.0002, thick=0.0010, skew0=S, skew1=S, mirror=True)
    K.skin("win_frame_l", body, "steel", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=94, a1=96, off=0.0002, thick=0.0010, skew0=S, skew1=S, mirror=True)

    # flank: movable cheek plates (raked seams), display, lines, labels
    K.skin("cheek", body, "gunmetal", x0=-0.100, x1=0.140, a0=97, a1=150, off=0.0004, thick=0.0022, skew0=S, skew1=S, mirror=True)
    K.skin("cheek_front", body, "gunmetal", x0=0.300, x1=0.350, a0=60, a1=120, off=0.0004, thick=0.0022, skew0=S, skew1=S, mirror=True)
    K.skin("top_deck", body, "steel", x0=-0.110, x1=0.355, a0=-14, a1=14, off=0.0003, thick=0.0012, skew0=-S, skew1=S)
    K.skin("display", body, "glow_c", x0=-0.095, x1=-0.060, a0=60, a1=80, off=0.0006, thick=0.0008, skew0=S, skew1=S, mirror=True)
    K.skin("flow_line", body, "glow_c", x0=-0.050, x1=WX0 - 0.012, a0=82.0, a1=83.0, off=0.0005, thick=0.0005, mirror=True)
    K.skin("pin_line", body, "label", x0=-0.110, x1=0.355, a0=156.0, a1=157.0, off=0.0004, thick=0.0005, mirror=True)
    y_lab = -(body.half_width(0.04) + 0.0004)
    K.text("lbl_name", "AXIOM-01", -0.040, 0.1040, 0.0080, y_lab, mirror=True)
    K.text("lbl_sub", "KINETIC DEMONSTRATOR", -0.040, 0.0965, 0.0030, y_lab, mirror=True)

    # ------------------------------------------------------------------ rails: two parallel box beams
    rail_u = Spine([(0.350, 0.1120, 0.0120, 0.0120, 0.0115), (0.928, 0.1120, 0.0120, 0.0120, 0.0110)], p=7.0)
    rail_l = Spine([(0.350, 0.0540, 0.0120, 0.0120, 0.0115), (0.908, 0.0540, 0.0120, 0.0120, 0.0110)], p=7.0)
    K.skin("rail_upper", rail_u, "titanium", x1=0.928, skew1=1.0, na=40)
    K.skin("rail_lower", rail_l, "titanium", x1=0.908, skew1=1.0, na=40)
    K.skin("conductor_u", rail_u, "gold", x0=0.385, x1=0.900, a0=165, a1=195, off=0.0002, thick=0.0010)
    K.skin("conductor_l", rail_l, "gold", x0=0.385, x1=0.880, a0=-15, a1=15, off=0.0002, thick=0.0010)
    K.skin("rail_line", rail_l, "glow_c", x0=0.392, x1=0.860, a0=96.0, a1=97.0, off=0.0005, thick=0.0005, mirror=True)
    for i, (xa, xb) in enumerate(((0.395, 0.585), (0.597, 0.790))):
        K.skin(f"rail_plate{i}", rail_u, "gunmetal", x0=xa, x1=xb, a0=-82, a1=82, off=0.0004, thick=0.0026, skew0=-S, skew1=-S)
    K.text("lbl_rail", "RAIL 05", 0.420, 0.0500, 0.0045, -(0.0115 + 0.0005), mirror=True)

    # SIGNATURE: the comb — 19 thin upright fins, depth follows one wave (top view)
    LT, UB = 0.0660, 0.1000
    N = 19
    for i in range(N):
        x = 0.402 + i * 0.0250
        t = i / (N - 1)
        depth = 0.018 + 0.044 * math.sin(math.pi * t)
        K.box(f"fin{i}", x, x + 0.0025, LT - 0.002, UB + 0.002, depth, mat="gunmetal", bevel=0.0005)
        # bare steel edge strips on the outer faces of every fin (seen from the hero / top views)
        K.box(f"fin_edge{i}", x - 0.0002, x + 0.0027, LT + 0.004, UB - 0.004, 0.0006, y=-(0.5 * depth + 0.0001),
              mat="steel", bevel=0.0, mirror=True)
    # cyan glow bar low in the comb, so the slits above it stay open daylight
    K.tube("comb_bar", 0.360, 0.878, 0.0020, z=LT + 0.0055, mat="glow_c", segs=10)
    K.lathe("comb_root", [(0.360, 0.0065), (0.382, 0.0048), (0.392, 0.0024)], z=LT + 0.0055, mat="gold", segs=6)
    K.skin("tip_u", rail_u, "steel", x0=0.900, x1=0.928, a0=0, a1=359.9, off=0.0004, thick=0.0010, skew0=1.0, skew1=1.0)
    K.skin("tip_l", rail_l, "steel", x0=0.880, x1=0.908, a0=0, a1=359.9, off=0.0004, thick=0.0010, skew0=1.0, skew1=1.0)

    # SIGNATURE: closed muzzle — a raked steel end frame tying both rail tips
    K.prof("end_frame", [(0.858, LT - 0.004), (0.874, LT - 0.004), (0.908, UB + 0.004), (0.892, UB + 0.004)], 0.0260,
           mat="steel", bevel=0.0010)
    K.sphere("end_core", 0.883, 0.083, 0.0040, mat="glow_w", n=14)

    # yoke at the rail root and a low fore keel (support-hand rest)
    K.prof("yoke", [(0.335, 0.0380), (0.365, 0.0380), (0.400, 0.1250), (0.335, 0.1250)], 0.0420, mat="gunmetal", bevel=0.0020)
    K.cyl_y("yoke_bolt_u", 0.352, 0.1120, 0.0040, 0.0450, mat="steel", bevel=0.0, n=6)
    K.cyl_y("yoke_bolt_l", 0.346, 0.0540, 0.0040, 0.0450, mat="steel", bevel=0.0, n=6)
    K.prof("keel", [(0.200, 0.0300), (0.420, 0.0300), (0.440, 0.0440), (0.180, 0.0460)], 0.0320, mat="graphite", bevel=0.0035, seg=3)

    # ------------------------------------------------------------------ grip, trigger guard, trigger
    grip = Spine([(-0.004, 0.062, 0.0175, 0.0195, 0.0150), (-0.018, 0.010, 0.0165, 0.0195, 0.0155),
                  (-0.036, -0.045, 0.0165, 0.0200, 0.0158), (-0.050, -0.084, 0.0155, 0.0190, 0.0150)], p=3.6)
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "steel", u0=0.95, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.050), (0.100, 0.050), (0.090, 0.004), (0.068, -0.020), (-0.014, -0.024)], 0.0085,
           mat="titanium", bevel=0.0015, holes=[[(0.020, 0.040), (0.088, 0.040), (0.080, 0.006), (0.062, -0.011), (0.008, -0.014)]])
    K.prof("trigger", [(0.036, 0.042), (0.045, 0.042), (0.042, 0.018), (0.034, 0.010), (0.030, 0.014), (0.036, 0.022)], 0.0055, mat="steel", bevel=0.0008)

    # ------------------------------------------------------------------ AX-K01 magazine prop (5 pips)
    mag = Spine([(0.126, 0.055, 0.0215, 0.0215, 0.0125), (0.148, -0.044, 0.0215, 0.0215, 0.0125)], p=7.0)
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "steel", u0=0.93, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        z = -0.030 + i * 0.0125
        xc = 0.126 + (0.055 - z) * (0.022 / 0.099) + 0.010
        K.box(f"mag_pip{i}", xc - 0.004, xc + 0.004, z, z + 0.0075, 0.0010, y=0.0131, mat="glow_a", bevel=0.0, mirror=True)
    K.text("lbl_mag", "AX-K01", 0.124, 0.0340, 0.0050, -0.0133, mirror=True)

    # ------------------------------------------------------------------ stock: one solid sweeping slab with a raked slot
    K.prof("stock", [(-0.395, 0.1240), (-0.110, 0.1240), (-0.110, 0.0520), (-0.392, -0.0040), (-0.400, 0.0000)], 0.0360,
           mat="cerakote", bevel=0.0040, seg=2,
           holes=[[(-0.330, 0.0300), (-0.205, 0.0560), (-0.180, 0.0960), (-0.305, 0.0700)]])
    K.prof("stock_cheek", [(-0.360, 0.1250), (-0.150, 0.1250), (-0.150, 0.1060), (-0.360, 0.1060)], 0.0380, mat="carbon", bevel=0.0015)
    K.prof("stock_rib", [(-0.300, 0.0263), (-0.140, 0.0583), (-0.140, 0.0623), (-0.300, 0.0303)], 0.0372, mat="graphite", bevel=0.0)
    K.text("lbl_stock", "PROVEN, NOT PROMISED.", -0.330, 0.1095, 0.0030, -0.0192, mirror=True)
    K.prof("butt", [(-0.392, 0.1240), (-0.410, 0.1200), (-0.414, 0.0040), (-0.404, -0.0100), (-0.392, -0.0040)], 0.0400,
           mat="polymer", bevel=0.0050, seg=3)
    K.prof("butt_plate", [(-0.409, 0.1160), (-0.4155, 0.1130), (-0.4195, 0.0500), (-0.4135, 0.0500)], 0.0240, mat="steel", bevel=0.0010)

    # ------------------------------------------------------------------ low sensor pod (display light) and hologram
    pod = Spine([(-0.010, 0.1230, 0.0010, 0.0010, 0.0040), (0.025, 0.1310, 0.0080, 0.0080, 0.0110),
                 (0.110, 0.1320, 0.0085, 0.0085, 0.0115), (0.140, 0.1315, 0.0080, 0.0080, 0.0110)], p=6.0)
    K.skin("hud_pod", pod, "gunmetal", skew1=-S)
    K.ring("hud_lens", 0.1395, 0.0064, 0.0040, 0.0028, z=0.1315, mat="steel", segs=6)
    K.ring("hud_eye", 0.1392, 0.0040, 0.0, 0.0018, z=0.1315, mat="glow_c", segs=6)
    K.rod("hud_arm", (0.128, 0.0, 0.1395), (0.156, 0.0, 0.1530), 0.0018, mat="titanium")
    K.holo("hud", 0.158, 0.1720, 0.0560, 0.0380)
