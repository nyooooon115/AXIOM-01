# -*- coding: utf-8 -*-
"""C11 KEEL — underslung glass tank: a long flat white deck on top, a glass 'keel' tank with turbine discs below."""
from axiom_kit import R

META = {
    "id": "C11",
    "name": "KEEL",
    "tagline_ja": "船の竜骨のように銃身の下へ吊ったガラスタンク。平らな白い甲板と、金の肋骨で抱いたタービン円盤の重心の低い姿",
    "tagline_en": "A glass tank slung under the barrel like a ship's keel: flat white deck above, gold-ribbed turbine discs below",
    "silhouette": "flat straight top deck, deep bottom-heavy glass keel with a raked bow and a drop fin, short solid stock",
    "signature": ["glass tank with gold turbine discs inside", "black keel frame with seven gold ribs", "flat white top deck"],
    "transform": "the three white tank shutters lift away from the ribs and the keel fin drops on its gold hinges",
    "vfx": "the tank fills with cyan light while charging, amber steam leaks from the fin vents afterwards",
    "designer": "Claude Opus (Industrial Design)",
}

TZ = 0.005   # tank axis height
TR = 0.045   # tank outer radius
RIBS = [0.21 + 0.065 * k for k in range(7)]


def build(K):
    # ---- receiver frame (black titanium); its belly lifts where the tank begins
    K.prof("frame", [(-0.12, 0.030), (0.150, 0.030), (0.172, 0.060), (0.300, 0.060), (0.300, 0.140), (-0.085, 0.140), (-0.12, 0.112)],
           0.044, mat="titanium", bevel=0.003)
    K.prof("panel", [(-0.100, 0.048), (0.140, 0.048), (0.158, 0.066), (0.158, 0.128), (-0.075, 0.128), (-0.100, 0.104)],
           0.006, y=0.0235, mat="ceramic_g", bevel=0.0025, mirror=True)
    K.box("display", -0.080, -0.020, 0.096, 0.118, 0.0012, y=-0.0272, mat="glow_c", bevel=0.0)
    K.box("display_trim", -0.084, -0.016, 0.092, 0.122, 0.0008, y=-0.0268, mat="gold", bevel=0.0)
    K.box("serial", 0.020, 0.110, 0.112, 0.118, 0.0010, y=0.0270, mat="gold", bevel=0.0, mirror=True)
    K.box("rx_line", -0.095, 0.150, 0.0560, 0.0572, 0.0010, y=0.0270, mat="glow_c", bevel=0.0, mirror=True)
    for i, (x, z) in enumerate(((-0.060, 0.062), (0.130, 0.062), (0.130, 0.118), (0.270, 0.075))):
        K.cyl_y(f"bolt{i}", x, z, 0.0038, 0.054, mat="steel", bevel=0.0, n=12)

    # ---- barrel hull (gunmetal) with raised ceramic side plates and a cyan line
    K.prof("barrel", [(0.28, 0.062), (0.72, 0.062), (0.80, 0.079), (0.80, 0.140), (0.28, 0.140)], 0.044, mat="gunmetal", bevel=0.003)
    # clinker hull planks: five raked plates, each stepping 1.5 mm further out (keel theme)
    for i in range(5):
        x = 0.305 + 0.075 * i
        K.prof(f"plank{i}", [(x, 0.072), (x + 0.074, 0.072), (x + 0.082, 0.110), (x + 0.082, 0.128), (x + 0.012, 0.128), (x + 0.004, 0.090)],
               0.004, y=0.0235 + 0.0015 * i, mat="ceramic_g", bevel=0.0015, mirror=True)
        K.box(f"plank_rib{i}", x + 0.066, x + 0.070, 0.073, 0.127, 0.0016, y=0.0262 + 0.0015 * i, mat="gold", bevel=0.0, mirror=True)
    K.prof("hull_keelson", [(0.29, 0.062), (0.72, 0.062), (0.73, 0.072), (0.30, 0.072)], 0.050, mat="titanium", bevel=0.002)
    K.box("barrel_line", 0.30, 0.79, 0.1340, 0.1352, 0.0010, y=0.0225, mat="glow_c", bevel=0.0, mirror=True)

    # ---- flat white top deck (the long straight line of the silhouette)
    K.prof("deck", [(-0.125, 0.138), (0.79, 0.138), (0.83, 0.150), (0.80, 0.164), (-0.075, 0.164), (-0.125, 0.150)],
           0.062, mat="ceramic", bevel=0.006, seg=3)
    for i, x in enumerate((0.03, 0.26, 0.66)):
        K.box(f"deck_split{i}", x, x + 0.001, 0.138, 0.1645, 0.0625, mat="titanium", bevel=0.0)
    K.array_x(lambda i, x: K.box(f"deck_vent{i}", x, x + 0.008, 0.159, 0.1642, 0.036, mat="titanium", bevel=0.0), 0.40, 0.045, 5)
    K.box("deck_line", -0.06, 0.78, 0.1500, 0.1515, 0.0010, y=0.0312, mat="glow_c", bevel=0.0, mirror=True)
    K.box("deck_gold", 0.28, 0.38, 0.1540, 0.1600, 0.0626, mat="gold", bevel=0.0)

    # ---- muzzle block
    K.prof("muzzle", [(0.79, 0.077), (0.850, 0.077), (0.870, 0.092), (0.870, 0.130), (0.850, 0.150), (0.79, 0.150)], 0.050, mat="ceramic", bevel=0.005, seg=3)
    K.ring("crown", 0.871, 0.018, 0.010, 0.004, z=0.112, mat="gold")
    K.lathe("bore", [(0.862, 0.010), (0.872, 0.010)], z=0.112, mat="glow_c", segs=24)
    K.box("muzzle_band", 0.812, 0.818, 0.077, 0.150, 0.051, mat="gold", bevel=0.0)

    # ---- the keel tank: glass tube, bulkheads, raked bow
    K.tube("tank", 0.18, 0.62, TR, TR - 0.0025, z=TZ, mat="glass", segs=48)
    K.lathe("bulk_rear", [(0.158, 0.040), (0.166, 0.054), (0.186, 0.054)], z=TZ, mat="titanium", segs=40)
    K.ring("bulk_rear_trim", 0.188, 0.0505, 0.044, 0.004, z=TZ, mat="gold")
    K.lathe("bow", [(0.614, 0.054), (0.640, 0.054), (0.690, 0.026), (0.700, 0.022)], z=TZ, mat="titanium", segs=40)
    K.ring("bow_trim", 0.612, 0.0505, 0.044, 0.004, z=TZ, mat="gold")
    K.lathe("bow_tip", [(0.700, 0.022), (0.712, 0.016), (0.716, 0.008)], z=TZ, mat="gold", segs=24)
    K.box("pylon_front", 0.60, 0.64, 0.052, 0.064, 0.022, mat="titanium", bevel=0.002)
    K.box("pylon_mid", 0.395, 0.415, 0.050, 0.064, 0.012, mat="titanium", bevel=0.001)

    # ---- keel frame: bottom stringer + seven gold ribs (hoops)
    K.box("stringer", 0.17, 0.63, -0.050, -0.039, 0.020, mat="titanium", bevel=0.002)
    for i, x in enumerate(RIBS):
        K.ring(f"rib{i}", x, TR + 0.0045, TR - 0.0002, 0.006, z=TZ, mat="gold", bevel=0.0)

    # ---- decorative turbine discs inside the tank (ornament, five stages, blades twist 12 deg stage to stage)
    K.tube("shaft", 0.19, 0.61, 0.0042, z=TZ, mat="glow_c", segs=16)
    for d in range(5):
        x = (RIBS[d] + RIBS[d + 1]) * 0.5
        K.lathe(f"hub{d}", [(x - 0.007, 0.007), (x - 0.003, 0.013), (x + 0.003, 0.013), (x + 0.007, 0.007)], z=TZ, mat="gold", segs=24)
        for b in range(6):
            a = d * 12.0 + b * 60.0
            K.revolve(f"blade{d}_{b}", [(x - 0.0022, 0.012), (x + 0.0022, 0.012), (x + 0.0022, 0.035), (x - 0.0022, 0.035)],
                      z=TZ, a0=a, a1=a + 30.0, segs=3, mat="gold" if d % 2 == 0 else "silver")
        K.ring(f"halo{d}", x, 0.0375, 0.0360, 0.0015, z=TZ, mat="glow_c", segs=40)
    xg = (RIBS[5] + RIBS[6]) * 0.5
    K.lathe("emitter", [(xg - 0.012, 0.006), (xg - 0.004, 0.022), (xg + 0.004, 0.022), (xg + 0.012, 0.006)], z=TZ, mat="glow_w", segs=32)

    # ---- movable armour: three white shutters over the top of the tank (raised off the ribs)
    for i, (x0, x1) in enumerate(((0.188, 0.334), (0.346, 0.464), (0.476, 0.612))):
        K.revolve(f"shutter{i}", [(x0, 0.0505), (x1, 0.0505), (x1, 0.0555), (x0, 0.0555)], z=TZ, a0=38.0, a1=142.0, segs=16,
                  mat="ceramic", bevel=0.0)

    # ---- movable armour: the drop fin under the keel (3 mm gap, gold hinges, steam vents)
    K.prof("keel_fin", [(0.27, -0.053), (0.585, -0.053), (0.550, -0.088), (0.305, -0.088)], 0.010, mat="titanium", bevel=0.002)
    K.box("fin_edge", 0.308, 0.547, -0.093, -0.087, 0.006, mat="gold", bevel=0.001)
    for i, x in enumerate((0.30, 0.55)):
        K.cyl_y(f"hinge{i}", x, -0.0515, 0.0042, 0.018, mat="gold", bevel=0.0, n=16)
    K.array_x(lambda i, x: K.box(f"vent{i}", x, x + 0.007, -0.080, -0.061, 0.0122, mat="gunmetal", bevel=0.0), 0.355, 0.040, 5)
    K.box("fin_line", 0.33, 0.53, -0.0845, -0.0835, 0.0010, y=0.0055, mat="glow_a", bevel=0.0, mirror=True)

    # ---- grip (12 deg rake), guard, trigger
    K.prof("grip", [(-0.048, 0.032), (0.012, 0.032), (-0.014, -0.092), (-0.074, -0.092), (-0.080, -0.070)], 0.034, mat="polymer", bevel=0.008, seg=3)
    K.box("grip_cap", -0.080, -0.010, -0.099, -0.092, 0.036, mat="gold", bevel=0.002)
    K.prof("guard", [(0.012, 0.030), (0.100, 0.030), (0.100, 0.022), (0.092, -0.030), (0.080, -0.042), (0.016, -0.046),
                     (0.012, -0.038), (0.076, -0.034), (0.084, -0.026), (0.091, 0.022), (0.012, 0.022)], 0.010, mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.040, 0.022), (0.050, 0.022), (0.045, -0.008), (0.037, -0.016), (0.033, -0.012), (0.039, -0.004)], 0.006, mat="gold", bevel=0.001)

    # ---- AX-K01 magazine prop (display shows 5)
    K.prof("mag", [(0.106, 0.030), (0.150, 0.030), (0.152, -0.072), (0.110, -0.072)], 0.026, mat="gunmetal", bevel=0.004)
    K.box("mag_base", 0.104, 0.156, -0.080, -0.072, 0.029, mat="gold", bevel=0.002)
    for i in range(5):
        K.box(f"mag_pip{i}", 0.120, 0.140, -0.060 + i * 0.016, -0.051 + i * 0.016, 0.0272, mat="glow_a", bevel=0.0)

    # ---- short solid stock (keel hull in miniature) with carbon cheek and black inset
    K.prof("stock", [(-0.11, 0.140), (-0.285, 0.140), (-0.298, 0.127), (-0.298, 0.010), (-0.270, -0.005), (-0.120, 0.082)],
           0.040, mat="ceramic", bevel=0.006, seg=3)
    K.prof("stock_inset", [(-0.135, 0.080), (-0.255, 0.010), (-0.270, 0.020), (-0.270, 0.112), (-0.135, 0.112)], 0.004, y=0.0205,
           mat="titanium", bevel=0.001, mirror=True)
    K.box("stock_line", -0.262, -0.145, 0.0995, 0.1010, 0.0010, y=0.0228, mat="glow_c", bevel=0.0, mirror=True)
    for i, x in enumerate((-0.235, -0.205, -0.175)):
        K.prof(f"stock_rib{i}", [(x, 0.104), (x + 0.004, 0.104), (x + 0.004, 0.084 + 0.58 * (x + 0.135)), (x, 0.084 + 0.58 * (x + 0.131))],
               0.0012, y=0.0228, mat="gold", bevel=0.0, mirror=True)
    K.box("cheek", -0.270, -0.140, 0.140, 0.150, 0.034, mat="carbon", bevel=0.003)
    K.prof("butt", [(-0.298, 0.142), (-0.318, 0.138), (-0.318, -0.002), (-0.298, -0.012)], 0.044, mat="polymer", bevel=0.005, seg=3)

    # ---- hologram projector on the deck
    K.prof("holo_pod", [(-0.020, 0.164), (0.075, 0.164), (0.075, 0.182), (0.062, 0.192), (-0.005, 0.192), (-0.020, 0.180)], 0.030, mat="gunmetal", bevel=0.004)
    K.ring("holo_lens", 0.077, 0.010, 0.006, 0.005, z=0.178, mat="gold")
    K.prof("holo_arm", [(0.075, 0.166), (0.125, 0.166), (0.125, 0.172), (0.075, 0.176)], 0.012, mat="titanium", bevel=0.001)
    K.holo("hud", 0.123, 0.205, 0.072, 0.050)
