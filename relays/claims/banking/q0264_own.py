"""Q0264 (refiles Q0250), banking seat V1 (fam1-v1-unset-04): this seat's own computation (standard library, mpmath, numpy, sympy).
The frozen census is read from data/census/census_le6_one_cusped.json and checked by SHA-256. Part 1: cusp shapes, the twisted
determinant D(a, b | tau) at the 2-torsion points, its Hessians, its maxima, and a 200 x 200 grid on every cusp. The displayed
covariance, symbolically and on S, T and products. Part 2: Fox calculus for Ad and for every SL(2, C) lift on 14 manifolds.
--control plants the claim that all 66 cusps are Z/2-locked; the comparison then fails and the script exits 1."""
import random
import numpy as np
import sympy as sp
import sys, itertools
import json, hashlib
import mpmath as mp

CENSUS = "data/census/census_le6_one_cusped.json"
CENSUS_SHA = "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"


def load_census():
    raw = open(CENSUS, "rb").read()
    ok = hashlib.sha256(raw).hexdigest() == CENSUS_SHA
    return ok, {m["name"]: m for m in json.loads(raw.decode("utf-8"))["manifolds"]}


def parse_tri(text):
    """(N, neighbors, perms, shapes0) from a SnapPy triangulation text; perms[t][f][v] = image of vertex v"""
    lines = [l.strip() for l in text.splitlines()]
    lines = [l for l in lines if l and not l.startswith("%")]
    # name, solution type, orientability, CS, cusp counts, cusp lines..., N
    i = 4
    nor, nnon = map(int, lines[i].split()); i += 1
    i += nor + nnon
    N = int(lines[i]); i += 1
    nb, pm, sh = [], [], []
    for t in range(N):
        nb.append([int(x) for x in lines[i].split()]); i += 1
        pm.append([[int(c) for c in p] for p in lines[i].split()]); i += 1
        i += 1          # cusp indices
        i += 4          # peripheral curves
        re_, im_ = lines[i].split(); i += 1
        sh.append(mp.mpc(mp.mpf(re_), mp.mpf(im_)))
    return N, nb, pm, sh


EVEN = {}
for (i, j) in [(a, b) for a in range(4) for b in range(4) if a != b]:
    k, l = [x for x in range(4) if x not in (i, j)]
    # (i, j, k, l) even?
    perm = [i, j, k, l]
    inv = sum(1 for a in range(4) for b in range(a + 1, 4) if perm[a] > perm[b])
    EVEN[(i, j)] = (k, l) if inv % 2 == 0 else (l, k)


def positions(z):
    return [mp.inf, mp.mpc(0), mp.mpc(1), z]


def edge_shape(z, i, j):
    """the shape parameter of edge (i, j) for a tetrahedron with z on edge 01"""
    e = frozenset((i, j))
    if e in (frozenset((0, 1)), frozenset((2, 3))):
        return z
    if e in (frozenset((0, 2)), frozenset((1, 3))):
        return 1 / (1 - z)
    return (z - 1) / z


def edge_classes(N, nb, pm):
    parent = {}
    def find(x):
        while parent.setdefault(x, x) != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for t in range(N):
        for i in range(4):
            for j in range(i + 1, 4):
                for f in range(4):
                    if f in (i, j):
                        continue
                    t2, p = nb[t][f], pm[t][f]
                    a, b = find((t, frozenset((i, j)))), find((t2, frozenset((p[i], p[j]))))
                    if a != b:
                        parent[a] = b
    cls = {}
    for t in range(N):
        for i in range(4):
            for j in range(i + 1, 4):
                cls.setdefault(find((t, frozenset((i, j)))), []).append((t, i, j))
    return sorted(cls.values())


def local_tri(z, v):
    """{w: position} of the vertex triangle at v, v sent to infinity"""
    p = positions(z)
    out = {}
    for w in range(4):
        if w == v:
            continue
        if v == 0:
            out[w] = p[w]
        else:
            out[w] = mp.mpc(0) if p[w] == mp.inf else 1 / (p[w] - p[v])
    return out


def develop(N, nb, pm, zs):
    """BFS development of the cusp: (placements, deck list [(tri, f, a, b)]) with deck x -> a x + b mapping existing to new"""
    placed = {(0, 0): local_tri(zs[0], 0)}
    order = [(0, 0)]
    deck = []
    k = 0
    while k < len(order):
        t, v = order[k]; k += 1
        P = placed[(t, v)]
        for f in range(4):
            if f == v:
                continue
            w1, w2 = [w for w in range(4) if w not in (v, f)]
            t2, p = nb[t][f], pm[t][f]
            v2 = p[v]
            L = local_tri(zs[t2], v2)
            a1, a2 = L[p[w1]], L[p[w2]]
            A = (P[w2] - P[w1]) / (a2 - a1)
            B = P[w1] - A * a1
            cand = {w: A * L[w] + B for w in L}
            key = (t2, v2)
            if key not in placed:
                placed[key] = cand
                order.append(key)
            else:
                E = placed[key]
                ws = sorted(E)
                aa = (cand[ws[1]] - cand[ws[0]]) / (E[ws[1]] - E[ws[0]])
                bb = cand[ws[0]] - aa * E[ws[0]]
                deck.append(((t, v), f, aa, bb))
    return placed, deck


def residuals(N, nb, pm, zs, classes, dk):
    r = []
    for c in classes[:-1]:
        r.append(mp.fsum(mp.log(edge_shape(zs[t], i, j)) for (t, i, j) in c) - 2j * mp.pi)
    _, deck = develop(N, nb, pm, zs)
    r.append(mp.log(deck[dk][2]))
    return r


def solve(text, dps=60, tol=None):
    mp.mp.dps = dps
    N, nb, pm, zs = parse_tri(text)
    classes = edge_classes(N, nb, pm)
    assert len(classes) == N
    # initial check of the convention
    for c in classes:
        s = mp.fsum(mp.log(edge_shape(zs[t], i, j)) for (t, i, j) in c)
        assert abs(s - 2j * mp.pi) < 1e-8, s
    _, deck = develop(N, nb, pm, zs)
    scale = max(abs(d[3]) for d in deck)
    dk = max(range(len(deck)), key=lambda q: abs(deck[q][3]))
    h = mp.mpf(10) ** (-(dps // 2))
    for it in range(40):
        r = residuals(N, nb, pm, zs, classes, dk)
        err = max(abs(x) for x in r)
        if err < mp.mpf(10) ** (-(dps - 8)):
            break
        J = mp.matrix(N, N)
        for k in range(N):
            z2 = list(zs); z2[k] = zs[k] + h
            r2 = residuals(N, nb, pm, z2, classes, dk)
            for q in range(N):
                J[q, k] = (r2[q] - r[q]) / h
        dz = mp.lu_solve(J, mp.matrix(r))
        zs = [zs[k] - dz[k] for k in range(N)]
    r = residuals(N, nb, pm, zs, classes, dk)
    return dict(N=N, nb=nb, pm=pm, zs=zs, classes=classes, res=max(abs(x) for x in r))


def lattice(N, nb, pm, zs):
    """(omega1, omega2, max linear-part defect, max lattice residual, area check) from the developed cusp"""
    placed, deck = develop(N, nb, pm, zs)
    adef = max(abs(d[2] - 1) for d in deck)
    trans = [d[3] for d in deck if abs(d[3]) > mp.mpf(10) ** -20]
    # Gauss reduction of the lattice generated by trans
    basis = []
    def reduce2(u, v):
        while True:
            if abs(u) > abs(v):
                u, v = v, u
            m = mp.nint(mp.re(v * mp.conj(u)) / abs(u) ** 2)
            if m == 0:
                return u, v
            v = v - m * u
    # build lattice by repeated reduction
    u = min(trans, key=abs)
    v = None
    for t in trans:
        if v is None:
            if abs(mp.im(t / u)) > 1e-10:
                v = t
            continue
    u, v = reduce2(u, v)
    changed = True
    while changed:
        changed = False
        for t in trans:
            # express t = x u + y v; if not integral, refine
            M = mp.matrix([[mp.re(u), mp.re(v)], [mp.im(u), mp.im(v)]])
            xy = mp.lu_solve(M, mp.matrix([mp.re(t), mp.im(t)]))
            x, y = xy[0], xy[1]
            if abs(x - mp.nint(x)) > 1e-12 or abs(y - mp.nint(y)) > 1e-12:
                # add t: reduce triple
                w = t - mp.floor(x) * u - mp.floor(y) * v
                cands = sorted([u, v, w, w - u, w - v], key=abs)
                u2 = cands[0]
                v2 = next(c for c in cands[1:] if abs(mp.im(c / u2)) > 1e-10)
                u, v = reduce2(u2, v2)
                changed = True
    resid = mp.mpf(0)
    for t in trans:
        M = mp.matrix([[mp.re(u), mp.re(v)], [mp.im(u), mp.im(v)]])
        xy = mp.lu_solve(M, mp.matrix([mp.re(t), mp.im(t)]))
        resid = max(resid, abs(xy[0] - mp.nint(xy[0])), abs(xy[1] - mp.nint(xy[1])))
    area_lat = abs(mp.im(mp.conj(u) * v))
    area_tri = mp.mpf(0)
    for P in placed.values():
        a, b, c = [P[w] for w in sorted(P)]
        area_tri += abs(mp.im(mp.conj(b - a) * (c - a))) / 2
    return u, v, adef, resid, area_lat, area_tri


def reduce_tau(u, v):
    tau = v / u
    if mp.im(tau) < 0:
        tau = -tau
    eps = mp.mpf(10) ** -26
    for _ in range(1000):
        tau = tau - mp.nint(mp.re(tau))
        if abs(tau) < 1 - eps:
            tau = -1 / tau
        else:
            break
    return tau


def pv(x):
    return mp.matrix([[1], [0]]) if x == mp.inf else mp.matrix([[x], [1]])

def frame(P1, P2, P3):
    """matrix A with A(inf)=P1, A(0)=P2, A(1)=P3"""
    a, b = pv(P1), pv(P2)
    c = pv(P3)
    M = mp.matrix([[a[0], b[0]], [a[1], b[1]]])
    l = mp.lu_solve(M, c)
    return mp.matrix([[l[0] * a[0], l[1] * b[0]], [l[0] * a[1], l[1] * b[1]]])

def mob(M, x):
    v = M * pv(x)
    return mp.inf if abs(v[1]) < mp.mpf(10) ** (-mp.mp.dps + 5) else v[0] / v[1]

def map3(src, dst):
    M = frame(*dst) * mp.inverse(frame(*src))
    d = mp.sqrt(mp.det(M))
    return M / d

def holonomy(N, nb, pm, zs):
    """generators (canonical non-tree faces), SL2 matrices (one sign choice), relator words [(gen, +-1)]"""
    base = [mp.inf, mp.mpc(0), mp.mpc(1)]
    g0 = mp.matrix([[2, mp.mpc(1, 1)], [mp.mpc(0.3, -0.7), 1]])     # generic move off infinity
    X = {0: [mob(g0, p) for p in [mp.inf, mp.mpc(0), mp.mpc(1), zs[0]]]}
    tree = set()
    order = [0]
    k = 0
    while k < len(order):
        t = order[k]; k += 1
        for f in range(4):
            t2, p = nb[t][f], pm[t][f]
            if t2 in X:
                continue
            ws = [w for w in range(4) if w != f]
            std = [mp.inf, mp.mpc(0), mp.mpc(1), zs[t2]]
            Nm = map3([std[p[w]] for w in ws], [X[t][w] for w in ws])
            X[t2] = [mob(Nm, std[u]) for u in range(4)]
            tree.add((t, f)); tree.add((t2, p[f]))
            order.append(t2)
    gens, mats = [], []
    for t in range(N):
        for f in range(4):
            if (t, f) in tree:
                continue
            t2, p = nb[t][f], pm[t][f]
            if (t2, p[f]) < (t, f):
                continue
            ws = [w for w in range(4) if w != f]
            M = map3([X[t2][p[w]] for w in ws], [X[t][w] for w in ws])
            gens.append((t, f)); mats.append(M)
    gi = {g: i for i, g in enumerate(gens)}
    def letter(t, f):
        if (t, f) in tree:
            return None
        if (t, f) in gi:
            return (gi[(t, f)], 1)
        t2, p = nb[t][f], pm[t][f]
        return (gi[(t2, p[f])], -1)
    # relators: walk around each edge class
    seen = set(); rels = []
    for t0 in range(N):
        for i0 in range(4):
            for j0 in range(i0 + 1, 4):
                if (t0, frozenset((i0, j0))) in seen:
                    continue
                word = []
                t, i, j = t0, i0, j0
                f = [x for x in range(4) if x not in (i, j)][0]
                while True:
                    seen.add((t, frozenset((i, j))))
                    l = letter(t, f)
                    if l:
                        word.append(l)
                    t2, p = nb[t][f], pm[t][f]
                    i, j = p[i], p[j]
                    other = [x for x in range(4) if x not in (i, j) and x != p[f]][0]
                    t, f = t2, other
                    if (t, frozenset((i, j))) == (t0, frozenset((i0, j0))) and f == [x for x in range(4) if x not in (i0, j0)][0]:
                        break
                    if (t, frozenset((i, j))) == (t0, frozenset((i0, j0))):
                        break
                rels.append(word)
    return gens, mats, rels

def evalw(word, mats, d):
    M = mp.eye(d)
    for g, e in word:
        M = M * (mats[g] if e == 1 else mp.inverse(mats[g]))
    return M

def sym2(A):
    a, b, c, d = A[0, 0], A[0, 1], A[1, 0], A[1, 1]
    return mp.matrix([[a * a, a * b, b * b], [2 * a * c, a * d + b * c, 2 * b * d], [c * c, c * d, d * d]])

def fox(rels, mats, d):
    r = len(mats); n = len(rels)
    inv = [mp.inverse(m) for m in mats]
    J = mp.matrix(d * n, d * r)
    for i, w in enumerate(rels):
        pre = mp.eye(d)
        for g, e in w:
            if e == 1:
                blk = pre
                pre = pre * mats[g]
            else:
                pre = pre * inv[g]
                blk = -pre
            for a in range(d):
                for b in range(d):
                    J[d * i + a, d * g + b] += blk[a, b]
    d0 = mp.matrix(d * r, d)
    for j, m in enumerate(mats):
        for a in range(d):
            for b in range(d):
                d0[d * j + a, b] = m[a, b] - (1 if a == b else 0)
    return J, d0


# ---------------------------------------------------------------- Q0264: this seat's own computation
CARD13 = ['m003', 'm010', 'm029', 'm116', 'm118', 'm119', 'm141', 'm160', 'm170', 'm180', 'm185', 's772', 's779']


def eta_abs(tau):
    q2 = mp.exp(2j * mp.pi * tau)
    prod, n = mp.mpf(1), 1
    while True:
        t = q2 ** n
        if abs(t) < mp.mpf(10) ** (-mp.mp.dps - 5):
            break
        prod *= (1 - t); n += 1
    return abs(mp.exp(1j * mp.pi * tau / 12) * prod)


def Dfun(tau):
    q = mp.exp(1j * mp.pi * tau)
    e = eta_abs(tau)
    def D(a, b):
        return (mp.exp(-mp.pi * a ** 2 * mp.im(tau)) * abs(mp.jtheta(1, mp.pi * (b - a * tau), q)) / e) ** 2
    return D


def dgrid(tau, n):
    """D on the n x n grid of (a, b), a in [-1/2, 1/2), b in [0, 1), in double precision, by the sine series of theta_1"""
    a = (np.arange(n) - n // 2) / n; b = np.arange(n) / n
    y = tau.imag; m = np.arange(24)
    eta = abs(np.exp(1j * np.pi * tau / 12) * np.prod(1 - np.exp(2j * np.pi * tau * np.arange(1, 60))))
    tot = np.zeros((n, n), dtype=complex)
    for k in m:
        c = (-1.0) ** k * np.exp(1j * np.pi * tau * (k + .5) ** 2)
        for sg in (1, -1):                                      # 2 sin((2k+1) pi z) = -i (e^+ - e^-), z = b - a tau
            tot += -1j * sg * c * np.outer(np.exp(-sg * 1j * np.pi * (2 * k + 1) * a * tau), np.exp(sg * 1j * np.pi * (2 * k + 1) * b))
    return a, b, (np.exp(-np.pi * a * a * y)[:, None] * np.abs(tot) / eta) ** 2


def hess(D, a, b):
    h11 = mp.diff(D, (a, b), (2, 0)); h22 = mp.diff(D, (a, b), (0, 2)); h12 = mp.diff(D, (a, b), (1, 1))
    return h11, h12, h22


def lam_max(h):
    h11, h12, h22 = h
    return (h11 + h22) / 2 + mp.sqrt(((h11 - h22) / 2) ** 2 + h12 ** 2)


def newton_max(D, a, b, steps=60):
    for _ in range(steps):
        g1 = mp.diff(D, (a, b), (1, 0)); g2 = mp.diff(D, (a, b), (0, 1))
        h11, h12, h22 = hess(D, a, b)
        det = h11 * h22 - h12 ** 2
        da = (h22 * g1 - h12 * g2) / det; db = (-h12 * g1 + h11 * g2) / det
        a, b = a - da, b - db
        if abs(da) + abs(db) < mp.mpf(10) ** (-mp.mp.dps + 10):
            break
    g = mp.sqrt(mp.diff(D, (a, b), (1, 0)) ** 2 + mp.diff(D, (a, b), (0, 1)) ** 2)
    return a, b, g


def part1(C, cohort, control):
    out = {}
    for n in cohort:
        mp.mp.dps = 60
        S = solve(C[n]["triangulation"], dps=60)
        u, v, adef, res, al, at = lattice(S["N"], S["nb"], S["pm"], S["zs"])
        tau = reduce_tau(u, v)
        mp.mp.dps = 40
        tau = mp.mpc(tau)
        D = Dfun(tau)
        tor = [(mp.mpf(1) / 2, mp.mpf(0)), (mp.mpf(0), mp.mpf(1) / 2), (mp.mpf(1) / 2, mp.mpf(1) / 2)]
        vals = [D(a, b) for a, b in tor]
        jac = abs(vals[0] * vals[1] * vals[2] - 4)
        top = max(vals)
        tied = [k for k in range(3) if abs(vals[k] - top) < mp.mpf(10) ** -25]
        hs = [hess(D, *tor[k]) for k in range(3)]
        kinds = sorted((1 if h[0] * h[2] - h[1] ** 2 > 0 and h[0] < 0 else (-1 if h[0] * h[2] - h[1] ** 2 < 0 else 0)) for h in hs)
        dets = min(abs(h[0] * h[2] - h[1] ** 2) for h in hs)
        lams = [lam_max(hs[k]) for k in tied]
        signs = set(1 if l > 0 else -1 for l in lams)
        # global maximum: a grid, then Newton from its best point
        ga, gb, Vg = dgrid(complex(tau), 200)
        k0 = np.unravel_index(int(np.argmax(Vg)), Vg.shape)
        starts = [(mp.mpf(int(k0[0]) - 100) / 200, mp.mpf(int(k0[1])) / 200)]
        nbrs = [np.roll(np.roll(Vg, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0)]
        gpk = [(int(i), int(j)) for i, j in np.argwhere(np.all([Vg > x for x in nbrs], axis=0))]
        gridmax = float(Vg.max())
        if signs == {1}:
            # also from the 2-torsion point, displaced both ways along the unstable eigenvector of its Hessian
            a0, b0 = tor[tied[0]]
            h11, h12, h22 = hess(D, a0, b0)
            lm = lam_max((h11, h12, h22))
            ev = (h12, lm - h11) if abs(h12) > mp.mpf(10) ** -30 else ((1, 0) if h11 > h22 else (0, 1))
            nv = mp.sqrt(ev[0] ** 2 + ev[1] ** 2)
            for sgn in (1, -1):
                starts.append((a0 + sgn * mp.mpf("0.05") * ev[0] / nv, b0 + sgn * mp.mpf("0.05") * ev[1] / nv))
        cands = []
        for a, b in starts:
            a, b, g = newton_max(D, a, b)
            cands.append((D(a, b), a, b, g, lam_max(hess(D, a, b))))
        good = [c for c in cands if c[4] < 0 and c[3] < mp.mpf(10) ** -25]
        Dmax, a, b, g, lpk = max(good or cands, key=lambda c: c[0])
        # where each local maximum of the grid leads: a 2-torsion point (exactly on the grid) or, by Newton, a critical point
        same = lambda P_, Q_: all(abs(x - y - mp.nint(x - y)) < mp.mpf(10) ** -20 for x, y in zip(P_, Q_))
        leads = []
        for i, j in gpk:
            if i % 100 == 0 and j % 100 == 0:
                leads.append("2-torsion maximum" if (abs(i - 100) / 200, j / 200) == tuple(float(x) for x in tor[tied[0]]) and signs == {-1} else "2-torsion saddle")
            else:
                A_, B_, g_ = newton_max(D, mp.mpf(i - 100) / 200, mp.mpf(j) / 200)
                leads.append("maximum" if g_ < mp.mpf(10) ** -25 and (same((A_, B_), (a, b)) or same((A_, B_), (-a, -b))) else "elsewhere")
        out[n] = dict(leads=sorted(leads), kinds=kinds, dets=dets, N=S["N"], res=S["res"], adef=adef, lres=res, area=abs(al - at), tau=tau, jac=jac, signs=signs,
                      ntied=len(tied), gridmax=gridmax, Dmax=Dmax, top=top, grad=g, lpk=lpk, peak=(a, b))
    return out


def part2(C, names):
    out = {}
    for n in names:
        mp.mp.dps = 50
        S = solve(C[n]["triangulation"], dps=60)
        mp.mp.dps = 50
        gens, mats, rels = holonomy(S["N"], S["nb"], S["pm"], S["zs"])
        r = len(mats)
        sgn = []
        for w in rels:
            P = evalw(w, mats, 2)
            sgn.append(1 if mp.mnorm(P - mp.eye(2), 1) < mp.mpf(10) ** -30 else (-1 if mp.mnorm(P + mp.eye(2), 1) < mp.mpf(10) ** -30 else 0))
        assert 0 not in sgn
        lifts = []
        for eps in itertools.product([1, -1], repeat=r):
            okl = True
            for w, s in zip(rels, sgn):
                pr = s
                for g, e in w:
                    pr *= eps[g]
                if pr != 1:
                    okl = False; break
            if okl:
                lifts.append(eps)
        # adjoint
        mp.mp.dps = 40
        A = [sym2(m) for m in mats]
        J, d0 = fox(rels, A, 3)
        jd = mp.mnorm(J * d0, 1)
        sJ = sorted(mp.svd_c(J, compute_uv=False))
        null = 3 * r - sum(1 for s in sJ if s > mp.mpf(10) ** -20)
        smallJ = [s for s in sJ if s > mp.mpf(10) ** -20]
        M1 = fox_m1(J, d0)
        s1 = sorted(mp.svd_c(M1, compute_uv=False))
        h1 = sum(1 for s in s1 if s < mp.mpf(10) ** -20)
        gapA = min(smallJ) if smallJ else mp.mpf(0)
        # spin lifts on C^2
        minsv = []
        jds = []
        for eps in lifts:
            B = [eps[k] * mats[k] for k in range(r)]
            J2, d2 = fox(rels, B, 2)
            jds.append(mp.mnorm(J2 * d2, 1))
            s0 = mp.svd_c(d2, compute_uv=False)
            sm = mp.svd_c(fox_m1(J2, d2), compute_uv=False)
            minsv.append(min(min(s0), min(sm)))
        # unitary scrambling of the adjoint and of the first lift
        def cayley(d):
            Hh = mp.matrix(d, d)
            for i in range(d):
                Hh[i, i] = mp.mpf(i + 1) / 7 - mp.mpf("0.4")
                for j in range(i + 1, d):
                    Hh[i, j] = mp.mpc(mp.mpf(i + 2 * j) / 9, mp.mpf(j - i) / 5)
                    Hh[j, i] = mp.conj(Hh[i, j])
            return (mp.eye(d) + 1j * Hh) * mp.inverse(mp.eye(d) - 1j * Hh)
        U2, U3 = cayley(2), cayley(3)
        Bs = [lifts[0][k] * mats[k] for k in range(r)]
        Bu = [U2 * m * mp.inverse(U2) for m in Bs]
        As = [sym2(m) for m in mats]
        Au = [U3 * m * mp.inverse(U3) for m in As]
        drift = mp.mpf(0)
        for X, Y in ((Bs, Bu), (As, Au)):
            d = X[0].rows
            Ja, da = fox(rels, X, d); Jb, db = fox(rels, Y, d)
            for P, Q in ((Ja, Jb), (da, db), (fox_m1(Ja, da), fox_m1(Jb, db))):
                sa = sorted(mp.svd_c(P, compute_uv=False)); sb = sorted(mp.svd_c(Q, compute_uv=False))
                drift = max(drift, max(abs(x - y) for x, y in zip(sa, sb)))
        out[n] = dict(r=r, N=len(rels), lifts=len(lifts), jd=max([jd] + jds), null=null, h1=h1, gapA=gapA,
                      minsv=min(minsv), drift=drift)
    return out


def fox_m1(J, d0):
    rows = d0.rows
    M = mp.matrix(rows, d0.cols + J.rows)
    for i in range(rows):
        for j in range(d0.cols):
            M[i, j] = d0[i, j]
        for j in range(J.rows):
            M[i, d0.cols + j] = mp.conj(J[j, i])
    return M


def z2_rank(h):
    """|H^1(M; Z/2)| from a homology string such as 'Z/2 + Z/4 + Z'"""
    k = 0
    for part in h.replace(" ", "").split("+"):
        if part == "Z":
            k += 1
        elif part.startswith("Z/") and int(part[2:]) % 2 == 0:
            k += 1
    return 2 ** k


def covariance():
    """D((a, b) M | tau') = D(a, b | tau), (a, b) M = (a p + b r, a q + b s), tau' = (s tau + q)/(r tau + p), as the card displays it:
    the identity behind it in symbols; then D itself on S, T, TS, TST and on random products at random points; and what is drawn from it"""
    A, B, P, Q, R, S_, T_ = sp.symbols("a b p q r s t")
    z2 = (A * Q + B * S_) - (A * P + B * R) * (S_ * T_ + Q) / (R * T_ + P)
    sym = sp.simplify(z2 * (R * T_ + P) - (B - A * T_) * (P * S_ - Q * R)) == 0
    mp.mp.dps = 40
    rnd = random.Random(264)
    mulm = lambda X, Y: (X[0] * Y[0] + X[1] * Y[2], X[0] * Y[1] + X[1] * Y[3], X[2] * Y[0] + X[3] * Y[2], X[2] * Y[1] + X[3] * Y[3])
    MS, MT = (0, -1, 1, 0), (1, 1, 0, 1)
    named = [("S", MS), ("T", MT), ("TS", mulm(MT, MS)), ("TST", mulm(mulm(MT, MS), MT))]
    for k in range(12):
        M = (1, 0, 0, 1)
        for _ in range(rnd.randint(3, 9)):
            M = mulm(M, rnd.choice([MS, MT, (1, -1, 0, 1)]))
        named.append(("w%d" % k, M))
    out, taus = {}, []
    tau = mp.mpc("0.2", "1.3"); a, b = mp.mpf("0.23"), mp.mpf("0.41")
    for name, (p, q, r, s) in named:
        assert p * s - q * r == 1
        if name[0] == "w":
            tau = mp.mpc(rnd.uniform(-.5, .5), rnd.uniform(.9, 2.5)); a, b = mp.mpf(rnd.uniform(.05, .95)), mp.mpf(rnd.uniform(.05, .95))
        t2 = (s * tau + q) / (r * tau + p)
        a2, b2 = a * p + b * r, a * q + b * s
        # D has period 1 in a and b up to the exact quasi-periodicity of theta_1; reduce a and b first
        out[name] = abs(Dfun(t2)(a2 - mp.nint(a2), b2 - mp.nint(b2)) - Dfun(tau)(a - mp.nint(a), b - mp.nint(b))) < mp.mpf(10) ** -25
    tau = mp.mpc("0.2", "1.3"); a, b = mp.mpf("0.23"), mp.mpf("0.41")
    # -(1/4 pi) ln D is a Green function: d^2 of ln D in the flat metric is constant away from 0
    y = mp.im(tau)
    lap = []
    for aa, bb in ((a, b), (mp.mpf("0.6"), mp.mpf("0.15")), (mp.mpf("0.5"), mp.mpf("0.5"))):
        f = lambda u, v: mp.log(Dfun(tau)(u, v))
        faa, fab, fbb = mp.diff(f, (aa, bb), (2, 0)), mp.diff(f, (aa, bb), (1, 1)), mp.diff(f, (aa, bb), (0, 2))
        # z = b - a tau = X + iY: a = -Y/y, b = X - Y x/y with x = Re tau
        x = mp.re(tau)
        lap.append(fbb + (faa + 2 * x * fab + x * x * fbb) / y ** 2)
    return sym, out, max(abs(v - lap[0]) for v in lap) < mp.mpf(10) ** -12 and abs(lap[0] + 4 * mp.pi / y) < mp.mpf(10) ** -12


def in_three_bases(tau):
    """the 2-torsion values, the inertia at the largest and the maximum on a grid, for three bases of the lattice of one cusp"""
    rows = []
    for p, q, r, s in ((1, 0, 0, 1), (1, 1, 0, 1), (1, -1, 1, 0)):
        t2 = (s * tau + q) / (r * tau + p); D = Dfun(t2); h = mp.mpf(1) / 2
        pts = [(h, mp.mpf(0)), (mp.mpf(0), h), (h, h)]
        v = [D(*x) for x in pts]; k = max(range(3), key=lambda i: v[i]); H = hess(D, *pts[k])
        rows.append((sorted(v), 1 if lam_max(H) > 0 else -1, float(dgrid(complex(t2), 200)[2].max())))
    return (all(abs(x - y) < mp.mpf(10) ** -30 for r_ in rows for x, y in zip(r_[0], rows[0][0])) and len({r_[1] for r_ in rows}) == 1
            and max(r_[2] for r_ in rows) - min(r_[2] for r_ in rows) < 2e-3)


def main():
    control = "--control" in sys.argv[1:]
    ok, C = load_census()
    cohort = sorted(n for n in C if C[n]["tetrahedra"] <= 4) + ["s447", "s772", "s779"]
    P1 = part1(C, cohort, control)
    locked = [n for n in cohort if P1[n]["signs"] == {-1}]
    saddle = [n for n in cohort if P1[n]["signs"] == {1}]
    mixed = [n for n in cohort if len(P1[n]["signs"]) > 1]
    eps40 = mp.mpf(10) ** -40
    print("cohort", len(cohort), "census sha256 ok", ok)
    for n in cohort:
        x = P1[n]
        print(n, x["N"], "tau", mp.nstr(x["tau"], 15), "jac", mp.nstr(x["jac"], 3), "signs", sorted(x["signs"]), "tied", x["ntied"],
              "Dmax", mp.nstr(x["Dmax"], 12), "top2tor", mp.nstr(x["top"], 12), "peak", mp.nstr(x["peak"][0], 8), mp.nstr(x["peak"][1], 8),
              "grad", mp.nstr(x["grad"], 3), "lpk", mp.nstr(x["lpk"], 5))
    geo_ok = all(P1[n]["res"] < eps40 and P1[n]["adef"] < eps40 and P1[n]["lres"] < mp.mpf(10) ** -30 and P1[n]["area"] < eps40 for n in cohort)
    jac_ok = all(P1[n]["jac"] < mp.mpf(10) ** -30 for n in cohort)
    lock_global = [n for n in locked if P1[n]["Dmax"] <= P1[n]["top"] + mp.mpf(10) ** -30]
    sad_ok = [n for n in saddle if P1[n]["grad"] < mp.mpf(10) ** -25 and P1[n]["lpk"] < 0 and P1[n]["Dmax"] > P1[n]["top"] + mp.mpf(10) ** -10]
    m3 = P1["m003"]
    m3_ok = abs(m3["Dmax"] - mp.sqrt(3)) < mp.mpf(10) ** -30 and all(abs(3 * c - mp.nint(3 * c)) < mp.mpf(10) ** -30 for c in m3["peak"])
    s772 = int(mp.nint(P1["s772"]["Dmax"] * 10 ** 8))
    claimed = CARD13 if not control else []
    print("DECISIVE: Q0264 part 1: %d cusps (63 with N <= 4 plus s447, s772, s779); gluing, completeness, lattice and area residuals < 1e-30 on all: %s; "
          "Jacobi product D(1/2,0) D(0,1/2) D(1/2,1/2) = 4 to < 1e-30 on all: %s" % (len(cohort), geo_ok, jac_ok))
    print("DECISIVE: Q0264 part 1: Hessian at the largest 2-torsion value negative-definite on %d, indefinite on %d, mixed over ties on %d; "
          "the indefinite list %s; equal to the card's 13: %s; m004 locked: %s; s447 locked: %s" %
          (len(locked), len(saddle), len(mixed), ",".join(saddle), saddle == sorted(claimed), "m004" in locked, "s447" in locked))
    print("DECISIVE: Q0264 part 1: global maximum at the 2-torsion point on %d of %d locked; Newton maxima with ||grad|| < 1e-25, negative-definite "
          "Hessian and value above the 2-torsion one on %d of %d saddles; m003 maximum sqrt(3) to < 1e-30 at a 3-torsion point: %s; "
          "s772 round(1e8 D_max) = %d" % (len(lock_global), len(locked), len(sad_ok), len(saddle), m3_ok, s772))
    re_ = {n: abs(mp.re(P1[n]["tau"])) for n in cohort}
    hi = [n for n in saddle if re_[n] >= mp.mpf("0.4499")]
    lo = [(n, mp.nstr(re_[n], 6)) for n in saddle if re_[n] < mp.mpf("0.4499")]
    hil = [n for n in locked if re_[n] >= mp.mpf("0.4499")]
    clause = len(hi) == 10 and lo == [("m141", "0.413978"), ("m170", "0.394545"), ("m185", "0.350753")] and hil == ["m015", "m035", "m038"]
    print("DECISIVE: Q0264 part 1: |Re tau| >= 0.4499 on %d of the 13; below it %s; locked cusps above it %s: %s" % (len(hi), lo, hil, clause))
    index = all(P1[n]["kinds"] == [-1, -1, 1] for n in locked) and all(P1[n]["kinds"] == [-1, -1, -1] for n in saddle)
    nondeg = min(P1[n]["dets"] for n in cohort) > mp.mpf(10) ** -4
    print("DECISIVE: Q0264 part 1: the three 2-torsion points are nondegenerate on all 66: %s; one maximum and two saddles on every locked cusp, "
          "three saddles on every other: %s" % (nondeg, index))
    sym, cov, green = covariance()
    bases = all(in_three_bases(P1[n]["tau"]) for n in ("m141", "m015", "s772"))
    print("DECISIVE: Q0264 definitions: b' - a' tau' = (b - a tau)/(r tau + p) for p s - q r = 1, in symbols: %s; D((a, b) M | tau') = D(a, b | tau) as displayed, tau' = (s tau + q)/(r tau + p): "
          "S %s, T %s, TS %s, TST %s, 12 random products at random points %s; ln D has constant Laplacian -4 pi/Im tau away from 0: %s; the 2-torsion values, the inertia and the maximum agree in three bases on m141, m015, s772: %s" %
          (sym, cov["S"], cov["T"], cov["TS"], cov["TST"], all(v for k, v in cov.items() if k[0] == "w"), green, bases))
    mended = sym and all(cov.values()) and bases
    over = max(P1[n]["gridmax"] - float(P1[n]["Dmax"]) for n in cohort); under = max(float(P1[n]["Dmax"]) - P1[n]["gridmax"] for n in cohort)
    grid_ok = (over < 1e-9 and under < 2e-3 and all(P1[n]["leads"] == ["2-torsion maximum"] for n in locked)
               and all("maximum" in P1[n]["leads"] and set(P1[n]["leads"]) <= {"maximum", "2-torsion saddle"} for n in saddle))
    print("DECISIVE: Q0264 a 200 x 200 grid on each of the 66 cusps, without the cited theorem: nowhere above the stated maximum, which it reaches to 0.002; every local maximum of the grid is the "
          "2-torsion maximum on the 53, and on the 13 leads by Newton to the stated maximum or its antipode, or is a 2-torsion saddle: %s" % grid_ok)
    names = sorted(n for n in C if C[n]["tetrahedra"] <= 3) + ["s447", "s772", "s779"]
    P2 = part2(C, names)
    for n in names:
        x = P2[n]
        print(n, "r", x["r"], "rels", x["N"], "lifts", x["lifts"], "H1(Z2)", z2_rank(C[n]["homology"]), "nullAd", x["null"], "h1Ad", x["h1"],
              "minsv lifts", mp.nstr(x["minsv"], 5), "gapAd", mp.nstr(x["gapA"], 5), "Jd0", mp.nstr(x["jd"], 3), "drift", mp.nstr(x["drift"], 3))
    tot = sum(P2[n]["lifts"] for n in names)
    z2ok = all(P2[n]["lifts"] == z2_rank(C[n]["homology"]) for n in names)
    print("DECISIVE: Q0264 part 2: %d manifolds (11 with N <= 3 plus s447, s772, s779); r = N + 1 generators on all: %s; ||J d_0|| < 1e-30 on all: %s; "
          "unitary drift of singular values < 1e-30 on all: %s; Ad right nullity 4 on %d, dim H^1(Ad) = 1 on %d; SL(2, C) lifts %d in all, "
          "equal to |H^1(M; Z/2)| on each: %s; lifts with a harmonic mode (smallest singular value < 1e-10) %d" %
          (len(names), all(P2[n]["r"] == P2[n]["N"] + 1 for n in names), all(P2[n]["jd"] < mp.mpf(10) ** -30 for n in names),
           all(P2[n]["drift"] < mp.mpf(10) ** -30 for n in names), sum(P2[n]["null"] == 4 for n in names), sum(P2[n]["h1"] == 1 for n in names),
           tot, z2ok, sum(1 for n in names if P2[n]["minsv"] < mp.mpf(10) ** -10)))
    good = (grid_ok and clause and index and nondeg and mended and green and ok and geo_ok and jac_ok and saddle == sorted(claimed) and len(locked) == 53 and not mixed and "m004" in locked and "s447" in locked
            and len(lock_global) == len(locked) and len(sad_ok) == len(saddle) and m3_ok and s772 == 201466533
            and tot == 36 and all(P2[n]["null"] == 4 and P2[n]["h1"] == 1 for n in names) and all(P2[n]["minsv"] > mp.mpf(10) ** -10 for n in names))
    print("agreement with the card on every item:", good)
    if not good:
        print("a check failed: see above")
        sys.exit(1)


if __name__ == "__main__":
    main()
