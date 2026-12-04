# -*- coding: utf-8 -*-
"""N03 BASTION - round 3 (NOIR). The bullpup slab.

All the mass sits behind the grip: one long flat-flanked box runs from the butt to just ahead of the grip
and IS the stock. The viewing window and the AX-K01 magazine prop live behind the grip. The slab is split
by one long diagonal into two blacks (matte cerakote above, gunmetal below) with a cyan line on the split.
The two rails leave the slab through a 45-degree wedge nose, and the muzzle repeats the same 45-degree cut.
In the gap: three open steel diamonds that shrink and spread towards the muzzle (ornament only).
Fully original outline; a decorative, non-functional prop.
"""
from axiom_kit import Spine

META = {
    "id": "N03",
    "name": "BASTION",
    "tagline_ja": "重さを握りの後ろに集めた黒い箱。長い斜め線で上下二色に塗り分け、45度のくさび鼻からレールが伸びる",
    "tagline_en": "A rear-heavy black slab split by one long diagonal into two blacks; the rails leave through a 45-degree wedge nose",
    "silhouette": "a tall flat box from the butt to just ahead of the grip, then two low rails for the front 60 %; 45-degree wedge nose and a matching 45-degree muzzle cut",
    "signature": ["one long diagonal two-black split with a cyan line on it", "45-degree wedge nose echoed by the 45-degree muzzle cut",
                  "three open steel diamonds in the gap, shrinking and spreading towards the muzzle"],
    "transform": "the upper slab (cerakote) slides back along the diagonal seam to open the window wider; the two rail plates slide forward on their 45-degree seams",
    "vfx": "the cyan line runs up the diagonal split, jumps into the rails and lights the three diamonds one after another, white-hot at the last one",
    "real_cues": ["bullpup layouts with the magazine behind the grip (layout only)", "two-tone matte black coatings",
                  "machined wedge faces on precision equipment"],
    "designer": "Claude Opus (Industrial Design)",
}

S = 0.60        # 30-degree rake (window ends)
W45 = 1.00      # 45-degree rake (wedge nose, muzzle cut, rail plates)
ZC = 0.0855     # slab centre line
HW = 0.0360     # slab half-width (constant: flat flanks)
XN = 0.080      # wedge nose (at the centre line)
Y_PL0 = HW - 0.0002   # inner face of the gunmetal flank plates
T_PL = 0.0018         # plate thickness
Y_PL1 = Y_PL0 + T_PL  # outer face

# the diagonal split: from the butt's bottom corner up to the wedge face near the top
DX0, DZ0, DX1, DZ1 = -0.490, 0.0460, 0.1145, 0.1200
M = (DZ1 - DZ0) / (DX1 - DX0)


def zd(x):
    return DZ0 + M * (x - DX0)


def raked_hit(a):
    """Where the raked line x = a + S*(z - ZC) meets the diagonal: returns (x, z)."""
    x = (a + S * (DZ0 - M * DX0 - ZC)) / (1.0 - S * M)
    return x, zd(x)


def build(K):
    # ------------------------------------------------------------------ slab: the stock and the body in one box
    slab = Spine([
        (-0.500, ZC - 0.001, 0.0420, 0.0450, HW),
        (-0.430, ZC - 0.001, 0.0445, 0.0465, HW),
        (-0.200, ZC, 0.0450, 0.0470, HW),
        (0.000, ZC, 0.0445, 0.0460, HW),
        (0.100, ZC, 0.0440, 0.0440, HW),
    ], p=7.0)
    WX0, WX1 = -0.370, -0.255
    K.skin("slab_rear", slab, "cerakote", x1=WX0, skew1=S)
    K.skin("slab_front", slab, "cerakote", x0=WX1, x1=XN, skew0=S, skew1=W45)
    K.skin("bay_roof", slab, "cerakote", x0=WX0, x1=WX1, a0=-84, a1=84, off=-0.004, thick=0.004, skew0=S, skew1=S)
    K.skin("bay_floor", slab, "cerakote", x0=WX0, x1=WX1, a0=96, a1=264, off=-0.004, thick=0.004, skew0=S, skew1=S)
    K.skin("glass", slab, "glass", x0=WX0, x1=WX1, a0=84, a1=96, off=-0.0012, thick=0.0012, skew0=S, skew1=S, mirror=True, bevel=0.0)
    K.skin("win_frame_t", slab, "steel", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=81.5, a1=84, off=0.0002, thick=0.0010, skew0=S, skew1=S, mirror=True)
    K.skin("win_frame_b", slab, "steel", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=96, a1=98.5, off=0.0002, thick=0.0010, skew0=S, skew1=S, mirror=True)
    # decorative core: a cyan bar threaded through three gold diamonds (ornament)
    K.tube("core_bar", WX0 - 0.010, WX1 + 0.010, 0.0042, z=ZC, mat="glow_c", segs=12)
    for i, (x, r) in enumerate(((-0.338, 0.0150), (-0.312, 0.0125), (-0.290, 0.0100))):
        K.prof(f"core_dia{i}", [(x - r, ZC), (x, ZC + r), (x + r, ZC), (x, ZC - r)], 0.0040, mat="gold", bevel=0.0006)
    # steel band on the wedge edge
    K.skin("nose_band", slab, "steel", x0=XN - 0.007, x1=XN, a0=0, a1=359.9, off=0.0003, thick=0.0010, skew0=W45, skew1=W45)

    # ------------------------------------------------------------------ the diagonal two-black split (gunmetal plates below it)
    xr_b = WX0 - 0.008 + S * (0.045 - ZC)
    xr_d, zr_d = raked_hit(WX0 - 0.008)
    xf_b = WX1 + 0.008 + S * (0.045 - ZC)
    xf_d, zf_d = raked_hit(WX1 + 0.008)
    xw_b = XN + W45 * (0.045 - ZC)
    yc = Y_PL0 + 0.5 * T_PL
    K.prof("split_rear", [(-0.490, 0.045), (xr_b, 0.045), (xr_d, zr_d), (-0.490, zd(-0.490))], T_PL, y=-yc,
           mat="gunmetal", bevel=0.0005, mirror=True)
    K.prof("split_front", [(xf_b, 0.045), (xw_b, 0.045), (DX1 - 0.001, DZ1 - 0.001), (xf_d, zf_d)], T_PL, y=-yc,
           mat="gunmetal", bevel=0.0005, mirror=True)
    yl = Y_PL1 + 0.0003

    def line(name, xa, xb):
        K.prof(name, [(xa, zd(xa) - 0.0008), (xb, zd(xb) - 0.0008), (xb, zd(xb) + 0.0008), (xa, zd(xa) + 0.0008)],
               0.0006, y=-yl, mat="glow_c", bevel=0.0, mirror=True)
    line("split_line_r", -0.486, xr_d - 0.002)
    line("split_line_f", xf_d + 0.002, DX1 - 0.006)

    # top deck (movable armour) and the display, labels
    K.skin("top_deck", slab, "graphite", x0=-0.240, x1=0.060, a0=-24, a1=24, off=0.0003, thick=0.0015, skew0=-S, skew1=W45)
    K.skin("butt_deck", slab, "graphite", x0=-0.488, x1=-0.390, a0=-24, a1=24, off=0.0003, thick=0.0015, skew0=-S, skew1=S)
    K.prof("display", [(-0.472, 0.100), (-0.434, 0.100), (-0.4256, 0.114), (-0.4636, 0.114)], 0.0008, y=-(HW + 0.0003),
           mat="glow_c", bevel=0.0, mirror=True)
    y_lab = -(HW + 0.0002)
    K.text("lbl_name", "AXIOM-01", -0.232, 0.1065, 0.0080, y_lab, mirror=True)
    K.text("lbl_sub", "KINETIC DEMONSTRATOR", -0.232, 0.0990, 0.0030, y_lab, mirror=True)
    K.text("lbl_motto", "PROVEN, NOT PROMISED.", -0.205, 0.0520, 0.0028, -(Y_PL1 + 0.0001), mirror=True)

    # ------------------------------------------------------------------ rails: two low box beams out of the wedge
    rail_u = Spine([(-0.020, 0.1135, 0.0115, 0.0115, 0.0110), (0.450, 0.1135, 0.0115, 0.0115, 0.0110),
                    (0.840, 0.1135, 0.0115, 0.0115, 0.0108)], p=7.0)
    rail_l = Spine([(-0.020, 0.0600, 0.0105, 0.0105, 0.0100), (0.450, 0.0600, 0.0105, 0.0105, 0.0100),
                    (0.840, 0.0600, 0.0105, 0.0105, 0.0098)], p=7.0)
    TIP = (0.838, 0.125)
    XU = TIP[0] - W45 * (TIP[1] - 0.1135)
    XL = TIP[0] - W45 * (TIP[1] - 0.0600)
    K.skin("rail_upper", rail_u, "titanium", x1=XU, skew1=W45)
    K.skin("rail_lower", rail_l, "titanium", x1=XL, skew1=W45)
    K.skin("tip_u", rail_u, "steel", x0=XU - 0.036, x1=XU, a0=0, a1=359.9, off=0.0004, thick=0.0010, skew0=W45, skew1=W45)
    K.skin("tip_l", rail_l, "steel", x0=XL - 0.030, x1=XL, a0=0, a1=359.9, off=0.0004, thick=0.0010, skew0=W45, skew1=W45)
    K.skin("conductor_u", rail_u, "gold", x0=0.130, x1=0.780, a0=165, a1=195, off=0.0002, thick=0.0010)
    K.skin("conductor_l", rail_l, "gold", x0=0.110, x1=0.720, a0=-15, a1=15, off=0.0002, thick=0.0010)
    K.skin("rail_line", rail_u, "glow_c", x0=0.150, x1=0.790, a0=104.0, a1=106.0, off=0.0005, thick=0.0005, mirror=True)
    for i, (xa, xb) in enumerate(((0.150, 0.430), (0.442, 0.720))):
        K.skin(f"rail_plate{i}", rail_u, "gunmetal", x0=xa, x1=xb, a0=-82, a1=82, off=0.0004, thick=0.0026, skew0=W45, skew1=W45)
    K.text("lbl_rail", "RAIL 03", 0.300, 0.1100, 0.0042, -(0.0110 + 0.0004 + 0.0026 + 0.0002), mirror=True)

    # gap ornament: three open steel diamonds, smaller and further apart towards the muzzle
    GL, GU = 0.0695, 0.1030
    GM = 0.5 * (GL + GU)
    for i, (x, r) in enumerate(((0.250, 0.034), (0.450, 0.029), (0.680, 0.024))):
        ri = r - 0.010
        hz = (GU - GL) * 0.5
        hzi = hz - 0.0075
        K.prof(f"diamond{i}", [(x - r, GM), (x, GU), (x + r, GM), (x, GL)], 0.0180, mat="steel", bevel=0.0008,
               holes=[[(x - ri, GM), (x, GM - hzi), (x + ri, GM), (x, GM + hzi)]])
        K.cyl_y(f"diamond{i}_nut_u", x, GU - 0.0005, 0.0035, 0.0200, mat="gold", bevel=0.0, n=6)
        K.cyl_y(f"diamond{i}_nut_l", x, GL + 0.0005, 0.0035, 0.0200, mat="gold", bevel=0.0, n=6)
    xe = XN + W45 * (GM - ZC)
    K.lathe("emitter", [(xe - 0.004, 0.0105), (xe + 0.014, 0.0070), (xe + 0.030, 0.0016)], z=GM, mat="gold", segs=6)
    K.sphere("emitter_core", xe + 0.027, GM, 0.0034, mat="glow_w", n=16)

    # support-hand rest under the lower rail (graphite, 45-degree ends)
    K.prof("fore_rest", [(0.180, 0.0515), (0.400, 0.0515), (0.382, 0.0335), (0.198, 0.0335)], 0.0300, mat="graphite", bevel=0.0035, seg=2)
    for i in range(3):
        x = 0.236 + 0.050 * i
        K.prof(f"rest_groove{i}", [(x, 0.0355), (x + 0.004, 0.0355), (x + 0.020, 0.0505), (x + 0.016, 0.0505)], 0.0310,
               mat="titanium", bevel=0.0)

    # ------------------------------------------------------------------ grip, trigger guard, trigger (hand zone kept free)
    grip = Spine([(-0.004, 0.064, 0.0175, 0.0195, 0.0150), (-0.018, 0.010, 0.0165, 0.0195, 0.0155),
                  (-0.036, -0.045, 0.0165, 0.0200, 0.0158), (-0.050, -0.084, 0.0155, 0.0190, 0.0150)], p=3.6)
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "steel", u0=0.95, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.060), (0.100, 0.060), (0.090, 0.006), (0.068, -0.020), (-0.014, -0.024)], 0.0085,
           mat="titanium", bevel=0.0015, holes=[[(0.020, 0.043), (0.086, 0.043), (0.080, 0.008), (0.062, -0.011), (0.008, -0.014)]])
    K.prof("trigger", [(0.036, 0.046), (0.045, 0.046), (0.042, 0.016), (0.034, 0.008), (0.030, 0.012), (0.036, 0.020)], 0.0055,
           mat="steel", bevel=0.0008)

    # ------------------------------------------------------------------ AX-K01 magazine prop BEHIND the grip (5 pips)
    MX0, MZ0, MX1, MZ1 = -0.122, 0.050, -0.140, -0.050
    mag = Spine([(MX0, MZ0, 0.0215, 0.0215, 0.0125), (MX1, MZ1, 0.0215, 0.0215, 0.0125)], p=7.0)
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "steel", u0=0.93, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)

    def mag_cx(z):
        return MX0 + (MZ0 - z) * (MX1 - MX0) / (MZ0 - MZ1)
    for i in range(5):
        z = -0.040 + i * 0.0120
        xc = mag_cx(z + 0.004) + 0.008
        K.box(f"mag_pip{i}", xc - 0.004, xc + 0.004, z, z + 0.0075, 0.0010, y=0.0131, mat="glow_a", bevel=0.0, mirror=True)
    K.text("lbl_mag", "AX-K01", mag_cx(0.030) - 0.016, 0.0275, 0.0048, -0.0133, mirror=True)

    # ------------------------------------------------------------------ butt pad
    K.prof("butt", [(-0.496, 0.1270), (-0.511, 0.1235), (-0.516, 0.0440), (-0.508, 0.0375), (-0.496, 0.0400)], 0.0680,
           mat="polymer", bevel=0.0045, seg=2)
    K.prof("butt_strip", [(-0.5115, 0.1150), (-0.5175, 0.1120), (-0.5200, 0.0700), (-0.5140, 0.0700)], 0.0300, mat="steel", bevel=0.0008)

    # ------------------------------------------------------------------ low sensor pod over the window (display light) + hologram
    pod = Spine([(-0.330, 0.1265, 0.0010, 0.0010, 0.0040), (-0.300, 0.1335, 0.0075, 0.0070, 0.0110),
                 (-0.160, 0.1345, 0.0080, 0.0080, 0.0120), (-0.135, 0.1340, 0.0075, 0.0075, 0.0115)], p=6.0)
    K.skin("hud_pod", pod, "gunmetal", skew1=-S)
    K.ring("hud_lens", -0.1355, 0.0062, 0.0040, 0.0030, z=0.1340, mat="steel", segs=6)
    K.ring("hud_eye", -0.1358, 0.0040, 0.0, 0.0020, z=0.1340, mat="glow_c", segs=6)
    K.rod("hud_arm", (-0.150, 0.0, 0.1410), (-0.122, 0.0, 0.1560), 0.0018, mat="titanium")
    K.holo("hud", -0.120, 0.1750, 0.0600, 0.0400)
