# -*- coding: utf-8 -*-
"""S08 TWINHULL — round 2 (STREAMLINE). Catamaran in the side view.

Two slender lofted hulls, one above the other: a fuller white upper hull that carries the top line and the window,
and a slimmer black lower hull that carries the grip, the magazine and the fore-end. Three raked pylons join them;
daylight runs between them from just behind the grip to the muzzle. At the rear the two hulls converge into the butt.
Decorative, non-functional prop: everything inside the window and the gap is ornament.
"""
from axiom_kit import Spine

META = {
    "id": "S08",
    "name": "TWINHULL",
    "tagline_ja": "上下二つの細い船体を斜めの柱三本でつないだ双胴船のような形で、銃床から銃口までほぼ全長に向こうが透けて見える隙間が通ります",
    "tagline_en": "A catamaran seen from the side: two slender hulls joined by three raked pylons, with daylight running almost the full length",
    "silhouette": "two long parallel streamlined hulls (full white upper, slim black lower) with a see-through gap over ~85 % of the length, three forward-raked pylons, hulls converging into the butt",
    "signature": ["see-through gap from behind the grip to the muzzle", "three forward-raked white pylons with gold pins",
                  "white upper hull with a side window over a gold coil core"],
    "transform": "the three white side blades on the upper hull slide forward along their 30-degree seams and the pylons lean further forward, opening the gap",
    "vfx": "cyan flow lines run along both hulls; gold conductors on the inner faces of the gap light from rear to front; the gap goes white-hot at the flash and cools vermilion to dark copper",
    "real_cues": ["frame members above and below the barrel on 1980s precision rifles", "thumbhole stocks with an open hand hole",
                  "smooth one-piece shells of modern bullpup rifles"],
    "designer": "Claude Opus (Industrial Design)",
}

S = 0.60   # 30-degree rake of seams and panel ends


def build(K):
    # ------------------------------------------------------------------ upper hull: fuller, carries the top line
    up = Spine([
        (-0.385, 0.097, 0.031, 0.031, 0.018, 3.0, 3.0),
        (-0.300, 0.099, 0.031, 0.028, 0.021, 3.0, 3.0),
        (-0.150, 0.101, 0.032, 0.028, 0.026, 2.8, 2.8),
        (0.020, 0.102, 0.034, 0.030, 0.031, 2.6, 2.4),
        (0.130, 0.103, 0.031, 0.027, 0.030, 2.6, 2.4),
        (0.300, 0.105, 0.021, 0.017, 0.021, 2.8, 2.8),
        (0.550, 0.107, 0.016, 0.012, 0.016, 3.0, 3.0),
        (0.800, 0.108, 0.013, 0.010, 0.013, 3.2, 3.2),
        (0.948, 0.108, 0.010, 0.008, 0.011, 3.4, 3.4),
    ])
    # ------------------------------------------------------------------ lower hull: slimmer, rises to the front
    lo = Spine([
        (-0.385, 0.046, 0.032, 0.032, 0.018, 3.0, 3.0),
        (-0.320, 0.041, 0.031, 0.027, 0.018, 3.0, 3.0),
        (-0.220, 0.028, 0.015, 0.016, 0.016, 3.0, 3.0),
        (0.000, 0.024, 0.012, 0.015, 0.016, 3.0, 3.0),
        (0.200, 0.031, 0.011, 0.013, 0.015, 3.0, 3.0),
        (0.450, 0.043, 0.010, 0.010, 0.012, 3.2, 3.2),
        (0.700, 0.051, 0.009, 0.008, 0.011, 3.4, 3.4),
        (0.905, 0.055, 0.008, 0.007, 0.010, 3.6, 3.6),
    ])

    # upper hull split around the window bay
    WX0, WX1 = 0.000, 0.140
    K.skin("hull_rear", up, "titanium", x1=WX0)
    K.skin("hull_front", up, "titanium", x0=WX1, skew1=2.2)
    K.skin("bay_roof", up, "titanium", x0=WX0, x1=WX1, a0=-42, a1=42, off=-0.003, thick=0.003)
    K.skin("bay_floor", up, "titanium", x0=WX0, x1=WX1, a0=112, a1=248, off=-0.003, thick=0.003)
    K.skin("lower_hull", lo, "titanium", skew1=2.2)

    # decorative core behind the window
    AXZ = 0.1025
    K.tube("core_spine", WX0 - 0.002, WX1 + 0.002, 0.007, z=AXZ, mat="steel")
    K.tube("core_glow", WX0 + 0.006, WX1 - 0.006, 0.0095, z=AXZ, mat="glow_c", segs=24)
    K.array_x(lambda i, x: K.ring(f"core_coil{i}", x, 0.0195, 0.0105, 0.010, z=AXZ, mat="gold", bevel=0.0012), 0.022, 0.024, 5)
    K.skin("glass", up, "glass", x0=WX0 - 0.002, x1=WX1 + 0.002, a0=42, a1=112, off=-0.0012, thick=0.0012, mirror=True, bevel=0.0)
    K.skin("win_trim_hi", up, "gold", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=39, a1=43, off=0.0002, thick=0.0012, mirror=True)
    K.skin("win_trim_lo", up, "gold", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=111, a1=115, off=0.0002, thick=0.0012, mirror=True)

    # ------------------------------------------------------------------ white shell of the upper hull
    K.skin("shell_stock", up, "ceramic", x0=-0.382, x1=-0.060, a0=-118, a1=118, off=0.0004, thick=0.0028, skew1=S)
    K.skin("shell_roof", up, "ceramic", x0=-0.054, x1=0.205, a0=-39, a1=39, off=0.0004, thick=0.0028, skew0=S, skew1=S)
    K.skin("shell_cheek_r", up, "ceramic", x0=-0.054, x1=WX0 - 0.006, a0=43, a1=118, off=0.0004, thick=0.0028, skew0=S, mirror=True)
    K.skin("shell_cheek_f", up, "ceramic", x0=WX1 + 0.006, x1=0.205, a0=43, a1=118, off=0.0004, thick=0.0028, skew1=S, mirror=True)
    # movable armour: three side blades on the front of the upper hull, wide raked seams
    for i, (xa, xb) in enumerate(((0.215, 0.405), (0.415, 0.605), (0.615, 0.800))):
        K.skin(f"blade{i}", up, "ceramic", x0=xa, x1=xb, a0=-118, a1=118, off=0.0004, thick=0.0026, skew0=S, skew1=S)
    K.skin("shell_nose", up, "ceramic", x0=0.810, x1=0.930, a0=-118, a1=118, off=0.0004, thick=0.0024, skew0=S, skew1=2.0)

    # lower hull: grey ceramic tail shell, carbon fore-end, gold conductor on top (inside the gap)
    K.skin("lo_shell", lo, "ceramic_g", x0=-0.382, x1=-0.070, a0=-150, a1=150, off=0.0004, thick=0.0024, skew1=-S)
    K.skin("lo_fairing", lo, "ceramic", x0=0.420, x1=0.860, a0=40, a1=140, off=0.0004, thick=0.0022, skew0=-S, skew1=-S, mirror=True)
    K.skin("fore_end", lo, "carbon", x0=0.200, x1=0.400, a0=40, a1=320, off=0.0004, thick=0.0030, skew0=S, skew1=S)
    K.array_x(lambda i, x: K.skin(f"gill{i}", lo, "steel", x0=x, x1=x + 0.006, a0=70, a1=115, off=0.0036, thick=0.0010,
                                  skew0=S, skew1=S), 0.232, 0.026, 6)

    # conductors on the inner faces of the gap + flow lines
    K.skin("cond_up", up, "gold", x0=0.160, x1=0.900, a0=160, a1=200, off=0.0002, thick=0.0012)
    K.skin("cond_lo", lo, "gold", x0=-0.200, x1=0.880, a0=-20, a1=20, off=0.0002, thick=0.0012)
    K.skin("flow_up", up, "glow_c", x0=-0.300, x1=0.925, a0=120, a1=122.5, off=0.0006, thick=0.0006, mirror=True)
    K.skin("flow_lo", lo, "glow_c", x0=-0.300, x1=0.880, a0=88, a1=92, off=0.0030, thick=0.0006, mirror=True)
    K.skin("display_frame", up, "titanium", x0=-0.239, x1=-0.156, a0=67, a1=103, off=0.0030, thick=0.0004, skew0=S, skew1=S, mirror=True)
    K.skin("display", up, "glow_c", x0=-0.234, x1=-0.161, a0=71, a1=99, off=0.0036, skew0=S, skew1=S, mirror=True)
    K.skin("nameplate", up, "gold", x0=0.300, x1=0.360, a0=92, a1=100, off=0.0032, mirror=True)

    # ------------------------------------------------------------------ three raked pylons (lean forward, 30 degrees)
    for i, xb in enumerate((0.175, 0.455, 0.720)):
        zb = lo.top(xb) - 0.004
        xt = xb + 0.030
        zt = up.belly(xt) + 0.004
        py = Spine([(xb, zb, 0.010, 0.010, 0.0070, 3.0, 3.0),
                    ((xb + xt) * 0.5, (zb + zt) * 0.5, 0.008, 0.008, 0.0060, 3.0, 3.0),
                    (xt, zt, 0.010, 0.010, 0.0070, 3.0, 3.0)])
        K.skin(f"pylon{i}", py, "ceramic")
        K.cyl_y(f"pylon{i}_pin", (xb + xt) * 0.5, (zb + zt) * 0.5, 0.0030, 0.0150, mat="gold", bevel=0.0, n=14)
        K.skin(f"pylon{i}_line", py, "glow_c", u0=0.15, u1=0.85, a0=86, a1=94, off=0.0004, mirror=True)

    # converging tail: fillet that closes the gap behind the grip (the thumbhole end)
    K.prof("tail_web", [(-0.345, 0.050), (-0.300, 0.060), (-0.282, 0.066), (-0.290, 0.076), (-0.345, 0.082)],
           0.026, mat="titanium", bevel=0.004, seg=2)

    # muzzle: raked gold tips (upper longer), emitter nodes on the inner faces
    K.prof("tip_u", [(0.925, 0.098), (0.934, 0.098), (0.952, 0.111), (0.943, 0.111)], 0.016, mat="gold", bevel=0.0008)
    K.prof("tip_l", [(0.880, 0.048), (0.889, 0.048), (0.903, 0.060), (0.894, 0.060)], 0.014, mat="gold", bevel=0.0008)
    for i, x in enumerate((0.830, 0.860, 0.890)):
        K.sphere(f"node_u{i}", x, up.belly(x) + 0.0005, 0.0030, mat="glow_w", n=12)

    # ------------------------------------------------------------------ grip, guard, trigger (hang from the lower hull)
    grip = Spine([(-0.010, 0.022, 0.018, 0.020, 0.0150, 3.2, 3.2), (-0.024, -0.020, 0.016, 0.019, 0.0155, 3.2, 3.2),
                  (-0.042, -0.068, 0.016, 0.020, 0.0160, 3.2, 3.2), (-0.052, -0.098, 0.015, 0.019, 0.0150, 3.2, 3.2)])
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "gold", u0=0.93, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.016), (0.102, 0.016), (0.098, -0.034), (0.084, -0.050), (0.014, -0.054),
                     (0.012, -0.047), (0.078, -0.043), (0.090, -0.031), (0.093, 0.010), (0.006, 0.010)], 0.009, mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.038, 0.012), (0.048, 0.012), (0.044, -0.020), (0.036, -0.028), (0.032, -0.024), (0.038, -0.016)], 0.006, mat="gold", bevel=0.001)

    # AX-K01 magazine prop (5 light pips)
    mag = Spine([(0.142, 0.026, 0.024, 0.024, 0.0120, 4.5, 4.5), (0.154, -0.072, 0.023, 0.023, 0.0120, 4.5, 4.5)])
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "gold", u0=0.92, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        K.box(f"mag_pip{i}", 0.143 + i * 0.0018, 0.152 + i * 0.0018, -0.058 + i * 0.015, -0.049 + i * 0.015, 0.0012, y=0.0123,
              mat="glow_a", bevel=0.0, mirror=True)

    # ------------------------------------------------------------------ butt pad and cheek rest
    K.prof("butt", [(-0.378, 0.132), (-0.398, 0.126), (-0.404, 0.022), (-0.392, 0.008), (-0.378, 0.012)], 0.038,
           mat="polymer", bevel=0.007, seg=3)
    K.skin("cheek_pad", up, "carbon", x0=-0.300, x1=-0.130, a0=-30, a1=30, off=0.0034, thick=0.0030, skew0=S, skew1=-S)

    # ------------------------------------------------------------------ HUD: low brow on the roof, plane above it
    brow = Spine([(0.150, 0.131, 0.001, 0.001, 0.003), (0.185, 0.136, 0.006, 0.004, 0.009, 3.0, 3.0),
                  (0.235, 0.135, 0.005, 0.004, 0.007, 3.0, 3.0), (0.262, 0.131, 0.001, 0.001, 0.002)])
    K.skin("hud_brow", brow, "gunmetal")
    K.skin("hud_brow_line", brow, "gold", u0=0.2, u1=0.85, a0=80, a1=100, off=0.0003, mirror=True)
    K.rod("hud_arm", (0.225, 0.0, 0.138), (0.262, 0.0, 0.152), 0.0018, mat="titanium")
    K.holo("hud", 0.264, 0.170, 0.066, 0.040)
