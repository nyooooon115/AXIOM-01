# -*- coding: utf-8 -*-
"""S07 SABRE — round 2 (STREAMLINE). Leaf blade with a guard bow.

The top line is one shallow convex arc (crown +22 mm at 40 % of the length) from the butt to the muzzle.
The lower rail leaves the upper rail at the hull nose, bows downward and rejoins it in a ferrule near the
muzzle, so the see-through gap is a long leaf / lens with veins (raked bridges) instead of a parallel slot.
Below, one continuous guard bow runs from the front of the trigger guard, in front of the fingers, under
the grip and back to the butt: the thumbhole loop drawn like a sabre's knuckle bow.
A long slim window along the crown (a 'fuller') shows a gold-wound light rod.
Decorative, non-functional prop: the parts inside the window and between the rails are ornaments.
"""
import math
from axiom_kit import Spine

META = {
    "id": "S07",
    "name": "SABRE",
    "tagline_ja": "柳の葉のような刃の形。上辺はゆるい弓なりの一本線、下のレールがふくらんで先端で合わさる。グリップ下はサーベルの護拳のような弓",
    "tagline_en": "A willow-leaf blade: one gently arched top line, a lower rail that bows away and rejoins near the muzzle, and a sabre-style guard bow from trigger to butt",
    "silhouette": "shallow convex arc from butt to muzzle; leaf-shaped see-through lens between the straight-arched upper rail and the bowed lower rail; one sweeping guard bow under the grip forming the thumbhole",
    "signature": ["leaf-shaped rail lens with seven raked veins", "one continuous guard bow from the trigger guard to the butt",
                  "long slim 'fuller' window along the crown over a gold-wound light rod"],
    "transform": "the three white segments of the bowed lower rail fan further down and the lens opens wider; folds back to a slim leaf to stow",
    "vfx": "cyan light runs along the bowed lower rail like the edge of a blade; the lens fills white-hot at the flash; the veins cool from pale peach to dark copper",
    "real_cues": ["thumbhole stocks with a closed hand loop", "sabre knuckle bows and blade fullers (outline only)",
                  "curved one-piece shells of modern precision stocks"],
    "designer": "Claude Opus (Industrial Design)",
}

S = 0.60            # 30-degree rake
XC, ZC = 0.146, 0.126   # crown of the top line (40 % of the length)


def top(x):
    """The top line: one shallow convex arc, 22 mm lower at both ends than at the crown."""
    k = 0.0766 if x < XC else 0.0340
    return ZC - k * (x - XC) ** 2


def zu(x):          # upper rail centre
    return top(x) - 0.0115


def bow(x):         # how far the lower rail bows away (leaf / lens)
    t = (x - 0.310) / 0.580
    return 0.036 * math.sin(math.pi * t) if 0.0 < t < 1.0 else 0.0


def zl(x):          # lower rail centre
    return zu(x) - 0.0205 - bow(x)


def build(K):
    # ------------------------------------------------------------------ hull: its top follows the arc, the belly rises forward
    def hs(x, dn_z, hw, p=2.7):
        t_ = top(x)
        zc = 0.5 * (t_ + dn_z)
        h = 0.5 * (t_ - dn_z)
        return (x, zc, h, h, hw, p, p)
    hull = Spine([hs(-0.372, 0.010, 0.021, 3.0), hs(-0.300, 0.011, 0.026), hs(-0.160, 0.022, 0.032), hs(-0.020, 0.034, 0.036),
                  hs(0.100, 0.049, 0.034), hs(0.220, 0.063, 0.028), hs(0.330, 0.074, 0.022, 3.0), hs(0.362, 0.078, 0.019, 3.2)])
    WX0, WX1 = -0.120, 0.200                       # the 'fuller' window
    WA0, WA1 = 64, 100
    K.skin("hull_rear", hull, "titanium", x1=WX0, skew1=S)
    K.skin("hull_front", hull, "titanium", x0=WX1, skew0=S)
    K.skin("bay_roof", hull, "titanium", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=-WA0, a1=WA0, off=-0.003, thick=0.003, skew0=S, skew1=S)
    K.skin("bay_floor", hull, "titanium", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=WA1, a1=360 - WA1, off=-0.003, thick=0.003, skew0=S, skew1=S)

    # decorative core: a light rod wound with nine gold rings
    AXW = 0.5 * (hull.point(hull.u_at_x(0.04), WA0)[2] + hull.point(hull.u_at_x(0.04), WA1)[2])
    K.tube("core_rod", WX0 + 0.010, WX1 - 0.010, 0.0062, z=AXW, mat="glow_c", segs=24)
    K.tube("core_spine", WX0 + 0.004, WX1 - 0.004, 0.0040, z=AXW, mat="steel", segs=16)
    K.array_x(lambda i, x: K.ring(f"core_ring{i}", x, 0.0150, 0.0110, 0.0055, z=AXW, mat="gold", segs=32, bevel=0.0008), -0.084, 0.0335, 9)
    K.skin("glass", hull, "glass", x0=WX0 - 0.003, x1=WX1 + 0.003, a0=WA0, a1=WA1, off=-0.0012, thick=0.0012, mirror=True, bevel=0.0,
           skew0=S, skew1=S)
    K.skin("win_trim_hi", hull, "gold", x0=WX0 - 0.002, x1=WX1 + 0.002, a0=WA0 - 3, a1=WA0 + 1, off=0.0002, thick=0.0012, mirror=True,
           skew0=S, skew1=S)
    K.skin("win_trim_lo", hull, "gold", x0=WX0 - 0.002, x1=WX1 + 0.002, a0=WA1 - 1, a1=WA1 + 3, off=0.0002, thick=0.0012, mirror=True,
           skew0=S, skew1=S)

    # ------------------------------------------------------------------ white ceramic shell (fixed panels, thin raked seams)
    K.skin("shell_stock", hull, "ceramic", x0=-0.366, x1=-0.128, a0=-118, a1=118, off=0.0004, thick=0.0028, skew1=S)
    K.skin("shell_spine", hull, "ceramic", x0=WX0 - 0.002, x1=WX1 + 0.002, a0=-WA0 + 4, a1=WA0 - 4, off=0.0004, thick=0.0028, skew0=S, skew1=S)
    K.skin("shell_cheek", hull, "ceramic", x0=WX0 - 0.002, x1=WX1 + 0.002, a0=WA1 + 4, a1=146, off=0.0004, thick=0.0028, skew0=S, skew1=S,
           mirror=True)
    K.skin("shell_nose", hull, "ceramic", x0=0.206, x1=0.340, a0=-118, a1=118, off=0.0004, thick=0.0028, skew0=S, skew1=S)
    K.skin("belly_keel", hull, "gunmetal", x0=-0.300, x1=0.330, a0=150, a1=210, off=0.0004, thick=0.0020, skew0=S, skew1=S)
    K.skin("cheek_pad", hull, "carbon", x0=-0.300, x1=-0.150, a0=-36, a1=36, off=0.0034, thick=0.0022, skew0=S, skew1=-S)
    # flow line under the fuller, display, nameplate
    K.skin("flow_line", hull, "glow_c", x0=-0.350, x1=0.345, a0=120, a1=123, off=0.0034, thick=0.0006, mirror=True, skew0=S, skew1=S)
    K.skin("display", hull, "glow_c", x0=-0.300, x1=-0.236, a0=62, a1=96, off=0.0040, skew0=S, skew1=S)
    K.skin("display_rim", hull, "gold", x0=-0.304, x1=-0.232, a0=59, a1=99, off=0.0032, thick=0.0006, skew0=S, skew1=S)
    K.skin("nameplate", hull, "gold", x0=0.236, x1=0.300, a0=78, a1=90, off=0.0034, thick=0.0006, mirror=True, skew0=S, skew1=S)

    # ------------------------------------------------------------------ the leaf: arched upper rail + bowed lower rail
    xs_u = [0.280, 0.400, 0.520, 0.640, 0.760, 0.880, 0.952]
    rail_u = Spine([(x, zu(x), 0.0115 - 0.002 * (x - 0.28) / 0.672, 0.0102 - 0.0017 * (x - 0.28) / 0.672,
                     0.0105 - 0.0022 * (x - 0.28) / 0.672, 4.0, 4.0) for x in xs_u])
    xs_l = [0.290, 0.330, 0.380, 0.450, 0.530, 0.600, 0.670, 0.750, 0.820, 0.870, 0.905]
    rail_l = Spine([(x, zl(x), 0.0098, 0.0105, 0.0095, 4.0, 4.0) for x in xs_l])
    K.skin("rail_upper", rail_u, "titanium", skew1=S)
    K.skin("rail_lower", rail_l, "titanium")
    K.skin("conductor_u", rail_u, "gold", x0=0.340, x1=0.860, a0=150, a1=210, off=0.0002, thick=0.0012)
    K.skin("conductor_l", rail_l, "gold", x0=0.345, x1=0.850, a0=-30, a1=30, off=0.0002, thick=0.0012)
    K.skin("rail_line_u", rail_u, "glow_c", x0=0.360, x1=0.930, a0=86, a1=93, off=0.0005, mirror=True)
    # the movable armour: three white segments on the bowed rail, wide raked seams
    for i, (xa, xb) in enumerate(((0.345, 0.500), (0.507, 0.672), (0.679, 0.840))):
        K.skin(f"edge_shell{i}", rail_l, "ceramic", x0=xa, x1=xb, a0=52, a1=308, off=0.0004, thick=0.0024, skew0=S, skew1=S)
    K.skin("edge_line", rail_l, "glow_c", x0=0.340, x1=0.850, a0=178, a1=182, off=0.0032, thick=0.0006)
    # ferrule where the two rails meet again, and the tip
    fer = Spine([(0.866, 0.5 * (zu(0.866) + zl(0.866)), 0.0200, 0.0215, 0.0118, 4.0, 4.0),
                 (0.906, 0.5 * (zu(0.906) + zl(0.906)), 0.0195, 0.0205, 0.0112, 4.0, 4.0)])
    K.skin("ferrule", fer, "gunmetal", skew0=-S, skew1=S)
    K.skin("ferrule_band", fer, "gold", x0=0.882, x1=0.889, a0=0, a1=359.9, off=0.0004, thick=0.0010, skew0=S, skew1=S)
    K.skin("tip_u", rail_u, "gold", x0=0.928, x1=0.938, a0=0, a1=359.9, off=0.0006, thick=0.0010, skew0=S, skew1=S)

    # seven veins in the leaf: raked 30 degrees forward, length follows the lens
    for i in range(7):
        x = 0.372 + 0.076 * i
        zb = zl(x) + 0.0098 - 0.0015
        zt = zu(x) - 0.0102 + 0.0015
        dx = (zt - zb) * 0.577
        zt = zu(x + dx) - 0.0102 + 0.0015
        K.prof(f"vein{i}", [(x, zb), (x + 0.009, zb), (x + dx + 0.009, zt), (x + dx, zt)], 0.0105,
               mat="silver" if i % 2 == 0 else "steel", bevel=0.0012)
        K.cyl_y(f"vein{i}_pin", x + 0.5 * dx + 0.0045, 0.5 * (zb + zt), 0.0024, 0.0135, mat="gold", bevel=0.0, n=12)
    ze = 0.5 * (zu(0.36) + zl(0.36))
    K.lathe("emitter", [(0.344, 0.0110), (0.362, 0.0080), (0.380, 0.0032)], z=ze, mat="gold", segs=28)
    K.sphere("emitter_core", 0.382, ze, 0.0042, mat="glow_w")

    # ------------------------------------------------------------------ slim scope pod on the crown + hologram
    pod = Spine([(-0.020, top(-0.020) - 0.004, 0.002, 0.002, 0.003), (0.020, top(0.020) + 0.006, 0.0085, 0.0070, 0.0100),
                 (0.100, top(0.100) + 0.0075, 0.0090, 0.0070, 0.0105), (0.150, top(0.150) + 0.0060, 0.0070, 0.0060, 0.0085)], p=2.6)
    K.skin("scope_pod", pod, "gunmetal")
    K.skin("pod_line", pod, "glow_c", u0=0.25, u1=0.92, a0=86, a1=94, off=0.0005, mirror=True)
    K.ring("scope_lens", 0.151, 0.0072, 0.0044, 0.004, z=top(0.150) + 0.0060, mat="gold")
    K.rod("hud_arm", (0.146, 0.0, top(0.146) + 0.004), (0.196, 0.0, 0.150), 0.0019, mat="titanium")
    K.holo("hud", 0.198, 0.164, 0.064, 0.044)

    # ------------------------------------------------------------------ grip + the guard bow (trigger guard -> under the grip -> butt)
    grip = Spine([(-0.010, 0.040, 0.018, 0.020, 0.0150, 3.2, 3.2), (-0.026, -0.010, 0.016, 0.019, 0.0155, 3.2, 3.2),
                  (-0.044, -0.060, 0.016, 0.020, 0.0160, 3.2, 3.2), (-0.054, -0.090, 0.015, 0.019, 0.0150, 3.2, 3.2)])
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "gold", u0=0.93, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    gb = Spine([(0.104, 0.050, 0.0070, 0.0070, 0.0080, 3.0, 3.0), (0.101, 0.002, 0.0070, 0.0070, 0.0080, 3.0, 3.0),
                (0.084, -0.032, 0.0070, 0.0070, 0.0082, 3.0, 3.0), (0.046, -0.052, 0.0072, 0.0072, 0.0085, 3.0, 3.0),
                (0.000, -0.078, 0.0074, 0.0074, 0.0090, 3.0, 3.0), (-0.050, -0.104, 0.0078, 0.0078, 0.0100, 3.0, 3.0),
                (-0.130, -0.100, 0.0078, 0.0078, 0.0100, 3.0, 3.0), (-0.230, -0.080, 0.0080, 0.0080, 0.0105, 3.0, 3.0),
                (-0.316, -0.044, 0.0085, 0.0085, 0.0110, 3.0, 3.0), (-0.368, -0.008, 0.0095, 0.0095, 0.0120, 3.0, 3.0)])
    K.skin("guard_bow", gb, "titanium")
    K.skin("bow_shell", gb, "ceramic", u0=0.52, u1=0.92, a0=0, a1=359.9, off=0.0004, thick=0.0020, skew0=S, skew1=S)
    K.skin("bow_line", gb, "glow_c", u0=0.06, u1=0.50, a0=86, a1=94, off=0.0005, mirror=True)
    K.skin("bow_foot", gb, "gold", u0=0.955, u1=0.975, a0=0, a1=359.9, off=0.0006, thick=0.0010)
    K.skin("bow_band", gb, "gold", u0=0.495, u1=0.515, a0=0, a1=359.9, off=0.0006, thick=0.0010)
    K.prof("trigger", [(0.038, 0.050), (0.048, 0.050), (0.044, -0.004), (0.036, -0.012), (0.032, -0.008), (0.038, 0.000)],
           0.006, mat="gold", bevel=0.001)

    # ------------------------------------------------------------------ AX-K01 magazine prop (shows 5), ahead of the guard bow
    mag = Spine([(0.168, 0.060, 0.024, 0.024, 0.0125, 4.5, 4.5), (0.178, -0.042, 0.024, 0.024, 0.0125, 4.5, 4.5)])
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "gold", u0=0.92, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        z0 = -0.030 + i * 0.0125
        xc = 0.168 + 0.010 * (0.060 - z0) / 0.102
        K.box(f"mag_pip{i}", xc - 0.006, xc + 0.006, z0, z0 + 0.0068, 0.0012, y=0.0128, mat="glow_a", bevel=0.0, mirror=True)

    # ------------------------------------------------------------------ butt pad (12 degrees)
    K.prof("butt", [(-0.362, 0.108), (-0.380, 0.106), (-0.392, 0.094), (-0.390, -0.004), (-0.382, -0.016), (-0.364, -0.014)],
           0.036, mat="polymer", bevel=0.007, seg=3)
    K.prof("butt_line", [(-0.389, 0.012), (-0.393, 0.012), (-0.393, 0.082), (-0.389, 0.082)], 0.004, mat="gold", bevel=0.0)
