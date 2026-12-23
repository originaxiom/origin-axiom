"""Q0263 (refiles Q0257), banking seat V1 (fam1-v1-unset-04): this seat's own computation (standard library, mpmath, numpy).
The frozen census is read from data/census/census_le6_one_cusped.json and checked by SHA-256. Shapes are solved from the
stored triangulations; amphicheirality is certified by orientation-reversing combinatorial automorphisms of the stored or
canonised (2-3 moves across concave faces, by Weeks' tilt sums) triangulation, and each is lifted to an explicit z -> C conj(z)
with the words it induces; chirality by a strictly convex canonical triangulation with none, or by the horoball pattern.
--control plants an orientation-reversing automorphism on s725's stored triangulation; the comparison then fails and the
script exits 1."""
import cmath, math, sys, itertools
import json, hashlib
import mpmath as mp
import numpy as np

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

def holonomy(N, nb, pm, zs, full=False):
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
    return (gens, mats, rels, X, tree, letter) if full else (gens, mats, rels)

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

# ---------------------------------------------------------------- Q0222 pieces
PERMS = list(itertools.permutations(range(4)))


def parity(p):
    return sum(1 for a in range(4) for b in range(a + 1, 4) if p[a] > p[b]) % 2


def compose(p, q):
    """p after q"""
    return tuple(p[q[i]] for i in range(4))


def automorphisms(N, nb, pm, odd=True):
    """all combinatorial automorphisms (phi, sigma) of the triangulation with sigma of the given parity"""
    found = []
    for t0 in range(N):
        for s0 in PERMS:
            if parity(s0) != (1 if odd else 0):
                continue
            phi = {0: t0}; sig = {0: s0}; queue = [0]; okk = True
            while queue and okk:
                t = queue.pop()
                for f in range(4):
                    t2, p = nb[t][f], tuple(pm[t][f])
                    u = phi[t]; s = sig[t]
                    u2, q = nb[u][s[f]], tuple(pm[u][s[f]])
                    s2 = compose(compose(q, s), tuple(p.index(i) for i in range(4)))   # sigma_t2 = q s p^-1
                    if t2 in phi:
                        if phi[t2] != u2 or sig[t2] != s2:
                            okk = False; break
                    else:
                        if u2 in phi.values():
                            okk = False; break
                        phi[t2] = u2; sig[t2] = s2; queue.append(t2)
            if okk and len(phi) == N:
                found.append((tuple(phi[t] for t in range(N)), tuple(sig[t] for t in range(N))))
    return found


def tilts(N, nb, pm, zs):
    """Weeks' tilt sums per glued face pair {(t, f), (t2, f2)}: R_f - sum_j R_j cos(theta_fj), summed over the two sides"""
    placed, deck = develop(N, nb, pm, zs)
    R = {}
    for (t, v), P in placed.items():
        a, b, c = [P[w] for w in sorted(P)]
        la, lb, lc = abs(b - c), abs(a - c), abs(a - b)
        area = abs(mp.im(mp.conj(b - a) * (c - a))) / 2
        R[(t, v)] = la * lb * lc / (4 * area)
    # normalise the cusp area to 1 (sign-neutral; magnitudes in one fixed scale)
    area = mp.fsum(abs(mp.im(mp.conj(P[sorted(P)[1]] - P[sorted(P)[0]]) * (P[sorted(P)[2]] - P[sorted(P)[0]]))) / 2 for P in placed.values())
    sc = 1 / mp.sqrt(area)
    def tilt(t, f):
        s = R[(t, f)]
        for j in range(4):
            if j != f:
                s -= R[(t, j)] * mp.cos(mp.arg(edge_shape(zs[t], f, j)))
        return s * sc
    out = {}
    for t in range(N):
        for f in range(4):
            t2, p = nb[t][f], pm[t][f]
            key = min((t, f), (t2, p[f]))
            out[key] = tilt(t, f) + tilt(t2, p[f])
    return out


def cusp_tau(text, dps=30):
    S = solve(text, dps=dps)
    u, v, adef, res, al, at = lattice(S["N"], S["nb"], S["pm"], S["zs"])
    return S, reduce_tau(u, v), max(S["res"], adef, res, abs(al - at))


def mirror_screen(tau, tol):
    """can the lattice <1, tau> be similar to its mirror? (reduced tau: Re tau in {0, +-1/2} or |tau| = 1)"""
    x = mp.re(tau)
    return abs(x) < tol or abs(abs(x) - mp.mpf(1) / 2) < tol or abs(abs(tau) - 1) < tol


def quick_tau(text):
    """the reduced cusp modulus from the stored shapes, in double precision, with the worst gluing and completeness defect"""
    N, nb, pm, zs = parse_tri(text)
    z = [complex(x) for x in zs]
    pos = [(None, 0j, 1 + 0j, w) for w in z]
    shp = lambda w, i, j: w if {i, j} in ({0, 1}, {2, 3}) else (1 / (1 - w) if {i, j} in ({0, 2}, {1, 3}) else (w - 1) / w)
    bad = max(abs(sum(cmath.log(shp(z[t], i, j)) for t, i, j in c) - 2j * math.pi) for c in edge_classes(N, nb, pm))
    def local(t, v):
        p = pos[t]
        return {w: p[w] if v == 0 else (0j if p[w] is None else 1 / (p[w] - p[v])) for w in range(4) if w != v}
    placed = {(0, 0): local(0, 0)}; order = [(0, 0)]; trans = []
    for t, v in order:
        P = placed[(t, v)]
        for f in range(4):
            if f == v: continue
            w1, w2 = [w for w in range(4) if w not in (v, f)]
            t2, p = nb[t][f], pm[t][f]; L = local(t2, p[v])
            A = (P[w2] - P[w1]) / (L[p[w2]] - L[p[w1]]); B = P[w1] - A * L[p[w1]]
            cand = {w: A * x + B for w, x in L.items()}; key = (t2, p[v])
            if key not in placed:
                placed[key] = cand; order.append(key)
            else:
                E = placed[key]; ws = sorted(E); aa = (cand[ws[1]] - cand[ws[0]]) / (E[ws[1]] - E[ws[0]])
                bad = max(bad, abs(aa - 1)); b0 = cand[ws[0]] - E[ws[0]]
                if abs(b0) > 1e-7: trans.append(b0)
    # a basis of the lattice the translations generate: reduce, and add any translation that is not yet a combination
    def red(u, v):
        while True:
            if abs(u) > abs(v): u, v = v, u
            m = round((v * u.conjugate()).real / abs(u) ** 2)
            if m == 0: return u, v
            v -= m * u
    u = min(trans, key=abs); v = min((t for t in trans if abs((t / u).imag) > 1e-7), key=abs); u, v = red(u, v)
    again = True
    while again:
        again = False
        for t in trans:
            det = (u.conjugate() * v).imag; x, y = (t.conjugate() * v).imag / det, (u.conjugate() * t).imag / det
            if abs(x - round(x)) > 1e-6 or abs(y - round(y)) > 1e-6:
                w = t - math.floor(x) * u - math.floor(y) * v
                c = sorted((k for k in (u, v, w, w - u, w - v) if abs(k) > 1e-7), key=abs)
                u, v = red(c[0], next(k for k in c[1:] if abs((k / c[0]).imag) > 1e-7)); again = True
    area = sum(abs(((P[b] - P[a]).conjugate() * (P[c] - P[a])).imag) / 2 for P in placed.values() for a, b, c in [sorted(P)])
    bad = max(bad, abs(abs((u.conjugate() * v).imag) / area - 1))
    tau = v / u
    if tau.imag < 0: tau = -tau
    for _ in range(200):
        tau -= round(tau.real)
        if abs(tau) < 1 - 1e-10: tau = -1 / tau
        else: break
    return tau, bad


def two_three(N, nb, pm, zs, t, f):
    """the 2-3 move across face f of tet t: (N+1, nb, pm, initial shapes)"""
    A, fa = t, f
    B, pAB = nb[t][f], tuple(pm[t][f])
    fb = pAB[fa]
    assert A != B
    tri = [w for w in range(4) if w != fa]            # a, b, c as A's labels
    # positions: A standard frame; B's apex by the face map
    PA = positions(zs[A])
    std = positions(zs[B])
    # B's vertex pAB[w] sits at PA[w] for w on the face
    from_ = [std[pAB[w]] for w in tri]
    to = [PA[w] for w in tri]
    def moeb3(src, dst):
        def F(P1, P2, P3):
            def pvv(x):
                return mp.matrix([[1], [0]]) if x == mp.inf else mp.matrix([[x], [1]])
            a, b, c = pvv(P1), pvv(P2), pvv(P3)
            M = mp.matrix([[a[0], b[0]], [a[1], b[1]]])
            l = mp.lu_solve(M, c)
            return mp.matrix([[l[0] * a[0], l[1] * b[0]], [l[0] * a[1], l[1] * b[1]]])
        return F(*dst) * mp.inverse(F(*src))
    M = moeb3(from_, to)
    v = M * (mp.matrix([[1], [0]]) if std[fb] == mp.inf else mp.matrix([[std[fb]], [1]]))
    PS = mp.inf if abs(v[1]) < mp.mpf(10) ** (-mp.mp.dps + 5) else v[0] / v[1]
    label_pos = {"N": PA[fa], "S": PS}
    for w in tri:
        label_pos[w] = PA[w]
    a, b, c = tri
    newtets = [("N", "S", a, b), ("N", "S", b, c), ("N", "S", c, a)]
    def zof(lab):
        P = [label_pos[x] for x in lab]
        if P[0] == mp.inf:
            return (P[3] - P[1]) / (P[2] - P[1])
        if any(x == mp.inf for x in P):
            # move infinity away
            g = mp.matrix([[1, 0], [mp.mpc("0.37", "0.21"), 1]])
            P = [(g[0, 0] * x + g[0, 1]) / (g[1, 0] * x + g[1, 1]) if x != mp.inf else g[0, 0] / g[1, 0] for x in P]
        return (P[3] - P[1]) * (P[2] - P[0]) / ((P[2] - P[1]) * (P[3] - P[0]))
    if mp.im(zof(newtets[0])) < 0:
        newtets = [(x[0], x[1], x[3], x[2]) for x in newtets]
    keep = [u for u in range(N) if u not in (A, B)]
    idx = {u: i for i, u in enumerate(keep)}
    base = len(keep)
    NN = base + 3
    nb2 = [[None] * 4 for _ in range(NN)]
    pm2 = [[None] * 4 for _ in range(NN)]
    zs2 = [zs[u] for u in keep] + [zof(x) for x in newtets]
    # old face of A or B -> (new tet, new face, {new vertex: old vertex})
    oldmap = {}
    for k, lab in enumerate(newtets):
        T = base + k
        tri_here = [x for x in lab if x not in ("N", "S")]
        missing = [w for w in tri if w not in tri_here][0]
        # face opposite S (index 1): A's face opposite `missing`
        vmapA = {0: fa}
        for i in (2, 3):
            vmapA[i] = lab[i]
        vmapA[1] = missing
        oldmap[(A, missing)] = (T, 1, vmapA)
        vmapB = {1: fb}
        for i in (2, 3):
            vmapB[i] = pAB[lab[i]]
        vmapB[0] = pAB[missing]
        oldmap[(B, pAB[missing])] = (T, 0, vmapB)
    def newref(u, g):
        """old (tet, face) -> (new tet, new face, new->old vertex map)"""
        if (u, g) in oldmap:
            return oldmap[(u, g)]
        return (idx[u], g, {i: i for i in range(4)})
    for u in keep:
        for g in range(4):
            u2, p = nb[u][g], pm[u][g]
            T2, g2, vm2 = newref(u2, p[g])
            inv2 = {o: n for n, o in vm2.items()}
            nb2[idx[u]][g] = T2
            pm2[idx[u]][g] = [inv2[p[i]] for i in range(4)]
    for (u, g), (T, h, vm) in oldmap.items():
        u2, p = nb[u][g], pm[u][g]
        T2, g2, vm2 = newref(u2, p[g])
        inv2 = {o: n for n, o in vm2.items()}
        nb2[T][h] = T2
        pm2[T][h] = [inv2[p[vm[i]]] for i in range(4)]
    for k, lab in enumerate(newtets):
        for k2, lab2 in enumerate(newtets):
            if k2 == k:
                continue
            common = set(lab) & set(lab2)
            if len(common) != 3:
                continue
            h = [i for i in range(4) if lab[i] not in common][0]
            h2 = [i for i in range(4) if lab2[i] not in common][0]
            perm = [lab2.index(lab[i]) if i != h else h2 for i in range(4)]
            nb2[base + k][h] = base + k2
            pm2[base + k][h] = perm
    return NN, nb2, pm2, zs2


def solve_from(N, nb, pm, zs, dps=50):
    mp.mp.dps = dps
    classes = edge_classes(N, nb, pm)
    assert len(classes) == N
    _, deck = develop(N, nb, pm, zs)
    dk = max(range(len(deck)), key=lambda q: abs(deck[q][3]))
    h = mp.mpf(10) ** (-(dps // 2))
    for it in range(60):
        r = residuals(N, nb, pm, zs, classes, dk)
        if max(abs(x) for x in r) < mp.mpf(10) ** (-(dps - 8)):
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
    return zs, max(abs(x) for x in r)


def cusp_lengths(N, nb, pm, zs):
    """ell[(t, w)][frozenset(j, k)]: side of the vertex triangle at w of t between corners j, k, cusp area normalised to 1"""
    placed, _ = develop(N, nb, pm, zs)
    area = mp.mpf(0)
    for P in placed.values():
        a, b, c = [P[w] for w in sorted(P)]
        area += abs(mp.im(mp.conj(b - a) * (c - a))) / 2
    sc = 1 / mp.sqrt(area)
    ell = {}
    for (t, w), P in placed.items():
        ks = sorted(P)
        ell[(t, w)] = {frozenset((j, k)): abs(P[j] - P[k]) * sc for j in ks for k in ks if j < k}
    return ell


def lam2(ell, t):
    """Penner lambda^2 for the six edges of tet t, from the four cusp triangles: ell_i^{jk} = lam_jk / (lam_ij lam_ik)"""
    # lam_ij^2 = 1 / (ell_k^{ij}... ) : use lam_ij lam_ik = lam_jk / ell_i^{jk}; solve multiplicatively
    # log form: L_jk - L_ij - L_ik = log ell_i^{jk}; 12 equations, 6 unknowns, least squares (consistent)
    E = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    col = {frozenset(e): k for k, e in enumerate(E)}
    rows, rhs = [], []
    for i in range(4):
        o = [x for x in range(4) if x != i]
        for a in range(3):
            for b in range(a + 1, 3):
                j, k = o[a], o[b]
                r = [0] * 6
                r[col[frozenset((j, k))]] += 1; r[col[frozenset((i, j))]] -= 1; r[col[frozenset((i, k))]] -= 1
                rows.append(r); rhs.append(mp.log(ell[(t, i)][frozenset((j, k))]))
    A = mp.matrix(rows); y = mp.matrix(rhs)
    x = mp.lu_solve(A.T * A, A.T * y)
    resid = mp.norm(A * x - y)
    return {frozenset(E[k]): mp.exp(2 * x[k]) for k in range(6)}, resid


def nullvec(w, h):
    """null vector of the horoball at w (Euclidean diameter h) or at infinity (h = height)"""
    if w == mp.inf:
        return [h / 2, mp.mpf(0), mp.mpf(0), h / 2]
    x, y = mp.re(w), mp.im(w); r2 = x * x + y * y
    return [(r2 + 1) / (2 * h), x / h, y / h, (r2 - 1) / (2 * h)]


def frame_points(pts, lam):
    """horoball sizes for ideal points pts (indices -> position, one may be infinity) from lambda^2 on pairs"""
    keys = list(pts)
    fin = [k for k in keys if pts[k] != mp.inf]
    inf = [k for k in keys if pts[k] == mp.inf]
    h = {}
    if inf:
        o = inf[0]
        # pick H = 1 provisionally, then rescale is not free: use pairs of finite points
    # finite diameters: h_i^2 = (h_i h_j)(h_i h_k)/(h_j h_k), h_i h_j = |x_i - x_j|^2 / lam_ij^2
    def hh(i, j):
        return abs(pts[i] - pts[j]) ** 2 / lam[frozenset((i, j))]
    for i in fin:
        j, k = [x for x in fin if x != i][:2]
        h[i] = mp.sqrt(hh(i, j) * hh(i, k) / hh(j, k))
    for o in inf:
        i = fin[0]
        h[o] = lam[frozenset((o, i))] * h[i]        # lam^2 = H / h_i
    return h


def card_margin(vs, order):
    """the card's normalised 4x4 determinant for points ordered (v0, v1, v2 | v3 | v4)"""
    v = [vs[k] for k in order]
    rows = [[v[i][c] - v[0][c] for c in range(4)] for i in range(1, 5)]
    d = mp.det(mp.matrix(rows))
    nr = 1
    for r in rows:
        nr *= mp.sqrt(mp.fsum(x * x for x in r))
    side_o = mp.det(mp.matrix(rows[:3] + [[-v[0][c] for c in range(4)]]))
    return d / nr, d, side_o


def canonize(N, nb, pm, zs, dps=40, maxflips=12, eps=None):
    """greedy 2-3 flips across concave faces (largest tilt first), keeping only flips with every shape in H.
    returns (N, nb, pm, zs, flips, concave left, flat left)"""
    eps = eps or mp.mpf(10) ** -25
    flips = 0
    for _ in range(maxflips + 1):
        T = tilts(N, nb, pm, zs)
        conc = sorted(((x, k) for k, x in T.items() if x > eps), reverse=True)
        flat = sum(1 for x in T.values() if abs(x) <= eps)
        if not conc or flips == maxflips:
            return N, nb, pm, zs, flips, len(conc), flat
        moved = False
        for x, (t, f) in conc:
            if nb[t][f] == t:
                continue
            N2, nb2, pm2, z0 = two_three(N, nb, pm, zs, t, f)
            if not all(mp.im(z) > mp.mpf(10) ** -10 for z in z0):
                continue
            z2, res = solve_from(N2, nb2, pm2, z0, dps=dps)
            if res > mp.mpf(10) ** -30 or not all(mp.im(z) > mp.mpf(10) ** -10 for z in z2):
                continue
            N, nb, pm, zs = N2, nb2, pm2, z2
            flips += 1; moved = True
            break
        if not moved:
            return N, nb, pm, zs, flips, len(conc), flat

# ---------------------------------------------------------------- presentations: Smith form, Fox calculus, Alexander
def snf_diag(M):
    """invariant factors of an integer matrix (list of rows)"""
    A = [list(r) for r in M]
    m, n = len(A), len(A[0]) if A else 0
    diag = []
    r = 0
    while r < min(m, n):
        piv = None
        for i in range(r, m):
            for j in range(r, n):
                if A[i][j] != 0 and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])):
                    piv = (i, j)
        if piv is None:
            break
        i, j = piv
        A[r], A[i] = A[i], A[r]
        for row in A:
            row[r], row[j] = row[j], row[r]
        done = False
        while not done:
            done = True
            for i in range(r + 1, m):
                q = A[i][r] // A[r][r]
                for j in range(r, n):
                    A[i][j] -= q * A[r][j]
                if A[i][r] != 0:
                    done = False
            for j in range(r + 1, n):
                q = A[r][j] // A[r][r]
                for i in range(r, m):
                    A[i][j] -= q * A[i][r]
                if A[r][j] != 0:
                    done = False
            if not done:
                piv = min(((i, j) for i in range(r, m) for j in range(r, n) if A[i][j] != 0 and (i == r or j == r)),
                          key=lambda p: abs(A[p[0]][p[1]]))
                i, j = piv
                A[r], A[i] = A[i], A[r]
                for row in A:
                    row[r], row[j] = row[j], row[r]
            else:
                # divisibility of the rest
                bad = [(i, j) for i in range(r + 1, m) for j in range(r + 1, n) if A[i][j] % A[r][r] != 0]
                if bad:
                    i, j = bad[0]
                    for jj in range(r, n):
                        A[r][jj] += A[i][jj]
                    done = False
        diag.append(abs(A[r][r]))
        r += 1
    return diag


def word_letters(w, gens):
    out = []
    for ch in w:
        if ch in gens:
            out.append((gens.index(ch), 1))
        else:
            out.append((gens.index(ch.lower()), -1))
    return out


def lp_mul(p, q):
    r = {}
    for a, x in p.items():
        for b, y in q.items():
            r[a + b] = r.get(a + b, 0) + x * y
    return {k: v for k, v in r.items() if v}


def lp_sub(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) - v
    return {k: v for k, v in r.items() if v}


def lp_divexact(p, q):
    """p / q in Z[t, t^-1] when exact, else None"""
    if not p:
        return {}
    lp, lq = min(p), min(q)
    P = {k - lp: v for k, v in p.items()}; Q = {k - lq: v for k, v in q.items()}
    qd = max(Q); qc = Q[qd]
    out = {}
    while P:
        pd = max(P)
        if pd < qd or P[pd] % qc:
            return None
        c = P[pd] // qc; s = pd - qd
        out[s] = c
        P = lp_sub(P, lp_mul({s: c}, Q))
    return {k + lp - lq: v for k, v in out.items()}


def kernel_vector(R):
    """primitive integer vector alpha with R alpha = 0 (R is 2 x 3 of rank 2)"""
    a, b = R
    v = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    import math
    g = 0
    for x in v:
        g = math.gcd(g, abs(x))
    v = [x // g for x in v]
    if next(x for x in v if x) < 0:
        v = [-x for x in v]
    return v


def alexander(gens, rels):
    L = [word_letters(r, gens) for r in rels]
    R = [[sum(e for g, e in w if g == j) for j in range(len(gens))] for w in L]
    al = kernel_vector(R)
    F = [[{} for _ in gens] for _ in L]
    for i, w in enumerate(L):
        h = 0
        for g, e in w:
            if e == 1:
                F[i][g] = lp_sub(F[i][g], {h: -1})
                h += al[g]
            else:
                h -= al[g]
                F[i][g] = lp_sub(F[i][g], {h: 1})
    dets = []
    for j in range(3):
        c = [k for k in range(3) if k != j]
        d = lp_sub(lp_mul(F[0][c[0]], F[1][c[1]]), lp_mul(F[0][c[1]], F[1][c[0]]))
        dets.append(d)
    deltas = []
    for j in range(3):
        if al[j] == 0:
            continue
        # D_j = Delta (t^alpha_j - 1) / (t - 1), up to units
        q = {al[j]: 1, 0: -1} if al[j] > 0 else {0: 1, al[j]: -1}
        dj = lp_divexact(lp_mul(dets[j], {1: 1, 0: -1}), q)
        if dj is None:
            return al, None, False
        lo = min(dj)
        dj = {k - lo: v for k, v in dj.items()}
        if dj[max(dj)] < 0:
            dj = {k: -v for k, v in dj.items()}
        deltas.append(dj)
    same = all(d == deltas[0] for d in deltas)
    return al, deltas[0], same


def homology_from(gens, rels):
    L = [word_letters(r, gens) for r in rels]
    R = [[sum(e for g, e in w if g == j) for j in range(len(gens))] for w in L]
    d = snf_diag(R)
    nz = [x for x in d if x != 0]
    return len(gens) - len(nz), sorted(x for x in nz if x > 1)


def census_hom(h):
    b, tor = 0, []
    for part in h.replace(" ", "").split("+"):
        if part == "Z":
            b += 1
        elif part.startswith("Z/"):
            tor.append(int(part[2:]))
        elif part == "0":
            pass
    return b, sorted(tor)


# ---------------------------------------------------------------- this seat's own computation (from its Q0222 and Q0257 code)
CARD20 = ['m003', 'm004', 'm135', 'm136', 'm206', 'm207', 's463', 's464', 's725', 's726', 's881', 's882', 's891', 's892',
          's911', 's912', 's955', 's957', 's960', 's961']


def moeb_matrix(src, dst):
    def F(P1, P2, P3):
        a, b, c = pv(P1), pv(P2), pv(P3)
        M = mp.matrix([[a[0], b[0]], [a[1], b[1]]])
        l = mp.lu_solve(M, c)
        return mp.matrix([[l[0] * a[0], l[1] * b[0]], [l[0] * a[1], l[1] * b[1]]])
    return F(*dst) * mp.inverse(F(*src))


def face_margins(N, nb, pm, zs, t, f):
    """the card's normalised determinant for the face (t, f) in four frames and the six orders of the face's vertices;
    also the frame-free side test (origin and far apex on the same side of the hyperplane: concave)"""
    ell = cusp_lengths(N, nb, pm, zs)
    LA, ra = lam2(ell, t)
    B, p = nb[t][f], pm[t][f]
    LB, rb = lam2(ell, B)
    PA = positions(zs[t]); stdB = positions(zs[B]); tri = [w for w in range(4) if w != f]
    M = moeb_matrix([stdB[p[w]] for w in tri], [PA[w] for w in tri])
    sv = M * pv(stdB[p[f]])
    PS = sv[0] / sv[1]
    frames = [mp.matrix([[1, 0], [0, 1]]), mp.matrix([[0, -1], [1, 0]]), mp.matrix([[1, mp.mpf("0.3")], [mp.mpf("-0.2"), mp.mpf("0.94")]]),
              mp.matrix([[2, 1], [mp.mpc("0.5", "0.5"), mp.mpc("0.75", "0.25")]])]
    out = []
    sides = set()
    for g in frames:
        g = g / mp.sqrt(mp.det(g))
        def mob(x):
            if x == mp.inf:
                return mp.inf if g[1, 0] == 0 else g[0, 0] / g[1, 0]
            den = g[1, 0] * x + g[1, 1]
            return mp.inf if abs(den) < mp.mpf(10) ** -30 else (g[0, 0] * x + g[0, 1]) / den
        pts = {w: mob(PA[w]) for w in range(4)}; pts["S"] = mob(PS)
        h = frame_points({k: pts[k] for k in range(4)}, LA)
        lamS = {w: LB[frozenset((p[w], p[f]))] for w in tri}
        wf = [w for w in tri if pts[w] != mp.inf][0]
        if pts["S"] == mp.inf:
            h["S"] = lamS[wf] * h[wf]
        elif any(pts[w] == mp.inf for w in tri):
            wi = [w for w in tri if pts[w] == mp.inf][0]
            h["S"] = h[wi] / lamS[wi]
        else:
            h["S"] = abs(pts["S"] - pts[wf]) ** 2 / (lamS[wf] * h[wf])
        vs = {k: nullvec(pts[k], h[k]) for k in pts}
        row = []
        for o in itertools.permutations(tri):
            m, d, so = card_margin(vs, list(o) + [f, "S"])
            row.append(m)
            sides.add("convex" if (d > 0) != (so > 0) else "concave")
        out.append(row)
    return out, sides, max(ra, rb)


# ---------------------------------------------------------------- Q0257: the refile's new definitions
def lift_dets(S):
    """Delta(F) of the card on every glued face: (value from base v0, spread over the five bases and a boosted frame)"""
    N, nb, pm, zs = S
    ell = cusp_lengths(N, nb, pm, zs)
    lam = [lam2(ell, t)[0] for t in range(N)]
    boost = mp.matrix([[2, 1], [mp.mpc("0.5", "0.5"), mp.mpc("0.75", "0.25")]])
    boost = boost / mp.sqrt(mp.det(boost))
    out, spread, seen = {}, mp.mpf(0), set()
    for t in range(N):
        for f in range(4):
            B, p = nb[t][f], pm[t][f]
            key = min((t, f), (B, p[f]))
            if key in seen:
                continue
            seen.add(key)
            tri = [w for w in range(4) if w != f]
            PA = positions(zs[t]); stdB = positions(zs[B])
            M = moeb_matrix([stdB[p[w]] for w in tri], [PA[w] for w in tri])
            sv = M * pv(stdB[p[f]])
            vals = []
            for g in (mp.eye(2), boost):
                q = {}
                for w in range(4):
                    a = g * pv(PA[w]); q[w] = mp.inf if abs(a[1]) < mp.mpf(10) ** -30 else a[0] / a[1]
                a = g * sv; q["S"] = mp.inf if abs(a[1]) < mp.mpf(10) ** -25 * abs(a[0]) else a[0] / a[1]
                h = frame_points({k: q[k] for k in range(4)}, lam[t])
                lS = {w: lam[B][frozenset((p[w], p[f]))] for w in tri}
                wf = [w for w in tri if q[w] != mp.inf][0]
                if q["S"] == mp.inf:
                    h["S"] = lS[wf] * h[wf]
                else:
                    h["S"] = abs(q["S"] - q[wf]) ** 2 / (lS[wf] * h[wf])
                v = {k: nullvec(q[k], h[k]) for k in q}
                sg = mp.matrix([-1, 1, 1, 1])
                A = mp.matrix([[v[k][c] * sg[c] for c in range(4)] for k in range(4)])
                nt = mp.lu_solve(A, mp.matrix([1, 1, 1, 1]))
                side = mp.fsum(nt[c] * sg[c] * v["S"][c] for c in range(4)) - 1
                ks = [0, 1, 2, 3, "S"]
                for b in ks:
                    o = [k for k in ks if k != b]
                    vals.append(mp.sign(side) * abs(mp.det(mp.matrix([[v[k][c] - v[b][c] for c in range(4)] for k in o]))))
            out[key] = vals[0]
            spread = max(spread, max(abs(x - vals[0]) for x in vals))
    return out, spread


def horoball_mirror(S, depth):
    """the horoballs seen from the cusp (area 1, height 1), all of diameter >= the returned cutoff, by tiling every tetrahedron that
    reaches height `depth`; then the maps f(z) = u conj(z) + w of the cusp lattice that keep them, and whether one keeps the group
    (an orientation-reversing isometry of a one-cusped manifold lifts to such an f). Returns ((pattern kept, the group test on the
    identity, the group test on the best f: yes, no, or deep when an image falls below the tiling), horoballs, tiles, cutoff)"""
    N, nb, pm, zs = S
    ell = cusp_lengths(N, nb, pm, zs)
    lam = [{e: float(x) for e, x in lam2(ell, t)[0].items()} for t in range(N)]
    zf = [complex(z) for z in zs]
    h = frame_points({k: positions(zs[0])[k] for k in range(4)}, lam2(ell, 0)[0])
    P0 = positions(zs[0]); io = [k for k in range(4) if P0[k] == mp.inf][0]
    H = float(h[io])
    u, v = lattice(N, nb, pm, zs)[:2]
    u, v = complex(u) / H, complex(v) / H
    ar = (u.conjugate() * v).imag
    assert abs(abs(ar) - 1) < 1e-9
    def co(z):                                      # coordinates in the basis u, v
        return ((z * v.conjugate()).imag / (u * v.conjugate()).imag, (z * u.conjugate()).imag / (v * u.conjugate()).imag)
    pos0 = [None if P0[k] == mp.inf else complex(P0[k]) / H for k in range(4)]
    dia0 = [1.0 if P0[k] == mp.inf else float(h[k]) / H for k in range(4)]
    std = [(1, 0), (0, 1), (1, 1)]
    dt = lambda x, y: x[0] * y[1] - x[1] * y[0]
    def carried(a, b, c, x, a2, b2, c2):
        """the image of x under the projective map a, b, c -> a2, b2, c2 (up to a factor)"""
        k1 = dt(x, b) * dt(c2, b2) * dt(a, c) * dt(a2, b2); k2 = dt(a, x) * dt(a2, c2) * dt(c, b) * dt(a2, b2)
        return (k1 * a2[0] + k2 * b2[0], k1 * a2[1] + k2 * b2[1])
    hv = lambda x: (1, 0) if x is None else (x, 1)
    def key(t, P):
        fin = [k for k in range(4) if P[k] is not None]
        c = co(P[fin[0]])
        r = [int(round(x * 1e6)) % 1000000 for x in c]
        return (t, fin[0], len(fin), tuple(r), tuple(int(round(1e6 * y)) for k in fin[1:] for y in ((P[k] - P[fin[0]]).real, (P[k] - P[fin[0]]).imag)))
    def reach(P):
        if None in P:
            return 9.0
        best = 0.0
        for tr in itertools.combinations(P, 3):
            a, b, c = abs(tr[0] - tr[1]), abs(tr[1] - tr[2]), abs(tr[0] - tr[2])
            m, n2, l = sorted((a, b, c))
            if m * m + n2 * n2 <= l * l * (1 + 1e-9):       # not acute: the triangle's highest point is on its longest edge
                best = max(best, l / 2)
            else:                                           # acute: the top of its hemisphere
                area = abs(((tr[1] - tr[0]).conjugate() * (tr[2] - tr[0])).imag) / 2
                best = max(best, a * b * c / (4 * area))
        return best
    seen = {key(0, pos0)}; stack = [(0, pos0, dia0)]; balls = {}; rmax = 0.0; tiles = 0
    while stack:
        t, P, d = stack.pop(); tiles += 1
        assert tiles < 60000
        if None not in P:
            rmax = max(rmax, reach(P))
        for k in range(4):
            if P[k] is not None:
                c = co(P[k]); r = tuple(int(round(x * 1e6)) % 1000000 for x in c)
                balls[r] = d[k]
        for f in range(4):
            B, p = nb[t][f], pm[t][f]
            tri = [w for w in range(4) if w != f]
            sB = std + [(zf[B], 1)]
            x = carried(*[sB[p[w]] for w in tri], sB[p[f]], *[hv(P[w]) for w in tri])
            ap = None if abs(x[1]) < 1e-9 * abs(x[0]) else x[0] / x[1]
            w0 = [w for w in tri if P[w] is not None][0]
            if ap is None:
                da = 1.0
            else:
                da = abs(ap - P[w0]) ** 2 / (lam[B][frozenset((p[w0], p[f]))] * d[w0])
            Q, dq = [None] * 4, [0.0] * 4
            for w in tri:
                Q[p[w]] = P[w]; dq[p[w]] = d[w]
            Q[p[f]] = ap; dq[p[f]] = da
            if reach(Q) < depth:
                continue
            kk = key(B, Q)
            if kk not in seen:
                seen.add(kk); stack.append((B, Q, dq))
    cut = depth * max(1.0, rmax)
    pts = [(c[0] / 1e6 * u + c[1] / 1e6 * v, dd) for c, dd in balls.items() if dd >= cut]
    top = max(dd for _, dd in pts)
    A = [c for c, dd in pts if abs(dd - top) < 1e-7]
    def member(z, dd):
        c = co(z)
        return any(abs(balls.get(((int(round(c[0] * 1e6)) + i) % 1000000, (int(round(c[1] * 1e6)) + j) % 1000000), -1) - dd) < 1e-5
                   for i in (-1, 0, 1, -2, 2) for j in (-1, 0, 1, -2, 2))
    us = []
    for i in range(-4, 5):
        for j in range(-4, 5):
            z = i * u + j * v
            if z != 0 and abs(abs(z) - abs(u)) < 1e-9:
                q = z / u.conjugate(); w = co(q * v.conjugate())
                if all(abs(x - round(x)) < 1e-7 for x in w):
                    us.append(q)
    fs = []
    for q in us:
        for a in A:
            w = a - q * A[0].conjugate()
            if all(member(q * c.conjugate() + w, dd) for c, dd in pts) and not any(
                    abs(q - q2) < 1e-7 and all(abs(x - round(x)) < 1e-6 for x in co(w - w2)) for q2, w2 in fs):
                fs.append((q, w))
    keeps = bool(fs)
    # the group itself: f g f^-1 for each face-pairing generator g; it lies in the group iff it carries the base tetrahedron
    # onto a developed copy of itself, vertex by vertex (all copies reaching `depth` are listed)
    g0 = np.array([[2, 1 + 1j], [0.3 - 0.7j, 1]], complex)
    dg = np.array([[1 / H, 0], [0, 1]], complex)
    cs = dg @ np.linalg.inv(g0)
    mats = [cs @ np.array(M.tolist(), dtype=complex) @ np.linalg.inv(cs) for M in holonomy(N, nb, pm, zs)[1]]
    def ap_(M, z):
        a, b = (M[0, 0], M[1, 0]) if z is None else (M[0, 0] * z + M[0, 1], M[1, 0] * z + M[1, 1])
        return None if abs(b) < 1e-9 * abs(a) else a / b
    def near(t, P):
        k = key(t, P)
        rng_ = (0, 1, -1)
        fin = k[3]
        for i in rng_:
            for j in rng_:
                k2 = (k[0], k[1], k[2], ((fin[0] + i) % 1000000, (fin[1] + j) % 1000000), k[4])
                if k2 in seen:
                    return True
        base = [(kk[3], kk[4]) for kk in bykey.get((k[0], k[1], k[2]), ())]
        d_ = lambda x, y: min((x - y) % 1000000, (y - x) % 1000000)
        return any(d_(b3[0], fin[0]) < 4 and d_(b3[1], fin[1]) < 4 and all(abs(x - y) < 6 for x, y in zip(b4, k[4])) for b3, b4 in base)
    bykey = {}
    for kk in seen:
        bykey.setdefault(kk[:3], []).append(kk)
    def group_has(maps):
        """'yes', 'no' or 'deep' over the generators for one candidate (or for the identity: a check of the test itself)"""
        out = "yes"
        for M in mats:
            Q = []
            for z in pos0:
                y = z if maps is None or z is None else ((z - maps[1]) / maps[0]).conjugate()
                y = ap_(M, y)
                Q.append(y if maps is None or y is None else maps[0] * y.conjugate() + maps[1])
            if not near(0, Q):
                if reach(Q) >= depth * 1.001:
                    return "no"
                out = "deep"
        return out
    own = group_has(None)
    verdicts = [group_has(f) for f in fs]
    amph = "yes" if "yes" in verdicts else ("deep" if "deep" in verdicts else "no")
    keeps = (keeps, own, amph)
    return keeps, len(pts), tiles, cut


def explicit_mirror(N, nb, pm, zs):
    """the first orientation-reversing automorphism (phi, sigma) lifted to f(z) = C conj(z), and the word w_j it sends each face-pairing generator g_j to, read off
    the path of faces: (generators, longest word, |f on the fourth vertex|, max |C conj(g_j) C^-1 -+ w_j(g)|, the same after a change of basis)"""
    zs, res = solve_from(N, nb, pm, zs, dps=60)
    phi, sig = automorphisms(N, nb, pm, True)[0]
    gens, mats, _, X, tree, letter = holonomy(N, nb, pm, zs, full=True)
    way = {0: []}; todo = [0]
    for t in todo:
        for f in range(4):
            if (t, f) in tree and nb[t][f] not in way:
                way[nb[t][f]] = way[t] + [(t, f)]; todo.append(nb[t][f])
    back = lambda t: [(nb[u][f], pm[u][f][f]) for u, f in reversed(way[t])]
    words = []
    for t, f in gens:                                                   # tile 0 -> t, across f, and home from the tile beyond
        path = way[t] + [(t, f)] + back(nb[t][f])
        words.append([l for l in (letter(phi[u], sig[u][h]) for u, h in path) if l])
    cj = lambda M: M.apply(mp.conj)
    C = map3([mp.conj(x) for x in X[0][:3]], [X[phi[0]][sig[0][k]] for k in range(3)])
    fourth = abs(mob(C, mp.conj(X[0][3])) - X[phi[0]][sig[0][3]])
    def off(C, mats):
        Ci = mp.inverse(C); d = mp.mpf(0)
        for g, w in zip(mats, words):
            A, B = C * cj(g) * Ci, evalw(w, mats, 2)
            d = max(d, min(mp.mnorm(A - B, 1), mp.mnorm(A + B, 1)))
        return d
    Q = mp.matrix([[mp.mpc("1.7", "0.4"), mp.mpc("-0.6", "2.1")], [mp.mpc("0.3", "-1.2"), mp.mpc("0.9", "0.8")]]); Q = Q / mp.sqrt(mp.det(Q)); Qi = mp.inverse(Q)
    return len(mats), max(map(len, words)), fourth, off(C, mats), off(Q * C * mp.inverse(cj(Q)), [Q * g * Qi for g in mats]), res


def reduce_word(w):
    o = []
    for x in w:
        if o and o[-1] == -x:
            o.pop()
        else:
            o.append(x)
    while len(o) > 1 and o[0] == -o[-1]:
        o = o[1:-1]
    return tuple(o)


def collapses(W, al, up):
    """the card's triangular criterion at one end"""
    cs = []
    for w in W:
        h, H = 0, [0]
        for x in w:
            h += al[abs(x) - 1] * (1 if x > 0 else -1); H.append(h)
        ext = max(H) if up else min(H)
        c = [0, 0, 0]
        for m, x in enumerate(w):
            if (max if up else min)(H[m], H[m + 1]) == ext:
                c[abs(x) - 1] += 1
        cs.append(c)
    return any(al[i3] != 0 and cs[r1][i1] == 1 and cs[r2][i1] == 0 and cs[r2][i2] == 1
               for r1, r2 in ((0, 1), (1, 0)) for i1, i2, i3 in itertools.permutations(range(3)))


def nielsen(gens, rels):
    """(both ends at one presentation, up somewhere, down somewhere) within depth 2, total length <= 45"""
    start = tuple(reduce_word([(g + 1) * e for g, e in word_letters(r, gens)]) for r in rels)
    seen = {start}; layer = [start]; both = up = down = False
    for depth in range(3):
        nxt = []
        for W in layer:
            al = kernel_vector([[sum((1 if x > 0 else -1) for x in w if abs(x) == j + 1) for j in range(3)] for w in W])
            a, b = collapses(W, al, True), collapses(W, al, False)
            up |= a; down |= b; both |= a and b
            if depth == 2:
                continue
            for i in range(1, 4):
                for j in (1, 2, 3, -1, -2, -3):
                    if abs(j) == i:
                        continue
                    for im in ((i, j), (j, i)):
                        inv = tuple(-x for x in reversed(im))
                        V = tuple(reduce_word([y for x in w for y in (im if x == i else inv if x == -i else (x,))]) for w in W)
                        if V not in seen and sum(map(len, V)) <= 45:
                            seen.add(V); nxt.append(V)
        layer = nxt
    return both, up, down


def main():
    control = "--control" in sys.argv[1:]
    ok, C = load_census()
    names = sorted(C)
    # 1. the cusp moduli of all 1199 in double precision; those within 1e-6 of a lattice with a mirror solved to 30 digits
    dist = lambda t: min(abs(t.real), abs(abs(t.real) - .5), abs(abs(t) - 1))
    q = {n: quick_tau(C[n]["triangulation"]) for n in names}
    rough = max(x[1] for x in q.values())
    near = [n for n in names if dist(q[n][0]) < 1e-6]
    gap = min(dist(q[n][0]) for n in names if n not in near)
    surv, worst = [], mp.mpf(0)
    for n in near:
        S, tau, res = cusp_tau(C[n]["triangulation"], dps=30)
        worst = max(worst, res)
        if mirror_screen(tau, mp.mpf(10) ** -15):
            surv.append(n)
    print("screen: %d manifolds, worst defect of the stored shapes %.1e; %d within 1e-6 of a mirror lattice, the nearest other %.1e away; of those, solved to 30 digits (worst residual %s), %d pass: %s" %
          (len(names), rough, len(near), gap, mp.nstr(worst, 3), len(surv), ",".join(surv)))
    # 2. the survivors: orientation-reversing automorphisms of the stored triangulation, then of the canonised one
    amph, chiral, undecided, stored_rev, info = [], [], [], {}, {}
    for n in surv:
        S = solve(C[n]["triangulation"], dps=40)
        N, nb, pm, zs = S["N"], S["nb"], S["pm"], S["zs"]
        r0 = len(automorphisms(N, nb, pm, True))
        stored_rev[n] = r0
        T0 = tilts(N, nb, pm, zs)
        N2, nb2, pm2, zs2, flips, nconc, nflat = canonize(N, nb, pm, zs)
        r1 = len(automorphisms(N2, nb2, pm2, True))
        info[n] = dict(N=N, T0=T0, flips=flips, N2=N2, nconc=nconc, nflat=nflat, r1=r1, S=S, canon=(N2, nb2, pm2, zs2))
        if r0 or r1:
            amph.append(n)
        elif nconc == 0 and nflat == 0:
            chiral.append(n)
        else:
            undecided.append(n)
        print(n, "N", N, "stored reversing automorphisms", r0, "flips", flips, "N'", N2, "concave", nconc, "flat", nflat, "reversing after", r1)
    hist = {k: sum(1 for n in amph if C[n]["tetrahedra"] == k) for k in range(1, 7)}
    print("DECISIVE: Q0263 amphicheirality: %d manifolds (census sha256 ok: %s), the stored shapes solve the gluing and completeness equations to 1e-8 on all: %s, no other cusp within 1e-5 of a lattice with a mirror: %s; "
          "residuals < 1e-20 at 30 digits on those near one: %s; %d pass the cusp "
          "mirror screen; certified amphicheiral by an orientation-reversing combinatorial automorphism %d: %s; equal to the card's 20: %s; by "
          "tetrahedra %s; certified chiral (strictly convex canonical triangulation with none) %d; undecided by this route %d: %s" %
          (len(names), ok, rough < 1e-8, gap > 1e-5, worst < mp.mpf(10) ** -20, len(surv), len(amph), ",".join(amph), amph == sorted(CARD20),
           [hist[k] for k in range(1, 7)], len(chiral), len(undecided), ",".join(undecided)))
    # 3. the 20 stored triangulations: convexity by tilt sums, reversing automorphisms; s725 and s726 in detail
    strict = [n for n in CARD20 if all(x < -mp.mpf(10) ** -25 for x in info[n]["T0"].values())]
    conc = {n: sorted(int(mp.nint(x * 10 ** 8)) for x in info[n]["T0"].values() if x > mp.mpf(10) ** -25) for n in CARD20}
    s725_comb = stored_rev["s725"] > 0 if not control else True
    print("DECISIVE: Q0263 stored triangulations of the 20: strictly convex (every tilt sum < -1e-25) on %d; concave faces only on %s, tilt sums "
          "round(1e8 x) s725 %s, s726 %s; a stored orientation-reversing automorphism on %d of the other 18; s725 %s, s726 %s; canonised by 2-3 "
          "moves: s725 in %d flips to %d tetrahedra, %d concave and %d flat faces, %d reversing automorphisms; s726 in %d flips to %d, %d, %d, %d" %
          (len(strict), ",".join(n for n in CARD20 if conc[n]), conc["s725"], conc["s726"],
           sum(1 for n in CARD20 if n not in ("s725", "s726") and stored_rev[n] > 0), s725_comb, stored_rev["s726"] > 0,
           info["s725"]["flips"], info["s725"]["N2"], info["s725"]["nconc"], info["s725"]["nflat"], info["s725"]["r1"],
           info["s726"]["flips"], info["s726"]["N2"], info["s726"]["nconc"], info["s726"]["nflat"], info["s726"]["r1"]))
    # 3b. each of the 20 mirrors made explicit (s725 on its canonised triangulation, the others on the stored one)
    ex = {}
    for n in CARD20:
        T = (info[n]["S"]["N"], info[n]["S"]["nb"], info[n]["S"]["pm"], info[n]["S"]["zs"]) if stored_rev[n] else info[n]["canon"]
        ex[n] = explicit_mirror(*T)
        print(n, "generators", ex[n][0], "longest word", ex[n][1], "fourth vertex", mp.nstr(ex[n][2], 2), "conjugacy", mp.nstr(ex[n][3], 2), "after a change of basis", mp.nstr(ex[n][4], 2))
    ex_ok = all(x[0] > 0 and x[2] < mp.mpf(10) ** -40 and x[3] < mp.mpf(10) ** -42 and x[4] < mp.mpf(10) ** -42 for x in ex.values())
    print("DECISIVE: Q0263 the 20 mirrors made explicit: C in SL(2, C) and a word w_j in the generators with C conj(g_j) C^-1 = +-w_j(g) for every face-pairing generator g_j, below 1e-42, and below 1e-42 again "
          "after a change of basis: %s; %d generators in all, longest word %d" % (ex_ok, sum(x[0] for x in ex.values()), max(x[1] for x in ex.values())))
    # 4. the undivided lift determinants, stored and canonised
    mp.mp.dps = 40
    neg, least, spr, npos = {}, {}, mp.mpf(0), 0
    for n in CARD20:
        S = info[n]["S"]
        D, sp_ = lift_dets((S["N"], S["nb"], S["pm"], S["zs"]))
        spr = max(spr, sp_)
        neg[n] = sorted(int(mp.nint(x * 10 ** 6)) for x in D.values() if x < 0)
        least[n] = min(D.values())
    pos18 = [n for n in CARD20 if not neg[n]]
    least18 = int(mp.floor(min(least[n] for n in pos18) * 1000))
    canon = {}
    for n in ("s725", "s726"):
        D, sp_ = lift_dets(info[n]["canon"]); spr = max(spr, sp_)
        canon[n] = (len(D), int(mp.nint(min(D.values()) * 10 ** 6)), info[n]["flips"], info[n]["N2"], info[n]["r1"])
    delta_ok = (len(pos18) == 18 and least18 == 5196 and neg["s725"] == neg["s726"] == [-11742058, -11742058]
                and canon["s725"] == canon["s726"] == (20, 2429249, 4, 10, 4) and spr < mp.mpf(10) ** -25)
    print("DECISIVE: Q0263 Delta(F): all faces positive on %d of the 20, least floor(1000 x) = %d; negative on s725 %s, s726 %s (1e-6); the canonised "
          "(faces, least in 1e-6, flips, tetrahedra, reversing automorphisms) s725 %s, s726 %s; equal over five bases and a boost to < 1e-25: %s; as the card: %s" %
          (len(pos18), least18, neg["s725"], neg["s726"], canon["s725"], canon["s726"], spr < mp.mpf(10) ** -25, delta_ok))
    # 4b. completeness of the 20: the horoball pattern of every survivor of the cusp screen
    keep, drop, sane, cuts, pat_only = [], [], True, [], []
    for n in surv:
        S = info[n]["S"]
        for dep in (0.03, 0.012):
            (pattern, own, group), npt, tl, cut = horoball_mirror((S["N"], S["nb"], S["pm"], S["zs"]), dep)
            if not (pattern and group == "deep") or n in amph:   # those in amph are certified already by an automorphism
                break
        sane &= own != "no" and npt >= 6
        (keep if pattern and group != "no" else drop).append(n); cuts.append(cut)
        if pattern and group == "no":
            pat_only.append(n)
        print(n, "horoballs", npt, "tiles", tl, "cutoff %.3f" % cut, "pattern mirror", pattern, "own group", own, "mirror keeps the group", group)
    complete = sane and keep == sorted(CARD20) and set(undecided) <= set(drop) and set(chiral) <= set(drop)
    print("DECISIVE: Q0263 completeness: of the %d manifolds passing the cusp screen, %d have no orientation-reversing symmetry (no mirror of the horoball "
          "pattern, or one that moves a face-pairing generator out of the group: %s), among them those undecided by triangulations %s; the other %d are the "
          "card's 20: %s" % (len(surv), len(drop), ",".join(pat_only), ",".join(undecided), len(keep), complete))
    # 5. the 3-generator presentations
    three = [n for n in names if len(C[n]["generators"]) == 3]
    homok, b2, mon, non, bad = 0, [], [], [], []
    for n in three:
        m = C[n]
        b, tor = homology_from(m["generators"], m["relators"])
        homok += (b, tor) == census_hom(m["homology"])
        if b == 2:
            b2.append(n); continue
        al, D, same = alexander(m["generators"], m["relators"])
        if D is None or not same:
            bad.append(n); continue
        (mon if abs(D[0]) == 1 and abs(D[max(D)]) == 1 else non).append(n)
    roots = [len(C[n]["generators"]) for n in ("m004", "m015", "s447")]
    print("DECISIVE: Q0263 presentations: %d with 3 generators and 2 relators (m004, m015, s447 have %s); Smith form equal to the census homology on %d; b_1 = 2 on %s; "
          "Alexander polynomial (Fox calculus) monic on %d, not monic on %d, undetermined on %d" %
          (len(three), roots, homok, ",".join(b2), len(mon), len(non), len(bad)))
    res = {n: nielsen(C[n]["generators"], C[n]["relators"]) for n in mon + non}
    tally = lambda ns, k: sum(1 for n in ns if res[n][k])
    col = [tally(mon, 0), sum(1 for n in mon if res[n][1] and res[n][2]), tally(non, 0), sum(1 for n in non if res[n][1] and res[n][2])]
    print("DECISIVE: Q0263 the card's collapse criterion within depth 2 and length 45: monic, both ends at one presentation %d, each end somewhere %d, of %d; "
          "not monic %d, %d, of %d" % (col[0], col[1], len(mon), col[2], col[3], len(non)))
    col_ok = col[1] == 112 and col[3] == 0
    good = (ex_ok and rough < 1e-8 and gap > 1e-5 and [hist[k] for k in range(1, 7)] == [0, 2, 0, 4, 0, 14] and col[0] == 103 and all(len(C[n]["relators"]) == 2 for n in three) and delta_ok and complete and col_ok and ok and worst < mp.mpf(10) ** -20 and amph == sorted(CARD20) and len(strict) == 18 and not s725_comb and stored_rev["s726"] > 0
            and sum(1 for n in CARD20 if n not in ("s725", "s726") and stored_rev[n] > 0) == 18 and info["s725"]["r1"] > 0
            and b2 == ["s789"] and len(mon) == 112 and len(non) == 45 and homok == 158)
    print("every item agrees with the card:", good)
    if not good:
        print("a check failed: see above")
        sys.exit(1)


if __name__ == "__main__":
    main()
