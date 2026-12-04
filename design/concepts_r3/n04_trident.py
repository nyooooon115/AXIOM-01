# -*- coding: utf-8 -*-
"""N04 TRIDENT — round 3 (NOIR).

Three rails in a triangle seen from the front: one upper rail on the centre line and two lower rails side by side.
Daylight shows in the side view (between the upper rail and the lower pair) and in the top view (between the upper
rail and each lower rail). Four open steel A-frames tie the three rails together with spacing that closes up towards
the muzzle, a thin cyan filament runs through their open centres, and the muzzle ends in a raked triangular frame.
The stock is an open triangular truss. Fully original outline; a decorative, non-functional prop.
"""
from axiom_kit import Spine

META = {
    "id": "N04",
    "name": "TRIDENT",
    "tagline_ja": "三本のレールを三角形に組んだ形。上からも横からも透けて見え、銃口は斜めの三角枠で終わる",
    "tagline_en": "Three rails in a triangle: daylight from the side and from above, four open A-frames and a raked triangular muzzle frame",
    "silhouette": "long and low; one upper rail over a pair of lower rails; a raked triangular frame closes the muzzle; open triangular truss stock",
    "signature": ["triangular three-rail section tied by four open steel A-frames (spacing closes up towards the muzzle)",
                  "raked triangular muzzle frame with a steel bezel",
                  "cyan filament threaded through the open centres of the A-frames",
                  "open triangular truss stock"],
    "transform": "the armour plates on the three rails slide forward on raked seams; the lower rails part sideways by a few millimetres and the A-frames turn 30 degrees, one after another, from the root to the muzzle",
    "vfx": "the cyan filament brightens from the root to the muzzle; at the flash the triangular muzzle frame rings white-hot, then cools to vermilion and dark copper",
    "real_cues": ["triangular truss booms and lattice towers (structure only)",
                  "matte black coatings with bare machined faces (finish only)"],
    "designer": "Claude Opus (Industrial Design)",
}

TOP = 0.118     # the one top line
S = 0.60        # 30-degree rake for seams
RK = 0.577      # tan(30): rake of the muzzle frame plane
YL = 0.032      # lower rails, half spacing
ZU, ZL = 0.106, 0.058
ZC = (ZU + 2 * ZL) / 3.0     # centroid of the rail triangle
XF = 0.898                   # muzzle frame (at the centroid height)


def tri(scale):
    """Triangle through the three rail centres, scaled about their centroid; as (y, z) points."""
    return [(0.0, ZC + (ZU - ZC) * scale), (YL * scale, ZC + (ZL - ZC) * scale), (-YL * scale, ZC + (ZL - ZC) * scale)]


def frame(K, name, x, s_out, s_in, t, mat, rake=0.0, bevel=0.0012):
    """Flat triangular frame in the YZ plane (open in the middle), optionally raked about Y."""
    ob = K.prof(name, tri(s_out), t, mat=mat, bevel=bevel, holes=[tri(s_in)])
    K.place(ob, rot=(0.0, 0.0, 90.0))
    K.place(ob, move=(x, 0.0, 0.0))
    if rake:
        K.place(ob, rot=(0.0, rake, 0.0), about=(x, 0.0, ZC))
    return ob


def build(K):
    # ------------------------------------------------------------------ body: a wide machined billet with a 45-degree nose
    body = Spine([
        (-0.110, 0.0960, 0.0220, 0.0200, 0.0180),
        (-0.040, 0.0900, 0.0280, 0.0300, 0.0250),
        (0.080, 0.0850, 0.0330, 0.0380, 0.0340),
        (0.240, 0.0845, 0.0335, 0.0400, 0.0400),
        (0.380, 0.0845, 0.0335, 0.0400, 0.0410),
    ], p=6.5)
    WX0, WX1 = 0.150, 0.252
    XN = 0.352
    K.skin("body_rear", body, "cerakote", x1=WX0, skew1=S)
    K.skin("body_front", body, "cerakote", x0=WX1, x1=XN, skew0=S, skew1=1.0)
    K.skin("bay_roof", body, "cerakote", x0=WX0, x1=WX1, a0=-84, a1=84, off=-0.003, thick=0.003, skew0=S, skew1=S)
    K.skin("bay_floor", body, "cerakote", x0=WX0, x1=WX1, a0=96, a1=264, off=-0.003, thick=0.003, skew0=S, skew1=S)
    # decorative core: a cyan bar inside a triangle of three gold rods with three steel collars (ornament only)
    CZ = body.point(body.u_at_x(0.20), 90.0)[2]
    K.tube("core_bar", WX0 - 0.004, WX1 + 0.004, 0.0045, z=CZ, mat="glow_c", segs=12)
    for k, (cy, cz) in enumerate(((0.0, 0.0105), (0.0091, -0.0052), (-0.0091, -0.0052))):
        K.rod(f"core_rod{k}", (WX0 - 0.002, cy, CZ + cz), (WX1 + 0.002, cy, CZ + cz), 0.0022, mat="gold", n=8)
    for k, xc in enumerate((0.168, 0.200, 0.232)):
        ob = K.prof(f"core_collar{k}", [(0.0, 0.0165), (0.0143, -0.0083), (-0.0143, -0.0083)], 0.004, mat="steel", bevel=0.0006,
                    holes=[[(0.0, 0.0115), (0.0100, -0.0058), (-0.0100, -0.0058)]])
        K.place(ob, rot=(0.0, 0.0, 90.0))
        K.place(ob, move=(xc, 0.0, CZ))
    K.skin("glass", body, "glass", x0=WX0, x1=WX1, a0=84, a1=96, off=-0.0012, thick=0.0012, skew0=S, skew1=S, mirror=True, bevel=0.0)
    K.skin("win_frame", body, "steel", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=81.5, a1=84, off=0.0002, thick=0.0010, skew0=S, skew1=S, mirror=True)

    # flank plates, deck, display, lines, labels
    K.skin("cheek", body, "gunmetal", x0=-0.030, x1=0.136, a0=72, a1=108, off=0.0004, thick=0.0022, skew0=-S, skew1=S, mirror=True)
    K.skin("cheek_front", body, "gunmetal", x0=0.268, x1=0.322, a0=72, a1=108, off=0.0004, thick=0.0022, skew0=S, skew1=1.0, mirror=True)
    K.skin("top_deck", body, "graphite", x0=-0.094, x1=0.330, a0=-24, a1=24, off=0.0003, thick=0.0012, skew0=-S, skew1=1.0)
    K.skin("display", body, "glow_c", x0=-0.086, x1=-0.050, a0=86, a1=96, off=0.0006, thick=0.0008, skew0=S, skew1=S, mirror=True)
    K.skin("flow_line", body, "glow_c", x0=-0.094, x1=WX0 - 0.012, a0=62.0, a1=63.2, off=0.0005, thick=0.0005, mirror=True)
    K.skin("pin_line", body, "label", x0=-0.094, x1=0.330, a0=118.0, a1=119.0, off=0.0004, thick=0.0005, mirror=True)
    y_lab = -(body.half_width(0.05) + 0.0004 + 0.0022 + 0.0002)
    K.text("lbl_name", "AXIOM-01", 0.010, 0.0880, 0.0080, y_lab, mirror=True)
    K.text("lbl_sub", "KINETIC DEMONSTRATOR  /  PROTOTYPE 04", 0.010, 0.0795, 0.0030, y_lab, mirror=True)
    K.box("lbl_block", -0.018, -0.006, 0.0795, 0.0960, 0.0006, y=y_lab, mat="label", bevel=0.0, mirror=True)

    # ------------------------------------------------------------------ three rails, tips cut on the raked muzzle-frame plane
    rail_u = Spine([(0.300, ZU, 0.0120, 0.0120, 0.0095), (0.960, ZU, 0.0120, 0.0120, 0.0095)], p=7.0)
    rail_l = Spine([(0.300, ZL, 0.0105, 0.0105, 0.0095), (0.960, ZL, 0.0105, 0.0105, 0.0095)], p=7.0)
    x_cut = lambda z: XF + 0.020 + RK * (z - ZC)                     # 12 mm in front of the frame face
    XU, XL = x_cut(ZU), x_cut(ZL)
    K.skin("rail_upper", rail_u, "titanium", x1=XU, skew1=RK)
    K.skin("rail_lower", rail_l, "titanium", x1=XL, skew1=RK, y=YL, mirror=True)
    K.skin("tip_u", rail_u, "steel", x0=XU - 0.016, x1=XU, a0=0, a1=359.9, off=0.0004, thick=0.0010, skew0=RK, skew1=RK)
    K.skin("tip_l", rail_l, "steel", x0=XL - 0.016, x1=XL, a0=0, a1=359.9, off=0.0004, thick=0.0010, skew0=RK, skew1=RK, y=YL, mirror=True)
    K.skin("conductor_u", rail_u, "gold", x0=0.372, x1=0.870, a0=160, a1=200, off=0.0002, thick=0.0010)
    K.skin("conductor_l", rail_l, "gold", x0=0.372, x1=0.850, a0=20, a1=62, off=0.0002, thick=0.0010, y=YL, mirror=True)
    K.skin("rail_line", rail_u, "glow_c", x0=0.372, x1=0.880, a0=95.0, a1=96.6, off=0.0005, thick=0.0005, mirror=True)

    # four open A-frames, spacing closing up towards the muzzle (0.150 / 0.125 / 0.100)
    XA = (0.440, 0.590, 0.715, 0.815)
    for i, xa in enumerate(XA):
        frame(K, f"aframe{i}", xa, 1.36, 0.72, 0.0080, "steel")
        K.sphere(f"aframe{i}_node", xa, ZU - 0.0135, 0.0024, mat="gold", n=12)
    # movable armour: plates between the A-frames on the upper rail (top) and on the outer faces of the lower rails
    spans = ((0.452, 0.578), (0.602, 0.703), (0.727, 0.803))
    for i, (xa, xb) in enumerate(spans):
        K.skin(f"plate_u{i}", rail_u, "gunmetal", x0=xa, x1=xb, a0=-78, a1=78, off=0.0004, thick=0.0026, skew0=-S, skew1=-S)
        K.skin(f"plate_l{i}", rail_l, "gunmetal", x0=xa, x1=xb, a0=232, a1=308, off=0.0004, thick=0.0026, skew0=-1.0, skew1=-1.0,
               y=YL, mirror=True)
    y_rail = -(YL + 0.0095 + 0.0004 + 0.0026 + 0.0002)
    K.text("lbl_rail", "RAIL 3", 0.470, ZL - 0.0025, 0.0045, y_rail, mirror=True)

    # raked triangular muzzle frame (gunmetal) with a steel bezel and a white-hot node at the centre
    frame(K, "muzzle_frame", XF, 1.38, 0.80, 0.0160, "gunmetal", rake=30.0, bevel=0.0020)
    frame(K, "muzzle_bezel", XF + 0.0005, 0.84, 0.66, 0.0200, "steel", rake=30.0, bevel=0.0006)
    # cyan filament through the open A-frame centres (display light only)
    K.tube("filament", 0.380, XF - 0.010, 0.0019, z=ZC, mat="glow_c", segs=10)
    K.lathe("emitter", [(0.356, 0.0085), (0.374, 0.0060), (0.386, 0.0016)], z=ZC, mat="gold", segs=6)
    K.sphere("node", XF - 0.012, ZC, 0.0042, mat="glow_w", n=16)

    # rail yoke: a raked collar where the three rails leave the body
    K.prof("yoke", [(0.300, 0.0445), (0.336, 0.0445), (0.382, 0.1180), (0.300, 0.1180)], 0.0880, mat="gunmetal", bevel=0.0022)
    K.cyl_y("yoke_bolt_u", 0.346, ZU, 0.0036, 0.0900, mat="steel", bevel=0.0, n=6)
    K.cyl_y("yoke_bolt_l", 0.318, ZL, 0.0036, 0.0900, mat="steel", bevel=0.0, n=6)

    # fore keel (support-hand rest)
    K.prof("keel", [(0.190, 0.0290), (0.300, 0.0290), (0.330, 0.0480), (0.170, 0.0560)], 0.0420, mat="graphite", bevel=0.0035, seg=3)

    # ------------------------------------------------------------------ grip, trigger guard, trigger
    grip = Spine([(-0.004, 0.064, 0.0175, 0.0195, 0.0150), (-0.018, 0.010, 0.0165, 0.0195, 0.0155),
                  (-0.036, -0.045, 0.0165, 0.0200, 0.0158), (-0.050, -0.084, 0.0155, 0.0190, 0.0150)], p=3.6)
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "steel", u0=0.95, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.058), (0.100, 0.058), (0.090, 0.006), (0.068, -0.020), (-0.014, -0.024)], 0.0085,
           mat="titanium", bevel=0.0015, holes=[[(0.020, 0.048), (0.088, 0.048), (0.080, 0.008), (0.062, -0.011), (0.008, -0.014)]])
    K.prof("trigger", [(0.036, 0.049), (0.045, 0.049), (0.042, 0.020), (0.034, 0.012), (0.030, 0.016), (0.036, 0.024)], 0.0055, mat="steel", bevel=0.0008)

    # ------------------------------------------------------------------ AX-K01 magazine prop (5 pips)
    mag = Spine([(0.126, 0.056, 0.0215, 0.0215, 0.0125), (0.148, -0.044, 0.0215, 0.0215, 0.0125)], p=7.0)
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "steel", u0=0.93, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        z = -0.030 + i * 0.0125
        xc = 0.126 + (0.056 - z) * (0.022 / 0.100) + 0.010
        K.box(f"mag_pip{i}", xc - 0.004, xc + 0.004, z, z + 0.0075, 0.0010, y=0.0131, mat="glow_a", bevel=0.0, mirror=True)
    K.text("lbl_mag", "AX-K01", 0.124, 0.0300, 0.0050, -0.0133, mirror=True)

    # ------------------------------------------------------------------ stock: open triangular truss
    comb = Spine([(-0.392, 0.1040, 0.0140, 0.0140, 0.0140), (-0.100, 0.1040, 0.0140, 0.0140, 0.0160)], p=6.0)
    K.skin("comb", comb, "cerakote")
    K.skin("comb_pad", comb, "carbon", x0=-0.340, x1=-0.150, a0=-70, a1=70, off=0.0004, thick=0.0016, skew0=S, skew1=-S)
    strut = Spine([(-0.386, 0.0040, 0.0070, 0.0070, 0.0085), (-0.052, -0.0770, 0.0070, 0.0070, 0.0085)], p=5.0)
    K.skin("strut", strut, "titanium")
    # one diagonal brace splits the opening into two triangles
    K.prof("brace", [(-0.246, 0.0920), (-0.230, 0.0920), (-0.150, -0.0450), (-0.168, -0.0410)], 0.0100, mat="gunmetal", bevel=0.0012)
    K.prof("brace_node", [(-0.258, 0.0915), (-0.214, 0.0915), (-0.236, 0.0760)], 0.0140, mat="steel", bevel=0.0010)
    K.prof("butt", [(-0.380, 0.1180), (-0.398, 0.1130), (-0.404, 0.0050), (-0.394, -0.0100), (-0.376, -0.0060)], 0.0320,
           mat="polymer", bevel=0.0050, seg=3)
    K.prof("butt_plate", [(-0.397, 0.1110), (-0.4035, 0.1080), (-0.4085, 0.0600), (-0.4030, 0.0600)], 0.0220, mat="steel", bevel=0.0010)

    # ------------------------------------------------------------------ low diamond-section sensor pod and hologram (display only)
    pod = Spine([(0.010, 0.1190, 0.0010, 0.0010, 0.0030, 1.4, 1.4), (0.040, 0.1260, 0.0080, 0.0080, 0.0110, 1.4, 1.4),
                 (0.128, 0.1260, 0.0080, 0.0080, 0.0110, 1.4, 1.4), (0.150, 0.1260, 0.0060, 0.0060, 0.0080, 1.4, 1.4)], p=1.4)
    K.skin("hud_pod", pod, "gunmetal", skew1=-S)
    ob = K.prof("hud_eye", [(0.0, 0.0050), (0.0045, -0.0028), (-0.0045, -0.0028)], 0.0020, mat="glow_c", bevel=0.0)
    K.place(ob, rot=(0.0, 0.0, 90.0))
    K.place(ob, move=(0.1505, 0.0, 0.1262))
    K.rod("hud_arm", (0.120, 0.0, 0.1320), (0.170, 0.0, 0.1480), 0.0018, mat="titanium")
    K.holo("hud", 0.172, 0.1650, 0.0560, 0.0360)
