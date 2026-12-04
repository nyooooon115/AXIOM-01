# -*- coding: utf-8 -*-
"""S04 MANTA — round 2 (STREAMLINE). Wide and flat.

The hull is a low, wide lifting body (half-width up to 55 mm, about 65 mm tall); in the top view it is a
delta that tapers into two prongs lying side by side (left / right) with a see-through gap between them.
Seen from the side it is a thin blade. Five chevron bridges point to the muzzle between the prongs.
Decorative, non-functional prop. Judge it in the top view as well as the side view.
"""
from axiom_kit import Spine

META = {
    "id": "S04",
    "name": "MANTA",
    "tagline_ja": "平たく幅の広いエイの形。上から見ると白い三角形が左右二本の角（レール）に分かれ、横から見ると薄い刃のように見える",
    "tagline_en": "Wide and flat like a manta ray: from above a white delta splits into two side-by-side prongs; from the side it is a thin blade",
    "silhouette": "side: a thin straight blade with a low body (65 mm) and a flat tail loop; top: a broad delta (116 mm) that tapers into two parallel prongs with a see-through gap",
    "signature": ["delta plan view splitting into two side-by-side prongs", "five gold-tipped chevron bridges between the prongs, seen from above",
                  "flush top window over a fan of gold vanes"],
    "transform": "the two wing panels on each side lift and slide outwards like a ray's wing beat; the prong fairings slide forward",
    "vfx": "cyan lines trace the delta's leading edges and the prongs; at the flash the gap between the prongs goes white-hot, chevrons cool from vermilion to dark copper",
    "real_cues": ["wide rounded symmetric bodies (FN P90 type)", "flat lifting-body aircraft planforms",
                  "thumbhole stocks with a flat lower strut"],
    "designer": "Claude Opus (Industrial Design)",
}

RY = 0.025        # prong centre, left / right
RZ = 0.1060       # prong centre height
SW = 0.6          # seam rake (about 30 degrees)


def build(K):
    # ------------------------------------------------------------------ wide flat hull: delta in plan, blade in side view
    hull = Spine([
        (-0.372, 0.100, 0.022, 0.024, 0.020, 3.0, 3.0),
        (-0.300, 0.100, 0.024, 0.026, 0.022, 3.0, 3.0),
        (-0.200, 0.099, 0.026, 0.029, 0.026, 2.8, 2.8),
        (-0.160, 0.098, 0.027, 0.031, 0.036, 2.7, 2.8),
        (-0.120, 0.098, 0.029, 0.033, 0.052, 2.6, 2.8),
        (-0.060, 0.097, 0.030, 0.034, 0.060, 2.6, 2.8),
        (0.000, 0.097, 0.031, 0.034, 0.060, 2.6, 2.8),
        (0.100, 0.097, 0.030, 0.033, 0.055, 2.6, 2.8),
        (0.200, 0.098, 0.028, 0.030, 0.050, 2.6, 2.8),
        (0.300, 0.100, 0.023, 0.025, 0.045, 2.6, 2.8),
        (0.380, 0.102, 0.017, 0.019, 0.040, 2.8, 3.0),
        (0.430, 0.103, 0.012, 0.013, 0.036, 3.0, 3.0),
        (0.465, 0.104, 0.006, 0.006, 0.026, 3.0, 3.0),
        (0.484, 0.105, 0.003, 0.003, 0.012, 3.0, 3.0),
    ])
    AX = 0.097
    WX0, WX1 = 0.000, 0.160                       # flush top window bay
    K.skin("hull_rear", hull, "titanium", x1=WX0, skew1=SW)
    K.skin("hull_front", hull, "titanium", x0=WX1, skew0=-SW)
    K.skin("bay_tub", hull, "titanium", x0=WX0, x1=WX1, a0=34, a1=326, off=-0.003, thick=0.003, skew0=SW, skew1=-SW)

    # decorative core: a cyan spine with a fan of raked gold vanes, wide at the rear like the delta
    K.tube("core_spine", WX0 + 0.004, WX1 - 0.004, 0.0075, z=AX, mat="glow_c", segs=24)
    for i in range(7):
        x = 0.020 + i * 0.019
        hw = 0.040 - i * 0.0035
        K.prof(f"core_vane{i}", [(x, AX - 0.013), (x + 0.005, AX - 0.013), (x + 0.012, AX + 0.010), (x + 0.007, AX + 0.010)],
               2 * hw, mat="gold", bevel=0.0008)
    K.skin("glass", hull, "glass", x0=WX0 - 0.003, x1=WX1 + 0.003, a0=-36, a1=36, off=-0.0012, thick=0.0012,
           skew0=SW, skew1=-SW, bevel=0.0)
    K.skin("win_trim", hull, "gold", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=34, a1=37, off=0.0002, thick=0.0012,
           skew0=SW, skew1=-SW, mirror=True)

    # ------------------------------------------------------------------ white shell: comb, nose spine, two wing panels a side
    K.skin("comb", hull, "ceramic", x0=-0.369, x1=-0.012, a0=-40, a1=40, off=0.0004, thick=0.0028, skew1=SW)
    K.skin("nose_spine", hull, "ceramic", x0=WX1 + 0.012, x1=0.470, a0=-36, a1=36, off=0.0004, thick=0.0028, skew0=-SW)
    K.skin("stock_flank", hull, "ceramic", x0=-0.369, x1=-0.160, a0=40, a1=118, off=0.0004, thick=0.0028, skew1=SW, mirror=True)
    # movable armour: rear and front wing per side, 5 mm raked gap between them
    K.skin("wing_rear", hull, "ceramic", x0=-0.140, x1=0.118, a0=40, a1=85, off=0.0004, thick=0.0030, skew0=SW, skew1=SW, mirror=True)
    K.skin("wing_front", hull, "ceramic", x0=0.124, x1=0.436, a0=40, a1=85, off=0.0004, thick=0.0030, skew0=SW, skew1=-1.0, mirror=True)
    K.skin("wing_hinge", hull, "gunmetal", x0=-0.136, x1=0.430, a0=37.5, a1=40, off=0.0004, thick=0.0016, mirror=True)
    # leading-edge light (outlines the delta from above), display, marks
    K.skin("edge_line", hull, "glow_c", x0=-0.136, x1=0.446, a0=86.5, a1=89.0, off=0.0006, thick=0.0006, mirror=True)
    K.skin("display", hull, "glow_c", x0=-0.230, x1=-0.170, a0=-22, a1=22, off=0.0040, skew0=SW, skew1=SW)
    K.skin("display_frame", hull, "gold", x0=-0.234, x1=-0.166, a0=-25, a1=25, off=0.0030, thick=0.0005, skew0=SW, skew1=SW)
    K.skin("nameplate", hull, "gold", x0=0.250, x1=0.318, a0=88, a1=98, off=0.0036, skew0=SW, skew1=SW, mirror=True)
    K.skin("belly_keel", hull, "gunmetal", x0=-0.100, x1=0.400, a0=145, a1=215, off=0.0004, thick=0.0020)

    # ------------------------------------------------------------------ two side-by-side prongs (rails)
    prong = Spine([(0.340, RZ, 0.0090, 0.0090, 0.0105, 4.0, 4.0), (0.620, RZ, 0.0088, 0.0088, 0.0100, 4.0, 4.0),
                   (0.860, RZ - 0.0005, 0.0080, 0.0080, 0.0092, 4.0, 4.0), (0.972, RZ - 0.0010, 0.0066, 0.0066, 0.0080, 4.0, 4.0)])
    K.skin("prong", prong, "titanium", y=RY, mirror=True, skew1=2.0)
    K.skin("conductor", prong, "gold", x0=0.470, x1=0.940, a0=58, a1=122, off=0.0002, thick=0.0010, y=RY, mirror=True)
    K.skin("prong_line_top", prong, "glow_c", x0=0.470, x1=0.950, a0=12, a1=22, off=0.0005, y=RY, mirror=True)
    K.skin("prong_line_side", prong, "glow_c", x0=0.470, x1=0.930, a0=262, a1=272, off=0.0005, y=RY, mirror=True)
    for i, (xa, xb) in enumerate(((0.480, 0.640), (0.648, 0.808))):
        K.skin(f"prong_fairing{i}", prong, "ceramic", x0=xa, x1=xb, a0=-118, a1=-26, off=0.0004, thick=0.0022,
               skew0=SW, skew1=SW, y=RY, mirror=True)
    K.skin("prong_tip", prong, "gold", x0=0.950, x1=0.956, a0=-170, a1=170, off=0.0003, thick=0.0006, skew0=2.0, skew1=2.0,
           y=RY, mirror=True)

    # five chevron bridges in the gap, pointing to the muzzle (seen from above), gold apex nodes
    def chevron(i, x):
        g = RY - 0.0095
        for k, sg in enumerate((-1.0, 1.0)):            # two convex arms (prof caps are single n-gons)
            pts = [(x, sg * g), (x + 0.006, sg * g), (x + 0.019, 0.0), (x + 0.013, 0.0)]
            ob = K.prof(f"chevron{i}_{k}", pts, 0.0060, mat="steel", bevel=0.0010)
            K.place(ob, rot=(90.0, 0.0, 0.0), move=(0.0, 0.0, RZ))
        K.sphere(f"chevron{i}_node", x + 0.017, RZ, 0.0034, mat="gold", n=16)
    K.array_x(chevron, 0.520, 0.088, 5)
    K.lathe("emitter", [(0.448, 0.0085), (0.472, 0.0070), (0.492, 0.0030)], z=RZ, mat="gold", segs=32)
    K.sphere("emitter_core", 0.494, RZ, 0.0040, mat="glow_w")

    # ------------------------------------------------------------------ support-hand pad under the delta
    K.skin("fore_pad", hull, "carbon", x0=0.200, x1=0.400, a0=138, a1=222, off=0.0030, thick=0.0022, skew0=SW, skew1=SW)
    K.array_x(lambda i, x: K.skin(f"pad_rib{i}", hull, "steel", x0=x, x1=x + 0.006, a0=150, a1=210, off=0.0054,
                                  thick=0.0008, skew0=SW, skew1=SW), 0.225, 0.034, 5)

    # ------------------------------------------------------------------ grip, trigger, guard
    grip = Spine([(-0.004, 0.068, 0.018, 0.020, 0.0150, 3.2, 3.2), (-0.016, 0.030, 0.017, 0.019, 0.0152, 3.2, 3.2),
                  (-0.030, -0.012, 0.016, 0.019, 0.0155, 3.2, 3.2), (-0.046, -0.060, 0.016, 0.020, 0.0160, 3.2, 3.2),
                  (-0.056, -0.088, 0.015, 0.019, 0.0150, 3.2, 3.2)])
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "gold", u0=0.93, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.010, 0.066), (0.106, 0.066), (0.102, -0.004), (0.086, -0.022), (0.016, -0.026),
                     (0.014, -0.019), (0.080, -0.015), (0.093, -0.001), (0.097, 0.044), (0.040, 0.044), (0.010, 0.050)], 0.009,
           mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.040, 0.045), (0.050, 0.045), (0.046, 0.008), (0.038, 0.000), (0.034, 0.004), (0.040, 0.012)], 0.006,
           mat="gold", bevel=0.001)

    # ------------------------------------------------------------------ AX-K01 magazine prop (shows 5)
    mag = Spine([(0.137, 0.070, 0.025, 0.025, 0.0125, 4.5, 4.5), (0.142, 0.030, 0.025, 0.025, 0.0125, 4.5, 4.5),
                 (0.152, -0.064, 0.024, 0.024, 0.0125, 4.5, 4.5)])
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "gold", u0=0.92, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        K.box(f"mag_pip{i}", 0.142 + i * 0.0012, 0.150 + i * 0.0012, -0.050 + i * 0.014, -0.042 + i * 0.014, 0.0012, y=0.0128,
              mat="glow_a", bevel=0.0, mirror=True)

    # ------------------------------------------------------------------ flat tail-loop thumbhole stock + butt pad
    # twin tail struts side by side (echo of the twin prongs), joined at the grip and at the butt
    # straight raked struts: the thumbhole is a long triangle (a ray's tail fin), not a sagging loop
    tail = Spine([(-0.036, 0.046, 0.006, 0.006, 0.006, 3.0, 3.0), (-0.120, 0.034, 0.008, 0.008, 0.0070, 3.0, 3.0),
                  (-0.240, 0.0193, 0.009, 0.009, 0.0075, 3.0, 3.0), (-0.340, 0.0070, 0.010, 0.010, 0.0075, 3.0, 3.0),
                  (-0.368, 0.0040, 0.010, 0.010, 0.0070, 3.0, 3.0)])
    K.skin("tail_strut", tail, "titanium", y=0.0105, mirror=True)
    K.skin("tail_shell", tail, "ceramic", u0=0.18, u1=0.88, a0=-80, a1=80, off=0.0004, thick=0.0020, skew0=SW, skew1=SW,
           y=0.0105, mirror=True)
    K.skin("tail_line", tail, "glow_c", u0=0.20, u1=0.86, a0=262, a1=268, off=0.0004, thick=0.0005, y=0.0105, mirror=True)
    K.array_x(lambda i, x: K.cyl_y(f"tail_tie{i}", x, 0.044 + 0.123 * (x + 0.040), 0.0032, 0.016, mat="gold", bevel=0.0, n=14), -0.250, 0.060, 3)
    K.prof("butt", [(-0.360, 0.124), (-0.386, 0.116), (-0.392, 0.012), (-0.380, -0.010), (-0.356, -0.008)], 0.044,
           mat="polymer", bevel=0.007, seg=3)
    K.prof("grip_web", [(-0.048, 0.066), (-0.012, 0.066), (-0.036, 0.024), (-0.058, 0.028)], 0.016, mat="titanium", bevel=0.003)

    # ------------------------------------------------------------------ HUD emitter at the front of the window
    K.sphere("hud_emitter", 0.176, hull.top(0.176) + 0.003, 0.0040, mat="gold")
    K.rod("hud_arm", (0.176, 0.0, hull.top(0.176) + 0.004), (0.196, 0.0, 0.140), 0.0020, mat="titanium")
    K.holo("hud", 0.200, 0.164, 0.070, 0.044)
