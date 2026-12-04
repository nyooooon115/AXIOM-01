# -*- coding: utf-8 -*-
"""AXIOM-01 concept kit — profile-layer blockout builder (headless Blender 5.3, also used on Colab).

A concept is drawn the way an industrial designer draws a side elevation:
every part is a closed outline in the side view (X = front/muzzle, Z = up, metres)
that is given a width in Y, a bevel and a CMF material. Round parts are revolved
around an axis parallel to X. The same data gives the 3D blockout, the silhouette
and the material split, so 12 concepts stay comparable.

Kit v2 (2026-12-04, user direction "streamlined, long and low"): Spine + Kit.skin / Kit.hull build
flowing lofted bodies, panels and lines that follow the body surface; prof() takes holes;
rod / sphere / ring_y / place cover round and canted parts.

Kit v3 (2026-12-05, round 3 "NOIR": dark, sharp, long and low): matte black / dark grey paints and a white
marking paint (cerakote, graphite, label), Kit.text() for small brand labels (AXIOM's own wording only),
and a lighter Workbench preview background so dark models stay readable.

Coordinates (MASTER_SPEC): +X muzzle, +Z up, +Y left, origin at the grip root.
This file only builds decorative shapes for a non-functional prop.
"""
import bpy
import bmesh
import math
from mathutils import Vector, Matrix
from mathutils.geometry import tessellate_polygon

# ----------------------------------------------------------------------------- CMF
# key: (base colour linear RGB, metallic, roughness, extras)
CMF = {
    "ceramic":   ((0.86, 0.87, 0.88), 0.0, 0.22, {"coat": 0.6, "coat_rough": 0.06}),   # white ceramic shell
    "ceramic_g": ((0.50, 0.52, 0.55), 0.0, 0.30, {"coat": 0.3, "coat_rough": 0.10}),   # grey ceramic (secondary shell)
    "titanium":  ((0.030, 0.031, 0.035), 1.0, 0.38, {}),                               # black titanium chassis
    "gunmetal":  ((0.11, 0.115, 0.125), 1.0, 0.33, {}),                                # dark machined metal
    "gold":      ((1.00, 0.58, 0.16), 1.0, 0.20, {}),                                  # gold conductors / accents
    "steel":     ((0.60, 0.61, 0.63), 1.0, 0.30, {"aniso": 0.6}),                      # brushed metal
    "silver":    ((0.88, 0.89, 0.91), 1.0, 0.12, {}),                                  # polished silver metal
    "carbon":    ((0.014, 0.014, 0.016), 0.0, 0.34, {"coat": 1.0, "coat_rough": 0.05}),  # carbon fibre
    "polymer":   ((0.020, 0.020, 0.022), 0.0, 0.62, {}),                               # grip / pad
    "cerakote":  ((0.040, 0.042, 0.046), 0.0, 0.50, {}),                               # matte black ceramic paint (round 3 shell)
    "graphite":  ((0.095, 0.100, 0.108), 0.0, 0.42, {}),                               # dark grey paint (secondary shell)
    "label":     ((0.80, 0.81, 0.82), 0.0, 0.45, {}),                                  # white marking paint (labels, thin lines)
    "glass":     ((0.80, 0.92, 1.00), 0.0, 0.02, {"transmission": 1.0, "ior": 1.45}),  # viewing window
    "glow_c":    ((0.0, 0.0, 0.0), 0.0, 0.5, {"emit": (0.05, 0.55, 1.00), "emit_s": 4.5}),   # cyan line (kept below clipping so it stays cyan)
    "glow_a":    ((0.0, 0.0, 0.0), 0.0, 0.5, {"emit": (1.00, 0.36, 0.04), "emit_s": 5.0}),   # amber line
    "glow_w":    ((0.0, 0.0, 0.0), 0.0, 0.5, {"emit": (1.00, 0.95, 0.88), "emit_s": 9.0}),   # white-hot
    "glow_r":    ((0.0, 0.0, 0.0), 0.0, 0.5, {"emit": (1.00, 0.10, 0.02), "emit_s": 9.0}),   # red-hot
    "holo":      ((0.0, 0.0, 0.0), 0.0, 0.5, {"emit": (0.20, 0.85, 1.00), "emit_s": 5.0, "alpha": 0.42}),  # hologram plane
}
VIEW_COL = {  # viewport colours for the fast Workbench preview
    "glass": (0.55, 0.75, 0.9, 0.35), "glow_c": (0.2, 0.8, 1.0, 1), "glow_a": (1.0, 0.5, 0.1, 1),
    "glow_w": (1.0, 0.96, 0.9, 1), "glow_r": (1.0, 0.15, 0.05, 1), "holo": (0.3, 0.9, 1.0, 0.4),
}


EXPOSURE = 0.0   # Cycles exposure (EV) for draft / final renders; build_concepts.py --exposure sets it


def R(x0, x1, z0, z1):
    """Rectangle outline in the side view."""
    return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]


def arc(cx, cz, r, a0, a1, n=8):
    """Points on an arc (degrees, counter-clockwise from +X) — for rounded outlines."""
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def ngon(cx, cz, r, n=6, rot=0.0):
    return [(cx + r * math.cos(math.radians(rot + 360.0 * i / n)),
             cz + r * math.sin(math.radians(rot + 360.0 * i / n))) for i in range(n)]


def _pchip(xs, ys):
    """Monotone cubic interpolant (no overshoot between stations)."""
    n = len(xs)
    if n == 1:
        return lambda x: ys[0]
    h = [xs[i + 1] - xs[i] for i in range(n - 1)]
    d = [(ys[i + 1] - ys[i]) / h[i] if h[i] > 1e-12 else 0.0 for i in range(n - 1)]
    m = [0.0] * n
    m[0], m[-1] = d[0], d[-1]
    for i in range(1, n - 1):
        if d[i - 1] * d[i] > 0.0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])

    def f(x):
        if x <= xs[0]:
            return ys[0]
        if x >= xs[-1]:
            return ys[-1]
        lo, hi = 0, n - 1
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if xs[mid] <= x:
                lo = mid
            else:
                hi = mid
        t = (x - xs[lo]) / h[lo]
        t2, t3 = t * t, t * t * t
        return ((2 * t3 - 3 * t2 + 1) * ys[lo] + (t3 - 2 * t2 + t) * h[lo] * m[lo]
                + (-2 * t3 + 3 * t2) * ys[lo + 1] + (t3 - t2) * h[lo] * m[lo + 1])
    return f


class Spine:
    """A streamlined body: a centre line in the side view with a soft cross-section at every station.

    stations: [(x, z, up, dn, hw), ...] or [(x, z, up, dn, hw, p_up, p_dn), ...], ordered along the body.
      x, z     centre of the section in the side view (metres)
      up, dn   half-heights on the two sides of the centre line, measured perpendicular to it.
               For a body that runs rear -> front, `up` is towards +Z and `dn` towards -Z.
               For a body that runs downwards (a grip), `up` is towards +X (its front face).
      hw       half-width in Y
      p_up/dn  roundness of the upper / lower half: 2 = ellipse, 2.6 = soft (default), 4-5 = soft box, 8+ = box
    Values between stations are interpolated smoothly, so 5-9 stations already give a flowing form.
    A section that shrinks to ~0 at the first / last station closes the body with a rounded or pointed end.
    """

    def __init__(self, stations, p=2.6):
        st = []
        for q in stations:
            q = tuple(float(v) for v in q)
            if len(q) == 5:
                q = q + (p, p)
            elif len(q) == 6:
                q = q + (q[5],)
            st.append(q)
        self.st = st
        acc = [0.0]
        for a_, b_ in zip(st, st[1:]):
            acc.append(acc[-1] + max(1e-6, math.hypot(b_[0] - a_[0], b_[1] - a_[1])))
        self.s = acc
        self.len = acc[-1]
        self._f = [_pchip(acc, [q[k] for q in st]) for k in range(7)]

    def u_at_x(self, x):
        """Parameter 0..1 where the centre line reaches X = x (for bodies that run along X)."""
        f = self._f[0]
        inc = f(self.len) >= f(0.0)
        lo, hi = 0.0, 1.0
        for _ in range(40):
            mid = 0.5 * (lo + hi)
            if (f(mid * self.len) < x) == inc:
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)

    def frame(self, u):
        s_ = min(max(u, 0.0), 1.0) * self.len
        v = [f(s_) for f in self._f]
        e = self.len * 2e-3
        s0, s1 = max(0.0, s_ - e), min(self.len, s_ + e)
        tx, tz = self._f[0](s1) - self._f[0](s0), self._f[1](s1) - self._f[1](s0)
        L = math.hypot(tx, tz) or 1.0
        tx, tz = tx / L, tz / L
        return v, (tx, tz), (-tz, tx)

    @staticmethod
    def _loc(v, ang):
        _, _, up, dn, hw, pu, pd = v
        a_ = math.radians(ang)
        c, s_ = math.cos(a_), math.sin(a_)
        p = max(1.2, pu if c >= 0 else pd)
        h = up if c >= 0 else dn
        zl = h * (abs(c) ** (2.0 / p)) * (1.0 if c >= 0 else -1.0)
        yl = -hw * (abs(s_) ** (2.0 / p)) * (1.0 if s_ >= 0 else -1.0)
        return yl, zl

    def local(self, u, ang):
        """(y, height above the centre line) of the surface at parameter u and angle ang."""
        v, _, _ = self.frame(u)
        return self._loc(v, ang)

    def point(self, u, ang, off=0.0):
        """Surface point. ang in degrees: 0 = top ridge, 90 = the -Y side (the camera side),
        180 = belly, 270 = the +Y side. off > 0 pushes the point outwards (metres)."""
        v, T, N = self.frame(u)
        yl, zl = self._loc(v, ang)
        if off:
            y1, z1 = self._loc(v, ang - 1.0)
            y2, z2 = self._loc(v, ang + 1.0)
            ny, nz = (z2 - z1), -(y2 - y1)
            if ny * yl + nz * zl < 0.0:
                ny, nz = -ny, -nz
            L = math.hypot(ny, nz)
            if L > 1e-12:
                yl += off * ny / L
                zl += off * nz / L
        return (v[0] + N[0] * zl, yl, v[1] + N[1] * zl)

    def top(self, x):
        """Z of the top ridge at X = x (handy for placing parts on the body)."""
        return self.point(self.u_at_x(x), 0.0)[2]

    def belly(self, x):
        return self.point(self.u_at_x(x), 180.0)[2]

    def half_width(self, x):
        return abs(self.point(self.u_at_x(x), 90.0)[1])


class Kit:
    """Builder handed to each concept's build(K)."""

    def __init__(self, concept_id):
        self.id = concept_id
        self.col = bpy.data.collections.new(concept_id)
        bpy.context.scene.collection.children.link(self.col)
        self._mats = {}
        self.parts = []

    # ------------------------------------------------------------------ materials
    def mat(self, key):
        if key in self._mats:
            return self._mats[key]
        if key not in CMF:
            raise KeyError(f"unknown CMF key '{key}'. Use one of: {', '.join(CMF)}")
        col, metal, rough, ex = CMF[key]
        m = bpy.data.materials.new("AX_" + key)
        m.use_nodes = True
        b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        b.inputs["Base Color"].default_value = (*col, 1.0)
        b.inputs["Metallic"].default_value = metal
        b.inputs["Roughness"].default_value = rough
        if "coat" in ex:
            b.inputs["Coat Weight"].default_value = ex["coat"]
            b.inputs["Coat Roughness"].default_value = ex["coat_rough"]
        if "aniso" in ex:
            b.inputs["Anisotropic"].default_value = ex["aniso"]
        if "transmission" in ex:
            b.inputs["Transmission Weight"].default_value = ex["transmission"]
            b.inputs["IOR"].default_value = ex["ior"]
        if "emit" in ex:
            b.inputs["Emission Color"].default_value = (*ex["emit"], 1.0)
            b.inputs["Emission Strength"].default_value = ex["emit_s"]
        if "alpha" in ex:
            b.inputs["Alpha"].default_value = ex["alpha"]
        vc = VIEW_COL.get(key, (*[min(1.0, c ** 0.45) for c in col], 1.0))
        m.diffuse_color = vc
        m.metallic = metal
        m.roughness = rough
        self._mats[key] = m
        return m

    # ------------------------------------------------------------------ internals
    def _finish(self, name, bm, mat, bevel, seg):
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
        bm.free()
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
        me.materials.append(self.mat(mat))
        ob = bpy.data.objects.new(f"{self.id}_{name}", me)
        self.col.objects.link(ob)
        if bevel and bevel > 0.0:
            b = ob.modifiers.new("Bevel", "BEVEL")
            b.width = bevel
            b.segments = seg
            b.limit_method = "ANGLE"
            b.angle_limit = math.radians(30.0)
            w = ob.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
            w.keep_sharp = True
            w.weight = 60
        else:
            me.set_sharp_from_angle(angle=math.radians(35.0))
        ob["cmf"] = mat
        self.parts.append(ob)
        return ob

    def _prof_bm(self, pts, w, y, taper, holes=None):
        bm = bmesh.new()
        xs = [p[0] for p in pts]
        x0, x1 = min(xs), max(xs)

        def half(x):
            if not taper or x1 - x0 < 1e-9:
                return w * 0.5
            t = (x - x0) / (x1 - x0)
            return 0.5 * (taper[0] + (taper[1] - taper[0]) * t)

        if not holes:
            a = [bm.verts.new((px, y - half(px), pz)) for px, pz in pts]
            b = [bm.verts.new((px, y + half(px), pz)) for px, pz in pts]
            n = len(pts)
            bm.faces.new(a)
            bm.faces.new(list(reversed(b)))
            for i in range(n):
                j = (i + 1) % n
                bm.faces.new((a[i], b[i], b[j], a[j]))
            return bm
        # outline with holes: triangulated caps + a wall for every loop
        loops = [list(pts)] + [list(h) for h in holes]
        flat = [q for lp in loops for q in lp]
        a = [bm.verts.new((px, y - half(px), pz)) for px, pz in flat]
        b = [bm.verts.new((px, y + half(px), pz)) for px, pz in flat]
        tris = tessellate_polygon([[Vector((px, pz, 0.0)) for px, pz in lp] for lp in loops])
        for t in tris:
            try:
                bm.faces.new((a[t[0]], a[t[1]], a[t[2]]))
                bm.faces.new((b[t[2]], b[t[1]], b[t[0]]))
            except ValueError:
                pass
        base = 0
        for lp in loops:
            n = len(lp)
            for i in range(n):
                j = (i + 1) % n
                bm.faces.new((a[base + i], b[base + i], b[base + j], a[base + j]))
            base += n
        return bm

    # ------------------------------------------------------------------ primitives
    def prof(self, name, pts, w, y=0.0, mat="titanium", bevel=0.003, seg=2, mirror=False, taper=None, holes=None):
        """Side-view outline `pts` [(x, z), ...] extruded to width `w` centred at `y`.
        taper=(w_rear, w_front) narrows the part in the top view. mirror=True also builds it at -y.
        holes=[[(x, z), ...], ...] cuts openings through the part (thumbhole, lightening slots, window frames)."""
        ob = self._finish(name, self._prof_bm(pts, w, y, taper, holes), mat, bevel, seg)
        if mirror and abs(y) > 1e-9:
            self._finish(name + "_R", self._prof_bm(pts, w, -y, taper, holes), mat, bevel, seg)
        return ob

    def box(self, name, x0, x1, z0, z1, w, y=0.0, **kw):
        return self.prof(name, R(x0, x1, z0, z1), w, y, **kw)

    def revolve(self, name, section, z=0.0, y=0.0, mat="titanium", segs=48, bevel=0.0, seg=2,
                closed=True, mirror=False, a0=0.0, a1=360.0):
        """Revolve a section [(x, r), ...] around the axis parallel to X through (y, z).
        closed=True joins last->first (ring / hollow tube). r = 0 becomes a pole. a0..a1 gives a partial sweep."""
        def build(yc):
            bm = bmesh.new()
            full = abs((a1 - a0) - 360.0) < 1e-6
            n = segs if full else segs + 1
            rings = []
            for (x, r) in section:
                if r < 1e-7:
                    rings.append([bm.verts.new((x, yc, z))])
                else:
                    ring = []
                    for k in range(n):
                        ang = math.radians(a0 + (a1 - a0) * k / segs)
                        ring.append(bm.verts.new((x, yc + r * math.cos(ang), z + r * math.sin(ang))))
                    rings.append(ring)
            m = len(rings)
            last = m if closed else m - 1
            for i in range(last):
                A, B = rings[i], rings[(i + 1) % m]
                kmax = n if full else n - 1
                for k in range(kmax):
                    k2 = (k + 1) % n
                    if len(A) > 1 and len(B) > 1:
                        bm.faces.new((A[k], A[k2], B[k2], B[k]))
                    elif len(A) > 1:
                        bm.faces.new((A[k], A[k2], B[0]))
                    elif len(B) > 1:
                        bm.faces.new((A[0], B[k2], B[k]))
            if not full and closed:  # cap the two cut faces of a partial ring
                for k in (0, n - 1):
                    loop = [rg[k] if len(rg) > 1 else rg[0] for rg in rings]
                    try:
                        bm.faces.new(loop)
                    except ValueError:
                        pass
            return bm
        ob = self._finish(name, build(y), mat, bevel, seg)
        if mirror and abs(y) > 1e-9:
            self._finish(name + "_R", build(-y), mat, bevel, seg)
        return ob

    def lathe(self, name, stations, **kw):
        """Solid turned part: stations [(x, r), ...] from rear to front."""
        sec = [(stations[0][0], 0.0)] + list(stations) + [(stations[-1][0], 0.0)]
        return self.revolve(name, sec, closed=False, **kw)

    def tube(self, name, x0, x1, r_out, r_in=0.0, **kw):
        """Straight tube along X. r_in > 0 makes it hollow."""
        if r_in > 0.0:
            return self.revolve(name, [(x0, r_in), (x1, r_in), (x1, r_out), (x0, r_out)], **kw)
        return self.lathe(name, [(x0, r_out), (x1, r_out)], **kw)

    def ring(self, name, x, r_out, r_in, t, **kw):
        """Flat ring (washer / coil / halo) of thickness t centred at x."""
        return self.tube(name, x - t * 0.5, x + t * 0.5, r_out, r_in, **kw)

    def cyl_y(self, name, x, z, r, w, y=0.0, n=32, **kw):
        """Cylinder whose axis runs left-right (pivot, dial, drum, roller)."""
        return self.prof(name, ngon(x, z, r, n), w, y, **kw)

    def holo(self, name, x, z, w, h, y=0.0, mat="holo", facing="x"):
        """Thin hologram plane. facing='x' = faces the user (YZ plane); 'y' = side panel (XZ plane)."""
        if facing == "x":
            return self.prof(name, R(x - 0.0006, x + 0.0006, z - h * 0.5, z + h * 0.5), w, y, mat=mat, bevel=0.0)
        return self.prof(name, R(x - w * 0.5, x + w * 0.5, z - h * 0.5, z + h * 0.5), 0.0012, y, mat=mat, bevel=0.0)

    # ------------------------------------------------------------------ streamlined bodies (kit v2)
    def skin(self, name, spine, mat="ceramic", x0=None, x1=None, u0=0.0, u1=1.0, a0=0.0, a1=360.0,
             off=0.0, thick=0.0, skew0=0.0, skew1=0.0, nu=None, na=None, mirror=False, bevel=None, y=0.0):
        """Surface that follows a Spine.

        Whole body:   K.skin("hull", sp, "ceramic")                      (closed, with end caps)
        Panel:        K.skin("cheek", sp, "ceramic", x0=.1, x1=.3, a0=40, a1=130, off=.0005, thick=.003)
        Line / inlay: K.skin("line", sp, "glow_c", x0=.0, x1=.6, a0=88, a1=92, off=.0004)
        Seam:         K.skin("seam", sp, "titanium", x0=.300, x1=.302, off=.0003)

        x0/x1 (or u0/u1 = 0..1 along the centre line) limit the length; a0/a1 limit the angle
        (0 = top ridge, 90 = camera side, 180 = belly, 270 = far side; a1 may exceed 360).
        off lifts the surface off the body, thick gives a panel its own thickness (outwards).
        skew0 / skew1 rake the rear / front edge: metres of X shift per metre of height (0.6 = about 30 deg).
        mirror=True also builds the same patch on the far side.
        y shifts the whole body sideways (side-by-side bodies); with mirror=True a twin is built at -y."""
        if x0 is not None:
            u0 = spine.u_at_x(x0)
        if x1 is not None:
            u1 = spine.u_at_x(x1)
        if u1 < u0:
            u0, u1 = u1, u0
        full = (a1 - a0) >= 360.0 - 1e-6
        if na is None:
            na = max(4, int(round(abs(a1 - a0) / 11.0)))
        if nu is None:
            nu = min(140, max(2, int(spine.len * (u1 - u0) / 0.011)))

        def build(b0, b1, yc):
            bm = bmesh.new()
            cols = na if full else na + 1
            angs = [b0 + (b1 - b0) * j / na for j in range(cols)]
            ua, ub = [], []
            for ang in angs:
                z0_ = spine.local(u0, ang)[1]
                z1_ = spine.local(u1, ang)[1]
                ua.append(u0 + skew0 * z0_ / spine.len)
                ub.append(u1 + skew1 * z1_ / spine.len)
            grid = []
            for i in range(nu + 1):
                t = i / nu
                row = []
                for j in range(cols):
                    q = spine.point(ua[j] + (ub[j] - ua[j]) * t, angs[j], off)
                    row.append(bm.verts.new((q[0], q[1] + yc, q[2])))
                grid.append(row)
            jmax = cols if full else cols - 1
            for i in range(nu):
                for j in range(jmax):
                    j2 = (j + 1) % cols
                    try:
                        bm.faces.new((grid[i][j], grid[i][j2], grid[i + 1][j2], grid[i + 1][j]))
                    except ValueError:
                        pass
            if full:
                for ring, rev in ((grid[0], True), (grid[-1], False)):
                    try:
                        bm.faces.new(list(reversed(ring)) if rev else ring)
                    except ValueError:
                        pass
            bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=2e-5)
            bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-6)
            return bm

        def finish(nm, bm):
            bm.normal_update()
            me = bpy.data.meshes.new(nm)
            bm.to_mesh(me)
            bm.free()
            me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
            me.set_sharp_from_angle(angle=math.radians(50.0))
            me.materials.append(self.mat(mat))
            ob = bpy.data.objects.new(f"{self.id}_{nm}", me)
            self.col.objects.link(ob)
            if thick > 0.0 and not full:
                so = ob.modifiers.new("Solidify", "SOLIDIFY")
                so.thickness = thick
                so.offset = 1.0
                bw = min(thick * 0.42, 0.0012) if bevel is None else bevel
                if bw > 0.0:
                    bv = ob.modifiers.new("Bevel", "BEVEL")
                    bv.width = bw
                    bv.segments = 2
                    bv.limit_method = "ANGLE"
                    bv.angle_limit = math.radians(40.0)
                    wn = ob.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
                    wn.keep_sharp = True
            ob["cmf"] = mat
            self.parts.append(ob)
            return ob

        ob = finish(name, build(a0, a1, y))
        if mirror and (not full or abs(y) > 1e-9):
            finish(name + "_R", build(360.0 - a1, 360.0 - a0, -y))
        return ob

    def hull(self, name, stations, mat="ceramic", p=2.6, **kw):
        """Closed streamlined body from stations (see Spine). Returns (object, spine)."""
        sp = Spine(stations, p)
        return self.skin(name, sp, mat, **kw), sp

    def rod(self, name, p0, p1, r, mat="steel", n=14, r1=None):
        """Round bar between two 3D points (x, y, z): struts, stays, cables, canted pins. r1 tapers the far end."""
        a_, b_ = Vector(p0), Vector(p1)
        d = b_ - a_
        L = d.length
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=n, radius1=r,
                              radius2=(r if r1 is None else r1), depth=L)
        rot = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
        bmesh.ops.transform(bm, matrix=Matrix.Translation((a_ + b_) * 0.5) @ rot, verts=bm.verts)
        return self._finish(name, bm, mat, 0.0, 1)

    def sphere(self, name, x, z, r, y=0.0, mat="steel", mirror=False, n=24):
        def build(yc):
            bm = bmesh.new()
            bmesh.ops.create_uvsphere(bm, u_segments=n, v_segments=max(8, n // 2), radius=r)
            bmesh.ops.transform(bm, matrix=Matrix.Translation((x, yc, z)), verts=bm.verts)
            return bm
        ob = self._finish(name, build(y), mat, 0.0, 1)
        if mirror and abs(y) > 1e-9:
            self._finish(name + "_R", build(-y), mat, 0.0, 1)
        return ob

    def ring_y(self, name, x, z, r_out, r_in, w, y=0.0, n=40, **kw):
        """Ring whose axis runs left-right, so it shows as a circle with a hole in the side view."""
        return self.prof(name, ngon(x, z, r_out, n), w, y, holes=[ngon(x, z, r_in, n)], **kw)

    def text(self, name, text, x, z, h, y, mat="label", depth=0.0006, mirror=False, spacing=1.05):
        """Small label in the side view: `text` starts at (x, z) (left end of the baseline), capital height h,
        on the plane Y = y (negative = the camera side). It reads left-to-right from outside the model;
        mirror=True adds the same label on the other side (also readable from outside).
        Only AXIOM's own wording (AXIOM, AX-01, AX-K01, numbers): never copy another product's label."""
        def glyph_mesh(size, extrude):
            cu = bpy.data.curves.new("ax_txt", "FONT")
            cu.body = text
            cu.size = size
            cu.extrude = extrude
            cu.resolution_u = 2
            cu.space_character = spacing
            tmp = bpy.data.objects.new("ax_txt_tmp", cu)
            self.col.objects.link(tmp)
            bpy.context.view_layer.update()
            dg = bpy.context.evaluated_depsgraph_get()
            me = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg))
            bpy.data.objects.remove(tmp)
            bpy.data.curves.remove(cu)
            return me

        probe = glyph_mesh(1.0, 0.0)
        ys = [v.co.y for v in probe.vertices] or [0.0, 1.0]
        hm = (max(ys) - min(ys)) or 1.0
        bpy.data.meshes.remove(probe)
        size = h / hm

        def build(yc, far):
            me = glyph_mesh(size, depth * 0.5)
            xs = [v.co.x for v in me.vertices] or [0.0]
            ys_ = [v.co.y for v in me.vertices] or [0.0]
            x_lo, x_hi, y_lo = min(xs), max(xs), min(ys_)
            bm = bmesh.new()
            bm.from_mesh(me)
            bpy.data.meshes.remove(me)
            for v in bm.verts:
                lx, ly, lz = v.co.x - x_lo, v.co.y - y_lo, v.co.z
                if far:      # readable from the +Y side: runs towards -X there, so flip inside the same X range
                    v.co = Vector((x + (x_hi - x_lo) - lx, yc + lz, z + ly))
                else:        # readable from the -Y (camera) side
                    v.co = Vector((x + lx, yc - lz, z + ly))
            return bm

        ob = self._finish(name, build(y, y > 0.0), mat, 0.0, 1)
        if mirror and abs(y) > 1e-9:
            self._finish(name + "_R", build(-y, -y > 0.0), mat, 0.0, 1)
        return ob

    def place(self, ob, rot=(0.0, 0.0, 0.0), move=(0.0, 0.0, 0.0), about=(0.0, 0.0, 0.0)):
        """Turn a finished part by rot = (rx, ry, rz) degrees about the point `about`, then shift it by `move`."""
        from mathutils import Euler
        R_ = Euler([math.radians(v) for v in rot], "XYZ").to_matrix().to_4x4()
        M = Matrix.Translation(Vector(move)) @ Matrix.Translation(Vector(about)) @ R_ @ Matrix.Translation(-Vector(about))
        ob.matrix_world = M @ ob.matrix_world
        bpy.context.view_layer.update()
        return ob

    def array_x(self, fn, x_start, step, count):
        """Call fn(i, x) for count stations — fins, vents, coil rings, clamps."""
        return [fn(i, x_start + step * i) for i in range(count)]


# ----------------------------------------------------------------------------- scene helpers
def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.unit_settings.system = "METRIC"
    return sc


def bbox(objs):
    lo = Vector((1e9, 1e9, 1e9)); hi = Vector((-1e9, -1e9, -1e9))
    dg = bpy.context.evaluated_depsgraph_get()
    for o in objs:
        e = o.evaluated_get(dg)
        for c in e.bound_box:
            p = e.matrix_world @ Vector(c)
            lo = Vector((min(lo.x, p.x), min(lo.y, p.y), min(lo.z, p.z)))
            hi = Vector((max(hi.x, p.x), max(hi.y, p.y), max(hi.z, p.z)))
    return lo, hi


def stats(objs):
    """Triangles (modifiers applied), object count, surface share per CMF key."""
    dg = bpy.context.evaluated_depsgraph_get()
    tris = 0
    area = {}
    for o in objs:
        e = o.evaluated_get(dg)
        me = e.to_mesh()
        me.calc_loop_triangles()
        tris += len(me.loop_triangles)
        key = o.get("cmf", "?")
        area[key] = area.get(key, 0.0) + sum(p.area for p in me.polygons)
        e.to_mesh_clear()
    tot = sum(area.values()) or 1.0
    lo, hi = bbox(objs)
    return {
        "objects": len(objs),
        "triangles": tris,
        "length_m": round(hi.x - lo.x, 4), "width_m": round(hi.y - lo.y, 4), "height_m": round(hi.z - lo.z, 4),
        "x_min": round(lo.x, 4), "x_max": round(hi.x, 4), "z_min": round(lo.z, 4), "z_max": round(hi.z, 4),
        "cmf_area_share": {k: round(v / tot, 3) for k, v in sorted(area.items(), key=lambda kv: -kv[1])},
    }


def _look_at(ob, target):
    d = (Vector(target) - ob.location)
    ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def setup_studio(objs, floor=True):
    """Dark studio: soft boxes for the metals, gradient world, glossy dark floor."""
    sc = bpy.context.scene
    lo, hi = bbox(objs)
    c = (lo + hi) * 0.5
    L = max(hi.x - lo.x, 0.5)
    w = bpy.data.worlds.new("AX_world")
    w.use_nodes = True
    nt = w.node_tree
    bg = next(n for n in nt.nodes if n.type == "BACKGROUND")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = -1.0
    mr.inputs["From Max"].default_value = 1.0
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.42
    ramp.color_ramp.elements[0].color = (0.010, 0.011, 0.013, 1)
    ramp.color_ramp.elements[1].position = 1.0
    ramp.color_ramp.elements[1].color = (0.050, 0.055, 0.064, 1)
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
    w.color = (0.34, 0.36, 0.40)     # Workbench preview background (Cycles uses the nodes above)
    sc.world = w

    def area(name, loc, size, size_y, energy, col=(1, 1, 1)):
        ld = bpy.data.lights.new(name, "AREA")
        ld.shape = "RECTANGLE"; ld.size = size; ld.size_y = size_y; ld.energy = energy; ld.color = col
        o = bpy.data.objects.new(name, ld)
        sc.collection.objects.link(o)
        o.location = Vector(loc)
        _look_at(o, c)
        return o
    area("key", (c.x + 0.25 * L, c.y - 1.1 * L, c.z + 1.0 * L), 1.2 * L, 0.6 * L, 95 * L * L)
    area("top", (c.x, c.y + 0.1 * L, c.z + 1.3 * L), 2.2 * L, 0.5 * L, 55 * L * L)
    area("rim", (c.x - 0.7 * L, c.y + 1.2 * L, c.z + 0.5 * L), 1.0 * L, 0.5 * L, 130 * L * L, (0.80, 0.90, 1.0))
    area("fill", (c.x + 1.2 * L, c.y - 0.3 * L, c.z + 0.1 * L), 0.9 * L, 0.9 * L, 18 * L * L, (1.0, 0.93, 0.85))
    if floor:
        me = bpy.data.meshes.new("floor")
        z = lo.z - 0.10
        s = 12.0
        me.from_pydata([(-s, -s, z), (s, -s, z), (s, s, z), (-s, s, z)], [], [(0, 1, 2, 3)])
        fm = bpy.data.materials.new("AX_floor"); fm.use_nodes = True
        b = next(n for n in fm.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        b.inputs["Base Color"].default_value = (0.012, 0.013, 0.015, 1)
        b.inputs["Roughness"].default_value = 0.9
        b.inputs["Specular IOR Level"].default_value = 0.0
        fm.diffuse_color = (0.09, 0.095, 0.10, 1)
        me.materials.append(fm)
        fo = bpy.data.objects.new("floor", me)
        sc.collection.objects.link(fo)
    return c, L


def make_camera(name, objs, view, aspect):
    """view: hero | rear | side | top | front. Fits the model with a margin."""
    sc = bpy.context.scene
    lo, hi = bbox(objs)
    c = (lo + hi) * 0.5
    size = hi - lo
    cd = bpy.data.cameras.new(name)
    cam = bpy.data.objects.new(name, cd)
    sc.collection.objects.link(cam)
    if view in ("side", "top", "front"):
        cd.type = "ORTHO"
        if view == "side":
            cam.location = (c.x, c.y - 6.0, c.z); span_h, span_v = size.x, size.z
        elif view == "top":
            cam.location = (c.x, c.y, c.z + 6.0); span_h, span_v = size.x, size.y
        else:
            cam.location = (c.x + 6.0, c.y, c.z); span_h, span_v = size.y, size.z
        _look_at(cam, c)
        if view == "top":
            cam.rotation_euler = (0.0, 0.0, 0.0)
        cd.ortho_scale = max(span_h * 1.10, span_v * aspect * 1.25)
        cd.clip_end = 50
        return cam
    cd.lens = 70
    d = {"hero": Vector((0.62, -0.72, 0.30)), "rear": Vector((-0.66, -0.70, 0.28)),
         "low": Vector((0.70, -0.68, -0.10))}.get(view, Vector((0.62, -0.72, 0.30))).normalized()
    dist = max(size.x, 0.5) * 2.2
    tan_h = (cd.sensor_width * 0.5) / cd.lens
    tan_v = tan_h / aspect
    corners = [Vector((x, y, z)) for x in (lo.x, hi.x) for y in (lo.y, hi.y) for z in (lo.z, hi.z)]
    for _ in range(6):
        cam.location = c + d * dist
        _look_at(cam, c)
        bpy.context.view_layer.update()
        inv = cam.matrix_world.inverted()
        need = 0.0
        for q in corners:
            v = inv @ q
            depth = max(-v.z, 1e-4)
            need = max(need, abs(v.x) / depth / tan_h, abs(v.y) / depth / tan_v)
        need /= 0.86  # margin
        if abs(need - 1.0) < 0.01:
            break
        dist *= need
    cd.clip_end = 80
    return cam


def render(path, cam, quality="preview", res=(960, 540), samples=None):
    """quality: sil (black silhouette, transparent) | preview (Workbench) | draft / final (Cycles)."""
    sc = bpy.context.scene
    sc.camera = cam
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"
    sc.render.filepath = path
    sc.render.film_transparent = False
    vs = sc.view_settings
    if quality in ("sil", "preview"):
        sc.render.engine = "BLENDER_WORKBENCH"
        sh = sc.display.shading
        vs.view_transform = "Standard"
        try:
            vs.look = "None"
        except TypeError:
            pass
        if quality == "sil":
            sc.render.film_transparent = True
            sc.render.image_settings.color_mode = "RGBA"
            sh.light = "FLAT"; sh.color_type = "SINGLE"; sh.single_color = (0, 0, 0)
            sh.show_shadows = False; sh.show_cavity = False; sh.show_object_outline = False
        else:
            sc.render.image_settings.color_mode = "RGB"
            sh.light = "STUDIO"; sh.color_type = "MATERIAL"
            sh.show_shadows = True; sh.shadow_intensity = 0.45
            sh.show_cavity = True; sh.cavity_type = "BOTH"
            sh.show_object_outline = False
            sh.show_specular_highlight = True
        sc.display.render_aa = "8"
    else:
        sc.render.engine = "CYCLES"
        sc.render.image_settings.color_mode = "RGB"
        sc.cycles.device = "CPU"
        sc.cycles.samples = samples or (40 if quality == "draft" else 128)
        sc.cycles.use_denoising = True
        sc.cycles.max_bounces = 6
        sc.cycles.transparent_max_bounces = 8
        vs.view_transform = "AgX"
        for look in ("AgX - Medium High Contrast", "Medium High Contrast"):
            try:
                vs.look = look
                break
            except TypeError:
                continue
        vs.exposure = EXPOSURE
    bpy.ops.render.render(write_still=True)
    return path
