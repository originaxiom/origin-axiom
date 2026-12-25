"""K7, the hostile reader: the three lengths by a route that uses no triangulation for the lengths or the names.

The route.
  1. On the closed space T is the reflection in a point. With that point at the centre of the ball, T acts on
     2 x 2 complex matrices of determinant 1 by g -> (g*)^-1. So the holonomy of N is a pair A, B with
         word_psi(a)(A, B) = e_a (A*)^-1,   word_psi(b)(A, B) = e_b (B*)^-1,   e_a, e_b signs,
     and then word_psi(psi(a)) = A and word_psi(psi(b)) = B hold of themselves: A, B is a representation of
     < a, b | psi psi (a) = a, psi psi (b) = b > in which a is a and b is b. The class of a word is read from its
     exponents; no isomorphism with a triangulation's group is needed.
  2. A starting pair is read off SnapPy's matrices on the filled bundle (two generators of the fibre, then a search
     through the changes of generators for the pair whose traces psi sends to their conjugates); it is only a start.
     The pair is then refined on the two equations above, in numpy and then in mpmath with 40 digits, and the
     residual is printed.
  3. All group elements that move the centre by at most a bound are listed by this script's own tiling: a polyhedron
     is cut out by the bisecting planes of group elements (Klein model, scipy's half-space intersection). Poincare's
     conditions are tested on it (faces paired by the elements that cut them, angle sums 2 pi round every edge), a and
     b are found among the products of its face pairings, and its volume is laid against SnapPy's volume of N.
     Its radius R gives the bound: a closed geodesic of length at most m is the axis of an element g whose axis
     passes within R of the centre, so cosh d(p, g p) <= cosh^2 R cosh m + sinh^2 R. Every such g is reached from
     the identity through face pairings while staying within that distance plus R (plus 0.05).
  4. The least length in each class is the least over that list, and it is the least in the class because the list
     holds every geodesic of length at most m, with m 0.05 above the largest of the three.
Floating numbers throughout: the statement is as strong as double precision, not an enclosure.
No data. Nothing is compared with a measured value.

usage: python3 own_holonomy.py            all nine hyperbolic closings of up to 11 adds
       python3 own_holonomy.py RUN ...    some of them (nothing is kept)
       python3 own_holonomy.py control    two planted errors: the pair of F F F L F L L L F L L on the equations of
                                          its mirror run, and with a and b exchanged on its own; exits 1
"""
import pathlib
import sys
import warnings
from math import gcd

import numpy as np

warnings.filterwarnings("ignore")
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
RUNS = ["LLFLLFLLF", "LLFFLFLFF", "LFFLFFFFF", "FFFFFFFFF", "FFFLFLLLFLL", "FFFLLFLLLFL", "FFFFLLLFLLL", "FFLLFLFLFLL",
        "FFFFLFLFLFL"]
OUT = []
I2 = np.eye(2, dtype=complex)


def say(s=""):
    OUT.append(s)
    print(s, flush=True)


def f6(x):
    return "%.6f" % (round(float(x), 6) + 0.0)


def letters(run):
    return run.replace("F", "LP")


def psi_eval(lets, a, b, mul=lambda x, y: x @ y):
    """the matrices of psi(a), psi(b) for the letters lets, at a -> a, b -> b.
    psi = s_n ... s_1 (the first letter's substitution applied first), so the substitutions act on the pair of
    matrices from the last letter to the first."""
    x, y = a, b
    for c in reversed(lets):
        if c == "L":
            x, y = x, mul(y, x)
        else:
            x, y = y, x
    return x, y


def psi_words(lets):
    """psi(a) and psi(b) as words, by the task's rule taken literally: x, y = a, b; for each letter of the run
    x, y = subst(x), subst(y), with L: a -> a, b -> b a and P: a <-> b. Letters a, b; no inverses occur."""
    x, y = "a", "b"
    for c in lets:
        table = {"a": "a", "b": "ba"} if c == "L" else {"a": "b", "b": "a"}
        x, y = "".join(table[ch] for ch in x), "".join(table[ch] for ch in y)
    return x, y


def word_matrix_mp(word, ma, mb):
    import mpmath as mp
    table = {"a": ma, "b": mb, "A": ma ** -1, "B": mb ** -1}
    out = mp.eye(2)
    for ch in word:
        out = out * table[ch]
    return out


def length_twist_mp(m):
    import mpmath as mp
    lam = 2 * mp.acosh((m[0, 0] + m[1, 1]) / 2)
    if mp.re(lam) < 0:
        lam = -lam
    tw = mp.im(lam)
    while tw > mp.pi:
        tw -= 2 * mp.pi
    while tw <= -mp.pi:
        tw += 2 * mp.pi
    return mp.re(lam), tw


# ------------------------------------------------------------------ the start, from SnapPy's bundle
def inv_word(w):
    return w[::-1].swapcase()


def adj(x):
    """the inverse of a 2 x 2 matrix of determinant 1"""
    return np.array([[x[1, 1], -x[0, 1]], [-x[1, 0], x[0, 0]]])


def cover_word(run):
    w, flip = "", False
    for c in letters(run) * 2:
        if c == "P":
            flip = not flip
        else:
            w += "R" if flip else "L"
    return w


def pair_from_traces(x, y, z):
    """two matrices of determinant 1 with traces x, y and trace of the product z"""
    t = (z + np.sqrt(z * z - 4 + 0j)) / 2
    return np.array([[x, -1], [1, 0]], dtype=complex), np.array([[0, t], [-1 / t, y]], dtype=complex)


def marking_defect(lets, x, y, z):
    """how far the traces of psi(a), psi(b), psi(a) psi(b) are from the conjugates of x, y, z"""
    a, b = pair_from_traces(x, y, z)
    wa, wb = psi_eval(lets, a, b)
    got = np.array([np.trace(wa), np.trace(wb), np.trace(wa @ wb)])
    want = np.conj(np.array([x, y, z]))
    return np.abs(got - want).max() / (1 + np.abs(want).max())


def snappy_start(run):
    """a starting pair for the refinement. SnapPy gives matrices of two elements p, q that generate the fibre's
    group, on the filled bundle. Every other pair of generators of the fibre has traces reached from theirs by the
    moves (x, y, z) -> (x, y, x y - z) and the exchanges of x, y, z. Among those the pair wanted is one whose
    traces are sent to their conjugates by psi; it is looked for, smallest traces first."""
    import heapq
    import snappy
    import sympy
    m = snappy.ManifoldHP("b++" + cover_word(run))     # four times double precision, for the start only

    def is_long(p, q):
        n = m.copy()
        n.dehn_fill((p, q), 0)
        return n.homology().betti_number() == 1

    tr = m.cusp_neighborhood().translations(0)
    lo = next((p, q) for p in range(-9, 10) for q in range(-9, 10) if gcd(p, q) == 1 and is_long(p, q))
    t0, t1 = complex(tr[0]), complex(tr[1])
    lt = lo[0] * t0 + lo[1] * t1
    sl = next((p, q) for p in range(-20, 21) for q in range(-20, 21)
              if gcd(p, q) == 1 and abs(p * lo[1] - q * lo[0]) == 1 and abs(((p * t0 + q * t1) / lt).real) < 1e-5)
    g = m.fundamental_group()
    gens = g.generators()

    def mat(grp, w):
        x = grp.SL2C(w)
        return np.array([[complex(x[0, 0]), complex(x[0, 1])], [complex(x[1, 0]), complex(x[1, 1])]])

    # the class of the fibre: the map to Z that kills it
    rel = sympy.Matrix([[r.count(x) - r.count(x.upper()) for x in gens] for r in g.relators()])
    ns = rel.nullspace()
    assert len(ns) == 1
    v = ns[0] * sympy.ilcm(*[x.q for x in ns[0]])
    h = {x: int(c) for x, c in zip(gens, v)}
    for x in gens:
        h[x.upper()] = -h[x]
    # two elements of the fibre whose commutator is the loop (trace -2 on the bundle, not the identity): they generate it
    kernel = [""]
    layer = [("", 0)]
    for _ in range(4):
        layer = [(w + ch, hv + h[ch]) for w, hv in layer for ch in sorted(h) if not (w and w[-1] == ch.swapcase())]
        kernel += [w for w, hv in layer if hv == 0]
    kernel = sorted(kernel[1:], key=lambda w: (len(w), w))[:60]
    basis = None
    for i, wp in enumerate(kernel):
        for wq in kernel[:i]:
            pm, qm = mat(g, wp), mat(g, wq)
            c = pm @ qm @ adj(pm) @ adj(qm)
            if abs(np.trace(c) + 2) < 1e-6 and np.abs(c - I2).max() > 1e-3 and np.abs(c + I2).max() > 1e-3:
                basis = (wq, wp)
                break
        if basis:
            break
    if basis is None:
        raise RuntimeError("no two fibre generators found among short words for " + run)
    n = m.copy()
    n.dehn_fill(sl, 0)
    gn = n.fundamental_group(True, False, True)
    assert gn.generators() == gens
    pm, qm = mat(gn, basis[0]), mat(gn, basis[1])
    lets = letters(run)
    start = (np.trace(pm), np.trace(qm), np.trace(pm @ qm))

    def size(tr3):
        return float(sum(abs(c) ** 2 for c in tr3))

    def key(tr3):
        return tuple(sorted((round(c.real, 6) + 0.0, round(c.imag, 6) + 0.0) for c in tr3))

    heap = [(size(start), 0, start)]
    seen = {key(start)}
    count = 0
    found = None
    while heap and count < 200000 and found is None:
        _, _, tr3 = heapq.heappop(heap)
        for perm in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)):
            x, y, z = tr3[perm[0]], tr3[perm[1]], tr3[perm[2]]
            if marking_defect(lets, x, y, z) < 1e-6:
                found = (x, y, z)
                break
        for i in range(3):
            nxt = list(tr3)
            nxt[i] = tr3[(i + 1) % 3] * tr3[(i + 2) % 3] - tr3[i]
            nxt = tuple(nxt)
            k = key(nxt)
            if k not in seen:
                seen.add(k)
                count += 1
                heapq.heappush(heap, (size(nxt), count, nxt))
    if found is None:
        raise RuntimeError("no marking found for " + run)
    a0, b0 = pair_from_traces(*found)
    return a0, b0, float(n.volume()), count


# ------------------------------------------------------------------ the pair with T as the point reflection
def star_inv(x):
    return np.linalg.inv(x).conj().T


def to_reflection_gauge(lets, a, b):
    """conjugate so that word_psi(a) = +-(a*)^-1, word_psi(b) = +-(b*)^-1"""
    wa, wb = psi_eval(lets, a, b)
    best = None
    for ea in (1, -1):
        for eb in (1, -1):
            rows = []
            for w, x, e in ((wa, a, ea), (wb, b, eb)):
                xs = star_inv(x)
                for i in range(2):
                    for j in range(2):
                        row = np.zeros(4, dtype=complex)
                        for k in range(2):
                            row[2 * k + j] += w[i, k]
                            row[2 * i + k] -= e * xs[k, j]
                        rows.append(row)
            u, s, vh = np.linalg.svd(np.array(rows))
            if best is None or s[-1] < best[0]:
                best = (s[-1], vh[-1].conj().reshape(2, 2), ea, eb)
    smin, c, ea, eb = best
    ph = c[0, 0] / abs(c[0, 0]) if abs(c[0, 0]) > abs(c[1, 1]) else c[1, 1] / abs(c[1, 1])
    c = c / ph
    herm = np.abs(c - c.conj().T).max() / np.abs(c).max()
    ev, q = np.linalg.eigh((c + c.conj().T) / 2)
    definite = ev[0] * ev[1] > 0
    if not definite:
        return None, smin, herm, definite, ea, eb
    hh = q @ np.diag(np.sqrt(np.abs(ev))) @ q.conj().T
    hi = np.linalg.inv(hh)
    return (hi @ a @ hh, hi @ b @ hh), smin, herm, definite, ea, eb


def fix_gauge(a, b):
    """rotate (by a unitary matrix) so that a b a^-1 b^-1 is diagonal and the entry (1, 2) of a is real and positive"""
    c = a @ b @ np.linalg.inv(a) @ np.linalg.inv(b)
    ev, q = np.linalg.eigh((c + c.conj().T) / 2)
    q = q / np.sqrt(np.linalg.det(q))
    a, b = q.conj().T @ a @ q, q.conj().T @ b @ q
    ph = np.exp(-0.5j * np.angle(a[0, 1]))
    d = np.diag([ph, ph.conjugate()])
    return d @ a @ d.conj().T, d @ b @ d.conj().T


def residual_np(v, lets, ea, eb):
    z = v[:8] + 1j * v[8:]
    a, b = z[:4].reshape(2, 2), z[4:].reshape(2, 2)
    wa, wb = psi_eval(lets, a, b)
    c = a @ b @ np.linalg.inv(a) @ np.linalg.inv(b)
    r = np.concatenate([[np.linalg.det(a) - 1, np.linalg.det(b) - 1], (wa @ a.conj().T - ea * I2).ravel(),
                        (wb @ b.conj().T - eb * I2).ravel(), [c[0, 1]]])
    return np.concatenate([r.real, r.imag, [a[0, 1].imag]])


def refine_np(a, b, lets, ea, eb):
    v = np.concatenate([np.concatenate([a.ravel(), b.ravel()]).real, np.concatenate([a.ravel(), b.ravel()]).imag])
    for _ in range(30):
        r = residual_np(v, lets, ea, eb)
        jac = np.empty((len(r), 16))
        for k in range(16):
            dv = np.zeros(16)
            dv[k] = 1e-7
            jac[:, k] = (residual_np(v + dv, lets, ea, eb) - residual_np(v - dv, lets, ea, eb)) / 2e-7
        step = np.linalg.lstsq(jac, -r, rcond=None)[0]
        v = v + step
        if np.abs(step).max() < 1e-14:
            break
    z = v[:8] + 1j * v[8:]
    return z[:4].reshape(2, 2), z[4:].reshape(2, 2), float(np.abs(residual_np(v, lets, ea, eb)).max())


def refine_mp(a, b, lets, ea, eb, dps=40):
    import mpmath as mp
    mp.mp.dps = dps

    def mats(v):
        return (mp.matrix([[mp.mpc(v[0], v[8]), mp.mpc(v[1], v[9])], [mp.mpc(v[2], v[10]), mp.mpc(v[3], v[11])]]),
                mp.matrix([[mp.mpc(v[4], v[12]), mp.mpc(v[5], v[13])], [mp.mpc(v[6], v[14]), mp.mpc(v[7], v[15])]]))

    def res(v):
        ma, mb = mats(v)
        wa, wb = psi_eval(lets, ma, mb, mul=lambda x, y: x * y)
        ra = wa * ma.H - ea * mp.eye(2)
        rb = wb * mb.H - eb * mp.eye(2)
        c = ma * mb * ma ** -1 * mb ** -1
        cs = [mp.det(ma) - 1, mp.det(mb) - 1] + [ra[i, j] for i in range(2) for j in range(2)] + \
             [rb[i, j] for i in range(2) for j in range(2)] + [c[0, 1]]
        return [mp.re(x) for x in cs] + [mp.im(x) for x in cs] + [mp.im(ma[0, 1])]

    v = [mp.mpf(float(x)) for x in np.concatenate([np.concatenate([a.ravel(), b.ravel()]).real,
                                                    np.concatenate([a.ravel(), b.ravel()]).imag])]
    h = mp.mpf(10) ** (-dps // 2)
    for _ in range(6):
        r = res(v)
        jac = mp.matrix(len(r), 16)
        for k in range(16):
            vp = list(v)
            vp[k] += h
            vm = list(v)
            vm[k] -= h
            rp, rm = res(vp), res(vm)
            for i in range(len(r)):
                jac[i, k] = (rp[i] - rm[i]) / (2 * h)
        step = mp.lu_solve(jac.T * jac, -(jac.T * mp.matrix(r)))
        v = [v[k] + step[k] for k in range(16)]
        if max(abs(x) for x in step) < mp.mpf(10) ** (-dps + 8):
            break
    ma, mb = mats(v)
    wa, wb = psi_eval(lets, ma, mb, mul=lambda x, y: x * y)
    ra = wa * ma.H - ea * mp.eye(2)
    rb = wb * mb.H - eb * mp.eye(2)
    wa2, wb2 = psi_eval(lets * 2, ma, mb, mul=lambda x, y: x * y)
    eq = max(max(abs(ra[i, j]), abs(rb[i, j])) for i in range(2) for j in range(2))
    rel = max(max(abs(wa2[i, j] - ma[i, j]), abs(wb2[i, j] - mb[i, j])) for i in range(2) for j in range(2))
    dets = max(abs(mp.det(ma) - 1), abs(mp.det(mb) - 1))
    npa = np.array([[complex(ma[i, j]) for j in range(2)] for i in range(2)])
    npb = np.array([[complex(mb[i, j]) for j in range(2)] for i in range(2)])
    return npa, npb, float(eq), float(rel), float(dets), ma, mb


# ------------------------------------------------------------------ geometry of the ball
def orbit_point(g):
    """the image of the centre under g (an array ... x 2 x 2): the vector (t, x, y, z) on the hyperboloid"""
    x = g @ np.conj(np.swapaxes(g, -1, -2))
    t = (x[..., 0, 0] + x[..., 1, 1]).real / 2
    return np.stack([t, x[..., 0, 1].real, x[..., 0, 1].imag, (x[..., 0, 0] - x[..., 1, 1]).real / 2], axis=-1)


def act_klein(g, k):
    """g on points k of the Klein ball (n x 3)"""
    t = 1 / np.sqrt(1 - (k ** 2).sum(axis=1))
    x = np.empty((len(k), 2, 2), dtype=complex)
    x[:, 0, 0] = t + t * k[:, 2]
    x[:, 1, 1] = t - t * k[:, 2]
    x[:, 0, 1] = t * k[:, 0] + 1j * t * k[:, 1]
    x[:, 1, 0] = t * k[:, 0] - 1j * t * k[:, 1]
    y = g @ x @ g.conj().T
    tt = (y[:, 0, 0] + y[:, 1, 1]).real / 2
    return np.stack([y[:, 0, 1].real, y[:, 0, 1].imag, (y[:, 0, 0] - y[:, 1, 1]).real / 2], axis=1) / tt[:, None]


class Elements:
    """group elements told apart by where they send the centre; two grids, half a cell apart, so that rounding
    never splits one element in two"""
    CELL = 1e-3

    def __init__(self):
        self.keys0, self.keys1 = set(), set()
        self.mats, self.par, self.pts = [], [], []

    @staticmethod
    def _keys(pts, off):
        q = np.floor(pts[:, 1:] / Elements.CELL + off).astype(np.int64)
        return (q[:, 0] * 4194304 + q[:, 1]) * 4194304 + q[:, 2]

    def add(self, mats, par):
        """adds the new ones; returns their positions in the batch"""
        pts = orbit_point(mats)
        k0, k1 = self._keys(pts, 0.0), self._keys(pts, 0.5)
        fresh = []
        for i in range(len(mats)):
            a, b = int(k0[i]), int(k1[i])
            if a in self.keys0 or b in self.keys1:
                continue
            self.keys0.add(a)
            self.keys1.add(b)
            fresh.append(i)
        if fresh:
            self.mats.append(mats[fresh])
            self.par.append(par[fresh])
            self.pts.append(pts[fresh])
        return fresh

    def arrays(self):
        return np.concatenate(self.mats), np.concatenate(self.par), np.concatenate(self.pts)


def closure(gens, gpar, cosh_cap):
    """all products of the generators that can be reached while the centre is moved by at most the cap"""
    els = Elements()
    front_m, front_p = I2[None], np.zeros((1, 2), dtype=np.int64)
    els.add(front_m, front_p)
    while len(front_m):
        nxt_m, nxt_p = [], []
        for lo in range(0, len(front_m), 5000):
            fm, fp = front_m[lo:lo + 5000], front_p[lo:lo + 5000]
            cand_m = (fm[:, None] @ gens[None]).reshape(-1, 2, 2)
            cand_p = ((fp[:, None] + gpar[None]) % 2).reshape(-1, 2)
            keep = orbit_point(cand_m)[:, 0] <= cosh_cap
            cand_m, cand_p = cand_m[keep], cand_p[keep]
            if len(cand_m):
                fresh = els.add(cand_m, cand_p)
                nxt_m.append(cand_m[fresh])
                nxt_p.append(cand_p[fresh])
        if not nxt_m:
            break
        front_m, front_p = np.concatenate(nxt_m), np.concatenate(nxt_p)
    return els.arrays()


def polyhedron(mats, par, pts):
    """the polyhedron cut out by the bisecting planes of the centre and its images, inside the cube that holds the
    Klein ball. Returns: is it bounded inside the ball; its vertices; and for each face that a group element cuts,
    the element, its class, its image of the centre, and which vertices lie on the face."""
    from scipy.spatial import HalfspaceIntersection
    sel = pts[:, 0] > 1 + 1e-9
    mats, par, pts = mats[sel], par[sel], pts[sel]
    normal, off = pts[:, 1:], pts[:, 0] - 1
    box = np.array([[1.0, 0, 0, -1], [-1.0, 0, 0, -1], [0, 1.0, 0, -1], [0, -1.0, 0, -1], [0, 0, 1.0, -1], [0, 0, -1.0, -1]])
    hs = HalfspaceIntersection(np.vstack([np.hstack([normal, -off[:, None]]), box]), np.zeros(3))
    verts = hs.intersections
    verts = verts[np.isfinite(verts).all(axis=1)]
    order = np.lexsort(np.round(verts, 7).T)
    verts = verts[order]
    keepv = [0]
    for i in range(1, len(verts)):
        if np.abs(verts[i] - verts[keepv]).max(axis=1).min() > 1e-7:
            keepv.append(i)
    verts = verts[keepv]
    bounded = bool((np.sqrt((verts ** 2).sum(axis=1)) < 1 - 1e-9).all())
    slack = verts @ normal.T - off[None]            # vertices x planes, zero on the plane
    scale = np.linalg.norm(normal, axis=1)
    tight = np.abs(slack) < 1e-8 * (1 + scale[None])
    faces = [i for i in range(len(normal)) if tight[:, i].sum() >= 3]
    return bounded, verts, mats[faces], par[faces], pts[faces], tight[:, faces]


def domain(a, b):
    """the polyhedron round the centre, grown until nothing new cuts it"""
    gens0 = np.array([a, adj(a), b, adj(b)])
    par0 = np.array([[1, 0], [1, 0], [0, 1], [0, 1]], dtype=np.int64)
    cap = float(np.arccosh(orbit_point(gens0)[:, 0].max())) + 0.3
    gens, gpar = gens0, par0
    before = None
    for _ in range(80):
        if cap > 7.0:
            break
        mats, par, pts = closure(gens, gpar, np.cosh(cap))
        bounded, verts, fm, fpar, fpts, tight = polyhedron(mats, par, pts)
        same = len(gens) == 4 + len(fm)
        gens, gpar = np.concatenate([gens0, fm]), np.concatenate([par0, fpar])
        if not bounded:
            if same:
                cap += 0.3
            continue
        rad = float(np.arctanh(np.sqrt((verts ** 2).sum(axis=1)).max()))
        now = (len(fm), len(verts), round(rad, 9))
        need = 2 * rad + 0.3
        if cap >= need and now == before:
            return verts, fm, fpar, fpts, tight, rad
        before = now if cap >= need else None
        cap = max(cap, need)
    raise RuntimeError("the polyhedron did not settle")


def edge_cycles(verts, fgens, fpar, fpts, tight):
    """Poincare's conditions on the polyhedron: every face of g is carried by g^-1 onto the face of g^-1, and round
    every edge the dihedral angles add up to 2 pi. Also: mates have one class, and the classes of the pairings add
    up to zero round every edge (so the classes are a homomorphism of the group the polyhedron presents).
    Returns: paired, number of edges, number of cycles, largest defect of an angle sum, classes consistent."""
    nf = len(fgens)
    paired = True
    mate = []
    for i in range(nf):
        gi = adj(fgens[i])
        target = orbit_point(gi[None])[0]
        j = [j for j in range(nf) if np.abs(fpts[j] - target).max() < 1e-6]
        if len(j) != 1:
            return False, 0, 0, np.inf, False
        mate.append(j[0])
        vi, vj = verts[tight[:, i]], verts[tight[:, j[0]]]
        img = act_klein(gi, vi)
        if len(vi) != len(vj) or max(np.abs(vj - q).max(axis=1).min() for q in img) > 1e-6:
            paired = False
    if not paired:
        return False, 0, 0, np.inf, False
    nrm = np.concatenate([fpts[:, :1] - 1, fpts[:, 1:]], axis=1)       # the vector from the centre to its image

    def mink(u, v):
        return -u[0] * v[0] + u[1:] @ v[1:]

    def angle(i, j):
        return float(np.arccos(np.clip(-mink(nrm[i], nrm[j]) / np.sqrt(mink(nrm[i], nrm[i]) * mink(nrm[j], nrm[j])), -1, 1)))

    vset = [set(np.where(tight[:, i])[0]) for i in range(nf)]
    edges = {}
    for i in range(nf):
        for j in range(i + 1, nf):
            common = vset[i] & vset[j]
            if len(common) >= 2:
                edges[(i, j)] = sorted(common)
    classes_ok = all((fpar[i] == fpar[mate[i]]).all() for i in range(nf))
    seen = set()
    worst = 0.0
    cycles = 0
    for (i, j) in edges:
        for start in ((i, j), (j, i)):
            if start in seen:
                continue
            total, cur, steps = 0.0, start, 0
            par = np.zeros(2, dtype=np.int64)
            while True:
                f, other = cur
                seen.add(cur)
                total += angle(f, other)
                par = (par + fpar[f]) % 2
                vs = edges[tuple(sorted(cur))]
                img = act_klein(adj(fgens[f]), verts[vs])
                idx = [int(np.abs(verts - q).max(axis=1).argmin()) for q in img]
                if max(np.abs(verts[k] - q).max() for k, q in zip(idx, img)) > 1e-6:
                    return True, len(edges), cycles, np.inf, False
                fm = mate[f]
                cands = [k for k in range(nf) if k != fm and set(idx) <= vset[k]]
                if len(cands) != 1:
                    return True, len(edges), cycles, np.inf, False
                cur = (cands[0], fm)
                steps += 1
                if cur == start or steps > 200:
                    break
            cycles += 1
            worst = max(worst, abs(total - 2 * np.pi))
            classes_ok &= bool((par == 0).all())
    return True, len(edges), cycles // 2, worst, classes_ok


def face_volume(vs, normal, off):
    """hyperbolic volume of the cone from the centre over a plane polygon with vertices vs (Klein model)"""
    nrm = np.linalg.norm(normal)
    hgt = off / nrm
    e1 = vs[1] - vs[0]
    e1 = e1 / np.linalg.norm(e1)
    e2 = np.cross(normal / nrm, e1)
    cen = vs.mean(axis=0)
    ang = np.arctan2((vs - cen) @ e2, (vs - cen) @ e1)
    vs = vs[np.argsort(ang)]
    gx, gw = np.polynomial.legendre.leggauss(40)
    gx, gw = (gx + 1) / 2, gw / 2
    total = 0.0
    for i in range(len(vs)):
        p, q = vs[i], vs[(i + 1) % len(vs)]
        # the triangle cen, p, q with coordinates u (towards the edge) and s (along it)
        u, s = np.meshgrid(gx, gx, indexing="ij")
        wu, ws = np.meshgrid(gw, gw, indexing="ij")
        pt = cen[None, None] + u[..., None] * ((p - cen)[None, None] + s[..., None] * (q - p)[None, None])
        area2 = np.linalg.norm(np.cross(p - cen, q - cen))
        rho = np.linalg.norm(pt, axis=-1)
        f = np.where(rho > 1e-6, (rho / (1 - rho ** 2) - np.arctanh(rho)) / (2 * rho ** 3 + 1e-300), 1.0 / 3)
        total += hgt * area2 * (f * u * wu * ws).sum()
    return total


def lengths_of(mats):
    t = mats[:, 0, 0] + mats[:, 1, 1]
    lam = 2 * np.arccosh(t / 2)
    lam = np.where(lam.real < 0, -lam, lam)
    tw = (lam.imag + np.pi) % (2 * np.pi) - np.pi
    return lam.real, tw


def axis_ends(g):
    """the two fixed points of g on the sphere at infinity, as unit vectors"""
    a, b, c, d = g[0, 0], g[0, 1], g[1, 0], g[1, 1]
    out = []
    if abs(c) > 1e-12:
        disc = np.sqrt((a + d) ** 2 - 4)
        zs = [((a - d) + disc) / (2 * c), ((a - d) - disc) / (2 * c)]
    else:
        zs = [b / (d - a), None]
    for z in zs:
        if z is None:
            out.append(np.array([0.0, 0.0, 1.0]))
        else:
            n = abs(z) ** 2
            out.append(np.array([2 * z.real, 2 * z.imag, n - 1]) / (n + 1))
    return out


def chord_meets(e1, e2, normal, off, tol=1e-9):
    """does the chord from e1 to e2 pass through the open polyhedron {k : normal k < off}"""
    d = e2 - e1
    num = off - normal @ e1
    den = normal @ d
    lo, hi = 0.0, 1.0
    with np.errstate(divide="ignore", invalid="ignore"):
        tt = num / den
    lo = max([lo] + list(tt[den < -1e-15]))
    hi = min([hi] + list(tt[den > 1e-15]))
    if (num[np.abs(den) <= 1e-15] < 0).any():
        return False
    return hi - lo > tol


WORDS = {}


def short_words(a, b, nmax=12):
    """all reduced words of up to nmax letters in a, b: (word, class, length, twist), by length of word"""
    gm = {"a": a, "A": np.linalg.inv(a), "b": b, "B": np.linalg.inv(b)}
    layer = [("", I2)]
    out = []
    for _ in range(nmax):
        new = []
        for w, x in layer:
            for ch in "aAbB":
                if w and w[-1] == ch.swapcase():
                    continue
                new.append((w + ch, x @ gm[ch]))
        layer = new
        ms = np.array([x for _, x in new])
        ln, tw = lengths_of(ms)
        for (w, _), l, t in zip(new, ln, tw):
            out.append((w, ((w.count("a") + w.count("A")) % 2, (w.count("b") + w.count("B")) % 2), l, t))
    return out


NAMES = {(1, 0): "a", (0, 1): "b", (1, 1): "ab"}


def refined(run):
    """the pair A, B for a run: start, frame of the point reflection, refinement. None if T is not a point reflection."""
    lets = letters(run)
    a0, b0, vol_snappy, tried = snappy_start(run)
    got, smin, herm, definite, ea, eb = to_reflection_gauge(lets, a0, b0)
    if got is None:
        return None
    a, b = fix_gauge(*got)
    a, b, res_np = refine_np(a, b, lets, ea, eb)
    a, b, eq, rel, dets, ma, mb = refine_mp(a, b, lets, ea, eb)
    return a, b, ea, eb, eq, rel, dets, ma, mb, vol_snappy


def one_run(run, keep=True):
    lets = letters(run)
    got = refined(run)
    if got is None:
        say("%s: the matrix that carries T is not definite; no point reflection" % run)
        return None
    a, b, ea, eb, eq, rel, dets, ma, mb, vol_snappy = got
    import mpmath as mp
    wa, wb = psi_words(lets)
    lit_a, lit_b = word_matrix_mp(wa, ma, mb), word_matrix_mp(wb, ma, mb)
    literal = max(max(abs(lit_a[i, j] - ea * ((ma.H) ** -1)[i, j]), abs(lit_b[i, j] - eb * ((mb.H) ** -1)[i, j]))
                  for i in range(2) for j in range(2))
    say("%s" % run)
    say("  start from SnapPy's matrices of two fibre generators; signs e_a, e_b = %+d, %+d" % (ea, eb))
    say("  after refinement with 40 digits: |word_psi(x) x* - e_x| < 1e-30: %s; |word_psipsi(x) - x| < 1e-30: %s; |det - 1| < 1e-30: %s"
        % (eq < 1e-30, rel < 1e-30, dets < 1e-30))
    say("  psi(a), psi(b) written out as words by the task's rule (%d and %d letters) and multiplied out: equal to e_x (x*)^-1 to 1e-30: %s"
        % (len(wa), len(wb), literal < mp.mpf(10) ** -30))
    # the traces, with the lift and the mirror image fixed: Re tr a > 0, Re tr b > 0, Im tr a > 0
    ta, tb, tab = ma[0, 0] + ma[1, 1], mb[0, 0] + mb[1, 1], (ma * mb)[0, 0] + (ma * mb)[1, 1]
    sa, sb = (1 if mp.re(ta) > 0 else -1), (1 if mp.re(tb) > 0 else -1)
    ta, tb, tab = sa * ta, sb * tb, sa * sb * tab
    if mp.im(ta) < 0:
        ta, tb, tab = mp.conj(ta), mp.conj(tb), mp.conj(tab)
    traces = [mp.nstr(x, 30, strip_zeros=False) for t in (ta, tb, tab) for x in (mp.re(t), mp.im(t))]
    say("  tr a = %s %s i, tr b = %s %s i, tr a b = %s %s i" % tuple(
        mp.nstr(x, 16, strip_zeros=False) if k % 2 == 0 else ("+ " if x >= 0 else "- ") + mp.nstr(abs(x), 16, strip_zeros=False)
        for t in (ta, tb, tab) for k, x in enumerate((mp.re(t), mp.im(t)))))
    loop = a @ b @ np.linalg.inv(a) @ np.linalg.inv(b)
    ll, lt = lengths_of(loop[None])
    say("  the loop a b a^-1 b^-1: hermitian to 1e-12: %s; length %s, twist %s (the axis of N)"
        % (np.abs(loop - loop.conj().T).max() < 1e-12, f6(ll[0]), f6(abs(lt[0]))))

    # the polyhedron
    verts, fgens, fpar, fpts, tight, rad = domain(a, b)
    normal, off = fpts[:, 1:], fpts[:, 0] - 1
    nf = len(fgens)
    paired, n_edges, n_cycles, defect, classes_hom = edge_cycles(verts, fgens, fpar, fpts, tight)
    vol = sum(face_volume(verts[tight[:, i]], normal[i], off[i]) for i in range(nf))
    say("  polyhedron round the reflection point: %d faces, %d edges, %d vertices, radius %s; every face carried onto its mate: %s; %d edge cycles, angle sums off 2 pi by less than 1e-9: %s; the classes of the pairings are a homomorphism: %s"
        % (nf, n_edges, len(verts), f6(rad), paired, n_cycles, defect < 1e-9, classes_hom))
    say("  its volume %s; SnapPy's volume of N %s; equal to 1e-6: %s" % (f6(vol), f6(vol_snappy), abs(vol - vol_snappy) < 1e-6))

    # the three least lengths: first from short words, then the complete list
    words = short_words(a, b, 10)
    first = {}
    for c in NAMES:
        first[c] = min(l for w, cc, l, t in words if cc == c)
    m_cap = max(first.values()) + 0.05
    r_used = np.ceil(rad * 1000) / 1000
    cosh_d = np.cosh(r_used) ** 2 * np.cosh(m_cap) + np.sinh(r_used) ** 2
    d_max = np.arccosh(cosh_d)
    emats, epar, epts = closure(fgens, fpar, np.cosh(d_max + r_used + 0.05))
    # a and b are products of face pairings, with the classes (1, 0) and (0, 1)
    gens_in = True
    for g, want in ((a, (1, 0)), (b, (0, 1))):
        hit = [i for i in range(len(emats)) if min(np.abs(emats[i] - g).max(), np.abs(emats[i] + g).max()) < 1e-7]
        gens_in &= len(hit) == 1 and tuple(int(x) for x in epar[hit[0]]) == want
    inside = epts[:, 0] <= cosh_d
    emats, epar = emats[inside], epar[inside]
    ln, tw = lengths_of(emats)
    say("  a and b are products of face pairings, with the classes (1, 0) and (0, 1): %s" % gens_in)
    say("  every geodesic of length at most %s is the axis of an element moving the centre by at most %s; such elements listed: %d"
        % (f6(m_cap), f6(d_max), int(inside.sum()) - 1))
    row = {}
    for c in ((1, 0), (0, 1), (1, 1)):
        selc = (epar[:, 0] == c[0]) & (epar[:, 1] == c[1]) & (ln > 1e-9)
        least = ln[selc].min()
        at = np.where(selc & (ln < least + 1e-8))[0]
        # the distinct closed geodesics of that length in the class: axes that pass through the polyhedron, joined by face pairings
        axes = {}
        for i in at:
            e1, e2 = axis_ends(emats[i])
            if not chord_meets(e1, e2, normal, off):
                continue
            key = tuple(sorted([tuple(np.round(e1, 6) + 0.0), tuple(np.round(e2, 6) + 0.0)]))
            axes.setdefault(key, (emats[i], abs(tw[i])))
        keys = list(axes)
        parent = list(range(len(keys)))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        index = {k: n for n, k in enumerate(keys)}
        for n_, k in enumerate(keys):
            g = axes[k][0]
            for f in fgens:
                h = f @ g @ np.linalg.inv(f)
                e1, e2 = axis_ends(h)
                kk = tuple(sorted([tuple(np.round(e1, 6) + 0.0), tuple(np.round(e2, 6) + 0.0)]))
                if kk in index:
                    parent[find(n_)] = find(index[kk])
        comps = {}
        for n_, k in enumerate(keys):
            comps.setdefault(find(n_), []).append(axes[k][1])
        twists = sorted(set(round(float(t), 6) + 0.0 for ts in comps.values() for t in ts))
        signed = sorted(set(round(float(t), 5) + 0.0 for t in tw[at]))
        both = any(abs(t) > 1e-5 and abs(abs(t) - np.pi) > 1e-5 for t in signed)
        witness = min((len(w), w) for w, cc, l, t in words if cc == c and abs(l - least) < 1e-8)[1] \
            if any(cc == c and abs(l - least) < 1e-8 for w, cc, l, t in words) else "none of up to 10 letters"
        second = np.sort(ln[selc & (ln > least + 1e-8)])
        exact = None
        if not witness.startswith("none"):
            le, te = length_twist_mp(word_matrix_mp(witness, ma, mb))
            exact = (mp.nstr(le, 15, strip_zeros=False), mp.nstr(abs(te), 15, strip_zeros=False))
        row[c] = (least, twists, len(comps), both and len(set(np.sign(t) for t in signed)) == 2, witness,
                  second[0] if len(second) else None, exact)
        say("  class of %-2s: least length %s, twist %s (%s), closed geodesics of that length in the class: %d; a word: %s; least from words of up to 10 letters: %s"
            % (NAMES[c], f6(least), " ".join(f6(t) for t in twists),
               "both signs occur" if row[c][3] else "its own mirror image",
               len(comps), witness, f6(first[c])))
        if exact:
            say("               that word's length and twist with 40 digits, to 15: %s, %s" % exact)
    ls = [row[c][0] for c in ((1, 0), (0, 1), (1, 1))]
    pairs = (("a", "b", ls[0] - ls[1]), ("a", "ab", ls[0] - ls[2]), ("b", "ab", ls[1] - ls[2]))
    say("  largest ratio %s; %s" % (f6(max(ls) / min(ls)), "; ".join(
        "%s and %s %s" % (x, y, "equal to 1e-11" if abs(d) < 1e-11 else "differ by %s" % f6(abs(d))) for x, y, d in pairs)))
    return dict(run=run, vol=vol, rad=rad, row=row, traces=traces,
                ok=bool(paired and defect < 1e-9 and classes_hom and gens_in and abs(vol - vol_snappy) < 1e-6 and eq < 1e-30 and rel < 1e-30
                        and literal < mp.mpf(10) ** -30),
                a=a, b=b)


def control():
    """two planted errors: the refined pair of one mirror run on the equations of the other; and the same pair with
    a and b exchanged on its own equations. Both must fail."""
    run, other = "FFFLFLLLFLL", "FFFLLFLLLFL"
    lets = letters(run)
    a0, b0, vol, tried = snappy_start(run)
    got, smin, herm, definite, ea, eb = to_reflection_gauge(lets, a0, b0)
    a, b = fix_gauge(*got)
    a, b, res = refine_np(a, b, lets, ea, eb)

    def off(lets_, x, y):
        wx, wy = psi_eval(lets_, x, y)
        return max(min(np.abs(wx - star_inv(x)).max(), np.abs(wx + star_inv(x)).max()),
                   min(np.abs(wy - star_inv(y)).max(), np.abs(wy + star_inv(y)).max()))

    good, mirror, swapped = off(lets, a, b), off(letters(other), a, b), off(lets, b, a)
    print("the pair of %s on its own equations: off by less than 1e-9: %s" % (run, good < 1e-9))
    print("the same pair on the equations of %s: off by more than 0.1: %s" % (other, mirror > 0.1))
    print("the same pair with a and b exchanged, on its own equations: off by more than 0.1: %s" % (swapped > 0.1))
    if good < 1e-9 and mirror > 0.1 and swapped > 0.1:
        print("CONTROL: both planted errors are caught; exit 1")
        return 1
    print("CONTROL: a planted error was NOT caught")
    return 0


def main(argv):
    if argv and argv[0] == "control":
        return control()
    runs = argv or RUNS
    results = []
    for run in runs:
        results.append(one_run(run))
        say()
    ok = all(r is not None and r["ok"] for r in results)
    say("ALL CHECKS HOLD: %s" % ok)
    if not argv:
        (HERE / "own_holonomy_out.txt").write_text("\n".join(OUT) + "\n")
        rows = ["run\tvolume\tclass a\tclass b\tclass ab\ttwist a\ttwist b\ttwist ab\tlargest ratio"]
        for r in results:
            ls = [r["row"][c][0] for c in ((1, 0), (0, 1), (1, 1))]
            tws = [" ".join(f6(t) for t in r["row"][c][1]) for c in ((1, 0), (0, 1), (1, 1))]
            rows.append("\t".join([r["run"], f6(r["vol"])] + [f6(x) for x in ls] + tws + [f6(max(ls) / min(ls))]))
        (HERE / "own_three_lengths.tsv").write_text("\n".join(rows) + "\n")
        rows = ["run\tRe tr a\tIm tr a\tRe tr b\tIm tr b\tRe tr ab\tIm tr ab"]
        for r in results:
            rows.append("\t".join([r["run"]] + r["traces"]))
        (HERE / "own_holonomy.tsv").write_text("\n".join(rows) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
