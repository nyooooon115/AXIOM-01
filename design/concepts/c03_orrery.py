# -*- coding: utf-8 -*-
"""C03 ORRERY — a round white drum with a porthole, seven gimbal rings on a slender open core barrel."""
from axiom_kit import arc

META = {
    "id": "C03",
    "name": "ORRERY",
    "tagline_ja": "丸窓の白いドラムから、径の違う七つのリングが細い芯の銃身に並ぶ。惑星儀のような円の機械",
    "tagline_en": "A white drum with a round porthole and seven rings of changing size strung on a slender open core, like a planetarium",
    "silhouette": "round drum receiver, ring-loop stock, seven rings of changing diameter along a thin exposed core barrel",
    "signature": ["rings alternate gold and black titanium", "round porthole window over a gold armillary", "circular motifs everywhere, almost no long straight shell"],
    "transform": "the rings counter-rotate and tilt like gimbals; the four drum petals open like an iris",
    "vfx": "the rings light one after another toward the muzzle; the sun at the drum centre pulses cyan to white",
    "designer": "Claude Opus (Industrial Design)",
}

AX = 0.090                 # barrel axis height
DX, DZ = 0.040, 0.090      # drum centre (side view)


def ann(K, name, x, z, ro, ri, w, y=0.0, a0=0.0, a1=360.0, n=24, **kw):
    """Annulus (or sector of one) in the side view = ring whose axis runs left-right; split in two closed halves."""
    if a1 - a0 >= 359.9:
        K.prof(name + "_a", arc(x, z, ro, 0, 180, n) + arc(x, z, ri, 180, 0, n), w, y, **kw)
        return K.prof(name + "_b", arc(x, z, ro, 180, 360, n) + arc(x, z, ri, 360, 180, n), w, y, **kw)
    return K.prof(name, arc(x, z, ro, a0, a1, n) + arc(x, z, ri, a1, a0, n), w, y, **kw)


def ball(K, name, x, z, r, y=0.0, mat="gold"):
    st = [(x - r * 0.98, r * 0.17), (x - r * 0.7, r * 0.71), (x, r), (x + r * 0.7, r * 0.71), (x + r * 0.98, r * 0.17)]
    return K.lathe(name, st, z=z, y=y, mat=mat, segs=16)


def build(K):
    # ---- drum receiver: white band, iris petals (movable armour), gold porthole bezel, glass
    ann(K, "drum_band", DX, DZ, 0.080, 0.070, 0.064, mat="ceramic", bevel=0.005, seg=3, n=32)
    for s, y in (("L", 0.0335), ("R", -0.0335)):
        for q in range(4):
            ann(K, f"petal{s}{q}", DX, DZ, 0.078, 0.047, 0.006, y=y, a0=q * 90 + 47, a1=q * 90 + 133, n=10,
                mat="ceramic", bevel=0.0025)
            K.cyl_y(f"petal_bolt{s}{q}", *arc(DX, DZ, 0.066, q * 90 + 90, q * 90 + 90, 1)[0], 0.0032, 0.0075, y=y,
                    mat="gold", bevel=0.0, n=12)
        for q in range(4):  # titanium hinge blocks in the petal seams (the 45-degree AXIOM cuts)
            ann(K, f"hinge{s}{q}", DX, DZ, 0.079, 0.050, 0.004, y=y * 0.985, a0=q * 90 + 40, a1=q * 90 + 47, n=2,
                mat="titanium", bevel=0.0)
        ann(K, f"bezel{s}", DX, DZ, 0.049, 0.042, 0.005, y=y + 0.0025 * (1 if y > 0 else -1), mat="gold", bevel=0.001)
        ann(K, f"display{s}", DX, DZ, 0.0745, 0.0695, 0.0010, y=y + 0.0034 * (1 if y > 0 else -1), a0=100, a1=170, n=8,
            mat="glow_c", bevel=0.0)
    K.cyl_y("glass", DX, DZ, 0.043, 0.0018, y=0.0305, mat="glass", bevel=0.0, mirror=True, n=40)
    K.prof("plinth", [(-0.055, 0.022), (0.150, 0.022), (0.165, 0.034), (0.120, 0.046), (-0.040, 0.046)], 0.040,
           mat="titanium", bevel=0.003)

    # ---- gold armillary inside the drum (ornament): orbits, sun, planets, spokes
    ann(K, "orbit_outer", DX, DZ, 0.037, 0.0335, 0.005, mat="gold", bevel=0.0)
    ann(K, "orbit_mid", DX, DZ, 0.026, 0.0245, 0.003, mat="glow_c", bevel=0.0)
    K.ring("meridian", DX, 0.026, 0.023, 0.004, z=DZ, mat="gold")
    ball(K, "sun", DX, DZ, 0.012, mat="glow_w")
    for i, (a, r, m) in enumerate(((30, 0.0353, "gold"), (150, 0.0353, "steel"), (250, 0.0253, "gold"), (320, 0.0353, "gold"))):
        px, pz = arc(DX, DZ, r, a, a, 1)[0]
        ball(K, f"planet{i}", px, pz, 0.0050 if i != 2 else 0.0038, mat=m)
    for i in range(6):  # thin radial spokes from orbit to band
        a = 15 + i * 60
        p0, p1 = arc(DX, DZ, 0.037, a, a, 1)[0], arc(DX, DZ, 0.070, a, a, 1)[0]
        q0, q1 = arc(DX, DZ, 0.037, a + 3, a + 3, 1)[0], arc(DX, DZ, 0.070, a + 2, a + 2, 1)[0]
        K.prof(f"spoke{i}", [p0, p1, q1, q0], 0.004, mat="titanium", bevel=0.0)

    # ---- hologram projector on the drum crown
    K.prof("hud_pod", [(0.010, 0.166), (0.070, 0.166), (0.076, 0.176), (0.064, 0.188), (0.016, 0.188), (0.004, 0.176)],
           0.026, mat="gunmetal", bevel=0.003)
    K.ring("hud_lens", 0.078, 0.009, 0.005, 0.005, z=0.178, mat="gold")
    K.prof("hud_arm", [(0.070, 0.168), (0.122, 0.180), (0.122, 0.186), (0.070, 0.176)], 0.008, mat="titanium", bevel=0.001)
    K.holo("hud", 0.120, 0.216, 0.060, 0.046)

    # ---- slender open core barrel: core tube, tie rods, glow rods, necks, muzzle crown
    K.lathe("neck", [(0.105, 0.034), (0.130, 0.030), (0.160, 0.018), (0.180, 0.016)], z=AX, mat="titanium", bevel=0.0)
    K.tube("core", 0.170, 0.905, 0.0095, z=AX, mat="gunmetal")
    for i, dz in enumerate((0.021, -0.021)):
        K.tube(f"tie{i}", 0.150, 0.900, 0.0028, z=AX + dz, mat="titanium", segs=12)
    K.tube("glowrod", 0.165, 0.895, 0.0016, z=AX, y=0.0175, mat="glow_c", segs=10, mirror=True)
    K.lathe("muzzle", [(0.885, 0.014), (0.895, 0.026), (0.925, 0.026), (0.940, 0.019), (0.940, 0.010)], z=AX,
            mat="titanium", bevel=0.0)
    K.ring("crown", 0.941, 0.019, 0.007, 0.003, z=AX, mat="gold")
    K.ring("crown_band", 0.910, 0.0275, 0.0255, 0.008, z=AX, mat="gold")

    # ---- the seven rings: sizes rise and fall like orbits, gold / titanium alternating, gimbals on the big ones
    radii = (0.040, 0.051, 0.057, 0.046, 0.053, 0.042, 0.034)
    for i, r in enumerate(radii):
        x = 0.215 + i * 0.104
        gold = i % 2 == 0
        sec = [(x - 0.007, r - 0.009), (x + 0.007, r - 0.009), (x + 0.007, r - 0.003), (x + 0.004, r),
               (x - 0.004, r), (x - 0.007, r - 0.003)]
        K.revolve(f"ring{i}", sec, z=AX, mat="gold" if gold else "titanium", segs=48)
        K.ring(f"ring{i}_lamp", x + 0.0072, r - 0.0035, r - 0.0065, 0.001, z=AX, mat="glow_c", segs=48)
        K.box(f"ring{i}_vspoke", x - 0.002, x + 0.002, AX - r + 0.004, AX + r - 0.004, 0.003, mat="gunmetal", bevel=0.0)
        K.box(f"ring{i}_hspoke", x - 0.002, x + 0.002, AX - 0.0015, AX + 0.0015, 2 * r - 0.008, mat="gunmetal", bevel=0.0)
        K.ring(f"ring{i}_hub", x, 0.0155, 0.0095, 0.014, z=AX, mat="titanium" if gold else "gold", bevel=0.001)
        if r > 0.042:  # gimbal: a second ring standing across the first
            ann(K, f"gimbal{i}", x, AX, r - 0.013, r - 0.018, 0.005, mat="titanium" if gold else "gold", bevel=0.0, n=20)

    # ---- ring-loop stock: open circle, gold inner orbit, carbon cheek arc, crescent butt pad, beam to the drum
    SX, SZ = -0.245, 0.070
    ann(K, "stock_loop", SX, SZ, 0.086, 0.062, 0.034, mat="titanium", bevel=0.003, n=32)
    ann(K, "stock_orbit", SX, SZ, 0.060, 0.0565, 0.012, mat="gold", bevel=0.0, n=32)
    ann(K, "cheek_arc", SX, SZ, 0.093, 0.084, 0.040, a0=45, a1=118, n=12, mat="carbon", bevel=0.003)
    ann(K, "butt_pad", SX, SZ, 0.097, 0.084, 0.046, a0=148, a1=222, n=12, mat="polymer", bevel=0.004)
    ann(K, "stock_ring_glow", SX, SZ, 0.0745, 0.0715, 0.0010, y=0.0172, a0=-40, a1=30, n=8, mat="glow_c", bevel=0.0, mirror=True)
    K.prof("stock_beam", [(-0.168, 0.052), (-0.030, 0.060), (-0.020, 0.120), (-0.168, 0.100)], 0.030,
           mat="titanium", bevel=0.003)
    K.prof("beam_cover", [(-0.160, 0.096), (-0.040, 0.112), (-0.030, 0.124), (-0.150, 0.110)], 0.034,
           mat="ceramic_g", bevel=0.003)
    ball(K, "moon", SX, SZ, 0.016, mat="gunmetal")
    K.ring("moon_band", SX, 0.0168, 0.0150, 0.006, z=SZ, mat="gold")
    for i in range(3):
        a = 200 + i * 70
        p0, p1 = arc(SX, SZ, 0.016, a, a, 1)[0], arc(SX, SZ, 0.058, a, a, 1)[0]
        q0, q1 = arc(SX, SZ, 0.016, a + 9, a + 9, 1)[0], arc(SX, SZ, 0.058, a + 4, a + 4, 1)[0]
        K.prof(f"stock_spoke{i}", [p0, p1, q1, q0], 0.006, mat="titanium", bevel=0.0)

    # ---- grip, round guard, trigger
    K.prof("grip", [(-0.050, 0.030), (0.012, 0.030), (-0.006, -0.090), (-0.064, -0.096), (-0.074, -0.076)],
           0.034, mat="polymer", bevel=0.008, seg=3)
    K.prof("grip_cap", [(-0.068, -0.096), (-0.004, -0.090), (-0.002, -0.097), (-0.010, -0.104), (-0.062, -0.104)], 0.036, mat="gold", bevel=0.002)
    ann(K, "guard", 0.052, 0.024, 0.042, 0.036, 0.010, a0=180, a1=360, n=14, mat="titanium", bevel=0.0015)
    K.prof("trigger", [(0.034, 0.024), (0.044, 0.024), (0.040, -0.006), (0.032, -0.014), (0.028, -0.010), (0.034, -0.002)],
           0.006, mat="gold", bevel=0.001)

    # ---- AX-K01 magazine prop with a round foot, display shows 5
    K.prof("mag", [(0.108, 0.022), (0.160, 0.022), (0.164, -0.070)] + arc(0.137, -0.070, 0.027, 0, -180, 8)[1:-1] +
           [(0.110, -0.070)], 0.028, mat="gunmetal", bevel=0.004)
    ann(K, "mag_foot", 0.137, -0.070, 0.0315, 0.0262, 0.031, a0=195, a1=345, n=10, mat="gold", bevel=0.001)
    for i in range(5):
        K.cyl_y(f"mag_pip{i}", 0.138, -0.058 + i * 0.014, 0.0042, 0.0292, mat="glow_a", bevel=0.0, n=12)
