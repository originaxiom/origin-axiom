#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0250 (the refile of Q0223), the cusp tori's twisted determinants and the Ad^3 / SL(2, C) cochains. mpmath, numpy, standard library;
input: main's frozen census (SHA-256 217e996c...).

    python3 relays/claims/banking/code/sm2_Q0250_cusps.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0250_cusps.py --control  # the Hessian without the exp(-2 pi a^2 Im tau) term: the split moves, exit 1

  * Shapes: Newton at 50 digits on N independent rows among the edge and cusp equations, all rows then checked.
  * The cusp torus: 4N triangles, corner parameters z, 1/(1-z), (z-1)/z, developed over a spanning tree; every other gluing is a translation
    (ratio 1: completeness). The lattice they generate, its area against the triangles', and tau_M reduced.
  * log D = 2 Re log theta_1(pi v) - 2 pi a^2 Im tau - 2 log|eta|, v = b - a tau. At a 2-torsion point (critical by symmetry), with
    h = d^2/dv^2 log theta_1(pi v): L_bb = 2 Re h, L_ab = -2 Re(tau h), L_aa = 2 Re(tau^2 h) - 4 pi Im tau.
  * Global maxima: -log D is up to a constant the Green function of the flat torus, whose critical points number 3 (the 2-torsion points) or 5
    (these and one more pair) by Lin and Wang's theorem. So a negative definite Hessian at the best 2-torsion point, with no larger value
    on a 60 x 60 grid, locks the maximum there; otherwise the extra pair, found by Newton from the best point along the unstable direction, is the maximum.
  * |Re tau| on the 13 saddles and on the locked cusps against 4499/10000, as the card now lists them.
    Why the theorem suffices: log D has no local minimum and its only pole is the origin, so (saddles) - (maxima) = 1 on the torus; a strict maximum
    at the best 2-torsion point therefore leaves no room for one further pair of non-degenerate critical points.
  * The cochains: Moebius face pairings over a spanning tree of tetrahedra, one relator per edge, Fox derivatives, d_0 and J in Ad^3 and in every
    sign lift; ranks from singular values, with the gap checked.
"""
import sys, json, hashlib, itertools, pathlib
from fractions import Fraction as Fr
import mpmath as mp
import numpy as np

CONTROL = "--control" in sys.argv
mp.mp.dps = 50; J = mp.mpc(0, 1); ok = {}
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
# ---------------------------------------------------------------- the determinant
def eta(t): q = mp.exp(J * mp.pi * t); return abs(mp.jtheta(2, 0, q) * mp.jtheta(3, 0, q) * mp.jtheta(4, 0, q) / 2) ** (mp.mpf(1) / 3)
def Dv(a, b, t): return (mp.exp(-mp.pi * a * a * mp.im(t)) * abs(mp.jtheta(1, mp.pi * (b - a * t), mp.exp(J * mp.pi * t))) / eta(t)) ** 2
def derivs(a, b, t):                                        # gradient and Hessian of log D
    q = mp.exp(J * mp.pi * t); u = mp.pi * (b - a * t); f0, f1, f2 = (mp.jtheta(1, u, q, k) for k in (0, 1, 2))
    g = mp.pi * f1 / f0; h = mp.pi ** 2 * (f2 / f0 - (f1 / f0) ** 2); y = 0 if CONTROL else mp.im(t)
    return (2 * mp.re(-t * g) - 4 * mp.pi * a * y, 2 * mp.re(g)), (2 * mp.re(t * t * h) - 4 * mp.pi * y, -2 * mp.re(t * h), 2 * mp.re(h))
def eigs(H): s, d = (H[0] + H[2]) / 2, mp.sqrt(((H[0] - H[2]) / 2) ** 2 + H[1] ** 2); return s - d, s + d
def grid(t, n=60):
    t = complex(t); a, b = np.meshgrid(np.arange(n) / n, np.arange(n) / n, indexing="ij"); v = b - a * t; q = np.exp(2j * np.pi * t); w = np.exp(2j * np.pi * v)
    f = np.abs(1 - w) * np.exp(np.pi * v.imag)              # |2 sin(pi v)|, up to the q-products
    for k in range(1, 12): f = f * np.abs((1 - q ** k * w) * (1 - q ** k / w))
    with np.errstate(divide="ignore"): L = 2 * np.log(f) + 2 * (np.pi / 6) * -t.imag - 2 * np.pi * a ** 2 * t.imag
    i = np.unravel_index(np.argmax(L), L.shape); return float(np.exp(L[i])), (i[0] / n, i[1] / n)
LIST13 = ["m003", "m010", "m029", "m116", "m118", "m119", "m141", "m160", "m170", "m180", "m185", "s772", "s779"]
small = [m["name"] for m in MAN.values() if m["tetrahedra"] <= 4]; COH = small + ["s447", "s772", "s779"]
half = mp.mpf(1) / 2; saddles, locked, res, prodmax, gl, near0 = [], [], {}, mp.mpf(0), True, []
SH = {}; geo = mp.mpf(0)
for nm in COH:
    T = parse(MAN[nm]["triangulation"]); cyc = edge_cycles(T); z, e1 = shapes(T, cyc); t, e2 = cusp(T, z); SH[nm] = (T, cyc, z); geo = max(geo, e1, e2)
    pts = [(half, mp.mpf(0)), (mp.mpf(0), half), (half, half)]; vals = [Dv(a, b, t) for a, b in pts]
    prodmax = max(prodmax, abs(vals[0] * vals[1] * vals[2] - 4)); k = max(range(3), key=lambda i: vals[i]); lo, hi = eigs(derivs(*pts[k], t)[1]); near0.append(abs(hi))
    gmax, gpt = grid(t)
    if hi < 0:
        locked.append(nm); gl &= gmax <= float(vals[k]) * (1 + 1e-9); res[nm] = (t, vals[k])
    else:
        saddles.append(nm); H = derivs(*pts[k], t)[1]; ang = mp.atan2(2 * H[1], H[0] - H[2]) / 2; ux, uy = mp.cos(ang), mp.sin(ang)
        sc = max((mp.mpf(i) / 400 for i in range(1, 121)), key=lambda s: Dv(pts[k][0] + s * ux, pts[k][1] + s * uy, t)); a, b = pts[k][0] + sc * ux, pts[k][1] + sc * uy  # along the unstable direction
        for _ in range(12):
            g, H = derivs(a, b, t); dt = H[0] * H[2] - H[1] ** 2; a, b = a - (H[2] * g[0] - H[1] * g[1]) / dt, b - (H[0] * g[1] - H[1] * g[0]) / dt
        g, H = derivs(a, b, t); D = Dv(a, b, t); res[nm] = (t, D, a % 1, b % 1)
        off = max(abs(2 * a - mp.nint(2 * a)), abs(2 * b - mp.nint(2 * b))) > 1e-3
        gl &= bool(max(abs(x) for x in g) < 1e-20 and eigs(H)[1] < 0 and D > vals[k] and float(D) >= gmax * (1 - 1e-9) and off)
ok["geometry"] = geo < mp.mpf(10) ** -30; ok["Jacobi"] = prodmax < mp.mpf(10) ** -25
ok["split"] = len(small) == 63 and len(COH) == 66 and len(locked) == 53 and saddles == LIST13 and min(near0) > 1e-6
ok["maxima"] = gl
t3 = res["m003"]; third = sorted((float(t3[2]), float(t3[3]))) if len(t3) > 3 else [0, 0]
ok["values"] = (len(t3) > 3 and len(res["s772"]) > 3 and abs(t3[1] - mp.sqrt(3)) < 1e-20 and all(min(abs(3 * x - k) for k in (1, 2)) < 1e-12 for x in third)
                and int(mp.nint(res["s772"][1] * 10 ** 8)) == 201466533 and abs(abs(mp.re(res["s772"][0])) - half) < 1e-25 and abs(mp.im(res["s772"][0]) - mp.sqrt(7) / 2) < 1e-25
                and abs(res["m004"][0] - 2 * J * mp.sqrt(3)) < 1e-25 and "m004" in locked and "s447" in locked)
far = {n: mp.nstr(abs(mp.re(res[n][0])), 6) for n in saddles if abs(mp.re(res[n][0])) < mp.mpf(4499) / 10000}; inner = [n for n in locked if abs(mp.re(res[n][0])) >= mp.mpf(4499) / 10000]
ok["boundary list"] = far == {"m141": "0.413978", "m170": "0.394545", "m185": "0.350753"} and sorted(inner) == ["m015", "m035", "m038"]
print("66 cusps: geometry residuals below 1e-30 %s; product identity below 1e-25 %s; locked %d, saddles %d: %s" % (ok["geometry"], ok["Jacobi"], len(locked), len(saddles), saddles))
print("saddles with |Re tau| below 0.4499: %s; locked cusps with |Re tau| >= 0.4499: %s; smallest |top eigenvalue| of the log D Hessian %s" % (far, inner, mp.nstr(min(near0), 4)))
# ---------------------------------------------------------------- the cochains
def moeb(src, dst):                                         # the 2 x 2 matrix taking three points (vectors) to three points
    def fr(P): a = mp.matrix([[P[0][0], P[1][0]], [P[0][1], P[1][1]]]); s = mp.lu_solve(a, mp.matrix(P[2])); return mp.matrix([[P[0][0] * s[0], P[1][0] * s[1]], [P[0][1] * s[0], P[1][1] * s[1]]])
    M = fr(dst) * mp.inverse(fr(src)); return M / mp.sqrt(mp.det(M))
def pairings(T, cyc, z):
    n = len(T); std = [[(1, 0), (0, 1), (1, 1), (x, 1)] for x in z]; M = {0: mp.eye(2)}; st = [0]; tree = set()
    ap = lambda A, v: (A[0, 0] * v[0] + A[0, 1] * v[1], A[1, 0] * v[0] + A[1, 1] * v[1])
    def adj(t, f):
        q = T[t][1][f]; us = [u for u in range(4) if u != f]
        return moeb([std[T[t][0][f]][q[u]] for u in us], [ap(M[t], std[t][u]) for u in us])
    while st:
        t = st.pop()
        for f in range(4):
            s = T[t][0][f]
            if s not in M: M[s] = adj(t, f); st.append(s); tree |= {(t, f), (s, T[t][1][f][f])}
    gen = {}; mats = []
    for t in range(n):
        for f in range(4):
            if (t, f) in tree or (t, f) in gen: continue
            gen[(t, f)] = (len(mats), 1); gen[(T[t][0][f], T[t][1][f][f])] = (len(mats), -1); mats.append(adj(t, f) * mp.inverse(M[T[t][0][f]]))
    return mats, [[gen[(t, f)] for t, _, f in c if (t, f) in gen] for c in cyc]
def sym2(A): a, b, c, d = A[0, 0], A[0, 1], A[1, 0], A[1, 1]; return mp.matrix([[a * a, a * b, b * b], [2 * a * c, a * d + b * c, 2 * b * d], [c * c, c * d, d * d]])
def chain(ms, rel):
    d = ms[0].rows; r = len(ms); inv = [mp.inverse(m) for m in ms]; d0 = mp.zeros(d * r, d); JJ = mp.zeros(d * len(rel), d * r); I = mp.eye(d); worst = mp.mpf(0)
    for j, m in enumerate(ms):
        for x in range(d):
            for y in range(d): d0[d * j + x, y] = m[x, y] - I[x, y]
    for i, R in enumerate(rel):
        P = mp.eye(d)
        for j, s in R:
            if s < 0: P = P * inv[j]
            for x in range(d):
                for y in range(d): JJ[d * i + x, d * j + y] += s * P[x, y]
            if s > 0: P = P * ms[j]
        worst = max(worst, mp.mnorm(P - I, "f"))
    return d0, JJ, max(worst, mp.mnorm(JJ * d0, "f"))
def npm(M): return np.array([[complex(M[i, j]) for j in range(M.cols)] for i in range(M.rows)])
def rank(M): s = np.linalg.svd(M, compute_uv=False); return int((s > 1e-7).sum()), bool(((s > 1e-4) | (s < 1e-11)).all())
C14 = [m["name"] for m in MAN.values() if m["tetrahedra"] <= 3] + ["s447", "s772", "s779"]
lowsv = 1e9; lifts = 0; ad = True; spin = True; cochain = mp.mpf(0); per = {}
for nm in C14:
    T, cyc, z = SH[nm]; ms, rel = pairings(T, cyc, z); r = len(ms); ad &= r == len(T) + 1 and len(rel) == len(T)
    d0, JJ, e = chain([sym2(m) for m in ms], rel); cochain = max(cochain, e); a, b = npm(d0), npm(JJ); r0, c0 = rank(a); r1, c1 = rank(b)
    ad &= c0 and c1 and r0 == 3 and r1 == 3 * r - 4 and 3 * r - r0 - r1 == 1
    H = np.diag([1.0, -0.5, 2.0]) + np.array([[0, 1j, 1], [-1j, 0, 0.5], [1, 0.5, 0]]); U = (np.eye(3) + 1j * H) @ np.linalg.inv(np.eye(3) - 1j * H); W = lambda k: np.kron(np.eye(k), U)
    M1, M2 = np.hstack([a, b.conj().T]), np.hstack([W(r) @ a @ U.conj().T, (W(len(rel)) @ b @ W(r).conj().T).conj().T])
    ad &= bool(np.max(np.abs(np.linalg.svd(M1, compute_uv=False) - np.linalg.svd(M2, compute_uv=False))) < 1e-11 * max(1, np.linalg.norm(M1)))
    cnt = 0
    for sg in itertools.product((1, -1), repeat=r):
        good = True
        for R in rel:
            P = mp.eye(2)
            for j, s in R: P = P * (sg[j] * (ms[j] if s > 0 else mp.inverse(ms[j])))
            if abs(P[0, 0] - 1) > 1e-20: good = False; break
        if not good: continue
        cnt += 1; d0, JJ, e = chain([s * m for s, m in zip(sg, ms)], rel); cochain = max(cochain, e); r0, c0 = rank(npm(d0)); r1, c1 = rank(npm(JJ))
        spin &= c0 and c1 and r0 == 2 and 2 * r - r0 - r1 == 0; lowsv = min(lowsv, np.linalg.svd(npm(d0), compute_uv=False)[-1], np.linalg.svd(np.hstack([npm(d0), npm(JJ).conj().T]), compute_uv=False)[-1])
    per[nm] = cnt; lifts += cnt
ok["Ad^3"] = bool(ad) and len(C14) == 14 and cochain < mp.mpf(10) ** -30; ok["spin"] = bool(spin) and lifts == 36 and lowsv > 1e-4
print("14 manifolds: relators and J d_0 zero below 1e-30 %s; SL(2, C) lifts %s, total %d; smallest singular value of d_0 and [d_0, J^H] over the lifts %.3g" % (cochain < mp.mpf(10) ** -30, per, lifts, lowsv))
print("DECISIVE: on all 66 cusps D(1/2, 0) D(0, 1/2) D(1/2, 1/2) = 4; the best 2-torsion point is a strict maximum on 53, m004 and s447 among them, and a saddle on exactly the 13 listed: %s"
      % (ok["input"] and ok["geometry"] and ok["Jacobi"] and ok["split"]))
print("DECISIVE: ten of the 13 have |Re tau| >= 4499/10000, and m141, m170, m185 lie below it at 0.413978, 0.394545, 0.350753; the locked cusps above it are m015, m035, m038: %s" % ok["boundary list"])
print("DECISIVE: the maximum is global at 2-torsion on the 53 and off it on the 13, sqrt 3 at 3-torsion on m003 and 2.01466533 on s772: %s" % (ok["maxima"] and ok["values"]))
print("DECISIVE: on the 14 manifolds J d_0 = 0, Ad^3 has right nullity 4 and b_1 = 1, and none of the 36 SL(2, C) lifts has a harmonic 0- or 1-cochain (singular values above 1e-4): %s" % (ok["Ad^3"] and ok["spin"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: the counts, the lists, the maxima and the cochains reproduce as filed" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
