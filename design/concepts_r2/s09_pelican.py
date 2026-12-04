# -*- coding: utf-8 -*-
"""S09 PELICAN — round 2 (STREAMLINE). Drop tank.

A very slim, dead-straight upper body (spine at the rear, two open rails at the front, about 44 mm tall)
carries a large white teardrop pod slung under its middle on two raked pylons, like an aircraft drop tank.
The pod's front third is glass; gold turbine discs sit inside it. Daylight runs between the pod and the body.
Decorative, non-functional prop: the discs, the rails and the bridges are ornaments.
"""
import math
from axiom_kit import Spine

META = {
    "id": "S09",
    "name": "PELICAN",
    "tagline_ja": "細くまっすぐな本体の下に、飛行機の増槽のような白い涙滴形のポッドを斜めの柱二本で吊り下げ、その先端のガラス越しに金色のタービン円盤が見える形です",
    "tagline_en": "A slim straight body with a white drop-tank pod slung underneath on two raked pylons; gold turbine discs glow behind the pod's glass nose",
    "silhouette": "one thin straight line from butt to muzzle with a big teardrop pod hanging under its middle, daylight between pod and body, open thumbhole stock",
    "signature": ["white teardrop pod under the body with a see-through gap above it", "glass pod nose over three gold turbine discs",
                  "dead-straight slim top line splitting into two open rails with five raked bridges"],
    "transform": "the pod's three white petals slide back along their 30-degree seams, the turbine discs spin up; the pylons lower the pod 15 mm",
    "vfx": "cyan flow lines along the body and the pod's waterline; the discs glow from cyan to white at the charge; the rail gap goes white-hot at the flash",
    "real_cues": ["under-slung faired modules", "aircraft drop tanks on raked pylons", "thumbhole precision-rifle stocks"],
    "designer": "Claude Opus (Industrial Design)",
}

S = 0.60      # 30-degree rake
PZ = -0.026   # pod axis


def build(K):
    # ------------------------------------------------------------------ slim straight spine (rear body)
    sp = Spine([
        (-0.385, 0.050, 0.024, 0.030, 0.016, 3.0, 3.0),
        (-0.300, 0.051, 0.023, 0.026, 0.018, 3.0, 3.0),
        (-0.120, 0.052, 0.022, 0.024, 0.021, 3.0, 3.0),
        (0.020, 0.052, 0.022, 0.024, 0.023, 3.0, 3.0),
        (0.200, 0.052, 0.022, 0.022, 0.021, 3.2, 3.2),
        (0.330, 0.052, 0.022, 0.021, 0.017, 3.4, 3.4),
        (0.392, 0.052, 0.021, 0.020, 0.014, 3.6, 3.6),
    ])
    K.skin("spine", sp, "titanium", skew1=S)
    # white shell on the spine: stock panel + roof panel, raked seams
    K.skin("shell_stock", sp, "ceramic", x0=-0.382, x1=-0.060, a0=-115, a1=115, off=0.0004, thick=0.0026, skew1=S)
    K.skin("shell_roof", sp, "ceramic", x0=-0.052, x1=0.330, a0=-80, a1=80, off=0.0004, thick=0.0026, skew0=S, skew1=S)
    K.skin("cheek_pad", sp, "carbon", x0=-0.300, x1=-0.140, a0=-28, a1=28, off=0.0032, thick=0.0026, skew0=S, skew1=-S)
    K.skin("flow_spine", sp, "glow_c", x0=-0.300, x1=0.360, a0=108, a1=111, off=0.0006, thick=0.0006, mirror=True)
    K.skin("display_frame", sp, "titanium", x0=-0.236, x1=-0.150, a0=62, a1=104, off=0.0028, thick=0.0004, skew0=S, skew1=S, mirror=True)
    K.skin("display", sp, "glow_c", x0=-0.231, x1=-0.155, a0=66, a1=100, off=0.0034, skew0=S, skew1=S, mirror=True)
    K.skin("nameplate", sp, "gold", x0=0.240, x1=0.300, a0=88, a1=96, off=0.0032, mirror=True)
    K.skin("keel", sp, "gunmetal", x0=-0.040, x1=0.380, a0=150, a1=210, off=0.0004, thick=0.0018)

    # ------------------------------------------------------------------ twin open rails (front half), five raked bridges
    ru = Spine([(0.340, 0.0675, 0.0060, 0.0060, 0.0100, 4.0, 4.0), (0.650, 0.0675, 0.0060, 0.0060, 0.0095, 4.0, 4.0),
                (0.958, 0.0670, 0.0055, 0.0055, 0.0080, 4.0, 4.0)])
    rl = Spine([(0.340, 0.0365, 0.0055, 0.0055, 0.0090, 4.0, 4.0), (0.650, 0.0368, 0.0052, 0.0052, 0.0085, 4.0, 4.0),
                (0.905, 0.0375, 0.0050, 0.0050, 0.0075, 4.0, 4.0)])
    K.skin("rail_upper", ru, "titanium", skew1=2.0)
    K.skin("rail_lower", rl, "titanium", skew1=2.0)
    K.skin("cond_u", ru, "gold", x0=0.400, x1=0.930, a0=150, a1=210, off=0.0002, thick=0.0010)
    K.skin("cond_l", rl, "gold", x0=0.400, x1=0.880, a0=-30, a1=30, off=0.0002, thick=0.0010)
    K.skin("rail_line_u", ru, "glow_c", x0=0.400, x1=0.930, a0=84, a1=96, off=0.0005, mirror=True)
    K.skin("rail_fairing", ru, "ceramic", x0=0.560, x1=0.900, a0=-70, a1=70, off=0.0004, thick=0.0022, skew0=-S, skew1=-S)

    def bridge(i, x):
        K.prof(f"bridge{i}", [(x, 0.0410), (x + 0.012, 0.0410), (x + 0.0235, 0.0625), (x + 0.0115, 0.0625)], 0.011,
               mat="silver" if i % 2 == 0 else "steel", bevel=0.0012)
        K.cyl_y(f"bridge{i}_pin", x + 0.012, 0.0518, 0.0026, 0.015, mat="gold", bevel=0.0, n=12)
    K.array_x(bridge, 0.470, 0.090, 5)
    K.sphere("emitter_core", 0.405, 0.052, 0.0050, mat="glow_w")
    K.lathe("emitter", [(0.384, 0.0100), (0.400, 0.0075), (0.412, 0.0030)], z=0.052, mat="gold", segs=28)
    K.prof("tip_u", [(0.934, 0.0610), (0.944, 0.0610), (0.960, 0.0738), (0.950, 0.0738)], 0.0175, mat="gold", bevel=0.0008)
    K.prof("tip_l", [(0.884, 0.0310), (0.893, 0.0310), (0.907, 0.0430), (0.898, 0.0430)], 0.0160, mat="gold", bevel=0.0008)

    # ------------------------------------------------------------------ the drop-tank pod
    pod = Spine([
        (0.215, PZ + 0.002, 0.002, 0.002, 0.002, 2.4, 2.4),
        (0.300, PZ + 0.001, 0.024, 0.024, 0.022, 2.4, 2.4),
        (0.400, PZ, 0.034, 0.034, 0.031, 2.2, 2.2),
        (0.490, PZ, 0.036, 0.036, 0.033, 2.2, 2.2),
        (0.590, PZ, 0.030, 0.030, 0.028, 2.2, 2.2),
        (0.645, PZ, 0.017, 0.017, 0.016, 2.2, 2.2),
        (0.668, PZ, 0.001, 0.001, 0.001, 2.2, 2.2),
    ])
    GX = 0.515                                     # glass starts here: front third of the pod
    K.skin("pod_body", pod, "titanium", x1=GX)
    K.skin("pod_glass", pod, "glass", x0=GX, bevel=0.0)
    K.skin("pod_glass_ring", pod, "gold", x0=GX - 0.003, x1=GX + 0.002, a0=0, a1=359.9, off=0.0004, thick=0.0012)
    # movable armour: three white petals with raked seams + grey belly keel
    for i, (xa, xb) in enumerate(((0.232, 0.331), (0.336, 0.420), (0.425, 0.506))):
        K.skin(f"petal{i}", pod, "ceramic", x0=xa, x1=xb, a0=-128, a1=128, off=0.0004, thick=0.0028, skew0=S, skew1=S)
    K.skin("pod_keel", pod, "ceramic_g", x0=0.250, x1=0.500, a0=134, a1=226, off=0.0004, thick=0.0022, skew0=-S, skew1=-S)
    K.skin("pod_line", pod, "glow_c", x0=0.240, x1=0.506, a0=129.5, a1=132, off=0.0008, thick=0.0006, mirror=True)
    # turbine discs behind the glass (ornament)
    K.tube("disc_core", GX - 0.004, 0.610, 0.0105, z=PZ, mat="glow_c", segs=24)
    K.lathe("spinner", [(0.600, 0.0090), (0.622, 0.0062), (0.640, 0.0)], z=PZ, mat="silver", segs=28)
    for i, (x, r) in enumerate(((0.528, 0.0300), (0.556, 0.0285), (0.584, 0.0245))):
        K.ring(f"disc{i}", x, r, 0.0125, 0.0035, z=PZ, mat="gold", bevel=0.0008, segs=40)
    for d, (x, r) in enumerate(((0.535, 0.0285), (0.577, 0.0240))):
        for k in range(7):
            a = math.radians(360.0 * k / 7 + d * 25.0)
            a2 = a + math.radians(28.0)
            K.rod(f"blade{d}_{k}", (x - 0.004, 0.0115 * math.cos(a), PZ + 0.0115 * math.sin(a)),
                  (x + 0.004, r * 0.92 * math.cos(a2), PZ + r * 0.92 * math.sin(a2)), 0.0016,
                  mat="silver" if d == 0 else "steel", n=8)

    # two raked pylons (lean forward 30 degrees), daylight between pod and body
    for i, xb in enumerate((0.300, 0.425)):
        zb = pod.top(xb) - 0.004
        xt = xb + 0.014
        upper = sp if xt < 0.37 else rl
        zt = upper.belly(xt) + 0.004
        py = Spine([(xb, zb, 0.013, 0.013, 0.0055, 3.0, 3.0), (xb + 0.007, (zb + zt) * 0.5, 0.010, 0.010, 0.0045, 3.0, 3.0),
                    (xt, zt, 0.012, 0.012, 0.0055, 3.0, 3.0)])
        K.skin(f"pylon{i}", py, "titanium")
        K.skin(f"saddle{i}", pod, "gunmetal", x0=xb - 0.020, x1=xb + 0.024, a0=-24, a1=24, off=0.0030, thick=0.0020, skew0=S, skew1=S)
        K.skin(f"pylon{i}_cond", py, "gold", u0=0.12, u1=0.88, a0=80, a1=100, off=0.0003, mirror=True)

    # ------------------------------------------------------------------ grip, guard, trigger
    grip = Spine([(-0.012, 0.034, 0.018, 0.020, 0.0150, 3.2, 3.2), (-0.026, -0.012, 0.016, 0.019, 0.0155, 3.2, 3.2),
                  (-0.044, -0.062, 0.016, 0.020, 0.0160, 3.2, 3.2), (-0.054, -0.092, 0.015, 0.019, 0.0150, 3.2, 3.2)])
    K.skin("grip", grip, "polymer")
    K.skin("grip_cap", grip, "gold", u0=0.93, u1=1.0, off=0.0008, thick=0.0010, a0=0, a1=359.9)
    K.prof("guard", [(0.006, 0.032), (0.104, 0.032), (0.100, -0.020), (0.086, -0.036), (0.014, -0.040),
                     (0.012, -0.033), (0.080, -0.029), (0.092, -0.017), (0.095, 0.025), (0.006, 0.025)], 0.009, mat="titanium", bevel=0.002)
    K.prof("trigger", [(0.038, 0.025), (0.048, 0.025), (0.044, -0.006), (0.036, -0.014), (0.032, -0.010), (0.038, -0.002)], 0.006, mat="gold", bevel=0.001)

    # AX-K01 magazine prop (5 light pips)
    mag = Spine([(0.138, 0.034, 0.024, 0.024, 0.0120, 4.5, 4.5), (0.148, -0.064, 0.023, 0.023, 0.0120, 4.5, 4.5)])
    K.skin("mag", mag, "gunmetal")
    K.skin("mag_base", mag, "gold", u0=0.92, u1=1.0, a0=0, a1=359.9, off=0.0008, thick=0.0012)
    for i in range(5):
        K.box(f"mag_pip{i}", 0.139 + i * 0.0018, 0.148 + i * 0.0018, -0.050 + i * 0.015, -0.041 + i * 0.015, 0.0012, y=0.0123,
              mat="glow_a", bevel=0.0, mirror=True)

    # ------------------------------------------------------------------ open thumbhole stock: comb = spine, lower strut, butt
    strut = Spine([(-0.066, -0.026, 0.008, 0.008, 0.010, 3.0, 3.0), (-0.200, -0.024, 0.009, 0.009, 0.011, 3.0, 3.0),
                   (-0.362, -0.016, 0.012, 0.012, 0.013, 3.0, 3.0)])
    K.skin("stock_strut", strut, "titanium")
    K.skin("strut_shell", strut, "ceramic", u0=0.18, u1=0.92, a0=-100, a1=100, off=0.0004, thick=0.0022, skew0=S, skew1=S)
    K.prof("grip_web", [(-0.046, 0.032), (-0.020, 0.032), (-0.046, -0.030), (-0.072, -0.030)], 0.016, mat="titanium", bevel=0.003)
    K.prof("butt", [(-0.360, 0.078), (-0.386, 0.072), (-0.392, -0.024), (-0.380, -0.038), (-0.360, -0.034)], 0.036,
           mat="polymer", bevel=0.007, seg=3)
    K.rod("stock_stay", (-0.330, 0.0, 0.024), (-0.250, 0.0, -0.014), 0.0028, mat="gold")

    # ------------------------------------------------------------------ HUD: flush emitter on the top line, plane above
    hb = Spine([(0.040, 0.0735, 0.001, 0.001, 0.003), (0.070, 0.0775, 0.004, 0.003, 0.008, 3.0, 3.0),
                (0.120, 0.0775, 0.004, 0.003, 0.007, 3.0, 3.0), (0.150, 0.0735, 0.001, 0.001, 0.002)])
    K.skin("hud_emitter", hb, "gunmetal")
    K.skin("hud_lens", hb, "gold", u0=0.25, u1=0.80, a0=-20, a1=20, off=0.0003)
    K.rod("hud_arm", (0.135, 0.0, 0.077), (0.168, 0.0, 0.090), 0.0017, mat="titanium")
    K.holo("hud", 0.170, 0.108, 0.064, 0.038)
