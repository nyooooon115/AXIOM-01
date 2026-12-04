# -*- coding: utf-8 -*-
"""N06 MONOLITH - round 3 (NOIR). The slotted blade.

The front half is ONE flat, tall, narrow blade (70 mm high, 24 mm wide) instead of two rails. Nine raked
parallelogram slots go right through it (daylight in every slot) and get longer towards the muzzle; gold
conductor strips line the top and bottom edge of every slot. The body is a hexagonal faceted prism (flat
flanks, a roof ridge and a keel ridge, like a stealth airframe), the stock a solid chamfered slab with a
raked thumbhole. The quietest silhouette of the series. Fully original; a decorative, non-functional prop.
"""
from axiom_kit import Spine

META = {
    "id": "N06",
    "name": "MONOLITH",
    "tagline_ja": "二本のレールの代わりに一枚の黒い刃。九つの斜めスロットが先へ行くほど長くなる、いちばん静かな形",
    "tagline_en": "One black blade instead of two rails: nine raked slots that grow longer towards the muzzle; the quietest outline",
    "silhouette": "a long calm rectangle: faceted body, then one tall flat blade with nine raked see-through slots; solid chamfered stock with a raked thumbhole",
    "signature": ["slotted monolith blade: nine raked through-slots, longer towards the muzzle, gold strips on the slot edges",
                  "hexagonal faceted (stealth-airframe) body with flat flanks, roof ridge and keel ridge",
                  "solid chamfered slab stock with a raked thumbhole"],
    "transform": "the three blade caps rise 6 mm on their 45-degree seams and the long cheek plate slides back 20 mm; the slots light one after another from the root",
    "vfx": "a cyan line runs along the blade top; at the flash the slot strips glow white-hot from the root to the muzzle, then fade to dark copper",
    "real_cues": ["faceted stealth airframes (facet language only)", "slotted cooling shrouds", "solid target stocks with a thumbhole"],
    "designer": "Claude Opus (Industrial Design)",
}

S = 0.60        # 30-degree rake
ZC = 0.0820     # body centre line
P = 3.0         # hexagonal facets: points at 0/60/120/180... with p = 3
FLANK = 0.0330 * 0.9086   # y of the flat flank chord where the half-width is 0.033
TOP = 0.118


def build(K):
    # ------------------------------------------------------------------ faceted body (hexagonal prism, na = 6)
    body = Spine([
        (-0.120, ZC, 0.0300, 0.0320, 0.0280),
        (-0.070, ZC, 0.0360, 0.0400, 0.0330),
        (0.120, ZC, 0.0360, 0.0400, 0.0330),
        (0.270, ZC, 0.0360, 0.0400, 0.0330),
        (0.330, ZC, 0.0355, 0.0380, 0.0310),
        (0.372, ZC, 0.0345, 0.0350, 0.0280),
    ], p=P)
    WX0, WX1 = 0.150, 0.255
    K.skin("body_rear", body, "cerakote", x1=WX0, skew1=S, na=6)
    K.skin("body_front", body, "cerakote", x0=WX1, x1=0.372, skew0=S, skew1=S, na=6)
    K.skin("bay_roof", body, "cerakote", x0=WX0, x1=WX1, a0=-60, a1=60, na=2, off=-0.004, thick=0.004, skew0=S, skew1=S)
    K.skin("bay_floor", body, "cerakote", x0=WX0, x1=WX1, a0=120, a1=240, na=2, off=-0.004, thick=0.004, skew0=S, skew1=S)
    K.skin("glass", body, "glass", x0=WX0, x1=WX1, a0=60, a1=120, na=1, off=-0.0012, thick=0.0012, skew0=S, skew1=S,
           mirror=True, bevel=0.0)
    zt, zb = ZC + 0.0227, ZC - 0.0252          # flank chord top / bottom
    fz0, fz1 = zb + 0.0012, zt - 0.0012

    def rk(x, z):
        return x + S * (z - ZC)
    K.prof("win_frame", [(rk(WX0 - 0.007, fz0), fz0), (rk(WX1 + 0.007, fz0), fz0), (rk(WX1 + 0.007, fz1), fz1), (rk(WX0 - 0.007, fz1), fz1)],
           0.0010, y=-(FLANK + 0.0005), mat="steel", bevel=0.0, mirror=True,
           holes=[[(rk(WX0, fz0 + 0.0025), fz0 + 0.0025), (rk(WX1, fz0 + 0.0025), fz0 + 0.0025),
                   (rk(WX1, fz1 - 0.0025), fz1 - 0.0025), (rk(WX0, fz1 - 0.0025), fz1 - 0.0025)]])
    # decorative core: a cyan bar through three small gold parallelogram plates (ornament)
    K.tube("core_bar", WX0 - 0.012, WX1 + 0.012, 0.0040, z=ZC, mat="glow_c", segs=24)
    x = 0.166
    for i in range(5):      # five small gold plates that grow longer towards the front, like the blade slots
        L = 0.006 + 0.002 * i
        K.prof(f"core_plate{i}", [(x - 0.008, ZC - 0.013), (x - 0.008 + L, ZC - 0.013), (x + 0.0076 + L, ZC + 0.013), (x + 0.0076, ZC + 0.013)],
               0.0110, mat="gold", bevel=0.0005, seg=3)
        x += L + 0.006

    # bare machined chamfer lines on the four chine edges of the body (steel)
    for nm, a in (("chine_t", 60.0), ("chine_b", 120.0)):
        K.skin(nm + "_r", body, "steel", x0=-0.100, x1=WX0 - 0.012, a0=a - 2.5, a1=a + 2.5, na=2, off=0.0002, thick=0.0006,
               skew1=S, mirror=True)
        K.skin(nm + "_f", body, "steel", x0=WX1 + 0.012, x1=0.360, a0=a - 2.5, a1=a + 2.5, na=2, off=0.0002, thick=0.0006,
               skew0=S, skew1=S, mirror=True)
    # stealth facets: graphite plates on the roof facets (movable armour), cheek plate on the flat flank
    K.skin("roof_facet", body, "graphite", x0=-0.090, x1=0.135, a0=0, a1=60, na=1, off=0.0003, thick=0.0012,
           skew0=-S, skew1=S, mirror=True)
    K.skin("roof_facet_f", body, "graphite", x0=0.270, x1=0.352, a0=0, a1=60, na=1, off=0.0003, thick=0.0012,
           skew0=S, skew1=S, mirror=True)
    TC = 0.0016
    yc = FLANK - 0.0001 + 0.5 * TC
    # cheek plate with a stealth sawtooth lower edge (five 45-degree notches)
    cheek = [(-0.070, 0.0590)]
    for k in range(5):
        xa = -0.036 + 0.028 * k
        cheek += [(xa, 0.0590), (xa + 0.007, 0.0660), (xa + 0.014, 0.0590)]
    cheek += [(0.125, 0.0590), (0.1502, 0.1010), (-0.0448, 0.1010)]
    K.prof("cheek", cheek, TC, y=-yc, mat="gunmetal", bevel=0.0004, mirror=True)
    y_out = -(FLANK - 0.0001 + TC + 0.0001)
    K.prof("display", [(-0.062, 0.0640), (-0.030, 0.0640), (-0.0252, 0.0720), (-0.0572, 0.0720)], 0.0006, y=y_out - 0.0003,
           mat="glow_c", bevel=0.0, mirror=True)
    K.text("lbl_name", "AXIOM-01", -0.020, 0.0880, 0.0080, y_out, mirror=True)
    K.text("lbl_sub", "KINETIC DEMONSTRATOR", -0.020, 0.0810, 0.0030, y_out, mirror=True)
    K.prof("body_line", [(-0.100, zt + 0.0020), (0.140, zt + 0.0020), (0.140, zt + 0.0032), (-0.100, zt + 0.0032)], 0.0004,
           y=-(0.0330 * 0.80), mat="glow_c", bevel=0.0, mirror=True)

    # ------------------------------------------------------------------ the monolith blade with nine raked through-slots
    BZ0, BZ1, BW = 0.048, TOP, 0.0240
    SZ0, SZ1 = 0.062, 0.104
    RK = S * (SZ1 - SZ0)
    slots, x = [], 0.405
    for i in range(9):
        L = 0.026 + 0.003 * i
        slots.append((x, L))
        x += L + 0.010
    holes = [[(xs, SZ0), (xs + L, SZ0), (xs + L + RK, SZ1), (xs + RK, SZ1)] for xs, L in slots]
    K.prof("blade", [(0.330, BZ0), (0.884, BZ0), (0.926, BZ1), (0.330, BZ1)], BW, mat="titanium", bevel=0.0024, seg=5, holes=holes)
    for i, (xs, L) in enumerate(slots):
        K.prof(f"slot_strip_b{i}", [(xs + 0.0004, SZ0 - 0.0006), (xs + L - 0.0004, SZ0 - 0.0006),
                                    (xs + L + 0.0011, SZ0 + 0.0018), (xs + 0.0019, SZ0 + 0.0018)], BW + 0.0006, mat="gold", bevel=0.0)
        K.prof(f"slot_strip_t{i}", [(xs + RK - 0.0011, SZ1 - 0.0018), (xs + L + RK - 0.0019, SZ1 - 0.0018),
                                    (xs + L + RK - 0.0004, SZ1 + 0.0006), (xs + RK + 0.0004, SZ1 + 0.0006)], BW + 0.0006, mat="gold", bevel=0.0)
    K.prof("blade_tip", [(0.866, BZ0 - 0.0004), (0.884, BZ0 - 0.0004), (0.9265, BZ1 + 0.0004), (0.9085, BZ1 + 0.0004)],
           BW + 0.0010, mat="steel", bevel=0.0008)
    K.prof("blade_keel", [(0.380, BZ0 - 0.0006), (0.860, BZ0 - 0.0006), (0.860, BZ0 + 0.0024), (0.380, BZ0 + 0.0024)],
           BW + 0.0008, mat="steel", bevel=0.0)
    K.prof("blade_line", [(0.400, 0.1078), (0.880, 0.1078), (0.880, 0.1092), (0.400, 0.1092)], 0.0006, y=-(BW * 0.5 + 0.0003), mat="glow_c", bevel=0.0, mirror=True)
    for i, (xa, xb) in enumerate(((0.345, 0.520), (0.530, 0.705), (0.715, 0.886))):
        K.prof(f"blade_cap{i}", [(xa, 0.1135), (xb, 0.1135), (xb + 0.007, 0.1205), (xa + 0.007, 0.1205)], BW + 0.0030,
               mat="gunmetal", bevel=0.0012, seg=4)
    # lower blade armour: two graphite plates per side with 45-degree seams (movable armour)
    for i, (xa, xb) in enumerate(((0.420, 0.630), (0.640, 0.850))):
        K.prof(f"blade_skirt{i}", [(xa, 0.0500), (xb, 0.0500), (xb + 0.0085, 0.0585), (xa + 0.0085, 0.0585)], 0.0012,
               y=-(BW * 0.5 + 0.0005), mat="graphite", bevel=0.0003, mirror=True)
    # stepped muzzle crown: three graphite facet steps behind the chisel tip, each with a steel edge
    XS9 = slots[-1][0] + slots[-1][1]            # front edge of the last slot (at SZ0)
    for k in range(3):
        zb = 0.0700 + 0.0080 * k
        xa = XS9 + 0.006 + S * (zb - SZ0)          # rear edge parallel to the last slot
        L = 0.030 - 0.010 * k
        K.prof(f"crown{k}", [(xa, zb), (xa + L, zb), (xa + L + S * (0.1170 - zb), 0.1170), (xa + S * (0.1170 - zb), 0.1170)],
               BW + 0.0020 + 0.0020 * k, mat="steel" if k == 2 else "graphite", bevel=0.0006, seg=3)
    for i, z in enumerate((0.056, 0.0745, 0.093, 0.1115)):
        K.cyl_y(f"collar_bolt{i}", 0.362 + 0.596 * (z - BZ0), z, 0.0026, BW + 0.0090, mat="titanium", bevel=0.0, n=6)
    K.text("lbl_rail", "RAIL 09", 0.420, 0.0520, 0.0040, -(BW * 0.5 + 0.0002), mirror=True)
    # root collar where the blade leaves the body
    K.prof("blade_collar", [(0.352, BZ0 - 0.0010), (0.372, BZ0 - 0.0010), (0.414, BZ1 + 0.0005), (0.394, BZ1 + 0.0005)],
           BW + 0.0060, mat="steel", bevel=0.0010)

    # ------------------------------------------------------------------ grip, trigger guard, trigger
    grip = Spine([(-0.004, 0.064, 0.0175, 0.0195, 0.0150), (-0.018, 0.010, 0.0165, 0.0195, 0.0155),
                  (-0.036, -0.045, 0.0165, 0.0200, 0.0158), (-0.050, -0.084, 0.0155, 0.0190, 0.0150)], p=3.6)
    K.skin("grip", grip, "polymer", na=48)
    K.skin("grip_cap", grip, "steel", u0=0.95, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.060), (0.100, 0.060), (0.090, 0.006), (0.068, -0.020), (-0.014, -0.024)], 0.0085,
           mat="titanium", bevel=0.0015, seg=4, holes=[[(0.020, 0.050), (0.088, 0.050), (0.080, 0.008), (0.062, -0.011), (0.008, -0.014)]])
    K.prof("trigger", [(0.036, 0.052), (0.045, 0.052), (0.042, 0.020), (0.034, 0.012), (0.030, 0.016), (0.036, 0.024)], 0.0055,
           mat="steel", bevel=0.0008)

    # ------------------------------------------------------------------ AX-K01 magazine prop (5 pips)
    mag = Spine([(0.126, 0.060, 0.0215, 0.0215, 0.0125), (0.148, -0.044, 0.0215, 0.0215, 0.0125)], p=7.0)
    K.skin("mag", mag, "gunmetal", na=48)
    K.skin("mag_base", mag, "steel", u0=0.93, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        z = -0.030 + i * 0.0125
        xc = 0.126 + (0.060 - z) * (0.022 / 0.104) + 0.010
        K.box(f"mag_pip{i}", xc - 0.004, xc + 0.004, z, z + 0.0075, 0.0010, y=0.0131, mat="glow_a", bevel=0.0, mirror=True)
    K.text("lbl_mag", "AX-K01", 0.124, 0.0340, 0.0050, -0.0133, mirror=True)

    # ------------------------------------------------------------------ solid chamfered slab stock with a raked thumbhole
    K.prof("stock", [(-0.394, -0.010), (-0.330, -0.010), (-0.080, 0.050), (-0.080, TOP), (-0.392, TOP), (-0.404, 0.106), (-0.404, 0.002)],
           0.0540, mat="cerakote", bevel=0.0060, seg=1,
           holes=[[(-0.290, 0.022), (-0.180, 0.046), (-0.150, 0.092), (-0.248, 0.092)]])
    sp = [(-0.380, 0.0960)]
    for k in range(4):       # the same stealth sawtooth as the cheek plate, on the carbon stock panel
        xa = -0.360 + 0.030 * k
        sp += [(xa, 0.0960), (xa + 0.006, 0.1020), (xa + 0.012, 0.0960)]
    sp += [(-0.240, 0.0960), (-0.2304, 0.1120), (-0.3704, 0.1120)]
    K.prof("stock_panel", sp, 0.0010, y=-0.0272, mat="carbon", bevel=0.0, mirror=True)
    K.text("lbl_motto", "PROVEN, NOT PROMISED.", -0.372, 0.0880, 0.0032, -0.0278, mirror=True)
    K.prof("butt", [(-0.398, 0.1165), (-0.415, 0.1120), (-0.415, 0.0000), (-0.398, -0.0085)], 0.0500, mat="polymer", bevel=0.0040, seg=4)
    K.prof("butt_strip", [(-0.4140, 0.1000), (-0.4190, 0.0980), (-0.4190, 0.0500), (-0.4140, 0.0500)], 0.0260, mat="steel", bevel=0.0006)

    # ------------------------------------------------------------------ flush faceted sensor pod (display light) + hologram
    pod = Spine([(0.000, TOP, 0.0010, 0.0010, 0.0040), (0.030, 0.1225, 0.0070, 0.0060, 0.0120),
                 (0.120, 0.1230, 0.0075, 0.0060, 0.0125), (0.140, 0.1225, 0.0070, 0.0060, 0.0120)], p=P)
    K.skin("hud_pod", pod, "gunmetal", skew1=-S, na=6)
    K.ring("hud_lens", 0.1395, 0.0060, 0.0038, 0.0030, z=0.1235, mat="steel", segs=6)
    K.ring("hud_eye", 0.1392, 0.0038, 0.0, 0.0020, z=0.1235, mat="glow_c", segs=6)
    K.rod("hud_arm", (0.128, 0.0, 0.1290), (0.158, 0.0, 0.1430), 0.0018, mat="titanium")
    K.holo("hud", 0.160, 0.1620, 0.0560, 0.0380)
