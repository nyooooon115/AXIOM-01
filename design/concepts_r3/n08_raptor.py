# -*- coding: utf-8 -*-
"""N08 RAPTOR — round 3 (NOIR). One wedge.

The top line is dead straight; the belly line rises in ONE straight line from the butt toe to the muzzle
point, so the whole side view is one long thin triangle (only a raked notch is left open for the hand).
The lower rail is the rising lower edge of that triangle and closes onto the upper rail: the gap narrows
to nothing and the two rails end in one pointed tip. Flat faceted flanks are split by one long diagonal
crease (a step) that carries the cyan line from the stock to the rail root. Fully original; a
decorative, non-functional prop.
"""
import math
from axiom_kit import Spine

META = {
    "id": "N08",
    "name": "RAPTOR",
    "tagline_ja": "全体が一枚の細長い三角形。下の線が銃口へまっすぐ上がり、隙間は先で消えて一点にとがる",
    "tagline_en": "One long thin triangle: the belly rises in one straight line, the gap closes to nothing at a single point",
    "silhouette": "a single long wedge: straight top, one straight rising belly from the butt toe to the muzzle point, a triangular sliver of daylight between the rails, a raked notch for the hand",
    "signature": ["single-wedge silhouette: one straight belly line from butt toe to muzzle point",
                  "a glowing diagonal crease (a stepped facet line) from the stock to the rail root",
                  "rails that converge into one pointed tip (the gap closes to nothing)"],
    "transform": "the two upper-rail plates slide forward on raked seams and the lower facet drops a few millimetres along the crease, opening a thin glowing slit",
    "vfx": "the crease line lights from the butt to the rail root, runs along the upper rail and gathers at the closed point; at the flash the point goes white-hot, then cools to vermilion",
    "real_cues": ["faceted low-observable aircraft surfaces (flat panels and one chine line)", "matte black coatings (finish only)"],
    "designer": "Claude Opus (Industrial Design)",
}

TOP = 0.110
S = 0.60
X_TOE, Z_TOE = -0.405, -0.020      # the butt toe
X_TIP, Z_TIP = 0.935, 0.104        # the muzzle point
SLOPE = (Z_TIP - Z_TOE) / (X_TIP - X_TOE)


def belly(x):
    return Z_TOE + SLOPE * (x - X_TOE)


def crease(x):
    """The diagonal crease: from mid-butt (-0.39, 0.050) up to the rail root (0.35, 0.094)."""
    return 0.050 + (0.094 - 0.050) / 0.740 * (x + 0.390)


def W(x):
    """Body width: a gentle wedge in plan, 44 mm at the butt to 30 mm at the rail root."""
    return 0.044 - 0.014 * (x + 0.400) / 0.770


def build(K):
    def slab(name, pts, mat, inset=0.0, bevel=0.0035, holes=None):
        xs = [p[0] for p in pts]
        a, b = min(xs), max(xs)
        return K.prof(name, pts, W(a), mat=mat, bevel=bevel, seg=2, holes=holes,
                      taper=(W(a) - 2 * inset, W(b) - 2 * inset))

    ANG = math.degrees(math.atan(0.5 * 0.014 / 0.770))   # flank angle in plan (the wedge)

    def on_flank(name, pts, mat, lift=0.0003, t=0.0008, inset=0.0):
        """Thin flat plate lying on both tapered flanks (turned to follow the wedge in plan)."""
        xs = [p[0] for p in pts]
        zs = [p[1] for p in pts]
        xm, zm = 0.5 * (min(xs) + max(xs)), 0.5 * (min(zs) + max(zs))
        y = 0.5 * W(xm) - inset + lift + 0.5 * t
        for sg, sfx in ((-1.0, ""), (1.0, "_R")):
            ob = K.prof(name + sfx, pts, t, y=sg * y, mat=mat, bevel=0.0)
            K.place(ob, rot=(0.0, 0.0, -sg * ANG), about=(xm, sg * y, zm))

    def label(name, text, x, z, h, inset=0.0, length=0.06):
        xm = x + 0.5 * length
        y = 0.5 * W(xm) - inset + 0.0003
        for sg, sfx in ((-1.0, ""), (1.0, "_R")):
            ob = K.text(name + sfx, text, x, z, h, sg * y)
            K.place(ob, rot=(0.0, 0.0, -sg * ANG), about=(xm, sg * y, z))

    # ------------------------------------------------------------------ the wedge body
    # upper facet: straight top down to the diagonal crease; a raked window is cut through it
    WIN = [(0.170, 0.0890), (0.262, 0.0890), (0.270, 0.1025), (0.178, 0.1025)]
    slab("upper_facet", [(-0.400, TOP), (0.372, TOP), (0.352, crease(0.352)), (-0.400, crease(-0.400))], "cerakote",
         bevel=0.0030, holes=[WIN])
    # lower facet (3 mm narrower each side -> the crease reads as a step), split into three convex parts
    IN = 0.003
    slab("lower_stock", [(X_TOE, Z_TOE), (-0.135, belly(-0.135)), (-0.085, 0.055), (-0.085, crease(-0.085)),
                         (-0.400, crease(-0.400))], "cerakote", inset=IN)
    slab("lower_roof", [(-0.0855, 0.055), (0.1155, 0.055), (0.1155, crease(0.1155)), (-0.0855, crease(-0.0855))],
         "cerakote", inset=IN)
    slab("lower_front", [(0.115, 0.055), (0.139, belly(0.139)), (0.336, belly(0.336)), (0.356, crease(0.356) - 0.001),
                         (0.115, crease(0.115))], "cerakote", inset=IN)
    # SIGNATURE: the glowing crease line sitting in the step
    for k, (xa, xb) in enumerate(((-0.392, -0.090), (-0.080, 0.110), (0.120, 0.350))):
        on_flank(f"crease_glow{k}", [(xa, crease(xa) - 0.0016), (xb, crease(xb) - 0.0016), (xb, crease(xb) - 0.0002),
                                     (xa, crease(xa) - 0.0002)], "glow_c", lift=0.0002, t=0.0006, inset=IN)

    # window: a raked slot through the upper facet with glass on both flanks and a decorative core
    K.prof("win_frame", [(0.164, 0.0870), (0.268, 0.0870), (0.2775, 0.1045), (0.1735, 0.1045)], W(0.22) + 0.0016, mat="steel",
           bevel=0.0, holes=[WIN])
    K.tube("core_bar", 0.150, 0.290, 0.0036, z=0.0958, mat="glow_c", segs=12)
    for i in range(4):
        K.ring(f"core_hex{i}", 0.188 + i * 0.022, 0.0058, 0.0037, 0.0030, z=0.0958, mat="gold", segs=6)
    on_flank("glass", WIN, "glass", lift=0.0008, t=0.0008)

    # flank plates (movable armour, raked seams), display, labels, pin line
    on_flank("plate_fore", [(0.282, crease(0.282) + 0.004), (0.338, crease(0.338) + 0.004), (0.349, 0.1065), (0.293, 0.1065)],
             "gunmetal", t=0.0020)
    on_flank("plate_mid", [(0.040, crease(0.040) + 0.004), (0.150, crease(0.150) + 0.004), (0.160, 0.0870), (0.050, 0.0870)],
             "gunmetal", t=0.0020)
    on_flank("display", [(-0.120, 0.0940), (-0.084, 0.0940), (-0.080, 0.1020), (-0.116, 0.1020)], "glow_c", lift=0.0004)
    on_flank("disp_bezel", [(-0.123, 0.0925), (-0.081, 0.0925), (-0.0765, 0.1035), (-0.1185, 0.1035)], "gunmetal", t=0.0004)
    on_flank("stock_panel", [(-0.360, crease(-0.360) + 0.006), (-0.170, crease(-0.170) + 0.006), (-0.180, 0.1040), (-0.350, 0.1040)],
             "carbon", t=0.0012)
    label("lbl_name", "AXIOM-01", -0.060, 0.0900, 0.0070, length=0.055)
    label("lbl_sub", "KINETIC DEMONSTRATOR", 0.056, 0.0900, 0.0026, length=0.060)
    label("lbl_stock", "PROVEN, NOT PROMISED.", -0.300, 0.0090, 0.0030, inset=IN, length=0.070)
    label("lbl_rail", "RAIL 08", 0.200, belly(0.200) + 0.007, 0.0032, inset=IN, length=0.025)
    for nm, (xa, xb) in (("r", (-0.380, -0.142)), ("f", (0.145, 0.320))):
        on_flank(f"pin_line_{nm}", [(xa, belly(xa) + 0.004), (xb, belly(xb) + 0.004), (xb, belly(xb) + 0.0048),
                                    (xa, belly(xa) + 0.0048)], "label", lift=0.0002, t=0.0004, inset=IN)

    # ------------------------------------------------------------------ rails: the upper keeps the top line, the lower rides the belly line
    rail_u = Spine([(0.330, 0.1010, 0.0090, 0.0090, 0.0100), (0.632, 0.1040, 0.0060, 0.0060, 0.0080),
                    (0.935, 0.1070, 0.0030, 0.0030, 0.0060)], p=7.0)

    def lo(x, t, hw):
        return (x, belly(x) + 0.5 * t, 0.5 * t, 0.5 * t, hw)
    rail_l = Spine([lo(0.330, 0.016, 0.0090), lo(0.6275, 0.0095, 0.0070), lo(0.925, 0.0030, 0.0050)], p=7.0)
    K.skin("rail_upper", rail_u, "titanium", x1=X_TIP, skew1=1.0, na=40, nu=120)
    K.skin("rail_lower", rail_l, "titanium", x1=0.925, skew1=1.0, na=40, nu=120)
    K.skin("tip_u", rail_u, "steel", x0=0.880, x1=X_TIP, a0=0, a1=359.9, off=0.0003, thick=0.0008, skew0=1.0, skew1=1.0)
    K.skin("tip_l", rail_l, "steel", x0=0.840, x1=0.925, a0=0, a1=359.9, off=0.0003, thick=0.0008, skew0=1.0, skew1=1.0)
    K.skin("conductor_u", rail_u, "gold", x0=0.372, x1=0.800, a0=160, a1=200, off=0.0002, thick=0.0008)
    K.skin("conductor_l", rail_l, "gold", x0=0.372, x1=0.780, a0=-20, a1=20, off=0.0002, thick=0.0008)
    # the crease line continues along the upper rail's lower flank to the point
    K.skin("rail_line", rail_u, "glow_c", x0=0.352, x1=0.870, a0=118, a1=124, off=0.0004, thick=0.0005, mirror=True)
    for i, (xa, xb) in enumerate(((0.400, 0.560), (0.572, 0.732))):
        K.skin(f"rail_plate{i}", rail_u, "gunmetal", x0=xa, x1=xb, a0=-80, a1=80, off=0.0004, thick=0.0018, skew0=-S, skew1=-S)
    # where the gap closes: a small gold collar and a white-hot point (ornament)
    K.sphere("close_core", 0.805, 0.0985, 0.0026, mat="glow_w", n=12)
    K.prof("close_collar", [(0.812, 0.0920), (0.822, 0.0920), (0.830, 0.1060), (0.820, 0.1060)], 0.0150, mat="gold", bevel=0.0006)
    # gap root: a small gold emitter in the triangular daylight
    zr = 0.5 * (rail_u.belly(0.372) + rail_l.top(0.372))
    K.lathe("emitter", [(0.352, 0.0080), (0.372, 0.0055), (0.386, 0.0014)], z=zr, mat="gold", segs=6)

    # ------------------------------------------------------------------ grip, trigger guard, trigger (in the raked hand notch)
    grip = Spine([(-0.004, 0.064, 0.0175, 0.0195, 0.0150), (-0.018, 0.010, 0.0165, 0.0195, 0.0155),
                  (-0.036, -0.045, 0.0165, 0.0200, 0.0158), (-0.050, -0.084, 0.0155, 0.0190, 0.0150)], p=3.6)
    K.skin("grip", grip, "polymer", na=36)
    K.skin("grip_cap", grip, "steel", u0=0.95, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.058), (0.100, 0.058), (0.090, 0.006), (0.068, -0.020), (-0.014, -0.024)], 0.0085,
           mat="titanium", bevel=0.0015, holes=[[(0.020, 0.049), (0.088, 0.049), (0.080, 0.008), (0.062, -0.011), (0.008, -0.014)]])
    K.prof("trigger", [(0.036, 0.057), (0.045, 0.057), (0.042, 0.020), (0.034, 0.012), (0.030, 0.016), (0.036, 0.024)], 0.0055, mat="steel", bevel=0.0008)

    # ------------------------------------------------------------------ AX-K01 magazine prop (5 pips)
    mag = Spine([(0.128, 0.062, 0.0200, 0.0200, 0.0120), (0.150, -0.044, 0.0200, 0.0200, 0.0120)], p=7.0)
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "steel", u0=0.93, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        z = -0.030 + i * 0.0125
        xc = 0.128 + (0.062 - z) * (0.022 / 0.106) + 0.009
        K.box(f"mag_pip{i}", xc - 0.004, xc + 0.004, z, z + 0.0075, 0.0010, y=0.0126, mat="glow_a", bevel=0.0, mirror=True)
    K.text("lbl_mag", "AX-K01", 0.126, 0.0340, 0.0050, -0.0128, mirror=True)

    # ------------------------------------------------------------------ butt (closes the wedge's tall end)
    K.prof("butt", [(-0.398, TOP), (-0.412, TOP - 0.004), (-0.418, Z_TOE + 0.010), (-0.405, Z_TOE), (-0.396, Z_TOE + 0.004)],
           0.0440, mat="polymer", bevel=0.0045, seg=2)
    K.prof("butt_plate", [(-0.412, 0.1020), (-0.4185, 0.0990), (-0.4225, 0.0300), (-0.4165, 0.0300)], 0.0280, mat="steel", bevel=0.0010)

    # ------------------------------------------------------------------ low sensor pod (display light) and hologram
    pod = Spine([(0.010, 0.1090, 0.0010, 0.0010, 0.0040), (0.040, 0.1170, 0.0075, 0.0075, 0.0100),
                 (0.118, 0.1180, 0.0080, 0.0080, 0.0105), (0.146, 0.1175, 0.0075, 0.0075, 0.0100)], p=6.0)
    K.skin("hud_pod", pod, "gunmetal", skew1=-S)
    K.ring("hud_lens", 0.1455, 0.0060, 0.0038, 0.0028, z=0.1175, mat="steel", segs=6)
    K.ring("hud_eye", 0.1452, 0.0038, 0.0, 0.0018, z=0.1175, mat="glow_c", segs=6)
    K.rod("hud_arm", (0.134, 0.0, 0.1250), (0.162, 0.0, 0.1390), 0.0016, mat="titanium")
    K.holo("hud", 0.164, 0.1570, 0.0520, 0.0350)
