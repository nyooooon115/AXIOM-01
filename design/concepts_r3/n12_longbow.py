# -*- coding: utf-8 -*-
"""N12 LONGBOW - round 3 (NOIR). The long one.

1.39 m, the lowest (65 mm body) and longest of the series; the two rails take 55 % of the length.
Two slim decorative legs lie folded flat under the lower rail from a pivot near the rail root (ornament:
they only swing down in the animation). A long low sensor bar (300 mm) lies on the top line. In the gap a
single glowing "bowstring" runs diagonally from the lower rail root to the upper rail tip, carried by two
steel eyelets. The stock is an open rectangular frame with a small spike under the toe.
Fully original; a decorative, non-functional prop.
"""
from axiom_kit import Spine

META = {
    "id": "N12",
    "name": "LONGBOW",
    "tagline_ja": "いちばん長く低い1.39m。レール下に脚を折りたたみ、上面に30cmの細いセンサーバー、隙間に光る弦が一本",
    "tagline_en": "The longest and lowest (1.39 m): legs folded under the rail, a 300 mm sensor bar on top, one glowing string across the gap",
    "silhouette": "very long and low; short body, rails for 55 % of the length with a thin double line of folded legs under the lower rail; long flat bar on the top line; open rectangular frame stock with a spike under the toe",
    "signature": ["two folded decorative legs under the lower rail with a visible pivot block",
                  "300 mm low sensor bar on the top line", "one glowing diagonal 'bowstring' across the gap, held by two steel eyelets"],
    "transform": "the legs swing down 60 degrees from their pivot and splay; the sensor bar slides forward 30 mm; the rail plates part on raked seams",
    "vfx": "the bowstring glows cyan from root to tip; at the flash it turns white-hot and the two eyelets flare amber",
    "real_cues": ["long-range target rifles with folding legs (fold-flat idea only)", "low rail-mounted sensor bars",
                  "open frame target stocks"],
    "designer": "Claude Opus (Industrial Design)",
}

S = 0.60        # 30-degree rake
TOP = 0.110
UZ, LZ = 0.1005, 0.0545          # rail centre lines
GL, GU = LZ + 0.0085, UZ - 0.0095  # gap edges (0.063 .. 0.091)


def build(K):
    # ------------------------------------------------------------------ body: short, low billet
    body = Spine([
        (-0.150, 0.0790, 0.0260, 0.0260, 0.0200),
        (-0.090, 0.0785, 0.0310, 0.0330, 0.0250),
        (0.060, 0.0785, 0.0315, 0.0340, 0.0260),
        (0.150, 0.0790, 0.0305, 0.0320, 0.0240),
        (0.178, 0.0795, 0.0300, 0.0300, 0.0230),
    ], p=6.0)
    WX0, WX1 = 0.030, 0.118
    K.skin("body_rear", body, "cerakote", x1=WX0, skew1=S)
    K.skin("body_front", body, "cerakote", x0=WX1, skew0=S, skew1=S)
    K.skin("bay_roof", body, "cerakote", x0=WX0, x1=WX1, a0=-84, a1=84, off=-0.004, thick=0.004, skew0=S, skew1=S)
    K.skin("bay_floor", body, "cerakote", x0=WX0, x1=WX1, a0=96, a1=264, off=-0.004, thick=0.004, skew0=S, skew1=S)
    K.skin("glass", body, "glass", x0=WX0, x1=WX1, a0=84, a1=96, off=-0.0012, thick=0.0012, skew0=S, skew1=S, mirror=True, bevel=0.0)
    K.skin("win_frame", body, "steel", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=81.5, a1=84, off=0.0002, thick=0.0010, skew0=S, skew1=S, mirror=True)
    K.skin("win_frame_b", body, "steel", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=96, a1=98.5, off=0.0002, thick=0.0010, skew0=S, skew1=S, mirror=True)
    CZ = body.point(body.u_at_x(0.075), 90.0)[2]
    K.tube("core_bar", WX0 - 0.006, WX1 + 0.006, 0.0036, z=CZ, mat="glow_c", segs=16)
    for i, x in enumerate((0.050, 0.066, 0.082, 0.098)):
        K.ring(f"core_ring{i}", x, 0.0120 - 0.0012 * i, 0.0034, 0.0030, z=CZ, mat="gold", segs=32)

    K.skin("cheek", body, "gunmetal", x0=-0.100, x1=0.014, a0=74, a1=106, off=0.0004, thick=0.0022, skew0=S, skew1=S, mirror=True)
    K.skin("cheek_front", body, "gunmetal", x0=0.132, x1=0.168, a0=74, a1=106, off=0.0004, thick=0.0022, skew0=S, skew1=S, mirror=True)
    K.skin("display", body, "glow_c", x0=-0.136, x1=-0.110, a0=84, a1=96, off=0.0006, thick=0.0008, skew0=S, skew1=S, mirror=True)
    K.skin("pin_line", body, "label", x0=-0.140, x1=0.170, a0=116.0, a1=117.0, off=0.0004, thick=0.0005, mirror=True)
    y_lab = -(body.half_width(-0.05) + 0.0004 + 0.0022 + 0.0002)
    K.text("lbl_name", "AXIOM-01", -0.088, 0.0820, 0.0072, y_lab, mirror=True)
    K.text("lbl_sub", "KINETIC DEMONSTRATOR", -0.088, 0.0755, 0.0027, y_lab, mirror=True)

    # ------------------------------------------------------------------ two long low rails
    rail_u = Spine([(0.120, UZ, 0.0095, 0.0095, 0.0105), (0.550, UZ, 0.0095, 0.0095, 0.0105), (0.930, UZ, 0.0095, 0.0095, 0.0102)], p=7.0)
    rail_l = Spine([(0.120, LZ, 0.0085, 0.0085, 0.0095), (0.550, LZ, 0.0085, 0.0085, 0.0095), (0.930, LZ, 0.0085, 0.0085, 0.0093)], p=7.0)
    TIP = (0.915, TOP)
    XU = TIP[0] - S * (TIP[1] - UZ)
    XL = TIP[0] - S * (TIP[1] - LZ)
    K.skin("rail_upper", rail_u, "titanium", x1=XU, skew1=S)
    K.skin("rail_lower", rail_l, "titanium", x1=XL, skew1=S)
    K.skin("tip_u", rail_u, "steel", x0=XU - 0.034, x1=XU, a0=0, a1=359.9, off=0.0004, thick=0.0010, skew0=S, skew1=S)
    K.skin("tip_l", rail_l, "steel", x0=XL - 0.028, x1=XL, a0=0, a1=359.9, off=0.0004, thick=0.0010, skew0=S, skew1=S)
    K.skin("conductor_u", rail_u, "gold", x0=0.240, x1=0.860, a0=168, a1=192, off=0.0002, thick=0.0010)
    K.skin("conductor_l", rail_l, "gold", x0=0.240, x1=0.840, a0=-12, a1=12, off=0.0002, thick=0.0010)
    K.prof("rail_line", [(0.230, 0.0968), (0.875, 0.0968), (0.875, 0.0980), (0.230, 0.0980)], 0.0006, y=-0.0108, mat="glow_c", bevel=0.0, mirror=True)
    for i, (xa, xb) in enumerate(((0.226, 0.540), (0.552, 0.850))):
        K.skin(f"rail_plate{i}", rail_u, "gunmetal", x0=xa, x1=xb, a0=-80, a1=80, off=0.0004, thick=0.0024, skew0=-S, skew1=-S)
    K.text("lbl_rail", "RAIL 12", 0.300, 0.1035, 0.0038, -(0.0105 + 0.0004 + 0.0024 + 0.0002), mirror=True)

    # ------------------------------------------------------------------ the bowstring: one glowing diagonal across the gap (ornament)
    A = (0.205, GL - 0.0010)
    B = (0.866, GU + 0.0010)

    def zs(x):
        return A[1] + (x - A[0]) * (B[1] - A[1]) / (B[0] - A[0])
    K.rod("bowstring", (A[0], 0.0, A[1]), (B[0], 0.0, B[1]), 0.0016, mat="glow_c", n=12)
    K.cyl_y("anchor_l", A[0], GL + 0.0005, 0.0040, 0.0140, mat="gold", bevel=0.0, n=6)
    K.cyl_y("anchor_u", B[0], GU - 0.0005, 0.0040, 0.0140, mat="gold", bevel=0.0, n=6)
    for i, (x, down) in enumerate(((0.430, True), (0.650, False))):
        z = zs(x)
        K.ring_y(f"eyelet{i}", x, z, 0.0048, 0.0021, 0.0050, mat="steel", n=24, bevel=0.0004)
        if down:
            z0, z1 = GL - 0.0010, z - 0.0040
        else:
            z0, z1 = z + 0.0040, GU + 0.0010
        xb = x - S * (z1 - z0)
        K.prof(f"eyelet_post{i}", [(xb - 0.0016, z0), (xb + 0.0016, z0), (x + 0.0016, z1), (x - 0.0016, z1)] if down else
               [(x - 0.0016, z0), (x + 0.0016, z0), (x + 0.0016 + S * (z1 - z0), z1), (x - 0.0016 + S * (z1 - z0), z1)],
               0.0040, mat="steel", bevel=0.0)
    K.lathe("emitter", [(0.176, 0.0070), (0.192, 0.0050), (0.204, 0.0014)], z=0.5 * (GL + GU), mat="gold", segs=6)

    # ------------------------------------------------------------------ folded legs under the lower rail (ornament)
    K.prof("leg_pivot", [(0.178, 0.0470), (0.242, 0.0470), (0.234, 0.0290), (0.190, 0.0290)], 0.0240, mat="gunmetal", bevel=0.0025, seg=3)
    K.cyl_y("leg_pin", 0.212, 0.0370, 0.0050, 0.0300, mat="steel", bevel=0.0, n=24)
    K.cyl_y("leg_pin_cap", 0.212, 0.0370, 0.0025, 0.0320, mat="gold", bevel=0.0, n=6)
    for side in (1.0, -1.0):
        nm = "L" if side > 0 else "R"
        y = 0.0080 * side
        # the leg hangs 2 mm under the rail (a thin line of daylight) and is clipped to it only at the foot
        K.prof(f"leg_{nm}", [(0.215, 0.0320), (0.585, 0.0385), (0.600, 0.0440), (0.215, 0.0440)], 0.0048, y=y,
               mat="gunmetal", bevel=0.0010, seg=2)
        K.prof(f"leg_band_{nm}", [(0.300, 0.0335), (0.318, 0.0338), (0.3277, 0.0440), (0.3097, 0.0440)], 0.0052, y=y,
               mat="steel", bevel=0.0)
        K.prof(f"foot_{nm}", [(0.583, 0.0385), (0.612, 0.0385), (0.618, 0.0465), (0.596, 0.0465)], 0.0056, y=y,
               mat="steel", bevel=0.0010, seg=2)

    # ------------------------------------------------------------------ grip, trigger guard, trigger
    grip = Spine([(-0.004, 0.064, 0.0175, 0.0195, 0.0150), (-0.018, 0.010, 0.0165, 0.0195, 0.0155),
                  (-0.036, -0.045, 0.0165, 0.0200, 0.0158), (-0.050, -0.084, 0.0155, 0.0190, 0.0150)], p=3.6)
    K.skin("grip", grip, "polymer", na=48)
    K.skin("grip_cap", grip, "steel", u0=0.95, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.060), (0.100, 0.060), (0.090, 0.006), (0.068, -0.020), (-0.014, -0.024)], 0.0085,
           mat="titanium", bevel=0.0015, seg=3, holes=[[(0.020, 0.046), (0.088, 0.046), (0.080, 0.008), (0.062, -0.011), (0.008, -0.014)]])
    K.prof("trigger", [(0.036, 0.048), (0.045, 0.048), (0.042, 0.020), (0.034, 0.012), (0.030, 0.016), (0.036, 0.024)], 0.0055,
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

    # ------------------------------------------------------------------ open rectangular frame stock + toe spike
    comb = Spine([(-0.462, 0.0980, 0.0120, 0.0120, 0.0140), (-0.300, 0.0980, 0.0120, 0.0120, 0.0145),
                  (-0.120, 0.0985, 0.0120, 0.0120, 0.0160)], p=6.0)
    K.skin("comb", comb, "cerakote")
    K.skin("comb_pad", comb, "carbon", x0=-0.420, x1=-0.200, a0=-70, a1=70, off=0.0004, thick=0.0014, skew0=S, skew1=-S)
    lower = Spine([(-0.462, 0.0200, 0.0080, 0.0080, 0.0110), (-0.140, 0.0200, 0.0080, 0.0080, 0.0110)], p=6.0)
    K.skin("lower_bar", lower, "titanium")
    K.prof("front_post", [(-0.162, 0.0130), (-0.138, 0.0130), (-0.096, 0.0550), (-0.120, 0.0550)], 0.0200, mat="titanium", bevel=0.0020)
    K.prof("rear_post", [(-0.452, 0.0260), (-0.436, 0.0260), (-0.436, 0.0880), (-0.452, 0.0880)], 0.0180, mat="gunmetal", bevel=0.0015)
    K.prof("butt", [(-0.458, 0.1110), (-0.474, 0.1080), (-0.478, 0.0120), (-0.468, 0.0060), (-0.456, 0.0080)], 0.0440,
           mat="polymer", bevel=0.0040, seg=3)
    K.prof("butt_strip", [(-0.4745, 0.0990), (-0.4800, 0.0970), (-0.4825, 0.0500), (-0.4770, 0.0500)], 0.0240, mat="steel", bevel=0.0008)
    K.prof("toe_spike", [(-0.444, 0.0140), (-0.412, 0.0140), (-0.436, -0.0200), (-0.442, -0.0200)], 0.0080, mat="steel", bevel=0.0008)
    K.text("lbl_motto", "PROVEN, NOT PROMISED.", -0.400, 0.0170, 0.0028, -(0.0110 + 0.0002), mirror=True)

    # ------------------------------------------------------------------ long low sensor bar on the top line (display light) + hologram
    bar = Spine([(-0.130, 0.1150, 0.0030, 0.0020, 0.0060), (-0.112, 0.1150, 0.0068, 0.0060, 0.0095),
                 (0.150, 0.1150, 0.0068, 0.0060, 0.0095), (0.170, 0.1150, 0.0062, 0.0056, 0.0090)], p=7.0)
    K.skin("sensor_bar", bar, "gunmetal", skew1=-S)
    K.prof("bar_slit", [(-0.100, 0.1147), (0.140, 0.1147), (0.140, 0.1157), (-0.100, 0.1157)], 0.0006, y=-0.0098, mat="glow_c", bevel=0.0, mirror=True)
    K.skin("bar_cap", bar, "steel", x0=0.150, x1=0.163, a0=0, a1=359.9, off=0.0003, thick=0.0008, skew0=-S, skew1=-S)
    K.ring("bar_lens", 0.1665, 0.0050, 0.0030, 0.0024, z=0.1150, mat="steel", segs=6)
    K.ring("bar_eye", 0.1662, 0.0030, 0.0, 0.0016, z=0.1150, mat="glow_c", segs=6)
    for i, x in enumerate((-0.080, 0.110)):
        K.prof(f"bar_foot{i}", [(x - 0.012, 0.1080), (x + 0.012, 0.1080), (x + 0.0145, 0.1130), (x - 0.0095, 0.1130)], 0.0230,
               mat="titanium", bevel=0.0008)
    K.rod("hud_arm", (0.160, 0.0, 0.1200), (0.186, 0.0, 0.1370), 0.0016, mat="titanium")
    K.holo("hud", 0.188, 0.1540, 0.0540, 0.0360)
