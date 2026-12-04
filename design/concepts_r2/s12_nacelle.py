# -*- coding: utf-8 -*-
"""S12 NACELLE — round 2 (STREAMLINE). One slim line with one bold ring.

A short white ring cowl with a gold lip (about 110 mm across, 90 mm long) surrounds the rail root
like an engine intake; the two rails pass through its centre; three swept struts join it to the
hull nose with daylight between. A second, smaller ring holds the rails near the muzzle.
The window shows a turbine-like stack of gold discs (ornament only).
Decorative, non-functional prop: nothing inside reproduces a real mechanism.
"""
from axiom_kit import Spine

META = {
    "id": "S12",
    "name": "NACELLE",
    "tagline_ja": "ジェットエンジンの吸気口のような白いリングが主役。細い一本の線の途中に金縁の太いリングが浮かび、銃口近くに小さなリングがもう一つ",
    "tagline_en": "One slim line with one bold ring: a white jet-intake cowl with a gold lip floats around the rail root on three swept struts",
    "silhouette": "long and low line; one bold 110 mm ring cowl at the rail root standing just above and below the line; a small second ring near the muzzle; open twin rails between them; closed teardrop hull with a thumbhole stock",
    "signature": ["white ring cowl with a gold intake lip on three swept struts, daylight all round",
                  "small muzzle ring that clasps both rails", "side window over a turbine-like stack of gold discs"],
    "transform": "the ring cowl slides forward along the rails to the muzzle ring and its rear half opens into four petals; the two cheek doors swing out on their 45-degree seams",
    "vfx": "cyan light runs around the cowl band and along the waterline; at the flash the cowl's inner face glows white like an intake at full power, then cools from vermilion to dark copper",
    "real_cues": ["aircraft engine nacelles and intake lips", "muzzle shrouds and ring cowls",
                  "thumbhole precision-rifle stocks (straight comb, closed hand hole)"],
    "designer": "Claude Opus (Industrial Design)",
}

AX = 0.090      # rail axis = centre of the ring cowls
S = 0.60        # 30-degree rake
D = 1.0         # 45-degree rake (movable doors)


def build(K):
    # ------------------------------------------------------------------ hull: black titanium body under a white shell
    hull = Spine([
        (-0.386, 0.1090, 0.0140, 0.0130, 0.0140, 3.0, 3.0),
        (-0.250, 0.1060, 0.0180, 0.0230, 0.0180, 2.8, 2.8),
        (-0.120, 0.0970, 0.0270, 0.0360, 0.0240, 2.6, 2.6),
        (0.000, 0.0920, 0.0320, 0.0420, 0.0270, 2.6, 2.4),
        (0.120, 0.0930, 0.0310, 0.0380, 0.0265, 2.6, 2.4),
        (0.220, 0.0940, 0.0280, 0.0290, 0.0220, 2.8, 2.6),
        (0.300, 0.0920, 0.0200, 0.0180, 0.0130, 3.0, 3.0),
    ])
    WX0, WX1 = 0.086, 0.206                       # window bay, ends raked 30 degrees
    K.skin("hull_rear", hull, "titanium", x1=WX0, skew1=S)
    K.skin("hull_front", hull, "titanium", x0=WX1, skew0=S)
    K.skin("bay_roof", hull, "titanium", x0=WX0, x1=WX1, a0=-42, a1=42, off=-0.003, thick=0.003, skew0=S, skew1=S)
    K.skin("bay_floor", hull, "titanium", x0=WX0, x1=WX1, a0=116, a1=244, off=-0.003, thick=0.003, skew0=S, skew1=S)

    # decorative turbine-like core behind the window (ornament only)
    CZ = hull.point(hull.u_at_x(0.146), 90.0)[2]
    K.tube("core_axle", WX0 - 0.004, WX1 + 0.004, 0.0045, z=CZ, mat="steel", segs=16)
    K.array_x(lambda i, x: K.ring(f"core_disc{i}", x, 0.0185 - 0.0016 * i, 0.0058, 0.0030, z=CZ, mat="gold", segs=36),
              0.104, 0.017, 5)
    K.lathe("core_spinner", [(0.186, 0.0105), (0.196, 0.0085), (0.204, 0.0030)], z=CZ, mat="glow_c", segs=24)
    K.tube("core_glow", 0.098, 0.184, 0.0080, z=CZ, mat="glow_c", segs=20)
    K.skin("glass", hull, "glass", x0=WX0, x1=WX1, a0=42, a1=116, off=-0.0012, thick=0.0012, skew0=S, skew1=S, mirror=True, bevel=0.0)
    K.skin("win_trim", hull, "gold", x0=WX0 + 0.003, x1=WX1 + 0.003, a0=113, a1=116, off=0.0002, thick=0.0010, skew0=S, skew1=S, mirror=True)

    # ------------------------------------------------------------------ white ceramic shell; the cheek doors are the movable armour (45-deg, wide seams)
    K.skin("shell_stock", hull, "ceramic", x0=-0.383, x1=-0.104, a0=-114, a1=114, off=0.0004, thick=0.0028, skew1=S)
    K.skin("shell_roof", hull, "ceramic", x0=-0.098, x1=0.252, a0=-39, a1=39, off=0.0004, thick=0.0028, skew0=S, skew1=S)
    K.skin("door_rear", hull, "ceramic", x0=-0.098, x1=WX0 - 0.007, a0=45, a1=114, off=0.0004, thick=0.0030, skew0=S, skew1=D, mirror=True)
    K.skin("door_front", hull, "ceramic", x0=WX1 + 0.007, x1=0.252, a0=45, a1=114, off=0.0004, thick=0.0030, skew0=D, skew1=S, mirror=True)
    K.skin("shell_nose", hull, "ceramic", x0=0.258, x1=0.300, a0=-112, a1=112, off=0.0004, thick=0.0024, skew0=S)
    K.skin("waterline", hull, "glow_c", x0=-0.320, x1=0.290, a0=117, a1=119, off=0.0006, thick=0.0006, mirror=True)
    K.skin("belly_keel", hull, "carbon", x0=-0.020, x1=0.240, a0=140, a1=220, off=0.0004, thick=0.0018)
    K.skin("display", hull, "glow_c", x0=-0.230, x1=-0.170, a0=66, a1=98, off=0.0034, thick=0.0008, skew0=S, skew1=S, mirror=True)
    K.skin("nameplate", hull, "gold", x0=-0.300, x1=-0.255, a0=80, a1=92, off=0.0034, thick=0.0006, mirror=True)
    K.skin("cheek_pad", hull, "carbon", x0=-0.320, x1=-0.150, a0=-32, a1=32, off=0.0034, thick=0.0028, skew0=S, skew1=-S)

    # ------------------------------------------------------------------ twin rails through the ring
    rail_u = Spine([(0.230, AX + 0.020, 0.0100, 0.0100, 0.0090, 4.0, 4.0), (0.960, AX + 0.020, 0.0094, 0.0094, 0.0084, 4.0, 4.0)])
    rail_l = Spine([(0.230, AX - 0.020, 0.0100, 0.0100, 0.0090, 4.0, 4.0), (0.922, AX - 0.020, 0.0094, 0.0094, 0.0084, 4.0, 4.0)])
    K.skin("rail_upper", rail_u, "titanium", skew1=2.0)
    K.skin("rail_lower", rail_l, "titanium", skew1=-2.0)
    for nm, sp, a_in in (("u", rail_u, 180), ("l", rail_l, 0)):
        K.skin(f"conductor_{nm}", sp, "gold", x0=0.430, x1=0.880, a0=a_in - 30, a1=a_in + 30, off=0.0002, thick=0.0010)
        K.skin(f"rail_line_{nm}", sp, "glow_c", x0=0.440, x1=0.830, a0=89.3, a1=90.7, off=0.0005, thick=0.0005, mirror=True)
    K.skin("fairing_u", rail_u, "ceramic", x0=0.436, x1=0.826, a0=-74, a1=74, off=0.0004, thick=0.0022, skew0=-0.6, skew1=-0.6)
    K.skin("fairing_l", rail_l, "ceramic_g", x0=0.436, x1=0.700, a0=106, a1=254, off=0.0004, thick=0.0020, skew0=0.6, skew1=0.6)

    # seven raked bridges in the gap between the cowl and the muzzle ring (ornament)
    def bridge(i, x):
        lt, ub = AX - 0.0115, AX + 0.0115
        K.prof(f"bridge{i}", [(x, lt), (x + 0.010, lt), (x + 0.0238, ub), (x + 0.0138, ub)], 0.0100,
               mat="silver" if i % 2 == 0 else "steel", bevel=0.0012)
        K.cyl_y(f"bridge{i}_pin", x + 0.0119, AX, 0.0026, 0.0140, mat="gold", bevel=0.0, n=12)
    K.array_x(bridge, 0.448, 0.058, 7)
    K.sphere("muzzle_core", 0.900, AX, 0.0040, mat="glow_w", n=16)

    # ------------------------------------------------------------------ the ring cowl: aerofoil section revolved about the rail axis
    cowl_sec = [(0.4215, 0.0470), (0.4185, 0.0515), (0.4110, 0.0545), (0.3980, 0.0555), (0.3800, 0.0550), (0.3600, 0.0528),
                (0.3420, 0.0490), (0.3310, 0.0460), (0.3300, 0.0446), (0.3450, 0.0444), (0.3700, 0.0435), (0.3950, 0.0425),
                (0.4100, 0.0428), (0.4180, 0.0442)]
    K.revolve("cowl", cowl_sec, z=AX, mat="ceramic", segs=64, closed=True)
    K.revolve("cowl_lip", [(0.4228, 0.0470), (0.4198, 0.0522), (0.4120, 0.0552), (0.4060, 0.0560), (0.4060, 0.0420), (0.4140, 0.0422), (0.4202, 0.0440)],
              z=AX, mat="gold", segs=64, closed=True)
    K.revolve("cowl_band", [(0.3640, 0.0540), (0.3720, 0.0548), (0.3720, 0.0538), (0.3640, 0.0530)], z=AX, mat="glow_c", segs=64, closed=True)
    K.revolve("cowl_throat", [(0.3880, 0.0425), (0.3960, 0.0423), (0.3960, 0.0416), (0.3880, 0.0418)], z=AX, mat="glow_c", segs=64, closed=True)
    K.revolve("cowl_tail", [(0.3292, 0.0453), (0.3360, 0.0476), (0.3360, 0.0438)], z=AX, mat="gunmetal", segs=64, closed=True)

    # three swept struts (top-left, top-right, bottom): built pointing up, then turned about the rail axis
    for i, ang in enumerate((60.0, -60.0, 180.0)):
        st = K.prof(f"strut{i}", [(0.226, AX + 0.010), (0.262, AX + 0.010), (0.356, AX + 0.0470), (0.334, AX + 0.0470)],
                    0.0060, mat="titanium", bevel=0.0018, taper=(0.0080, 0.0050))
        K.place(st, rot=(ang, 0.0, 0.0), about=(0.0, 0.0, AX))
        pin = K.sphere(f"strut{i}_boss", 0.290, AX + 0.0265, 0.0040, mat="gold", n=14)
        K.place(pin, rot=(ang, 0.0, 0.0), about=(0.0, 0.0, AX))

    # small muzzle ring clasping both rails (daylight at the sides)
    K.revolve("muzzle_ring", [(0.882, 0.0300), (0.879, 0.0352), (0.868, 0.0372), (0.846, 0.0362), (0.840, 0.0330),
                              (0.842, 0.0294), (0.862, 0.0291), (0.878, 0.0293)], z=AX, mat="ceramic", segs=48, closed=True)
    K.revolve("muzzle_lip", [(0.8835, 0.0300), (0.8800, 0.0360), (0.8760, 0.0368), (0.8760, 0.0292)], z=AX, mat="gold", segs=48, closed=True)

    # ------------------------------------------------------------------ grip, trigger guard, trigger
    grip = Spine([(-0.010, 0.056, 0.0180, 0.0200, 0.0150, 3.2, 3.2), (-0.024, 0.006, 0.0165, 0.0195, 0.0155, 3.2, 3.2),
                  (-0.042, -0.048, 0.0165, 0.0200, 0.0160, 3.2, 3.2), (-0.054, -0.084, 0.0155, 0.0190, 0.0150, 3.2, 3.2)])
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "gold", u0=0.94, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.002, 0.054), (0.100, 0.054), (0.094, 0.010), (0.076, -0.020), (-0.018, -0.026)], 0.0085,
           mat="titanium", bevel=0.0015, holes=[[(0.016, 0.046), (0.088, 0.046), (0.082, 0.010), (0.068, -0.012), (0.004, -0.016)]])
    K.prof("trigger", [(0.034, 0.047), (0.043, 0.047), (0.040, 0.016), (0.032, 0.008), (0.028, 0.012), (0.034, 0.020)], 0.0055, mat="gold", bevel=0.0008)

    # ------------------------------------------------------------------ AX-K01 magazine prop (5 pips)
    mag = Spine([(0.136, 0.058, 0.0240, 0.0240, 0.0125, 4.5, 4.5), (0.148, -0.050, 0.0230, 0.0230, 0.0125, 4.5, 4.5)])
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "gold", u0=0.93, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        z = -0.036 + i * 0.015
        xc = 0.136 + (0.058 - z) * (0.012 / 0.108)
        K.box(f"mag_pip{i}", xc - 0.006, xc + 0.006, z, z + 0.009, 0.0012, y=0.0132, mat="glow_a", bevel=0.0, mirror=True)

    # ------------------------------------------------------------------ thumbhole stock: comb = hull, aerofoil lower strut, butt pad
    strut = Spine([(-0.058, -0.010, 0.0120, 0.0100, 0.0070, 2.4, 2.4), (-0.200, -0.008, 0.0130, 0.0110, 0.0075, 2.4, 2.4),
                   (-0.372, 0.016, 0.0140, 0.0120, 0.0090, 2.6, 2.6)])
    K.skin("stock_strut", strut, "titanium")
    K.skin("strut_shell", strut, "ceramic", x0=-0.340, x1=-0.090, a0=-96, a1=96, off=0.0004, thick=0.0020, skew0=S, skew1=S)
    K.skin("strut_line", strut, "glow_c", x0=-0.320, x1=-0.110, a0=104, a1=107, off=0.0005, thick=0.0005, mirror=True)
    K.prof("butt", [(-0.372, 0.126), (-0.392, 0.120), (-0.404, 0.008), (-0.392, -0.006), (-0.370, -0.002)], 0.034,
           mat="polymer", bevel=0.007, seg=3)
    K.prof("butt_cap", [(-0.394, 0.112), (-0.399, 0.110), (-0.405, 0.020), (-0.400, 0.020)], 0.022, mat="gold", bevel=0.0010)
    K.prof("grip_web", [(-0.052, 0.050), (-0.026, 0.050), (-0.050, -0.006), (-0.070, -0.006)], 0.016, mat="titanium", bevel=0.003)

    # ------------------------------------------------------------------ low emitter pod and hologram
    pod = Spine([(-0.010, 0.1220, 0.001, 0.001, 0.003), (0.020, 0.1280, 0.0070, 0.0060, 0.0110, 3.0, 3.0),
                 (0.070, 0.1290, 0.0075, 0.0060, 0.0115, 3.0, 3.0), (0.096, 0.1280, 0.0060, 0.0050, 0.0095, 3.0, 3.0)])
    K.skin("hud_pod", pod, "gunmetal")
    K.ring("hud_lens", 0.0965, 0.0058, 0.0036, 0.004, z=0.1285, mat="gold", segs=24)
    K.rod("hud_arm", (0.092, 0.0, 0.133), (0.140, 0.0, 0.150), 0.0020, mat="titanium")
    K.holo("hud", 0.142, 0.172, 0.064, 0.046)
