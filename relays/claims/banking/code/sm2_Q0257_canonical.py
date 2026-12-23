#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0257 (the refile of Q0222), amphicheirality and face margins over main's frozen census, and the 158 three-generator presentations.
Standard library, mpmath and numpy; input: the census (SHA-256 217e996c...). No outside topology package.

    python3 relays/claims/banking/code/sm2_Q0257_canonical.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0257_canonical.py --control  # flips made without regard to orientation: s725 loses its geometric decomposition, exit 1

  * Amphicheirality. A mirror makes the cusp shape mirror symmetric (Re tau = 0 or 1/2, or |tau| = 1), which leaves 41 of the 1,199. On these, a mirror f may be
    taken to fix the cusp at infinity, w -> u conj(w) + c, and keeps the pattern of horoballs above a size; that leaves finitely many f. Each is tested by
    f Gamma f^-1 = Gamma on generators, membership in Gamma by walking through the tetrahedra. Where every face is strictly convex (Epstein-Penner), the
    number of mirrors must equal the number of orientation-reversing automorphisms. s725 and s726 are also flipped (2-3) to their canonical decomposition.
  * Margins. The signed volume of the five light-like vectors at a face does not depend on the frame. Dividing by |v_i - v_0| does: the Euclidean norm on the
    frame, the Minkowski norm on which face vertex is v_0. Two faces are congruent if their ten squared lambda lengths agree in some order.
  * Fibredness, two relators and three generators, x_i of height a_i. Drop a column j with a_j != 0 from the Fox matrix. If for a pairing of rows and columns
    both paired entries have a single term of extreme height and the other product lies strictly inside, the 2 x 2 matrix is invertible over the Novikov ring
    of the free group (triangular leading part with units), so H_1 vanishes there and that direction lies in Sigma^1 (Sikorav). Both ends: the
    kernel of the height is finitely generated, and the manifold fibres (Stallings). Nielsen moves (x_i -> x_i x_j^e or x_j^e x_i) are searched to depth 3.
"""
import sys, json, hashlib, itertools, pathlib
from fractions import Fraction as Fr
import mpmath as mp
import numpy as np

CONTROL = "--control" in sys.argv
mp.mp.dps = 30; J = mp.mpc(0, 1); ok = {}
raw = (pathlib.Path(__file__).resolve().parents[4] / "data/census/census_le6_one_cusped.json").read_bytes()
ok["input"] = hashlib.sha256(raw).hexdigest().startswith("217e996cff6bbd29")
MAN = {m["name"]: m for m in json.loads(raw)["manifolds"]}
TY = {frozenset(s): k for k, ss in enumerate([((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]) for s in ss}
def parse(tri):
    L = tri.split("\n"); i = 0
    while not L[i].strip().startswith("torus"): i += 1
    while L[i].strip().startswith("torus") or not L[i].strip(): i += 1
    n = int(L[i]); tok = " ".join(L[i + 1:]).split(); p = 0; T = []
    for _ in range(n):
        nb = [int(v) for v in tok[p:p + 4]]; p += 4
        pm = [[int(c) for c in s] for s in tok[p:p + 4]]; p += 8
        cv = [[int(v) for v in tok[p + 16 * r:p + 16 * r + 16]] for r in range(4)]; p += 64
        T.append((nb, pm, cv, mp.mpc(tok[p], tok[p + 1]))); p += 2
    return T
def edge_cycles(T):                                         # per edge: the tetrahedra around it with the face crossed next
    seen = set(); out = []
    for t in range(len(T)):
        for a, b in itertools.combinations(range(4), 2):
            if (t, frozenset((a, b))) in seen: continue
            cyc = []; f, g = [x for x in range(4) if x not in (a, b)]; s = (t, a, b, f, g)
            while True:
                tt, aa, bb, ff, gg = s; seen.add((tt, frozenset((aa, bb)))); cyc.append((tt, TY[frozenset((aa, bb))], ff))
                nb, pm = T[tt][0], T[tt][1]; q = pm[ff]     # cross face ff; there the entered face is q[ff] and the next one is q[gg]
                s = (nb[ff], q[aa], q[bb], q[gg], q[ff])
                if s == (t, a, b, f, g): break
            out.append(cyc)
    return out
def shapes(T, cyc):
    n = len(T); rows = []
    for c in cyc:
        k = [[0, 0, 0] for _ in range(n)]
        for t, ty, _ in c: k[t][ty] += 1
        rows.append([x[0] - x[2] for x in k] + [x[2] - x[1] for x in k])
    for w in (0, 2):
        A = [0] * n; B = [0] * n
        for t in range(n):
            for v in range(4): A[t] -= T[t][2][w][4 * v + (v ^ 2)]; B[t] -= T[t][2][w][4 * v + (v ^ 1)]
        rows.append(A + B)
    z = [t[3] for t in T]
    val = lambda r, z: mp.fsum(r[i] * mp.log(z[i]) + r[n + i] * mp.log(1 - z[i]) for i in range(n))
    rhs = [mp.nint(mp.im(val(r, z)) / mp.pi) * mp.pi * J for r in rows]
    jac = np.array([[complex(r[i] / z[i] - r[n + i] / (1 - z[i])) for i in range(n)] for r in rows]); pick = []
    for i in range(len(rows)):
        if np.linalg.matrix_rank(jac[pick + [i]], tol=1e-8) == len(pick) + 1: pick.append(i)
    assert len(pick) == n
    for _ in range(4):
        F = mp.matrix([val(rows[i], z) - rhs[i] for i in pick])
        D = mp.matrix([[rows[i][k] / z[k] - rows[i][n + k] / (1 - z[k]) for k in range(n)] for i in pick]); d = mp.lu_solve(D, F)
        z = [z[k] - d[k] for k in range(n)]
    return z, max(abs(val(r, z) - c) for r, c in zip(rows, rhs))
def cusp(T, z):
    n = len(T); tri = {(t, v): {v ^ 1: mp.mpc(0), v ^ 2: mp.mpc(1), v ^ 3: z[t]} for t in range(n) for v in range(4)}
    pos = {(0, 0): (mp.mpc(1), mp.mpc(0))}; st = [(0, 0)]; tr = []; bad = mp.mpf(0)
    def glue(s, f):
        t, v = s; q = T[t][1][f]; s2 = (T[t][0][f], q[v]); u1, u2 = [u for u in range(4) if u not in (v, f)]
        A, B = pos[s]; P1, P2 = (A * tri[s][u] + B for u in (u1, u2)); w1, w2 = (tri[s2][q[u]] for u in (u1, u2))
        a = (P2 - P1) / (w2 - w1); return s2, (a, P1 - a * w1)
    while st:
        s = st.pop()
        for f in range(4):
            if f == s[1]: continue
            s2, m = glue(s, f)
            if s2 not in pos: pos[s2] = m; st.append(s2)
    for s in pos:
        for f in range(4):
            if f != s[1]: s2, m = glue(s, f); bad = max(bad, abs(m[0] / pos[s2][0] - 1)); tr.append(m[1] - pos[s2][1])
    tr = [x for x in tr if abs(x) > 1e-20]; e1 = tr[0]; e2 = next(x for x in tr if abs(mp.im(x / e1)) > 1e-15)
    def co(x): y = mp.im(x / e1) / mp.im(e2 / e1); return mp.re((x - y * e2) / e1), y
    rows = []
    for x in tr:
        c = [Fr(int(mp.nint(u * 5040)), 5040) for u in co(x)]; bad = max(bad, *(abs(mp.mpf(r.numerator) / r.denominator - u) for r, u in zip(c, co(x)))); rows.append(c)
    den = 5040; M = [[int(c * den) for c in r] for r in rows]  # the lattice in the basis e1, e2: integer row reduction
    b = []
    for col in (0, 1):
        while True:
            nz = [r for r in M if r[col]]
            if len(nz) <= 1: break
            p = min(nz, key=lambda r: abs(r[col])); M = [r if r is p else [r[0] - r[col] // p[col] * p[0], r[1] - r[col] // p[col] * p[1]] for r in M]
        p = next(r for r in M if r[col]); b.append(p); M = [r for r in M if r is not p and any(r)]
    w = [mp.mpf(p[0]) / den * e1 + mp.mpf(p[1]) / den * e2 for p in b]
    area = sum(abs(pos[s][0]) ** 2 * abs(mp.im(z[s[0]])) / 2 for s in pos); t = w[1] / w[0]
    bad = max(bad, abs(abs(mp.im(t)) * abs(w[0]) ** 2 / area - 1))
    if mp.im(t) < 0: t = mp.conj(t)
    while True:
        t -= mp.nint(mp.re(t))
        if abs(t) < 1 - mp.mpf(10) ** -26: t = -1 / t
        else: return t, bad
def cx(z): return [complex(x) for x in z]
def gluing(T): return {(t, f): (T[t][0][f], tuple(T[t][1][f])) for t in range(len(T)) for f in range(4)}
def cuspdev(G, z):                                          # developed cusp triangles: (scale, shift) per (t, v), and the total area
    n = len(z); tri = lambda t, v: {v ^ 1: 0j, v ^ 2: 1 + 0j, v ^ 3: z[t]}; pos = {(0, 0): (1 + 0j, 0j)}; st = [(0, 0)]
    while st:
        t, v = st.pop(); a, b = pos[t, v]
        for f in range(4):
            if f == v: continue
            t2, q = G[t, f]; s2 = (t2, q[v])
            if s2 in pos: continue
            u1, u2 = [u for u in range(4) if u not in (v, f)]; w1, w2 = tri(t2, q[v])[q[u1]], tri(t2, q[v])[q[u2]]; P1, P2 = a * tri(t, v)[u1] + b, a * tri(t, v)[u2] + b
            m = (P2 - P1) / (w2 - w1); pos[s2] = (m, P1 - m * w1); st.append(s2)
    return pos, sum(abs(pos[s][0]) ** 2 * abs(z[s[0]].imag) / 2 for s in pos), tri
def lam(G, z):                                              # squared lambda lengths at cusp area 1
    pos, A, tri = cuspdev(G, z); sc = A ** -0.5; side = lambda t, v, u, w: abs(pos[t, v][0]) * sc * abs(tri(t, v)[u] - tri(t, v)[w]); out = {}
    for t in range(len(z)):
        for v, u in itertools.permutations(range(4), 2): w = next(x for x in range(4) if x not in (u, v)); out[t, v, u] = 1 / (side(t, v, u, w) * side(t, u, v, w))
    return out
def pair(z, G, t, f, L):                                    # five light-like vectors: the face's three vertices, the two apexes
    a, b, c = [v for v in range(4) if v != f]; t2, q = G[t, f]; P = {0: None, 1: 0j, 2: 1 + 0j, 3: z[t]}
    std = lambda zz: {0: (1, 0), 1: (0, 1), 2: (1, 1), 3: (zz, 1)}
    # move a to infinity, b to 0, c to 1
    def norm(zz, A, B, C, D): s = std(zz); d = lambda x, y: s[x][0] * s[y][1] - s[x][1] * s[y][0]; return d(D, B) * d(C, A) / (d(D, A) * d(C, B))
    x, y = norm(z[t], a, b, c, f), norm(z[t2], q[a], q[b], q[c], q[f])
    # horosphere at infinity at height 1: rescale so that lambda^2(b, c) = |w|^2/(h_b h_c)
    hb, hc = 1 / L[t, a, b], 1 / L[t, a, c]; r = (L[t, b, c] * hb * hc) ** 0.5
    pts = [(None, 1.0), (0j, hb), (r + 0j, hc), (r * x, 1 / L[t, a, f]), (r * y, 1 / L[t2, q[a], q[f]])]
    vec = lambda w, h: np.array([0.5, 0, 0, 0.5]) / h if w is None else np.array([(abs(w) ** 2 + 1) / 2, w.real, w.imag, (abs(w) ** 2 - 1) / 2]) / h
    return [vec(*p) for p in pts]
def margin(z, G, t, f, L):                                 # signed volume of the five vectors: Lorentz invariant, positive when convex
    v = pair(z, G, t, f, L); D = [x - v[0] for x in v[1:]]; d = np.linalg.det(np.array(D)); o = np.linalg.det(np.array([v[1] - v[0], v[2] - v[0], v[3] - v[0], [1, 0, 0, 0]]))
    return d * np.sign(o)
def margins(z, G):
    L = lam(G, z); out = {}
    for t, f in G:
        t2, q = G[t, f]
        if (t2, q[f]) >= (t, f): out[t, f] = margin(z, G, t, f, L)
    return out
def autos(G, n, odd):                                       # combinatorial automorphisms of the given parity
    res = []; sgn = lambda p: sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2
    for t0 in range(n):
        for p0 in itertools.permutations(range(4)):
            if sgn(p0) != odd: continue
            M = {0: (t0, p0)}; st = [0]; good = True
            while st and good:
                t = st.pop(); T_, p = M[t]
                for f in range(4):
                    s, q = G[t, f]; S_, Q_ = G[T_, p[f]]; r = [0] * 4
                    for v in range(4): r[q[v]] = Q_[p[v]]
                    r = tuple(r)
                    if s in M:
                        if M[s] != (S_, r): good = False; break
                    else: M[s] = (S_, r); st.append(s)
            if good and len({v[0] for v in M.values()}) == n: res.append(M)
    return res
CARD20 = ['m003', 'm004', 'm135', 'm136', 'm206', 'm207', 's463', 's464', 's725', 's726', 's881', 's882', 's891', 's892', 's911', 's912', 's955', 's957', 's960', 's961']
def flip23(z, G, t, f):                                     # two tetrahedra on a face become three on the edge joining the apexes
    s, q = G[t, f]; a = [v for v in range(4) if v != f]; o = [f] + a; a = a if CONTROL or sum(o[i] > o[j] for i in range(4) for j in range(i + 1, 4)) % 2 == 0 else [a[1], a[0], a[2]]; n = len(z); keep = [x for x in range(n) if x not in (t, s)]; new = {x: i for i, x in enumerate(keep)}; N = [len(keep) + i for i in range(3)]
    loc = {}                                                # old outer face -> (new tetrahedron, new face, old vertex -> new label)
    for i in range(3):
        b, c = a[(i + 1) % 3], a[(i + 2) % 3]               # N_i = (apex of t, apex of s, b, c)
        loc[t, a[i]] = (N[i], 1, {f: 0, b: 2, c: 3}); loc[s, q[a[i]]] = (N[i], 0, {q[f]: 1, q[b]: 2, q[c]: 3})
    for x in keep:
        for g in range(4): loc[x, g] = (new[x], g, {v: v for v in range(4) if v != g})
    H = {}
    for (x, g), (nx, ng, mp_) in loc.items():
        y, r = G[x, g]; ny, nh, m2 = loc[y, r[g]]; p = [0] * 4; p[ng] = nh
        for v, w in mp_.items(): p[w] = m2[r[v]]
        H[nx, ng] = (ny, tuple(p))
    for i in range(3): H[N[i], 2] = (N[(i + 1) % 3], (0, 1, 3, 2)); H[N[(i + 1) % 3], 3] = (N[i], (0, 1, 3, 2))
    std = lambda zz: [(1, 0), (0, 1), (1, 1), (zz, 1)]; d = lambda u, v: u[0] * v[1] - u[1] * v[0]
    P = std(z[t]); Q_ = std(z[s]); A = np.array(P, complex)[a].T; B = np.array([Q_[q[v]] for v in a], complex).T    # the Moebius map of s into t's frame
    la, lb = np.linalg.solve(A[:, :2], A[:, 2]), np.linalg.solve(B[:, :2], B[:, 2]); M = (A[:, :2] * la) @ np.linalg.inv(B[:, :2] * lb); y = M @ np.array(Q_[q[f]], complex)
    cr = lambda p0, p1, p2, p3: d(p3, p1) * d(p2, p0) / (d(p3, p0) * d(p2, p1))
    return [z[x] for x in keep] + [cr(P[f], y, P[a[(i + 1) % 3]], P[a[(i + 2) % 3]]) for i in range(3)], H
def congr(z, G, faces):
    L = lam(G, z); out = []
    ip = lambda u, v: -2 * (-u[0] * v[0] + float(np.dot(u[1:], v[1:])))
    for t, f in faces: v = pair(z, G, t, f, L); out.append(np.array([[ip(x, y) for y in v] for x in v]))
    return out
same5 = lambda A, B: any(np.abs(A - B[np.ix_(p + r, p + r)]).max() < 1e-7 for p in itertools.permutations(range(3)) for r in ((3, 4), (4, 3)))
def horoballs(z, G, cut):                                   # every horoball of diameter >= cut (cusp area 1), modulo the lattice
    pos, A, tri = cuspdev(G, z); sc = A ** -0.5; L = lam(G, z); std = lambda zz: [(1, 0), (0, 1), (1, 1), (zz, 1)]; pts = []; seen = {}
    d = lambda u, v: u[0] * v[1] - u[1] * v[0]
    st = []
    for (t, v) in pos:                                      # a tetrahedron with v at infinity: its other corners
        w = tri(t, v); a, b = pos[t, v]; C = [None] * 4; D = [None] * 4
        for u in w: C[u] = (a * w[u] + b) * sc; D[u] = 1 / L[t, v, u]
        st.append((t, C, D, v))
    def add(w, h): pts.append((w, h))
    for t, C, D, v in st:
        for u in range(4):
            if u != v: add(C[u], D[u])
    # descend through the face opposite infinity
    todo = [(t, C, D, v) for t, C, D, v in st]; b1, b2 = lattice(z, G); det = (np.conj(b1) * b2).imag; been = set()
    def key(t, C):                                          # a tetrahedron modulo the lattice
        x = np.array(C); w = x[0]; m, n = np.floor(-(np.conj(b2) * w).imag / det + 1e-6), np.floor((np.conj(b1) * w).imag / det + 1e-6); return (t,) + tuple((round(float(c.real), 5) + 0.0, round(float(c.imag), 5) + 0.0) for c in x - m * b1 - n * b2)
    while todo:
        t, C, D, v = todo.pop(); s, q = G[t, v]; X, Y = [None] * 4, [None] * 4
        fc = [u for u in range(4) if u != v]; diam = max(abs(C[a] - C[b]) for a, b in itertools.combinations(fc, 2))
        if diam < cut: continue
        for u in fc: X[q[u]] = C[u]; Y[q[u]] = D[u]
        k = q[v]; g = [q[u] for u in fc]; S_ = std(z[s]); A_ = np.array([S_[x] for x in g], complex).T; B_ = np.array([[X[x], 1] for x in g], complex).T
        la, lb = np.linalg.solve(A_[:, :2], A_[:, 2]), np.linalg.solve(B_[:, :2], B_[:, 2]); y = (B_[:, :2] * lb) @ np.linalg.inv(A_[:, :2] * la) @ np.array(S_[k], complex)
        if abs(y[1]) < 1e-9 * abs(y[0]): continue             # back at infinity
        X[k] = y[0] / y[1]; kk = key(s, X)
        if kk in been: continue
        been.add(kk)
        Y[k] = abs(X[k] - X[g[0]]) ** 2 / (L[s, k, g[0]] * Y[g[0]]); add(X[k], Y[k])
        for u in range(4):
            if u != k: todo.append((s, X, Y, u))
    return [(w, h) for w, h in pts if h >= cut * (1 - 1e-9)], sc
def lattice(z, G):                                          # translations of the developed cusp, area 1
    pos, A, tri = cuspdev(G, z); sc = A ** -0.5; tr = []
    for (t, v) in pos:
        for f in range(4):
            if f == v: continue
            t2, q = G[t, f]; u1 = next(u for u in range(4) if u not in (v, f)); P1 = pos[t, v][0] * tri(t, v)[u1] + pos[t, v][1]; w1 = tri(t2, q[v])[q[u1]]; tr.append((P1 - pos[t2, q[v]][0] * w1 - pos[t2, q[v]][1]) * sc)
    tr = [x for x in tr if abs(x) > 1e-9]; b1 = tr[0]; b2 = next(x for x in tr if abs((np.conj(b1) * x).imag) > 1e-7); todo = tr[:]
    while todo:                                             # add one translation at a time, keeping a reduced basis
        x = todo.pop(); det = (np.conj(b1) * b2).imag; x = x - round(-(np.conj(b2) * x).imag / det) * b1; x = x - round((np.conj(b1) * x).imag / det) * b2
        if abs(x) < 1e-7: continue
        if abs((np.conj(b1) * x).imag) > 1e-7: todo += [b2, x]; b2 = x
        else: todo += [b1, x]; b1 = x
    while True:
        if abs(b2) < abs(b1): b1, b2 = b2, b1
        x = (b2 / b1).real; k = round(x)
        if abs(x) < 0.5 + 1e-9: break
        b2 = b2 - k * b1
    if abs(b2) < abs(b1): b1, b2 = b2, b1
    assert abs(abs((np.conj(b1) * b2).imag) - 1) < 1e-6; return b1, b2
def pattern(z, G, cut):                                     # reflections w -> u conj(w) + c of the cusp plane, modulo the lattice, that keep the horoball pattern
    pts, _ = horoballs(z, G, cut); b1, b2 = lattice(z, G); det = (np.conj(b1) * b2).imag; w = np.array([p[0] for p in pts]); h = np.array([p[1] for p in pts])
    co = lambda w: np.stack([-(np.conj(b2) * w).imag / det, (np.conj(b1) * w).imag / det], -1); keep = []; cw = co(w)
    near = lambda a, b: (np.abs((a - b) - np.round(a - b)) < 1e-6).all(-1)
    for i in range(len(w)):
        if not keep or not (near(cw[keep], cw[i]) & (np.abs(h[keep] - h[i]) < 1e-6)).any(): keep.append(i)
    w, h, cw = w[keep], h[keep], cw[keep]; top = np.nonzero(np.abs(h - h.max()) < 1e-6)[0]; V = [m * b1 + n * b2 for m in range(-3, 4) for n in range(-3, 4) if (m, n) != (0, 0)]
    us = [x / np.conj(b1) for x in V if abs(abs(x) - abs(b1)) < 1e-7]; us = [u for u in us if any(abs(u * np.conj(b2) - y) < 1e-6 for y in V)]; same_h = np.abs(h[:, None] - h[None, :]) < 1e-6; out = []
    for u in us:
        for k in top:
            c = w[k] - u * np.conj(w[top[0]]); im = co(u * np.conj(w) + c)
            if (near(im[:, None, :], cw[None, :, :]) & same_h).any(1).all(): out.append((u, c))
    return out, len(w)
def mirrors(z, G, cut=0.08):                                # the orientation-reversing isometries, counted: candidates from the pattern, then f Gamma f^-1 = Gamma
    cands, npt = pattern(z, G, cut); L = lam(G, z); n = len(z); eta = np.diag([-1.0, 1, 1, 1]); std = lambda zz: [None, 0j, 1 + 0j, zz]
    vec = lambda w, h: np.array([0.5, 0, 0, 0.5]) / h if w is None else np.array([(abs(w) ** 2 + 1) / 2, w.real, w.imag, (abs(w) ** 2 - 1) / 2]) / h
    pos, A, tri = cuspdev(G, z); sc = A ** -0.5
    # local frames: corner 0 at infinity, in the developed position of the cusp triangle (t, 0), so that f acts in tetrahedron 0's frame
    V = []
    for t in range(n): a, b = pos[t, 0] if (t, 0) in pos else (1, 0); w = tri(t, 0); V.append(np.array([vec(None, 1.0)] + [vec((a * w[u] + b) * sc, 1 / L[t, 0, u]) for u in (1, 2, 3)]).T)
    def nrm(M, f):                                          # unit normal to a face, pointing away from corner f
        B = np.array([M[:, v] for v in range(4) if v != f]) @ eta; x = np.linalg.svd(B)[2][-1]; x = x / np.sqrt(abs(x @ eta @ x)); return x if x @ eta @ M[:, f] < 0 else -x
    step = {}
    for (t, f), (s, q) in G.items():
        fv = [v for v in range(4) if v != f]; k = q[f]; B = np.array([V[s][:, q[v]] for v in fv] + [-nrm(V[s], k)]).T; co = np.linalg.solve(B, V[s][:, k]); W = np.zeros((4, 4))
        for v in fv: W[:, q[v]] = V[t][:, v]
        W[:, k] = np.array([V[t][:, v] for v in fv] + [nrm(V[t], f)]).T @ co; step[t, f] = np.linalg.solve(V[t], W)
    # generators of Gamma: face pairings of a developed fundamental domain based at tetrahedron 0
    dev = {0: V[0]}; st = [0]; gens = []
    while st:
        t = st.pop()
        for f in range(4):
            s = G[t, f][0]
            if s not in dev: dev[s] = dev[t] @ step[t, f]; st.append(s)
    for (t, f), (s, q) in G.items(): g = dev[t] @ step[t, f] @ np.linalg.inv(dev[s]); gens += [g] if np.abs(g - np.eye(4)).max() > 1e-6 else []
    wt = np.array([0.31, 0.23, 0.27, 0.19]); p = V[0] @ wt
    def member(h):
        X = h @ p; t, C = 0, V[0]
        for _ in range(400):
            b = np.linalg.solve(C, X); f = int(np.argmin(b))
            if b[f] > -1e-7: return t == 0 and np.abs(C - h @ V[0]).max() < 1e-4 * np.abs(C).max()
            C = C @ step[t, f]; t = G[t, f][0]
        raise RuntimeError("walk did not end")
    P0 = np.array([vec(None, 1.0), vec(0j, 1.0), vec(1 + 0j, 1.0), vec(1j, 1.0)]).T; good = 0
    assert all(member(g) for g in gens[:4])
    for u, c in cands:
        F = np.array([vec(None, 1.0), vec(c, 1.0), vec(u + c, 1.0), vec(-1j * u + c, 1.0)]).T @ np.linalg.inv(P0); Fi = np.linalg.inv(F); good += all(member(F @ g @ Fi) for g in gens)
    return good, len(cands), npt
def canonical(z, G):                                        # the card's rule: always across the most negative face between distinct tetrahedra
    k = 0
    while True:
        m = margins(z, G); neg = sorted((v, w) for w, v in m.items() if v < -1e-8 and G[w][0] != w[0])
        if not neg or k > 12: return z, G, k, sum(abs(v) < 1e-7 for v in m.values()), len(m)
        z, G = flip23(z, G, *neg[0][1]); k += 1
def delta(z, G, t, f, L):                                   # the card's Delta(F) by its own recipe, for the five choices of v_base
    v = [np.asarray(x, float) for x in pair(z, G, t, f, L)]; tri_, ap, bp = v[:3], v[3], v[4]; eta = np.diag([-1.0, 1, 1, 1])
    n = np.linalg.solve(np.array([ap] + tri_) @ eta, np.ones(4)); sg = np.sign(n @ eta @ bp - 1); V5 = [ap] + tri_ + [bp]
    return [sg * abs(np.linalg.det(np.array([V5[i] - V5[b] for i in range(5) if i != b]))) for b in range(5)]
# ---------------------------------------------------------------- the filter over all 1,199
def cusp_ratio(z, G):                                       # a mirror-symmetric lattice: |b1| = |b2|, or Re(b2/b1) in Z/2
    b1, b2 = lattice(z, G); t = b2 / b1; t = t if t.imag > 0 else np.conj(t); t -= round(t.real); return min(abs(t.real), abs(abs(t.real) - 0.5), abs(abs(t) - 1)) < 1e-7
cand = []; ntet = {}
for nm, m in MAN.items():
    T = parse(m["triangulation"]); ntet[nm] = len(T)
    if cusp_ratio(cx([t[3] for t in T]), gluing(T)): cand.append(nm)
amph, strict, odd, concave, info = [], [], {}, {}, {}; agree = True
for nm in cand:
    T = parse(MAN[nm]["triangulation"]); z, e = shapes(T, edge_cycles(T)); z = cx(z); G = gluing(T); m = margins(z, G); odd[nm] = len(autos(G, len(z), 1)) > 0; neg = [k for k, v in m.items() if v < -1e-8]; info[nm] = (z, G)
    nm_, _, _ = mirrors(z, G); nodd = len(autos(G, len(z), 1)); mir = nm_ > 0
    if min(m.values()) > 1e-8: strict.append(nm); agree = agree and nm_ == nodd      # the triangulation is canonical: the two counts must be equal
    else: concave[nm] = neg
    if mir: amph.append(nm)
ok["mirrors = automorphisms where canonical"] = agree; ok["amphicheiral"] = sorted(amph) == sorted(CARD20) and [sum(ntet[n] == k for n in amph) for k in range(2, 7)] == [2, 0, 4, 0, 14]
s18 = [n for n in CARD20 if n in strict]; ok["18 strict, s725 alone without a mirror automorphism"] = sorted(set(CARD20) - set(s18)) == ["s725", "s726"] and [n for n in CARD20 if not odd[n]] == ["s725"] and all(len(concave[n]) == 2 for n in ("s725", "s726"))
print("cusp shapes allowing a mirror: %d of %d; amphicheiral: %s" % (len(cand), len(MAN), sorted(amph)))
print("strictly convex as given: %d of the 20; no orientation-reversing automorphism: %s" % (len(s18), [n for n in CARD20 if not odd[n]]))
# ---------------------------------------------------------------- s725 against s726
Gr = {n: congr(*info[n], concave[n]) for n in ("s725", "s726")}; vol = {n: [margins(*info[n])[k] for k in concave[n]] for n in Gr}; allg = Gr["s725"] + Gr["s726"]
ok["the four concave faces are congruent"] = all(same5(allg[0], g) for g in allg[1:])
mk = sorted({round(float(abs(vol["s725"][0]) / np.prod([np.sqrt(allg[0][b, k]) for k in range(5) if k != b])), 5) for b in range(3)})
print("signed volumes at the concave faces: %s; all four congruent: %s; Minkowski-normalised values over the choice of v_0: %s" % ({n: [round(float(v), 5) for v in vol[n]] for n in vol}, ok["the four concave faces are congruent"], mk))
can = {}
for n in ("s725", "s726"): z, G, k, flat, nf = canonical(*info[n]); can[n] = (k, len(z), nf, flat, len(autos(G, len(z), 1)), min(x.imag for x in z) > 0); print("%s after %d flips: %d tetrahedra, %d faces, %d flat, %d orientation-reversing automorphisms, all shapes positive %s" % ((n,) + can[n]))
ok["s725 has a mirror after flipping"] = all(can[n] == (4, 10, 20, 0, 4, True) for n in can)
dl = {n: {k: delta(z, G, *k, lam(G, z)) for k in margins(z, G)} for n in CARD20 for z, G in [info[n]]}
spread = max(max(v) - min(v) for d in dl.values() for v in d.values()); neg6 = {n: sorted(round(1e6 * v[0]) for v in dl[n].values() if v[0] < 0) for n in ("s725", "s726")}
low18 = min(v[0] for n in s18 for v in dl[n].values()); minc = {n: min(margins(*canonical(*info[n])[:2]).values()) for n in can}
ok["Delta"] = spread < 1e-8 and all(v == [-11742058] * 2 for v in neg6.values()) and low18 >= 5.196 and all(abs(delta_ - m_) < 1e-8 for n in CARD20 for k, m_ in margins(*info[n]).items() for delta_ in [dl[n][k][0]])
ok["canonical minimum"] = all(round(1e6 * v) == 2429249 for v in minc.values())
print("Delta by the card's recipe equals the signed volume and does not depend on v_base: %s; concave faces, times 10^6: %s; smallest over the other 18: %.6f; smallest after canonicalization: %s" % (ok["Delta"], neg6, low18, {n: "%.6f" % v for n, v in minc.items()}))
# ---------------------------------------------------------------- the 158 presentations
three = [m for m in MAN.values() if len(m["generators"]) == 3]; num = lambda w: [(ord(c.lower()) - 97, 1 if c.islower() else -1) for c in w]
def height(R):                                              # primitive integer vector killed by both exponent rows; None when b_1 > 1
    E = [[sum(s for g, s in r if g == j) for j in range(3)] for r in R]; h = [E[0][1] * E[1][2] - E[0][2] * E[1][1], E[0][2] * E[1][0] - E[0][0] * E[1][2], E[0][0] * E[1][1] - E[0][1] * E[1][0]]; g = int(np.gcd.reduce(h)); return [x // g for x in h] if g else None
def terms(R, h):                                            # heights and signs of the Fox derivatives' terms
    out = []
    for r in R:
        row = [[], [], []]; a = 0
        for g, s in r:
            if s > 0: row[g].append((a, 1)); a += h[g]
            else: a -= h[g]; row[g].append((a, -1))
        out.append(row)
    return out
def pmul(p, q): o = {}; [o.__setitem__(a + b, o.get(a + b, 0) + x * y) for a, x in p.items() for b, y in q.items()]; return o
def monic(R, h):
    M = [[(lambda d: [d.__setitem__(a, d.get(a, 0) + s) for a, s in e] and d or d)({}) for e in row] for row in terms(R, h)]; j = max(range(3), key=lambda k: abs(h[k])); c = [k for k in range(3) if k != j]
    D = pmul(M[0][c[0]], M[1][c[1]])
    for a, x in pmul(M[0][c[1]], M[1][c[0]]).items(): D[a] = D.get(a, 0) - x
    D = {a: x for a, x in D.items() if x}; return bool(D) and abs(D[max(D)]) == 1 and abs(D[min(D)]) == 1     # the extra factor (t^h - 1)/(t - 1) is monic
def ends(R, h):
    T_ = terms(R, h); got = [False, False]
    for sg in (0, 1):
        E = [[(lambda hs: (min(hs), hs.count(min(hs))) if hs else (10 ** 6, 0))([a if sg else -a for a, _ in e]) for e in row] for row in T_]
        for j in range(3):
            if h[j] == 0: continue
            c = [k for k in range(3) if k != j]
            for p in (c, c[::-1]):
                if E[0][p[0]][1] == 1 and E[1][p[1]][1] == 1 and E[0][p[0]][0] + E[1][p[1]][0] < E[0][p[1]][0] + E[1][p[0]][0]: got[sg] = True
    return got
def card_ends(R, h):                                        # the card's criterion as written, with its counts c_r(x_j)
    got = []
    for top in (True, False):
        cnt = []; pick = max if top else min
        for r_ in R:
            hs = [0]
            for g, s_ in r_: hs.append(hs[-1] + s_ * h[g])
            M = pick(hs); c = [0, 0, 0]
            for m_, (g, s_) in enumerate(r_): c[g] += pick(hs[m_], hs[m_ + 1]) == M
            cnt.append(c)
        got.append(any(h[p[2]] != 0 and cnt[r1][p[0]] == 1 and cnt[1 - r1][p[0]] == 0 and cnt[1 - r1][p[1]] == 1 for r1 in (0, 1) for p in itertools.permutations(range(3))))
    return got
def reduce_(w):
    o = []
    for g, s in w:
        if o and o[-1] == (g, -s): o.pop()
        else: o.append((g, s))
    while len(o) > 1 and o[0] == (o[-1][0], -o[-1][1]): o = o[1:-1]
    return o
MOVES = [(i, j, e, left) for i in range(3) for j in range(3) if i != j for e in (1, -1) for left in (0, 1)]
def move(R, mv):
    i, j, e, left = mv; f = [(j, e), (i, 1)] if left else [(i, 1), (j, e)]; b = [(g, -s) for g, s in f[::-1]]
    return [reduce_([y for g, s in r for y in ((f if s > 0 else b) if g == i else [(g, s)])]) for r in R]
def collapse(R, most=3, crit=None, bound=None):                                            # smallest depth by which both ends have collapsed
    key = lambda R: tuple(tuple(w) for w in R); level = [R]; seen = {key(R)}; got = [False, False]
    for depth in range(most + 1):
        nxt = []
        for Q_ in level:
            h = height(Q_)
            e = (ends if crit is None else crit)(Q_, h); got = [a or b for a, b in zip(got, e)]
            if all(got): return depth
        if depth == most: return None
        for Q_ in level:
            for mv in MOVES:
                N_ = move(Q_, mv); k = key(N_)
                if k not in seen and (bound is None or sum(map(len, N_)) <= bound): seen.add(k); nxt.append(N_)
        level = nxt
b2, non, mon = [], [], []
for m in three:
    R = [num(r) for r in m["relators"]]; h = height(R); (b2 if h is None else mon if monic(R, h) else non).append(m["name"])
dep = {n: collapse([num(r) for r in MAN[n]["relators"]]) for n in mon}; miss = [n for n in mon if dep[n] is None]
false = [n for n in non if collapse([num(r) for r in MAN[n]["relators"]], 2) is not None]; ok["no non-monic one collapses"] = not false
ok["158 = 1 + 45 + 112"] = (len(three), b2, len(non), len(mon)) == (158, ["s789"], 45, 112); ok["all monic collapse"] = not miss
nums = lambda n: [num(r) for r in MAN[n]["relators"]]; cm = {n: collapse(nums(n), 2, card_ends, 45) for n in mon}; cn = {n: collapse(nums(n), 2, card_ends, 45) for n in non}
ok["the card's criterion"] = all(v is not None for v in cm.values()) and all(v is None for v in cn.values())
# each word of extremal height in column j sits at the extreme less max(0, h_j) (upward), so the counts are those of the leading Fox terms
def shifted(R, h):
    T_ = terms(R, h)
    for r_, row in zip(R, T_):
        hs = [0]
        for g, s_ in r_: hs.append(hs[-1] + s_ * h[g])
        steps = [[], [], []]
        for m_, (g, s_) in enumerate(r_): steps[g].append((max(hs[m_], hs[m_ + 1]), min(hs[m_], hs[m_ + 1])))
        for j in range(3):
            if sorted(a for a, _ in row[j]) != sorted(u - max(0, h[j]) for u, _ in steps[j]) or sorted(a for a, _ in row[j]) != sorted(l - min(0, h[j]) for _, l in steps[j]): return False
    return True
ok["counts are leading Fox terms"] = all(shifted(nums(n), height(nums(n))) for n in mon + non)
print("the card's criterion with its counts, two moves, length at most 45: %d of %d monic, %d of %d non-monic; the counts are those of the leading Fox terms: %s" % (sum(v is not None for v in cm.values()), len(cm), sum(v is not None for v in cn.values()), len(cn), ok["counts are leading Fox terms"]))
hist = lambda d: {k: sum(v == k for v in d.values()) for k in (0, 1, 2, 3, None)}
print("three generators: %d; b_1 = 2: %s; non-monic %d, monic %d; depth by which both ends collapse %s; not collapsed %s; non-monic ones passing within two moves %s" % (len(three), b2, len(non), len(mon), hist(dep), miss, false))
print("DECISIVE: exactly the card's 20 of the 1,199 are amphicheiral, at 2, 4, 6 tetrahedra in numbers 2, 4, 14: %s" % (ok["input"] and ok["amphicheiral"] and agree))
print("DECISIVE: 18 of the 20 triangulations are strictly convex; s725 and s726 have two concave faces each and only s725 lacks an orientation-reversing automorphism; four flips, not one, bring either to its canonical decomposition of 10 tetrahedra with 4 such automorphisms: %s" % (ok["18 strict, s725 alone without a mirror automorphism"] and ok["s725 has a mirror after flipping"]))
print("DECISIVE: the concave faces of s725 and s726 are all congruent, each with 10^6 Delta = -11742058 whatever v_base; the other 18 have Delta at least 5.196, and the canonical minimum is 2.429249: %s" % (ok["the four concave faces are congruent"] and ok["Delta"] and ok["canonical minimum"]))
print("DECISIVE: of 158 three-generator presentations one has b_1 = 2, 45 are non-monic, 112 monic, and all 112 satisfy the card's criterion at both ends within two Nielsen moves, no non-monic one does: %s" % (ok["the card's criterion"] and ok["counts are leading Fox terms"] and ok["158 = 1 + 45 + 112"] and ok["no non-monic one collapses"] and ok["all monic collapse"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: the mirrors, the determinants, the canonical decompositions and the fibring criterion reproduce as filed" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
