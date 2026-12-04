# -*- coding: utf-8 -*-
"""C04 MONOLITH — brutalist slab prototype: white ceramic slabs bolted onto a black cage, gold bus bars in the seams."""
from axiom_kit import arc

META = {
    "id": "C04",
    "name": "MONOLITH",
    "tagline_ja": "黒い檻の骨格に白いセラミック板をボルト留めした試験装置。板の継ぎ目に金のバスバーが光る、短く重いブルータリズム",
    "tagline_en": "A test rig, not a sculpture: white ceramic slabs bolted to a black cage, gold bus bars in every seam",
    "silhouette": "tall rectangular slab receiver, thick rectangular barrel block, top carry beam with lifting eyes, open cage stock",
    "signature": ["white ceramic slabs bolted on a black cage", "gold bus bars in the slab gaps", "test-rig handles and lifting eyes"],
    "transform": "the side slabs slide outward on their bolts and expose the gold bus bars",
    "vfx": "amber light in the slab gaps, blocky heat shimmer above the barrel block",
    "designer": "Claude Opus (Industrial Design)",
}


def slab(x0, x1, z0, z1, n=0.014):
    """Rectangle with the AXIOM notch: one 45-degree cut on the top-front corner."""
    return [(x0, z0), (x1, z0), (x1, z1 - n), (x1 - n, z1), (x0, z1)]


def ann(K, name, x, z, ro, ri, w, **kw):
    K.prof(name + "_a", arc(x, z, ro, 0, 180, 12) + arc(x, z, ri, 180, 0, 12), w, **kw)
    K.prof(name + "_b", arc(x, z, ro, 180, 360, 12) + arc(x, z, ri, 360, 180, 12), w, **kw)


def build(K):
    # ---- receiver cage (black titanium): rails + four posts; three bays A | window B | C
    K.box("rx_rail_top", -0.062, 0.302, 0.199, 0.216, 0.058, mat="titanium", bevel=0.003)
    K.box("rx_rail_bot", -0.062, 0.302, 0.029, 0.046, 0.058, mat="titanium", bevel=0.003)
    for i, x in enumerate((-0.060, 0.054, 0.172, 0.288)):
        K.box(f"rx_post{i}", x, x + 0.012, 0.046, 0.199, 0.058, mat="titanium", bevel=0.002)
    for n, (x0, x1) in (("A", (-0.048, 0.054)), ("C", (0.184, 0.288))):
        K.box(f"rx_core{n}", x0, x1, 0.046, 0.199, 0.050, mat="gunmetal", bevel=0.0)
        K.prof(f"rx_slab{n}", slab(x0 + 0.002, x1 - 0.002, 0.050, 0.195), 0.008, y=0.032, mat="ceramic",
               bevel=0.005, seg=3, mirror=True)
    for i, x in enumerate((0.060, 0.178)):  # bus bars + amber seam light at the posts
        K.box(f"rx_bus{i}", x - 0.003, x + 0.003, 0.056, 0.189, 0.063, mat="gold", bevel=0.0008)
        K.box(f"rx_seam{i}", x + 0.0035, x + 0.0050, 0.052, 0.193, 0.0010, y=0.0295, mat="glow_a", bevel=0.0, mirror=True)
    K.box("rx_bus_top", -0.040, 0.280, 0.216, 0.221, 0.012, mat="gold", bevel=0.001)
    K.box("display", -0.036, 0.012, 0.150, 0.180, 0.0012, y=0.0368, mat="glow_c", bevel=0.0)
    K.box("display_frame", -0.040, 0.016, 0.146, 0.184, 0.0010, y=0.0362, mat="gunmetal", bevel=0.0)
    K.box("nameplate", 0.200, 0.262, 0.172, 0.182, 0.0010, y=0.0365, mat="gold", bevel=0.0)
    K.box("rx_line", -0.058, 0.298, 0.2065, 0.2080, 0.0010, y=0.0292, mat="glow_c", bevel=0.0, mirror=True)

    # ---- window bay B: glass over a stacked cell core (fictional ornament: steel cells, gold plates, amber column)
    for j in range(5):
        z0 = 0.054 + j * 0.028
        K.box(f"cell{j}r", 0.080, 0.114, z0, z0 + 0.022, 0.036, mat="steel", bevel=0.0015)
        K.box(f"cell{j}f", 0.124, 0.158, z0, z0 + 0.022, 0.036, mat="steel", bevel=0.0015)
        if j < 4:
            K.box(f"cell_plate{j}", 0.075, 0.163, z0 + 0.023, z0 + 0.027, 0.046, mat="gold", bevel=0.0005)
    K.box("cell_riser_r", 0.068, 0.074, 0.048, 0.197, 0.012, mat="gold", bevel=0.0)
    K.box("cell_riser_f", 0.164, 0.170, 0.048, 0.197, 0.012, mat="gold", bevel=0.0)
    K.box("cell_column", 0.117, 0.121, 0.050, 0.195, 0.030, mat="glow_a", bevel=0.0)
    K.box("cell_bus", 0.114, 0.1165, 0.050, 0.195, 0.040, mat="gold", bevel=0.0)
    K.box("glass", 0.066, 0.172, 0.046, 0.199, 0.0018, y=0.0285, mat="glass", bevel=0.0, mirror=True)
    K.box("win_trim_lo", 0.066, 0.172, 0.046, 0.051, 0.003, y=0.0305, mat="gold", bevel=0.0008, mirror=True)
    K.box("win_trim_hi", 0.066, 0.172, 0.194, 0.199, 0.003, y=0.0305, mat="gold", bevel=0.0008, mirror=True)

    # ---- barrel block: gunmetal core, carbon top plate, five bolted slabs per side, bus bars in the four seams
    K.box("bb_core", 0.300, 0.792, 0.050, 0.140, 0.046, mat="gunmetal", bevel=0.002)
    K.box("bb_top", 0.300, 0.786, 0.140, 0.150, 0.052, mat="carbon", bevel=0.003)
    K.box("bb_rail", 0.300, 0.792, 0.040, 0.052, 0.056, mat="titanium", bevel=0.003)
    for i in range(5):
        x0 = 0.306 + i * 0.097
        K.prof(f"bb_slab{i}", slab(x0, x0 + 0.087, 0.056, 0.136, 0.012), 0.008, y=0.028, mat="ceramic",
               bevel=0.005, seg=3, mirror=True)
        for k, z in enumerate((0.065, 0.127)):
            K.cyl_y(f"bb_bolt{i}{k}", x0 + 0.012 + k * 0.063, z, 0.0042, 0.0660, mat="steel", bevel=0.0, n=6)
        if i < 4:
            c = x0 + 0.092
            K.box(f"bb_bus{i}", c - 0.002, c + 0.002, 0.060, 0.132, 0.054, mat="gold", bevel=0.0005)
            K.box(f"bb_seam{i}", c + 0.0025, c + 0.0040, 0.058, 0.134, 0.0010, y=0.0236, mat="glow_a", bevel=0.0, mirror=True)
    K.array_x(lambda i, x: K.box(f"bb_rib{i}", x, x + 0.010, 0.150, 0.162, 0.040, mat="titanium", bevel=0.0015), 0.330, 0.0444, 11)

    # ---- muzzle block: chamfered 45-degree corners, gold face, square bore plate
    K.prof("muzzle", [(0.790, 0.036), (0.846, 0.036), (0.862, 0.052), (0.862, 0.138), (0.846, 0.154), (0.790, 0.154)],
           0.062, mat="titanium", bevel=0.004)
    K.box("muzzle_face", 0.860, 0.866, 0.066, 0.124, 0.038, mat="gold", bevel=0.001)
    K.box("muzzle_bore", 0.864, 0.869, 0.082, 0.108, 0.022, mat="gunmetal", bevel=0.0005)
    K.box("muzzle_band", 0.800, 0.812, 0.030, 0.160, 0.066, mat="ceramic_g", bevel=0.002)

    # ---- carry beam with handle sleeve, posts and two lifting eyes
    K.box("beam", -0.040, 0.560, 0.252, 0.272, 0.030, mat="titanium", bevel=0.003)
    K.box("beam_line", -0.030, 0.550, 0.2610, 0.2625, 0.0010, y=0.0152, mat="glow_c", bevel=0.0, mirror=True)
    for i, (x, z0) in enumerate(((-0.030, 0.216), (0.250, 0.216), (0.540, 0.150))):
        K.box(f"beam_post{i}", x, x + 0.016, z0, 0.252, 0.022, mat="titanium", bevel=0.002)
        K.box(f"beam_foot{i}", x - 0.006, x + 0.022, z0, z0 + 0.006, 0.034, mat="gold", bevel=0.001)
    K.box("handle", 0.030, 0.200, 0.247, 0.277, 0.036, mat="polymer", bevel=0.006, seg=3)
    K.array_x(lambda i, x: K.box(f"handle_rib{i}", x, x + 0.004, 0.246, 0.278, 0.037, mat="gunmetal", bevel=0.0), 0.048, 0.032, 5)
    for i, x in enumerate((-0.012, 0.530)):
        ann(K, f"eye{i}", x, 0.286, 0.015, 0.008, 0.009, mat="steel", bevel=0.001)

    # ---- hologram projector on the beam
    K.box("hud_pod", 0.300, 0.368, 0.272, 0.293, 0.026, mat="gunmetal", bevel=0.003)
    K.ring("hud_lens", 0.370, 0.009, 0.005, 0.005, z=0.2825, mat="gold")
    K.box("hud_arm", 0.368, 0.420, 0.274, 0.280, 0.008, mat="titanium", bevel=0.001)
    K.holo("hud", 0.418, 0.305, 0.062, 0.046)

    # ---- open cage stock, 45-degree braces, ceramic butt slab
    K.box("st_bar_top", -0.292, -0.060, 0.172, 0.192, 0.034, mat="titanium", bevel=0.003)
    K.box("st_bar_bot", -0.292, -0.060, 0.034, 0.054, 0.034, mat="titanium", bevel=0.003)
    K.box("st_post", -0.182, -0.168, 0.054, 0.172, 0.030, mat="titanium", bevel=0.002)
    K.prof("st_brace0", [(-0.288, 0.054), (-0.270, 0.054), (-0.182, 0.142), (-0.182, 0.160)], 0.012, mat="gold", bevel=0.001)
    K.prof("st_brace1", [(-0.168, 0.142), (-0.168, 0.160), (-0.080, 0.072), (-0.080, 0.054), (-0.090, 0.054)], 0.012,
           mat="steel", bevel=0.001)
    K.box("cheek_rest", -0.252, -0.098, 0.192, 0.206, 0.040, mat="ceramic_g", bevel=0.004)
    K.prof("butt_slab", slab(-0.314, -0.290, 0.018, 0.208, 0.010), 0.052, mat="ceramic", bevel=0.005, seg=3)
    K.box("butt_pad", -0.328, -0.312, 0.024, 0.198, 0.048, mat="polymer", bevel=0.005, seg=3)
    for i, z in enumerate((0.044, 0.182)):
        K.cyl_y(f"st_bolt{i}", -0.300, z, 0.0045, 0.056, mat="steel", bevel=0.0, n=6)

    # ---- grip, square guard, trigger
    K.prof("grip", [(-0.054, 0.030), (0.012, 0.030), (-0.006, -0.092), (-0.068, -0.098), (-0.078, -0.080)],
           0.034, mat="polymer", bevel=0.007, seg=3)
    K.box("grip_cap", -0.074, -0.002, -0.106, -0.096, 0.036, mat="gold", bevel=0.002)
    K.box("guard_front", 0.088, 0.096, -0.046, 0.030, 0.010, mat="titanium", bevel=0.0015)
    K.box("guard_bot", 0.008, 0.096, -0.046, -0.038, 0.010, mat="titanium", bevel=0.0015)
    K.prof("trigger", [(0.036, 0.029), (0.046, 0.029), (0.044, -0.010), (0.034, -0.016), (0.034, -0.004)],
           0.006, mat="gold", bevel=0.001)

    # ---- AX-K01 magazine prop, display shows 5
    K.prof("mag", [(0.112, 0.029), (0.170, 0.029), (0.170, -0.064), (0.156, -0.078), (0.112, -0.078)], 0.030,
           mat="gunmetal", bevel=0.004)
    K.box("mag_base", 0.108, 0.162, -0.087, -0.078, 0.033, mat="gold", bevel=0.002)
    for i in range(5):
        K.box(f"mag_pip{i}", 0.150, 0.160, -0.066 + i * 0.016, -0.056 + i * 0.016, 0.0308, mat="glow_a", bevel=0.0)

    # ---- test-rig handle under the barrel block
    for i, x in enumerate((0.470, 0.590)):
        K.box(f"rig_leg{i}", x, x + 0.012, -0.022, 0.042, 0.020, mat="titanium", bevel=0.002)
    K.box("rig_bar", 0.462, 0.610, -0.036, -0.020, 0.026, mat="polymer", bevel=0.005, seg=3)
