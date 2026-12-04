# -*- coding: utf-8 -*-
"""C10 CARTOGRAPHER — a survey instrument: theodolite arch carrying the HUD projector, enamel dials, glass level tube."""
import math
import bpy
from axiom_kit import R, arc

META = {
    "id": "C10",
    "name": "CARTOGRAPHER",
    "tagline_ja": "測量機器の佇まい。上部の大きなアーチがホログラム投影器を経緯儀のように掲げ、金の目盛り・白い文字盤・ガラスの水準管が並ぶ",
    "tagline_en": "A survey instrument: a tall theodolite arch carries the HUD projector over enamel dials, gold scales and a glass level tube",
    "silhouette": "big semicircular arch standing on a slim low body, needle-thin ruled barrel, drafting-compass skeleton stock",
    "signature": ["engraved gold scales and dials", "glass level tube", "the HUD is the hero element"],
    "transform": "the arch folds flat forward on its gold knuckles and the dials spin to zero",
    "vfx": "HUD-centred soft cyan; fine light tick marks inside the arch, on the dials and along the barrel rule",
    "designer": "Claude Opus (Industrial Design)",
}
AX = 0.080   # barrel axis height
BW = 0.050   # body width
ACX, ACZ, RO, RI = 0.100, 0.130, 0.125, 0.110   # theodolite arch: centre, outer / inner radius


def turn(ob, loc, rz=math.pi / 2):
    """Kit rings run around X; turning one 90 degrees about Z makes a porthole bezel / gimbal ring seen in side view."""
    ob.rotation_euler = (0.0, 0.0, rz)
    ob.location = loc
    return ob


def star(cx, cz, r0, r1, rin, n):
    """Toothed ring (outline with a hair-thin slit, since the kit has no holes): behind a dial face the teeth read as light ticks."""
    a = [math.radians(0.5 + 359.0 * k / (2 * n)) for k in range(2 * n + 1)]
    out = [(cx + (r0 if k % 2 == 0 else r1) * math.cos(t), cz + (r0 if k % 2 == 0 else r1) * math.sin(t)) for k, t in enumerate(a)]
    return out + [(cx + rin * math.cos(t), cz + rin * math.sin(t)) for t in reversed(a[::2])]


def dial(K, name, x, z, r, w):
    K.cyl_y(name + "_bezel", x, z, r, w, mat="gold", bevel=0.0015, n=40)
    K.prof(name + "_ticks", star(x, z, r * 0.93, r * 0.80, r * 0.72, 24), 0.002, y=w * 0.5, mat="glow_c", bevel=0.0, mirror=True)
    K.cyl_y(name + "_face", x, z, r * 0.78, w + 0.004, mat="ceramic", bevel=0.001, n=40)
    K.cyl_y(name + "_hub", x, z, r * 0.14, w + 0.010, mat="gold", bevel=0.0, n=16)
    a = math.radians(48.0)
    K.prof(name + "_needle", [(x - 0.002 * math.sin(a), z + 0.002 * math.cos(a)), (x + 0.70 * r * math.cos(a), z + 0.70 * r * math.sin(a)),
                              (x + 0.002 * math.sin(a), z - 0.002 * math.cos(a))], w + 0.008, mat="titanium", bevel=0.0)


def build(K):
    # ---- slim white body, gunmetal deck, gold seam
    K.prof("body", [(-0.100, 0.030), (0.180, 0.030), (0.180, 0.120), (-0.064, 0.120), (-0.100, 0.096)], BW, mat="ceramic", bevel=0.006, seg=3)
    K.prof("nose", [(0.290, 0.030), (0.318, 0.046), (0.336, 0.066), (0.336, 0.094), (0.318, 0.110), (0.290, 0.120)], 0.046, mat="ceramic", bevel=0.005, seg=3)
    K.prof("deck", [(-0.070, 0.118), (0.290, 0.118), (0.300, 0.122), (0.290, 0.127), (-0.060, 0.127)], 0.044, mat="gunmetal", bevel=0.002)
    K.box("keel", -0.080, 0.320, 0.024, 0.033, 0.034, mat="titanium", bevel=0.002)
    K.box("seam", -0.085, 0.330, 0.0405, 0.0425, 0.001, y=0.0252, mat="gold", bevel=0.0, mirror=True)
    K.box("line", -0.060, 0.330, 0.1110, 0.1130, 0.001, y=0.0252, mat="glow_c", bevel=0.0, mirror=True)

    # ---- round porthole straight through the body (upper ceramic / lower titanium halves), glass, gold bezels
    XC, ZC, RP = 0.235, 0.075, 0.034
    K.prof("port_hi", [(0.180, ZC)] + arc(XC, ZC, RP, 180, 0, 16) + [(0.290, ZC), (0.290, 0.120), (0.180, 0.120)], BW, mat="ceramic", bevel=0.004)
    K.prof("port_lo", [(0.180, ZC)] + arc(XC, ZC, RP, 180, 360, 16) + [(0.290, ZC), (0.290, 0.030), (0.180, 0.030)], BW, mat="titanium", bevel=0.003)
    K.cyl_y("port_glass", XC, ZC, RP, 0.0016, y=0.0245, mat="glass", bevel=0.0, n=40, mirror=True)
    for s in (1, -1):
        turn(K.ring(f"port_bezel{'L' if s > 0 else 'R'}", 0.0, RP + 0.008, RP - 0.001, 0.004, mat="gold", bevel=0.001), (XC, s * 0.0262, ZC))
    # gimbal core (ornament): two gold rings facing the viewer, one around X, one at 45 degrees, glowing heart, gold axle
    for j, (y, r) in enumerate(((0.012, 0.027), (-0.012, 0.027))):
        turn(K.ring(f"gimbal_v{j}", 0.0, r, r - 0.0035, 0.003, mat="gold"), (XC, y, ZC))
    K.ring("gimbal_x", XC, 0.022, 0.0185, 0.003, z=ZC, mat="gold")
    turn(K.ring("gimbal_d", 0.0, 0.019, 0.0160, 0.0025, mat="gold"), (XC, 0.0, ZC), math.radians(45.0))
    K.lathe("heart", [(XC - 0.010, 0.004), (XC - 0.006, 0.008), (XC, 0.010), (XC + 0.006, 0.008), (XC + 0.010, 0.004)], z=ZC, mat="glow_c", segs=24)
    K.cyl_y("axle", XC, ZC, 0.0025, 0.046, mat="steel", bevel=0.0, n=12)
    K.box("spoke", XC - 0.0015, XC + 0.0015, ZC - RP, ZC + RP, 0.004, mat="gold", bevel=0.0)

    # ---- side dials (big at the arch centre, small at the rear), display, level tube on top
    dial(K, "dial", ACX, 0.075, 0.037, 0.058)
    dial(K, "dial_s", -0.020, 0.072, 0.022, 0.056)
    K.box("disp_bezel", -0.094, -0.050, 0.086, 0.112, 0.002, y=0.0255, mat="gold", bevel=0.0)
    K.box("display", -0.091, -0.053, 0.089, 0.109, 0.0012, y=0.0268, mat="glow_c", bevel=0.0)
    K.prof("level_cradle", [(-0.096, 0.127), (-0.024, 0.127), (-0.030, 0.136), (-0.090, 0.136)], 0.020, mat="ceramic_g", bevel=0.002)
    K.tube("level", -0.090, -0.030, 0.0085, z=0.142, mat="glass", segs=32)
    K.lathe("level_bubble", [(-0.066, 0.002), (-0.061, 0.0045), (-0.055, 0.0045), (-0.050, 0.002)], z=0.142, mat="glow_w", segs=16)
    K.array_x(lambda i, x: K.ring(f"level_cap{i}", x, 0.0105, 0.0080, 0.006, z=0.142, mat="gold", bevel=0.0008), -0.090, 0.060, 2)
    K.array_x(lambda i, x: K.ring(f"level_mark{i}", x, 0.0090, 0.0084, 0.0012, z=0.142, mat="glow_c"), -0.068, 0.004, 5)

    # ---- theodolite arch (movable: folds on gold knuckles): two white enamel standards, gold scale, light ticks
    horse = arc(ACX, ACZ, RO, 0, 180, 32) + arc(ACX, ACZ, RI, 180, 0, 32)
    K.prof("arch", horse, 0.008, y=0.031, mat="ceramic", bevel=0.002, mirror=True)
    K.prof("arch_scale", arc(ACX, ACZ, RO - 0.002, 4, 176, 28) + arc(ACX, ACZ, RO - 0.007, 176, 4, 28), 0.0012, y=0.0356, mat="gold", bevel=0.0, mirror=True)
    comb = arc(ACX, ACZ, RI + 0.003, 8, 172, 24) + [(ACX + (RI - (0.006 if k % 2 else 0.003)) * math.cos(math.radians(172 - 164 * k / 24)),
                                                     ACZ + (RI - (0.006 if k % 2 else 0.003)) * math.sin(math.radians(172 - 164 * k / 24))) for k in range(25)]
    K.prof("arch_ticks", comb, 0.004, y=0.031, mat="glow_c", bevel=0.0, mirror=True)
    for i, x in enumerate((ACX - (RO + RI) / 2, ACX + (RO + RI) / 2)):
        K.prof(f"arch_foot{i}", [(x - 0.014, 0.127), (x + 0.014, 0.127), (x + 0.010, 0.136), (x - 0.010, 0.136)], 0.072, mat="gunmetal", bevel=0.002)
        K.cyl_y(f"knuckle{i}", x, 0.134, 0.0065, 0.078, mat="gold", bevel=0.0, n=20)
    K.prof("finial", [(ACX - 0.016, ACZ + RO - 0.004), (ACX + 0.016, ACZ + RO - 0.004), (ACX + 0.008, ACZ + RO + 0.010), (ACX - 0.008, ACZ + RO + 0.010)],
           0.074, mat="gold", bevel=0.002)

    # ---- HUD projector slung under the arch apex (telescope), trunnion, and the HUD planes (hero element)
    PZ = ACZ + RI - 0.022
    K.lathe("projector", [(0.040, 0.009), (0.050, 0.016), (0.120, 0.016), (0.134, 0.020), (0.160, 0.020), (0.166, 0.013)], z=PZ, mat="ceramic", bevel=0.002)
    K.array_x(lambda i, x: K.ring(f"proj_band{i}", x, 0.0175, 0.015, 0.003, z=PZ, mat="gold"), 0.062, 0.016, 4)
    K.ring("proj_lens", 0.166, 0.016, 0.009, 0.004, z=PZ, mat="gold")
    K.tube("proj_glow", 0.165, 0.170, 0.009, z=PZ, mat="glow_c", segs=24)
    K.cyl_y("trunnion", ACX, PZ, 0.0055, 0.070, mat="gold", bevel=0.0, n=16)
    K.box("hanger", ACX - 0.006, ACX + 0.006, PZ + 0.012, ACZ + RO - 0.002, 0.012, mat="gunmetal", bevel=0.001)
    K.holo("hud", 0.262, 0.240, 0.150, 0.096)
    K.holo("hud_back", 0.246, 0.244, 0.090, 0.050)
    K.holo("hud_strip", 0.262, 0.180, 0.110, 0.012)
    for zz in (0.2875, 0.1925):
        K.box(f"hud_brk{zz:.3f}", 0.2614, 0.2626, zz - 0.0008, zz + 0.0008, 0.026, y=0.062, mat="glow_c", bevel=0.0, mirror=True)

    # ---- grip, guard, trigger
    K.prof("grip", [(-0.046, 0.032), (0.012, 0.032), (0.002, -0.030), (0.004, -0.060), (-0.008, -0.096), (-0.062, -0.096),
                    (-0.070, -0.070), (-0.060, -0.030)], 0.032, mat="polymer", bevel=0.008, seg=3)
    K.box("grip_cap", -0.066, -0.004, -0.103, -0.096, 0.034, mat="gold", bevel=0.002)
    K.prof("guard", [(0.012, 0.030), (0.106, 0.030), (0.106, 0.022), (0.096, -0.034), (0.020, -0.044), (0.018, -0.036),
                     (0.088, -0.028), (0.098, 0.022), (0.012, 0.022)], 0.008, mat="titanium", bevel=0.0015)
    K.prof("trigger", [(0.040, 0.022), (0.050, 0.022), (0.046, -0.008), (0.038, -0.016), (0.034, -0.012), (0.040, -0.004)], 0.006, mat="titanium", bevel=0.001)

    # ---- AX-K01 magazine prop (5 pips)
    K.prof("mag", [(0.122, 0.030), (0.170, 0.030), (0.180, -0.070), (0.132, -0.070)], 0.028, mat="ceramic", bevel=0.004)
    K.box("mag_base", 0.126, 0.186, -0.078, -0.070, 0.031, mat="gold", bevel=0.002)
    K.box("mag_window", 0.140, 0.162, -0.064, 0.016, 0.0292, mat="titanium", bevel=0.001)
    for i in range(5):
        K.box(f"mag_pip{i}", 0.144 + i * 0.0010, 0.158 + i * 0.0010, -0.058 + i * 0.015, -0.050 + i * 0.015, 0.0300, mat="glow_a", bevel=0.0)

    # ---- drafting-compass skeleton stock: two enamel legs from a gold hinge, gold quadrant, butt pad
    HX, HZ = -0.110, 0.080
    K.prof("leg_hi", [(HX, HZ + 0.010), (-0.352, 0.142), (-0.352, 0.120), (HX, HZ - 0.006)], 0.022, mat="ceramic", bevel=0.004)
    K.prof("leg_lo", [(HX, HZ + 0.006), (-0.352, -0.008), (-0.352, -0.030), (HX, HZ - 0.012)], 0.018, mat="ceramic_g", bevel=0.004)
    K.cyl_y("hinge", HX, HZ, 0.024, 0.040, mat="gold", bevel=0.0015, n=32)
    K.cyl_y("hinge_cap", HX, HZ, 0.013, 0.046, mat="ceramic", bevel=0.001, n=24)
    qa = arc(HX, HZ, 0.205, 166, 203, 12) + arc(HX, HZ, 0.196, 203, 166, 12)
    K.prof("quadrant", qa, 0.006, mat="gold", bevel=0.001)
    K.prof("quadrant_ticks", arc(HX, HZ, 0.198, 168, 201, 8) + arc(HX, HZ, 0.194, 201, 168, 8), 0.0072, mat="glow_c", bevel=0.0)
    K.prof("butt", [(-0.350, 0.150), (-0.364, 0.148), (-0.376, 0.050), (-0.366, -0.036), (-0.350, -0.036)], 0.040, mat="polymer", bevel=0.006, seg=3)
    K.prof("cheek_rest", [(-0.300, 0.127), (-0.180, 0.101), (-0.180, 0.112), (-0.300, 0.138)], 0.028, mat="carbon", bevel=0.003)

    # ---- slim ruled barrel: titanium tube, white rule with 11 gold ticks and light minor ticks, 5 spectacle rings, muzzle
    K.tube("barrel", 0.330, 0.920, 0.010, z=AX, mat="titanium")
    K.box("rule", 0.336, 0.884, AX + 0.010, AX + 0.024, 0.026, mat="ceramic", bevel=0.003)
    K.array_x(lambda i, x: K.box(f"tick{i}", x, x + 0.0025, AX + 0.015, AX + 0.0245, 0.0268, mat="gold", bevel=0.0), 0.350, 0.052, 11)
    K.array_x(lambda i, x: K.box(f"mtick{i}", x, x + 0.0012, AX + 0.019, AX + 0.0243, 0.0264, mat="glow_c", bevel=0.0), 0.376, 0.052, 10)
    K.array_x(lambda i, x: K.ring(f"spec{i}", x, 0.017, 0.0098, 0.005, z=AX, mat="gold", bevel=0.0008), 0.400, 0.110, 5)
    K.lathe("muzzle", [(0.905, 0.012), (0.915, 0.020), (0.950, 0.020), (0.965, 0.013)], z=AX, mat="ceramic", bevel=0.003)
    K.ring("muzzle_au", 0.965, 0.014, 0.006, 0.003, z=AX, mat="gold")
    K.tube("muzzle_glow", 0.963, 0.968, 0.006, z=AX, mat="glow_c", segs=16)
    K.box("plumb_line", 0.7990, 0.8010, AX - 0.048, AX - 0.009, 0.0016, mat="gold", bevel=0.0)
    K.prof("plumb_bob", [(0.800, AX - 0.044), (0.809, AX - 0.054), (0.800, AX - 0.072), (0.791, AX - 0.054)], 0.012, mat="gold", bevel=0.001)
    for i, (x, z) in enumerate(((-0.080, 0.050), (0.165, 0.045), (0.165, 0.105), (0.310, 0.075))):
        K.cyl_y(f"bolt{i}", x, z, 0.0035, 0.054, mat="steel", bevel=0.0, n=12)
    bpy.context.view_layer.update()
