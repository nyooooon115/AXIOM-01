# -*- coding: utf-8 -*-
"""N11 CARBINE — round 3 (NOIR). The short one (about 1.12 m).

A compact, bullpup-like black body: the stock and the AX-K01 magazine sit behind the grip, the viewing
window sits just ahead of it. Two thick box rails take only about 40 % of the length. Their root is
covered by a two-piece sliding armour sleeve split on a raked seam, a fore-grip fin lies folded flat
under the sleeve, and the rail tips are tied by a raked steel crown with a window through it.
Fully original; a decorative, non-functional prop.
"""
from axiom_kit import Spine

META = {
    "id": "N11",
    "name": "CARBINE",
    "tagline_ja": "唯一の短い版。太いレールの根元を二分割の装甲スリーブが覆い、下に折りたたみのひれ",
    "tagline_en": "The only short one: thick rails whose root is covered by a two-piece armour sleeve, a fin folded flat beneath",
    "silhouette": "compact and blocky: a tall bullpup-like rear with the magazine behind the grip, a fat armour sleeve at the rail root, a short open gap, a raked steel crown at the tip",
    "signature": ["compact proportions: 1.12 m, rails about 40 % of the length, magazine behind the grip",
                  "two-piece sliding armour sleeve on a raked seam over the rail root",
                  "fore-grip fin folded flat under the sleeve + raked steel crown with a window at the tip"],
    "transform": "the front half of the sleeve slides forward along its raked seam, the folded fin swings down 78 degrees as a fore-grip, and the crown window lights",
    "vfx": "cyan strips glow on the inner faces of the rails and through the crown window; at the flash the crown window turns white-hot, then cools to vermilion",
    "real_cues": ["compact bullpup layouts (magazine behind the grip)", "folding fore-grip fins", "matte black coatings (finish only)"],
    "designer": "Claude Opus (Industrial Design)",
}

TOP = 0.125
S = 0.60


def build(K):
    # ------------------------------------------------------------------ body: tall rear (stock), lower front, flat flanks
    body = Spine([
        (-0.400, 0.0640, 0.0610, 0.0610, 0.0220),
        (-0.240, 0.0655, 0.0595, 0.0595, 0.0240),
        (-0.080, 0.0830, 0.0420, 0.0430, 0.0240),
        (0.120, 0.0840, 0.0410, 0.0420, 0.0230),
        (0.275, 0.0850, 0.0400, 0.0400, 0.0215),
    ], p=7.0)
    WX0, WX1 = 0.060, 0.170
    K.skin("body_rear", body, "cerakote", x1=WX0, skew1=S, na=52)
    K.skin("body_front", body, "cerakote", x0=WX1, skew0=S, skew1=-S, na=52)
    K.skin("bay_roof", body, "cerakote", x0=WX0 - 0.006, x1=WX1 + 0.006, a0=-87, a1=87, off=-0.0035, thick=0.0034, skew0=S, skew1=S)
    K.skin("bay_floor", body, "cerakote", x0=WX0 - 0.006, x1=WX1 + 0.006, a0=93, a1=267, off=-0.0035, thick=0.0034, skew0=S, skew1=S)
    CZ = body.point(body.u_at_x(0.115), 90.0)[2]
    # decorative core: a short thick cyan bar between two stepped gold hex blocks (ornament only)
    K.tube("core_bar", WX0 - 0.006, WX1 + 0.006, 0.0050, z=CZ, mat="glow_c", segs=12)
    for i, (x, r) in enumerate(((0.082, 0.0120), (0.094, 0.0095), (0.136, 0.0095), (0.148, 0.0120))):
        K.ring(f"core_hex{i}", x, r, 0.0052, 0.0060, z=CZ, mat="gold", segs=6)
    K.skin("glass", body, "glass", x0=WX0 - 0.002, x1=WX1 + 0.002, a0=85, a1=95, off=-0.0012, thick=0.0012,
           skew0=S, skew1=S, mirror=True, bevel=0.0)
    K.skin("win_frame_u", body, "steel", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=84, a1=86, off=0.0002, thick=0.0010, skew0=S, skew1=S, mirror=True)
    K.skin("win_frame_l", body, "steel", x0=WX0 - 0.004, x1=WX1 + 0.004, a0=94, a1=96, off=0.0002, thick=0.0010, skew0=S, skew1=S, mirror=True)

    # flank: cheek panel, display, lines, labels
    K.skin("cheek", body, "carbon", x0=-0.340, x1=-0.170, a0=30, a1=80, off=0.0004, thick=0.0016, skew0=S, skew1=S, mirror=True)
    K.skin("stock_plate", body, "gunmetal", x0=-0.350, x1=-0.170, a0=100, a1=150, off=0.0004, thick=0.0022, skew0=S, skew1=S, mirror=True)
    K.skin("top_deck", body, "steel", x0=-0.380, x1=0.255, a0=-12, a1=12, off=0.0003, thick=0.0010, skew0=-S, skew1=S)
    K.skin("display", body, "glow_c", x0=-0.150, x1=-0.110, a0=60, a1=80, off=0.0006, thick=0.0008, skew0=S, skew1=S, mirror=True)
    K.skin("flow_line", body, "glow_c", x0=-0.100, x1=WX0 - 0.012, a0=82.0, a1=83.0, off=0.0005, thick=0.0005, mirror=True)
    K.skin("pin_line", body, "label", x0=-0.380, x1=0.255, a0=158.0, a1=159.0, off=0.0004, thick=0.0005, mirror=True)
    K.text("lbl_name", "AXIOM-01", -0.095, 0.1040, 0.0080, -(body.half_width(-0.07) + 0.0004), mirror=True)
    K.text("lbl_sub", "KINETIC DEMONSTRATOR", -0.095, 0.0965, 0.0030, -(body.half_width(-0.07) + 0.0004), mirror=True)
    K.text("lbl_stock", "PROVEN, NOT PROMISED.", -0.340, 0.0200, 0.0030, -(body.half_width(-0.30) + 0.0004 + 0.0022), mirror=True)

    # ------------------------------------------------------------------ rails: two thick box beams (about 40 % of the length)
    rail_u = Spine([(0.250, 0.1110, 0.0140, 0.0140, 0.0150), (0.700, 0.1110, 0.0140, 0.0140, 0.0145)], p=7.0)
    rail_l = Spine([(0.250, 0.0580, 0.0130, 0.0130, 0.0150), (0.695, 0.0580, 0.0130, 0.0130, 0.0145)], p=7.0)
    K.skin("rail_upper", rail_u, "titanium", na=40)
    K.skin("rail_lower", rail_l, "titanium", na=40)
    K.skin("conductor_u", rail_u, "gold", x0=0.440, x1=0.670, a0=160, a1=200, off=0.0002, thick=0.0010)
    K.skin("conductor_l", rail_l, "gold", x0=0.440, x1=0.670, a0=-20, a1=20, off=0.0002, thick=0.0010)
    K.skin("inner_glow_u", rail_u, "glow_c", x0=0.440, x1=0.668, a0=146, a1=154, off=0.0003, thick=0.0005, mirror=True)
    K.skin("inner_glow_l", rail_l, "glow_c", x0=0.440, x1=0.668, a0=26, a1=34, off=0.0003, thick=0.0005, mirror=True)
    K.skin("rail_line", rail_u, "glow_c", x0=0.450, x1=0.660, a0=96.0, a1=97.0, off=0.0005, thick=0.0005, mirror=True)
    K.lathe("emitter", [(0.430, 0.0095), (0.452, 0.0070), (0.468, 0.0018)], z=0.0845, mat="gold", segs=6)
    K.sphere("emitter_core", 0.464, 0.0845, 0.0038, mat="glow_w", n=14)

    # SIGNATURE: the two-piece sliding armour sleeve over the rail root (raked seam)
    sleeve = Spine([(0.225, 0.0850, 0.0440, 0.0440, 0.0270), (0.445, 0.0850, 0.0440, 0.0440, 0.0260)], p=7.0)
    K.skin("sleeve_liner", sleeve, "titanium", x0=0.322, x1=0.352, off=-0.0008, skew0=S, skew1=S)
    K.skin("sleeve_rear", sleeve, "graphite", x0=0.232, x1=0.334, skew0=S, skew1=S, na=48)
    K.skin("sleeve_front", sleeve, "gunmetal", x0=0.338, x1=0.440, skew0=S, skew1=S, na=48)
    K.skin("sleeve_band", sleeve, "steel", x0=0.420, x1=0.440, a0=0, a1=359.9, off=0.0003, thick=0.0012, skew0=S, skew1=S)
    K.skin("sleeve_line", sleeve, "glow_c", x0=0.250, x1=0.410, a0=60.0, a1=61.5, off=0.0004, thick=0.0005, mirror=True)
    K.text("lbl_rail", "RAIL 11", 0.352, 0.0950, 0.0050, -(0.0260 + 0.0004), mirror=True)
    for i, x in enumerate((0.250, 0.282)):
        K.cyl_y(f"sleeve_bolt{i}", x, 0.1080, 0.0030, 0.0560, mat="steel", bevel=0.0, n=6)

    # SIGNATURE: fore-grip fin folded flat under the sleeve (plan shape made in XZ, then turned flat)
    fin = K.prof("fold_fin", [(0.255, -0.0190), (0.385, -0.0120), (0.402, 0.0000), (0.385, 0.0120), (0.255, 0.0190)],
                 0.0060, mat="graphite", bevel=0.0012)
    K.place(fin, rot=(90.0, 0.0, 0.0), move=(0.0, 0.0, 0.0380))
    for i in range(4):
        g = K.box(f"fin_groove{i}", 0.290 + i * 0.022, 0.296 + i * 0.022, -0.0160, 0.0160, 0.0064, mat="titanium", bevel=0.0)
        K.place(g, rot=(90.0, 0.0, 0.0), move=(0.0, 0.0, 0.0380))
    K.cyl_y("fin_hinge", 0.258, 0.0400, 0.0045, 0.0420, mat="steel", bevel=0.0, n=12)
    K.cyl_y("fin_hinge_pin", 0.258, 0.0400, 0.0020, 0.0460, mat="gold", bevel=0.0, n=6)

    # SIGNATURE: raked steel crown tying the tips, with a window through it
    def rakepts(x, w, z0, z1, k=0.20):
        return [(x + k * (z0 - 0.040), z0), (x + w + k * (z0 - 0.040), z0), (x + w + k * (z1 - 0.040), z1), (x + k * (z1 - 0.040), z1)]
    K.prof("crown", rakepts(0.666, 0.028, 0.040, 0.130), 0.0360, mat="steel", bevel=0.0012,
           holes=[rakepts(0.672, 0.016, 0.0735, 0.0955)])
    K.prof("crown_glow", rakepts(0.675, 0.010, 0.0750, 0.0940), 0.0060, mat="glow_c", bevel=0.0)
    K.prof("crown_cap", rakepts(0.690, 0.006, 0.044, 0.126), 0.0300, mat="titanium", bevel=0.0008)

    # ------------------------------------------------------------------ grip, trigger guard, trigger
    grip = Spine([(-0.004, 0.064, 0.0175, 0.0195, 0.0150), (-0.018, 0.010, 0.0165, 0.0195, 0.0155),
                  (-0.036, -0.045, 0.0165, 0.0200, 0.0158), (-0.050, -0.084, 0.0155, 0.0190, 0.0150)], p=3.6)
    K.skin("grip", grip, "polymer", na=36)
    K.skin("grip_cap", grip, "steel", u0=0.95, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.058), (0.100, 0.058), (0.090, 0.006), (0.068, -0.020), (-0.014, -0.024)], 0.0085,
           mat="titanium", bevel=0.0015, holes=[[(0.020, 0.049), (0.088, 0.049), (0.080, 0.008), (0.062, -0.011), (0.008, -0.014)]])
    K.prof("trigger", [(0.036, 0.051), (0.045, 0.051), (0.042, 0.020), (0.034, 0.012), (0.030, 0.016), (0.036, 0.024)], 0.0055, mat="steel", bevel=0.0008)

    # ------------------------------------------------------------------ AX-K01 magazine prop behind the grip (5 pips)
    mag = Spine([(-0.152, 0.040, 0.0215, 0.0215, 0.0125), (-0.130, -0.064, 0.0215, 0.0215, 0.0125)], p=7.0)
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "steel", u0=0.93, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        z = -0.050 + i * 0.0125
        xc = -0.152 + (0.040 - z) * (0.022 / 0.104) + 0.010
        K.box(f"mag_pip{i}", xc - 0.004, xc + 0.004, z, z + 0.0075, 0.0010, y=0.0131, mat="glow_a", bevel=0.0, mirror=True)
    K.text("lbl_mag", "AX-K01", -0.154, 0.0140, 0.0050, -0.0133, mirror=True)

    # ------------------------------------------------------------------ butt
    K.prof("butt", [(-0.396, 0.1250), (-0.412, 0.1210), (-0.416, 0.0100), (-0.406, 0.0000), (-0.394, 0.0040)], 0.0420,
           mat="polymer", bevel=0.0050, seg=3)
    K.prof("butt_plate", [(-0.411, 0.1150), (-0.4175, 0.1120), (-0.4215, 0.0500), (-0.4155, 0.0500)], 0.0260, mat="steel", bevel=0.0010)

    # ------------------------------------------------------------------ low sensor pod (display light) and hologram
    pod = Spine([(-0.070, 0.1240, 0.0010, 0.0010, 0.0040), (-0.040, 0.1320, 0.0085, 0.0080, 0.0120),
                 (0.030, 0.1330, 0.0090, 0.0090, 0.0125), (0.058, 0.1325, 0.0085, 0.0085, 0.0120)], p=6.0)
    K.skin("hud_pod", pod, "gunmetal", skew1=-S)
    K.ring("hud_lens", 0.0575, 0.0068, 0.0044, 0.0030, z=0.1325, mat="steel", segs=6)
    K.ring("hud_eye", 0.0572, 0.0044, 0.0, 0.0020, z=0.1325, mat="glow_c", segs=6)
    K.rod("hud_arm", (0.046, 0.0, 0.1410), (0.074, 0.0, 0.1550), 0.0018, mat="titanium")
    K.holo("hud", 0.076, 0.1730, 0.0560, 0.0380)
