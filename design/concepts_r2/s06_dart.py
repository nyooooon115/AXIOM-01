# -*- coding: utf-8 -*-
"""S06 DART — round 2 (STREAMLINE). Spindle of revolution.

The body is one round spindle (largest radius 38 mm at about 30 % of the length) that tapers forward and
splits into two D-section halves with a narrow slit between them: the rails ARE the needle.
Tail: three slim fins in a Y; the lowest one is the stock blade and carries the butt pad.
The front shell is three petals split at 120 degrees (the movable armour) that echo the Y tail.
Decorative, non-functional prop: the parts inside the window and in the slit are ornaments.
"""
from axiom_kit import Spine

META = {
    "id": "S06",
    "name": "DART",
    "tagline_ja": "回転体の紡錘形。太い丸胴が前へ細くなり、針の先が上下二つに割れてレールになる。尾は Y 字の三枚羽根で、下の一枚が肩当て",
    "tagline_en": "A spindle of revolution that tapers into a split needle, with a Y of three slim tail fins; the lowest fin is the stock",
    "silhouette": "one smooth spindle, fattest just above the grip, tapering into a needle split by a narrow slit; small Y tail flights; swept lower fin down to the butt with a thumbhole loop",
    "signature": ["split-needle rails: the two halves of one tapering spindle with a narrow slit",
                  "Y-tail of three slim fins, the lowest is the stock blade",
                  "three-petal front shell split at 120 degrees with light in the seams"],
    "transform": "the three front petals peel open like a flower and the slit widens; the Y fins fold flat along the spindle to stow",
    "vfx": "cyan light breathes in the three petal seams; at the flash the slit goes white along its full length; heat fades back along the needle halves to dark copper",
    "real_cues": ["slim free-rifle and target-rifle proportions", "aerodynamic bodies of revolution (tail-finned spindles)",
                  "thumbhole stocks with a swept skeleton blade"],
    "designer": "Claude Opus (Industrial Design)",
}

AX = 0.072          # axis of the spindle
SL = 0.010          # half of the slit
S = 0.60            # 30-degree rake


def build(K):
    # ------------------------------------------------------------------ the spindle (round: up = dn = hw, p = 2)
    def st(x, r):
        return (x, AX, r, r, r, 2.0, 2.0)
    body = Spine([st(-0.336, 0.004), st(-0.318, 0.011), st(-0.260, 0.020), st(-0.150, 0.030), st(-0.040, 0.0355),
                  st(0.020, 0.0365), st(0.120, 0.0352), st(0.240, 0.0322), st(0.330, 0.0296), st(0.362, 0.0290)])
    WX0, WX1 = 0.044, 0.196                      # window bay
    K.skin("body_rear", body, "titanium", x1=WX0, skew1=S)
    K.skin("body_front", body, "titanium", x0=WX1, skew0=S)
    K.skin("bay_roof", body, "titanium", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=-40, a1=40, off=-0.003, thick=0.003, skew0=S, skew1=S)
    K.skin("bay_floor", body, "titanium", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=118, a1=242, off=-0.003, thick=0.003, skew0=S, skew1=S)

    # decorative core: a small gold dart inside five glowing rings
    K.tube("core_spine", WX0 + 0.006, WX1 - 0.006, 0.0030, z=AX, mat="steel", segs=16)
    K.lathe("core_dart", [(0.060, 0.0010), (0.084, 0.0100), (0.140, 0.0120), (0.168, 0.0080), (0.186, 0.0010)], z=AX, mat="gold", segs=32)
    K.array_x(lambda i, x: K.ring(f"core_ring{i}", x, 0.0225, 0.0190, 0.0040, z=AX, mat="glow_c", segs=36), 0.070, 0.026, 5)
    K.skin("glass", body, "glass", x0=WX0 - 0.003, x1=WX1 + 0.003, a0=40, a1=118, off=-0.0012, thick=0.0012, mirror=True, bevel=0.0,
           skew0=S, skew1=S)
    K.skin("win_trim_hi", body, "gold", x0=WX0 - 0.002, x1=WX1 + 0.002, a0=37, a1=41, off=0.0002, thick=0.0012, mirror=True, skew0=S, skew1=S)
    K.skin("win_trim_lo", body, "gold", x0=WX0 - 0.002, x1=WX1 + 0.002, a0=117, a1=121, off=0.0002, thick=0.0012, mirror=True, skew0=S, skew1=S)

    # ------------------------------------------------------------------ white ceramic shell
    K.skin("shell_tail", body, "ceramic", x0=-0.300, x1=-0.128, a0=-160, a1=160, off=0.0004, thick=0.0026, skew1=S)
    K.skin("shell_mid", body, "ceramic", x0=-0.122, x1=WX0 - 0.006, a0=-150, a1=150, off=0.0004, thick=0.0028, skew0=S, skew1=S)
    K.skin("shell_roof", body, "ceramic", x0=WX0 - 0.002, x1=WX1 + 0.002, a0=-34, a1=34, off=0.0004, thick=0.0028, skew0=S, skew1=S)
    # movable armour: three petals split at 120 degrees (seams 6 mm, light inside)
    for i, (pa, pb) in enumerate(((-56, 56), (64, 176), (184, 296))):
        K.skin(f"petal{i}", body, "ceramic", x0=WX1 + 0.006, x1=0.352, a0=pa, a1=pb, off=0.0004, thick=0.0028, skew0=S, skew1=S)
    for i, a in enumerate((60, 180, 300)):
        K.skin(f"petal_seam{i}", body, "glow_c", x0=WX1 + 0.010, x1=0.348, a0=a - 2.5, a1=a + 2.5, off=0.0002, thick=0.0006)
    # flow lines and marks on the shell
    K.skin("flow_line", body, "glow_c", x0=-0.290, x1=WX0 - 0.010, a0=102, a1=105, off=0.0034, thick=0.0006, mirror=True, skew0=S, skew1=S)
    K.skin("display", body, "glow_c", x0=-0.226, x1=-0.168, a0=66, a1=96, off=0.0040, skew0=S, skew1=S)
    K.skin("display_rim", body, "gold", x0=-0.230, x1=-0.164, a0=63, a1=99, off=0.0032, thick=0.0006, skew0=S, skew1=S)
    K.skin("nameplate", body, "gold", x0=-0.090, x1=-0.030, a0=80, a1=90, off=0.0034, thick=0.0006, mirror=True, skew0=S, skew1=S)
    K.skin("belly_keel", body, "gunmetal", x0=-0.150, x1=WX0 - 0.004, a0=156, a1=204, off=0.0004, thick=0.0018, skew0=S, skew1=S)

    # ------------------------------------------------------------------ the split needle (two D-section halves, slit 20 mm)
    up = Spine([(0.300, AX + SL + 0.0015, 0.0200, 0.0015, 0.0285, 2.0, 8.0), (0.620, AX + SL + 0.0015, 0.0135, 0.0015, 0.0185, 2.0, 8.0),
                (0.958, AX + SL + 0.0015, 0.0075, 0.0015, 0.0085, 2.0, 8.0)])
    lo = Spine([(0.300, AX - SL - 0.0015, 0.0015, 0.0200, 0.0285, 8.0, 2.0), (0.620, AX - SL - 0.0015, 0.0015, 0.0135, 0.0185, 8.0, 2.0),
                (0.944, AX - SL - 0.0015, 0.0015, 0.0075, 0.0085, 8.0, 2.0)])
    K.skin("needle_upper", up, "titanium", skew1=S)
    K.skin("needle_lower", lo, "titanium", skew1=S)
    K.skin("conductor_u", up, "gold", x0=0.370, x1=0.920, a0=152, a1=208, off=0.0002, thick=0.0010)
    K.skin("conductor_l", lo, "gold", x0=0.370, x1=0.905, a0=-28, a1=28, off=0.0002, thick=0.0010)
    K.skin("needle_line_u", up, "glow_c", x0=0.370, x1=0.930, a0=62, a1=68, off=0.0005, mirror=True)
    K.skin("needle_line_l", lo, "glow_c", x0=0.370, x1=0.915, a0=112, a1=118, off=0.0005, mirror=True)
    # white ceramic sleeves on the halves (fixed panels, thin seams)
    K.skin("sleeve_u", up, "ceramic", x0=0.372, x1=0.600, a0=-52, a1=52, off=0.0004, thick=0.0022, skew0=S, skew1=S)
    K.skin("sleeve_l", lo, "ceramic", x0=0.372, x1=0.560, a0=128, a1=232, off=0.0004, thick=0.0022, skew0=S, skew1=S)
    K.skin("tip_u", up, "gold", x0=0.926, x1=0.938, a0=0, a1=359.9, off=0.0006, thick=0.0010, skew0=S, skew1=S)
    K.skin("tip_l", lo, "gold", x0=0.912, x1=0.924, a0=0, a1=359.9, off=0.0006, thick=0.0010, skew0=S, skew1=S)

    # seven raked bridges in the slit (ornament)
    def bridge(i, x):
        K.prof(f"bridge{i}", [(x, AX - SL - 0.001), (x + 0.008, AX - SL - 0.001), (x + 0.020, AX + SL + 0.001), (x + 0.012, AX + SL + 0.001)],
               0.012 - i * 0.0006, mat="silver" if i % 2 == 0 else "steel", bevel=0.001)
        K.cyl_y(f"bridge{i}_pin", x + 0.010, AX, 0.0022, 0.0150 - i * 0.0006, mat="gold", bevel=0.0, n=12)
    K.array_x(bridge, 0.420, 0.070, 7)
    K.lathe("emitter", [(0.356, 0.0085), (0.374, 0.0068), (0.392, 0.0030)], z=AX, mat="gold", segs=28)
    K.sphere("emitter_core", 0.394, AX, 0.0040, mat="glow_w")

    # ------------------------------------------------------------------ Y tail: two upper flights at +-30 deg, lower fin = stock blade
    flight = [(-0.200, AX), (-0.262, AX + 0.030), (-0.318, AX + 0.058), (-0.346, AX + 0.066), (-0.372, AX + 0.063),
              (-0.358, AX + 0.034), (-0.338, AX)]
    for nm, ang in (("flight_r", 30.0), ("flight_l", -30.0)):
        f = K.prof(nm, flight, 0.0055, mat="titanium", bevel=0.0018, taper=(0.0045, 0.0065))
        K.place(f, rot=(ang, 0.0, 0.0), about=(0.0, 0.0, AX))
        g = K.prof(nm + "_tip", [(-0.340, AX + 0.0635), (-0.370, AX + 0.0610), (-0.3655, AX + 0.0530), (-0.332, AX + 0.0610)],
                   0.0062, mat="gold", bevel=0.0006)
        K.place(g, rot=(ang, 0.0, 0.0), about=(0.0, 0.0, AX))
    blade = [(-0.112, 0.058), (-0.160, 0.034), (-0.236, -0.006), (-0.296, -0.040), (-0.330, -0.054), (-0.366, -0.058),
             (-0.374, -0.040), (-0.374, 0.030), (-0.345, 0.060), (-0.300, 0.066), (-0.200, 0.062)]
    K.prof("stock_blade", blade, 0.010, mat="titanium", bevel=0.0025, taper=(0.012, 0.008),
           holes=[[(-0.262, 0.044), (-0.346, -0.002), (-0.330, -0.002), (-0.246, 0.044)]])
    K.prof("blade_inlay", [(-0.150, 0.034), (-0.232, -0.004), (-0.292, -0.036), (-0.300, -0.030), (-0.240, 0.004), (-0.158, 0.042)],
           0.0108, mat="ceramic", bevel=0.0008, taper=(0.0124, 0.0090))
    K.prof("butt", [(-0.370, 0.042), (-0.388, 0.038), (-0.394, 0.028), (-0.392, -0.050), (-0.384, -0.062), (-0.368, -0.060)],
           0.034, mat="polymer", bevel=0.007, seg=3)
    K.lathe("tail_cap", [(-0.352, 0.0010), (-0.340, 0.0060), (-0.326, 0.0110)], z=AX, mat="gold", segs=28)
    # heel bar closes the thumbhole loop from the blade to the grip toe
    heel = Spine([(-0.326, -0.047, 0.007, 0.007, 0.0085, 3.0, 3.0), (-0.180, -0.074, 0.007, 0.007, 0.0090, 3.0, 3.0),
                  (-0.050, -0.088, 0.007, 0.007, 0.0095, 3.0, 3.0)])
    K.skin("heel_bar", heel, "titanium")
    K.skin("heel_sleeve", heel, "ceramic", u0=0.25, u1=0.85, a0=-110, a1=110, off=0.0004, thick=0.0020, skew0=S, skew1=S)

    # ------------------------------------------------------------------ sensor bead on the crown + hologram
    pod = Spine([(-0.070, 0.1065, 0.002, 0.002, 0.003), (-0.030, 0.1130, 0.0085, 0.006, 0.0095), (0.030, 0.1150, 0.0085, 0.006, 0.0095),
                 (0.062, 0.1135, 0.0050, 0.004, 0.0065)], p=2.2)
    K.skin("sensor_bead", pod, "gunmetal")
    K.ring("sensor_lens", 0.063, 0.0060, 0.0036, 0.004, z=0.1135, mat="gold")
    K.rod("hud_arm", (0.058, 0.0, 0.116), (0.128, 0.0, 0.134), 0.0019, mat="titanium")
    K.holo("hud", 0.130, 0.150, 0.062, 0.042)

    # ------------------------------------------------------------------ grip, trigger, guard
    grip = Spine([(-0.010, 0.042, 0.018, 0.020, 0.0150, 3.2, 3.2), (-0.026, -0.010, 0.016, 0.019, 0.0155, 3.2, 3.2),
                  (-0.044, -0.060, 0.016, 0.020, 0.0160, 3.2, 3.2), (-0.054, -0.090, 0.015, 0.019, 0.0150, 3.2, 3.2)])
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "gold", u0=0.93, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.040), (0.100, 0.040), (0.098, -0.014), (0.084, -0.032), (0.014, -0.038),
                     (0.012, -0.031), (0.078, -0.026), (0.090, -0.012), (0.091, 0.034), (0.006, 0.034)], 0.009, mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.038, 0.036), (0.048, 0.036), (0.044, -0.004), (0.036, -0.012), (0.032, -0.008), (0.038, 0.000)],
           0.006, mat="gold", bevel=0.001)

    # ------------------------------------------------------------------ AX-K01 magazine prop (shows 5)
    mag = Spine([(0.142, 0.046, 0.024, 0.024, 0.0125, 4.5, 4.5), (0.152, -0.058, 0.024, 0.024, 0.0125, 4.5, 4.5)])
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "gold", u0=0.92, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        z0 = -0.046 + i * 0.0125
        xc = 0.142 + 0.010 * (0.046 - z0) / 0.104
        K.box(f"mag_pip{i}", xc - 0.006, xc + 0.006, z0, z0 + 0.0068, 0.0012, y=0.0128, mat="glow_a", bevel=0.0, mirror=True)
