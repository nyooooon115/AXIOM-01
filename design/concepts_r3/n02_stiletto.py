# -*- coding: utf-8 -*-
"""N02 STILETTO — round 3 (NOIR). The needle: the slimmest and lowest of the series.

A 60 mm tall black wedge body that narrows in plan towards the front, one long machined steel fuller
groove down each flank that opens into the viewing window, and two thin blade rails that taper from
16 mm to 6 mm and converge towards the tips, held only by three tiny gold spacers. The stock is one
straight box tube ending in a small T-shaped butt. Fully original; a decorative, non-functional prop.
"""
from axiom_kit import Spine, R

META = {
    "id": "N02",
    "name": "STILETTO",
    "tagline_ja": "いちばん細く低い針。先へ細くなる刃のレール二本と、側面を走る一本の銀の溝",
    "tagline_en": "The needle: the slimmest, lowest body, two blade rails that taper to 6 mm, one steel fuller down each flank",
    "silhouette": "a thin straight needle: 60 mm body, belly line rising to the muzzle, blade rails that narrow and converge, a single box-tube stock with a small T butt and open daylight under it",
    "signature": ["needle taper: blade rails 16 mm -> 6 mm that converge towards the tips",
                  "one long machined steel fuller per flank that opens into the viewing window",
                  "only three tiny gold spacers with glowing cyan nodes (no row of bridges)"],
    "transform": "the two rail armour plates slide forward on their raked seams and the blade tips part by a few millimetres; the fuller lights from the stock to the window",
    "vfx": "cyan strips glow on the inner faces of both blades and the three spacer nodes pulse; at the flash the nodes go white-hot from root to tip, then cool to vermilion",
    "real_cues": ["the fuller groove of a blade (as an ornament line)", "matte black coatings with bare machined faces (finish only)",
                  "minimal tube-frame stocks"],
    "designer": "Claude Opus (Industrial Design)",
}

TOP = 0.105     # the one top line
S = 0.60        # 30-degree rake
XB0, XB1 = -0.105, 0.360   # body ends


def HW(x):
    """Body half-width: a straight wedge in plan, 20 mm at the rear to 13 mm at the nose."""
    t = (x - XB0) / (XB1 - XB0)
    return 0.020 - 0.007 * t


def rk(xa, xb, z0, z1, zc, s=S):
    """Side-view band whose two ends are raked by s (top forward)."""
    return [(xa + s * (z0 - zc), z0), (xb + s * (z0 - zc), z0), (xb + s * (z1 - zc), z1), (xa + s * (z1 - zc), z1)]


def build(K):
    def flank(name, pts, mat, lift=0.0004, bevel=0.0):
        """A flat band on both body flanks (prof through the body, tapered like the wedge)."""
        xs = [p[0] for p in pts]
        a, b = min(xs), max(xs)
        return K.prof(name, pts, 2 * HW(a), mat=mat, bevel=bevel, taper=(2 * (HW(a) + lift), 2 * (HW(b) + lift)))

    # ------------------------------------------------------------------ body: a narrow 60 mm wedge, raked nose
    st = []
    for x, zc, up, dn in ((-0.105, 0.0780, 0.0270, 0.0270), (-0.040, 0.0760, 0.0290, 0.0310),
                          (0.080, 0.0770, 0.0280, 0.0290), (0.220, 0.0775, 0.0275, 0.0280), (0.360, 0.0770, 0.0280, 0.0300)):
        st.append((x, zc, up, dn, HW(x)))
    body = Spine(st, p=6.0)
    WX0, WX1 = 0.165, 0.255
    K.skin("body_rear", body, "cerakote", x1=WX0, skew1=S, na=48)
    K.skin("body_front", body, "cerakote", x0=WX1, x1=XB1, skew0=S, skew1=-S, na=48)
    K.skin("bay_roof", body, "cerakote", x0=WX0 - 0.006, x1=WX1 + 0.006, a0=-87, a1=87, off=-0.0035, thick=0.0034, skew0=S, skew1=S)
    K.skin("bay_floor", body, "cerakote", x0=WX0 - 0.006, x1=WX1 + 0.006, a0=93, a1=267, off=-0.0035, thick=0.0034, skew0=S, skew1=S)
    CZ = body.point(body.u_at_x(0.21), 90.0)[2]
    # decorative core: a cyan needle with three gold hex collars (ornament only)
    K.tube("core_bar", WX0 - 0.006, WX1 + 0.006, 0.0040, z=CZ, mat="glow_c", segs=12)
    for i, x in enumerate((0.186, 0.210, 0.234)):
        K.ring(f"core_hex{i}", x, 0.0100 - 0.0012 * i, 0.0042, 0.0034, z=CZ, mat="gold", segs=6)
    K.skin("glass", body, "glass", x0=WX0 - 0.002, x1=WX1 + 0.002, a0=85, a1=95, off=-0.0012, thick=0.0012, skew0=S, skew1=S, mirror=True, bevel=0.0)
    K.skin("win_frame_u", body, "steel", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=84, a1=86, off=0.0002, thick=0.0010, skew0=S, skew1=S, mirror=True)
    K.skin("win_frame_l", body, "steel", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=94, a1=96, off=0.0002, thick=0.0010, skew0=S, skew1=S, mirror=True)

    # SIGNATURE: the fuller — a steel groove between two raised gunmetal lips, opening into the window
    ZF = 0.0785
    for seg, (xa, xb) in (("r", (-0.092, WX0 - 0.012)), ("f", (WX1 + 0.012, 0.330))):
        flank(f"fuller_{seg}", rk(xa, xb, ZF - 0.0035, ZF + 0.0035, ZF), "steel", lift=0.0003)
        flank(f"lip_up_{seg}", rk(xa - 0.004, xb + 0.004, ZF + 0.0035, ZF + 0.0085, ZF), "gunmetal", lift=0.0020)
        flank(f"lip_lo_{seg}", rk(xa - 0.004, xb + 0.004, ZF - 0.0085, ZF - 0.0035, ZF), "gunmetal", lift=0.0020)
    flank("fuller_glow", rk(-0.088, 0.040, ZF - 0.0007, ZF + 0.0007, ZF), "glow_c", lift=0.0006)

    # flank details: display, thin white pin line, labels, top deck
    flank("display", rk(-0.086, -0.050, 0.0905, 0.0985, 0.0945), "glow_c", lift=0.0005)
    flank("disp_bezel", rk(-0.089, -0.047, 0.0895, 0.0995, 0.0945), "gunmetal", lift=0.0003)
    K.skin("pin_line", body, "label", x0=-0.092, x1=0.300, a0=101.0, a1=101.8, off=0.0003, thick=0.0004, mirror=True)
    K.skin("top_deck", body, "graphite", x0=-0.094, x1=0.334, a0=-30, a1=30, off=0.0003, thick=0.0010, skew0=-S, skew1=S)
    y_lab = -(HW(0.0) + 0.0005)
    K.text("lbl_name", "AXIOM-01", 0.000, 0.0905, 0.0070, -(HW(0.0) + 0.0004), mirror=True)
    K.text("lbl_sub", "KINETIC DEMONSTRATOR", 0.062, 0.0905, 0.0028, -(HW(0.062) + 0.0004), mirror=True)
    K.text("lbl_rail", "RAIL 02", 0.262, 0.0640, 0.0032, -(HW(0.262) + 0.0004), mirror=True)
    _ = y_lab

    # ------------------------------------------------------------------ blade rails: 16 mm -> 6 mm, converging
    rail_u = Spine([(0.330, 0.0970, 0.0080, 0.0080, 0.0065), (0.640, 0.0995, 0.0055, 0.0055, 0.0055),
                    (0.950, 0.1020, 0.0030, 0.0030, 0.0045)], p=7.0)
    rail_l = Spine([(0.330, 0.0560, 0.0080, 0.0080, 0.0065), (0.620, 0.0680, 0.0055, 0.0055, 0.0055),
                    (0.910, 0.0800, 0.0030, 0.0030, 0.0045)], p=7.0)
    K.skin("rail_upper", rail_u, "titanium", x1=0.945, skew1=1.0, na=36)
    K.skin("rail_lower", rail_l, "titanium", x1=0.905, skew1=1.0, na=36)
    K.skin("tip_u", rail_u, "steel", x0=0.905, x1=0.945, a0=0, a1=359.9, off=0.0003, thick=0.0008, skew0=1.0, skew1=1.0)
    K.skin("tip_l", rail_l, "steel", x0=0.870, x1=0.905, a0=0, a1=359.9, off=0.0003, thick=0.0008, skew0=1.0, skew1=1.0)
    K.skin("conductor_u", rail_u, "gold", x0=0.372, x1=0.890, a0=160, a1=200, off=0.0002, thick=0.0008)
    K.skin("conductor_l", rail_l, "gold", x0=0.372, x1=0.860, a0=-20, a1=20, off=0.0002, thick=0.0008)

    def rail_band(name, sp, xa, xb, dz, h, mat, lift):
        za, zb = sp.point(sp.u_at_x(xa), 90.0)[2] + dz, sp.point(sp.u_at_x(xb), 90.0)[2] + dz
        return K.prof(name, [(xa, za - h), (xb, zb - h), (xb, zb + h), (xa, za + h)], 0.01, mat=mat, bevel=0.0,
                      taper=(2 * (sp.half_width(xa) + lift), 2 * (sp.half_width(xb) + lift)))
    rail_band("rail_line", rail_l, 0.372, 0.860, 0.0, 0.0006, "glow_c", 0.0004)
    # movable armour: two plates on the upper blade, raked seams
    for i, (xa, xb) in enumerate(((0.395, 0.570), (0.582, 0.760))):
        K.skin(f"rail_plate{i}", rail_u, "gunmetal", x0=xa, x1=xb, a0=-82, a1=82, off=0.0004, thick=0.0016, skew0=-S, skew1=-S)

    # SIGNATURE: only three tiny gold spacers (raked 45 degrees, uneven spacing) carrying a cyan filament
    mids = []
    for i, x in enumerate((0.470, 0.635, 0.785)):
        ub, lt = rail_u.belly(x), rail_l.top(x)
        g = ub - lt
        K.prof(f"spacer{i}", [(x, lt - 0.0015), (x + 0.005, lt - 0.0015), (x + 0.005 + g, ub + 0.0015), (x + g, ub + 0.0015)],
               0.0085, mat="gold", bevel=0.0006)
        mids.append((x + 0.5 * g + 0.0025, 0.5 * (ub + lt)))
    for i, (mx, mz) in enumerate(mids):
        K.sphere(f"spacer_node{i}", mx, mz, 0.0032, mat="glow_c", n=12)
    # cyan glow strips on the inner faces of both blades, beside the gold conductors
    K.skin("inner_glow_u", rail_u, "glow_c", x0=0.372, x1=0.880, a0=150, a1=158, off=0.0003, thick=0.0005, mirror=True)
    K.skin("inner_glow_l", rail_l, "glow_c", x0=0.372, x1=0.850, a0=22, a1=30, off=0.0003, thick=0.0005, mirror=True)

    # ------------------------------------------------------------------ grip, trigger guard, trigger
    grip = Spine([(-0.004, 0.064, 0.0175, 0.0195, 0.0150), (-0.018, 0.010, 0.0165, 0.0195, 0.0155),
                  (-0.036, -0.045, 0.0165, 0.0200, 0.0158), (-0.050, -0.084, 0.0155, 0.0190, 0.0150)], p=3.6)
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "steel", u0=0.95, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.058), (0.100, 0.058), (0.090, 0.006), (0.068, -0.020), (-0.014, -0.024)], 0.0080,
           mat="titanium", bevel=0.0015, holes=[[(0.020, 0.048), (0.088, 0.048), (0.080, 0.008), (0.062, -0.011), (0.008, -0.014)]])
    K.prof("trigger", [(0.036, 0.050), (0.045, 0.050), (0.042, 0.020), (0.034, 0.012), (0.030, 0.016), (0.036, 0.024)], 0.0055, mat="steel", bevel=0.0008)

    # ------------------------------------------------------------------ AX-K01 magazine prop (5 pips)
    mag = Spine([(0.126, 0.058, 0.0200, 0.0200, 0.0120), (0.148, -0.044, 0.0200, 0.0200, 0.0120)], p=7.0)
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "steel", u0=0.93, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        z = -0.030 + i * 0.0125
        xc = 0.126 + (0.058 - z) * (0.022 / 0.102) + 0.009
        K.box(f"mag_pip{i}", xc - 0.004, xc + 0.004, z, z + 0.0075, 0.0010, y=0.0126, mat="glow_a", bevel=0.0, mirror=True)
    K.text("lbl_mag", "AX-K01", 0.124, 0.0340, 0.0050, -0.0128, mirror=True)

    # ------------------------------------------------------------------ stock: one straight box tube + small T butt
    tube = Spine([(-0.392, 0.0915, 0.0135, 0.0135, 0.0110), (-0.090, 0.0915, 0.0135, 0.0135, 0.0120)], p=7.0)
    K.skin("stock_tube", tube, "cerakote", na=40)
    K.skin("stock_pad", tube, "carbon", x0=-0.330, x1=-0.160, a0=-70, a1=70, off=0.0004, thick=0.0014, skew0=S, skew1=-S)
    K.skin("stock_ferrule", tube, "steel", x0=-0.128, x1=-0.112, a0=0, a1=359.9, off=0.0003, thick=0.0010, skew0=S, skew1=S)
    K.skin("stock_line", tube, "glow_c", x0=-0.300, x1=-0.140, a0=118, a1=122, off=0.0004, thick=0.0004, mirror=True)
    K.text("lbl_stock", "PROVEN, NOT PROMISED.", -0.300, 0.0930, 0.0030, -0.0114, mirror=True)
    K.prof("butt", [(-0.384, 0.1080), (-0.400, 0.1060), (-0.404, 0.0040), (-0.396, -0.0060), (-0.384, 0.0040)], 0.0380,
           mat="polymer", bevel=0.0035, seg=2)
    K.prof("butt_plate", [(-0.399, 0.1040), (-0.4065, 0.1010), (-0.4085, 0.0080), (-0.4015, 0.0060)], 0.0280, mat="steel", bevel=0.0008)
    K.cyl_y("butt_bolt", -0.388, 0.0915, 0.0032, 0.0400, mat="gold", bevel=0.0, n=6)

    # ------------------------------------------------------------------ slim sensor pod (display light) + hologram
    pod = Spine([(0.030, 0.1040, 0.0010, 0.0010, 0.0030), (0.060, 0.1100, 0.0060, 0.0060, 0.0065),
                 (0.122, 0.1110, 0.0065, 0.0065, 0.0070), (0.150, 0.1105, 0.0060, 0.0060, 0.0065)], p=6.0)
    K.skin("hud_pod", pod, "gunmetal", skew1=-S)
    K.ring("hud_lens", 0.1495, 0.0050, 0.0030, 0.0026, z=0.1105, mat="steel", segs=6)
    K.ring("hud_eye", 0.1492, 0.0030, 0.0, 0.0018, z=0.1105, mat="glow_c", segs=6)
    K.rod("hud_arm", (0.140, 0.0, 0.1160), (0.166, 0.0, 0.1300), 0.0016, mat="titanium")
    K.holo("hud", 0.168, 0.1480, 0.0520, 0.0340)
