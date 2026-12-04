# -*- coding: utf-8 -*-
"""S03 LONGNOSE — round 2 (STREAMLINE). Sleeper cowl.

One calm white teardrop from butt to tip: the whole front half is a closed, tapering nose fairing with a
flattened wedge tip (high-speed-train nose). The rails are hidden inside; a long see-through side slot
(12 mm high, about 45 % of the length) shows the gold rails and seven raked ribs. The nose is two jaws
(upper and lower) whose white shells are cut by raked seams: the drama is the nose splitting open along the slot.
Decorative, non-functional prop.

Kit note: a skin with a fixed angle range cannot keep a slot at a constant height while the nose tapers,
so the two jaws are their own Spines sampled from the master teardrop (flat inner faces, same outer line).
"""
from axiom_kit import Spine

META = {
    "id": "S03",
    "name": "LONGNOSE",
    "tagline_ja": "静かな一枚殻。銃床から先端まで白い涙のしずく形で、前半分は新幹線の鼻のような長いカウル。横に細いすき間が通り、中の金のレールが見える",
    "tagline_en": "A calm one-piece white teardrop: the front half is a long closed nose cowl, and a slim see-through side slot shows the gold rails inside",
    "silhouette": "the quietest of the 12: one smooth teardrop from butt to a flattened wedge tip, cut only by a long thin see-through slot; sweeping white thumbhole loop",
    "signature": ["long closed nose fairing with a flattened wedge tip", "12 mm see-through slot over 45 % of the length showing gold rails",
                  "raked seams that let the nose split into upper and lower jaws"],
    "transform": "the upper jaw lifts and the lower jaw drops along the slot (4 segments each, rear first), opening the rails; closes flush when stowed",
    "vfx": "cyan lines trace both lips of the slot; at the flash the slot fills white-hot from the rear forward and cools to vermilion and dark copper",
    "real_cues": ["fully enclosed monocoque shells (one-piece polymer bullpup housings)", "high-speed-train nose fairings",
                  "Gemini's missing type: a calm one-piece cowl that splits open"],
    "designer": "Claude Opus (Industrial Design)",
}

SX0, SX1 = 0.300, 0.905      # the see-through slot (0.605 m = 44 % of the length)
SW = 0.6                      # rake of the seams (top edge forward, about 30 degrees)


def _slot_half(x):
    """Half-height of the slot: 7 mm at the rear, 5 mm near the tip."""
    t = (x - SX0) / (SX1 - SX0)
    return 0.0070 - 0.0020 * min(max(t, 0.0), 1.0)


def build(K):
    # ------------------------------------------------------------------ master teardrop (butt -> wedge tip)
    master = Spine([
        (-0.372, 0.098, 0.024, 0.026, 0.018, 3.0, 3.0),
        (-0.300, 0.098, 0.026, 0.027, 0.021, 3.0, 3.0),
        (-0.150, 0.095, 0.030, 0.033, 0.026, 2.8, 2.8),
        (0.000, 0.091, 0.036, 0.040, 0.031, 2.6, 2.6),
        (0.080, 0.090, 0.037, 0.040, 0.032, 2.6, 2.6),
        (0.220, 0.091, 0.034, 0.034, 0.030, 2.6, 2.6),
        (0.400, 0.092, 0.029, 0.026, 0.027, 2.6, 2.6),
        (0.600, 0.092, 0.024, 0.021, 0.023, 2.6, 2.6),
        (0.800, 0.0915, 0.019, 0.017, 0.020, 2.6, 2.6),
        (0.905, 0.0910, 0.0150, 0.0135, 0.0175, 2.8, 2.8),
        (0.958, 0.0890, 0.0105, 0.0080, 0.0160, 3.2, 4.0),
        (0.986, 0.0868, 0.0064, 0.0046, 0.0132, 3.4, 4.0),
        (1.000, 0.0858, 0.0020, 0.0018, 0.0070, 3.4, 4.0),
    ])

    def jaw(upper):
        st = []
        n = 12
        for i in range(n + 1):
            x = SX0 + (SX1 - SX0) * i / n
            v, _, _ = master.frame(master.u_at_x(x))
            _, zc, up, dn, hw, pu, pd = v
            h = _slot_half(x)
            if upper:
                st.append((x, zc + h, up - h, 0.0016, hw * 0.985, pu, 12.0))
            else:
                st.append((x, zc - h, 0.0016, dn - h, hw * 0.985, 12.0, pd))
        return Spine(st)

    jaw_u, jaw_l = jaw(True), jaw(False)
    AX = 0.091
    WX0, WX1 = 0.020, 0.170                         # side window over the core

    # rear hull split around the window bay; the nose cap closes the slot at the front
    K.skin("hull_rear", master, "titanium", x1=WX0, skew1=SW)
    K.skin("hull_mid", master, "titanium", x0=WX1, x1=SX0 + 0.004, skew0=SW)
    K.skin("bay_roof", master, "titanium", x0=WX0, x1=WX1, a0=-50, a1=50, off=-0.003, thick=0.003, skew0=SW, skew1=SW)
    K.skin("bay_floor", master, "titanium", x0=WX0, x1=WX1, a0=122, a1=238, off=-0.003, thick=0.003, skew0=SW, skew1=SW)
    K.skin("jaw_upper", jaw_u, "titanium")
    K.skin("jaw_lower", jaw_l, "titanium")
    K.skin("nose_cap", master, "titanium", x0=SX1 - 0.004, x1=1.000)
    # dark lips inside the slot
    K.skin("lip_u", jaw_u, "gunmetal", x0=SX0 + 0.004, x1=SX1 - 0.004, a0=150, a1=210, off=0.0003)
    K.skin("lip_l", jaw_l, "gunmetal", x0=SX0 + 0.004, x1=SX1 - 0.004, a0=-30, a1=30, off=0.0003)

    # decorative core: a stack of gold plates around a cyan bar
    K.tube("core_bar", WX0 + 0.004, WX1 - 0.004, 0.0070, z=AX, mat="glow_c", segs=24)
    K.array_x(lambda i, x: K.ring(f"core_plate{i}", x, 0.0225 if i % 2 == 0 else 0.0185, 0.0080, 0.0050, z=AX,
                                  mat="gold" if i % 2 == 0 else "gunmetal", bevel=0.0008, segs=40), 0.041, 0.018, 7)
    K.skin("glass", master, "glass", x0=WX0 - 0.003, x1=WX1 + 0.003, a0=50, a1=122, off=-0.0012, thick=0.0012,
           skew0=SW, skew1=SW, mirror=True, bevel=0.0)
    K.skin("win_trim", master, "gold", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=121, a1=124, off=0.0002, thick=0.0012,
           skew0=SW, skew1=SW, mirror=True)

    # ------------------------------------------------------------------ white shell: wide calm panels, raked seams
    K.skin("shell_stock", master, "ceramic", x0=-0.369, x1=-0.060, a0=-118, a1=118, off=0.0004, thick=0.0028, skew1=SW)
    K.skin("shell_roof", master, "ceramic", x0=-0.054, x1=SX0 + 0.010, a0=-50, a1=50, off=0.0004, thick=0.0028, skew0=SW, skew1=SW)
    K.skin("shell_cheek_r", master, "ceramic", x0=-0.054, x1=WX0 - 0.006, a0=50, a1=118, off=0.0004, thick=0.0028, skew0=SW, mirror=True)
    K.skin("shell_cheek_f", master, "ceramic", x0=WX1 + 0.006, x1=SX0 + 0.010, a0=50, a1=118, off=0.0004, thick=0.0028, skew1=SW, mirror=True)
    # the jaws: four segments each, wide 4 mm raked gaps = movable armour
    segs = ((0.316, 0.462), (0.468, 0.614), (0.620, 0.766), (0.772, SX1 - 0.002))
    for i, (xa, xb) in enumerate(segs):
        K.skin(f"jaw_u_shell{i}", jaw_u, "ceramic", x0=xa, x1=xb, a0=-88, a1=88, off=0.0004, thick=0.0024, skew0=SW, skew1=SW)
        K.skin(f"jaw_l_shell{i}", jaw_l, "ceramic", x0=xa, x1=xb, a0=92, a1=268, off=0.0004, thick=0.0024, skew0=SW, skew1=SW)
    K.skin("nose_shell", master, "ceramic", x0=SX1 + 0.002, x1=0.997, a0=-178, a1=178, off=0.0004, thick=0.0020, skew0=SW, skew1=SW)
    K.skin("nose_band", master, "gold", x0=0.952, x1=0.956, a0=-178, a1=178, off=0.0004, thick=0.0008, skew0=SW, skew1=SW)

    # glow lines trace both lips of the slot, then run back along the hull as one flow line
    K.skin("slot_line_u", jaw_u, "glow_c", x0=SX0 + 0.012, x1=SX1 - 0.010, a0=84, a1=87.5, off=0.0030, thick=0.0005, mirror=True)
    K.skin("slot_line_l", jaw_l, "glow_c", x0=SX0 + 0.012, x1=SX1 - 0.010, a0=92.5, a1=96, off=0.0030, thick=0.0005, mirror=True)
    K.skin("flow_line", master, "glow_c", x0=-0.330, x1=SX0, a0=118.5, a1=121.0, off=0.0006, thick=0.0006, mirror=True)
    K.skin("display", master, "glow_c", x0=-0.222, x1=-0.178, a0=70, a1=100, off=0.0034, skew0=SW, skew1=SW, mirror=True)
    K.skin("nameplate", master, "gold", x0=0.210, x1=0.272, a0=84, a1=94, off=0.0034, skew0=SW, skew1=SW, mirror=True)

    # ------------------------------------------------------------------ inside the slot: two gold rails + seven raked ribs
    def rail_z(x, upper):
        v, _, _ = master.frame(master.u_at_x(x))
        h = _slot_half(x)
        return v[1] + (h - 0.0022) * (1.0 if upper else -1.0)
    K.rod("rail_u", (SX0 - 0.010, 0.0, rail_z(SX0, True)), (SX1 + 0.012, 0.0, rail_z(SX1, True)), 0.0024, mat="gold", n=16)
    K.rod("rail_l", (SX0 - 0.010, 0.0, rail_z(SX0, False)), (SX1 + 0.012, 0.0, rail_z(SX1, False)), 0.0024, mat="gold", n=16)

    def rib(i, x):
        zt, zb = rail_z(x, True) + 0.0030, rail_z(x, False) - 0.0030
        d = (zt - zb) * 0.577                          # 30 degrees
        K.prof(f"rib{i}", [(x, zb), (x + 0.007, zb), (x + 0.007 + d, zt), (x + d, zt)], 0.020,
               mat="titanium", bevel=0.0008)
    K.array_x(rib, 0.340, 0.085, 7)
    K.sphere("emitter_core", SX0 + 0.004, 0.0910, 0.0042, mat="glow_w")

    # ------------------------------------------------------------------ grip, trigger, guard
    grip = Spine([(-0.004, 0.062, 0.018, 0.020, 0.0150, 3.2, 3.2), (-0.016, 0.030, 0.017, 0.019, 0.0152, 3.2, 3.2),
                  (-0.030, -0.012, 0.016, 0.019, 0.0155, 3.2, 3.2), (-0.046, -0.060, 0.016, 0.020, 0.0160, 3.2, 3.2),
                  (-0.056, -0.088, 0.015, 0.019, 0.0150, 3.2, 3.2)])
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "gold", u0=0.93, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.010, 0.058), (0.106, 0.058), (0.102, -0.004), (0.086, -0.022), (0.016, -0.026),
                     (0.014, -0.019), (0.080, -0.015), (0.093, -0.001), (0.097, 0.040), (0.040, 0.040), (0.010, 0.046)], 0.009,
           mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.040, 0.041), (0.050, 0.041), (0.046, 0.008), (0.038, 0.000), (0.034, 0.004), (0.040, 0.012)], 0.006,
           mat="gold", bevel=0.001)

    # ------------------------------------------------------------------ AX-K01 magazine prop (shows 5)
    mag = Spine([(0.137, 0.062, 0.025, 0.025, 0.0125, 4.5, 4.5), (0.142, 0.030, 0.025, 0.025, 0.0125, 4.5, 4.5),
                 (0.152, -0.064, 0.024, 0.024, 0.0125, 4.5, 4.5)])
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "gold", u0=0.92, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        K.box(f"mag_pip{i}", 0.142 + i * 0.0012, 0.150 + i * 0.0012, -0.050 + i * 0.014, -0.042 + i * 0.014, 0.0012, y=0.0128,
              mat="glow_a", bevel=0.0, mirror=True)

    # support-hand pad under the lower jaw
    K.skin("fore_pad", jaw_l, "carbon", x0=0.330, x1=0.520, a0=128, a1=232, off=0.0030, thick=0.0020, skew0=SW, skew1=SW)
    K.array_x(lambda i, x: K.skin(f"pad_rib{i}", jaw_l, "steel", x0=x, x1=x + 0.005, a0=140, a1=220, off=0.0052,
                                  thick=0.0008, skew0=SW, skew1=SW), 0.360, 0.030, 5)

    # ------------------------------------------------------------------ sweeping white thumbhole loop: strut + butt
    strut = Spine([(-0.030, 0.030, 0.007, 0.007, 0.009, 3.0, 3.0), (-0.090, 0.004, 0.010, 0.010, 0.013, 3.0, 3.0),
                   (-0.220, -0.002, 0.012, 0.011, 0.015, 3.0, 3.0), (-0.340, 0.012, 0.014, 0.012, 0.016, 3.0, 3.0),
                   (-0.368, 0.030, 0.012, 0.010, 0.016, 3.0, 3.0)])
    K.skin("stock_strut", strut, "ceramic")
    K.skin("strut_line", strut, "gold", u0=0.12, u1=0.86, a0=86, a1=94, off=0.0004, thick=0.0006, mirror=True)
    K.prof("butt", [(-0.360, 0.126), (-0.386, 0.118), (-0.392, 0.016), (-0.380, -0.004), (-0.358, 0.000)], 0.034,
           mat="polymer", bevel=0.007, seg=3)
    K.prof("grip_web", [(-0.048, 0.060), (-0.012, 0.060), (-0.036, 0.020), (-0.058, 0.024)], 0.016, mat="titanium", bevel=0.003)
    K.skin("cheek_pad", master, "carbon", x0=-0.300, x1=-0.130, a0=-34, a1=34, off=0.0034, thick=0.0026, skew0=SW, skew1=-SW)

    # ------------------------------------------------------------------ flush HUD emitter on the roof
    K.lathe("hud_base", [(0.132, 0.0060), (0.150, 0.0045), (0.156, 0.0020)], z=master.top(0.14) + 0.002, mat="gold", segs=24)
    K.rod("hud_arm", (0.150, 0.0, master.top(0.15) + 0.004), (0.176, 0.0, 0.142), 0.0020, mat="titanium")
    K.holo("hud", 0.180, 0.166, 0.062, 0.044)
