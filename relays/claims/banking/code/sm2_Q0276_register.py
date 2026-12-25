#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0276 (the refile of Q0269 and Q0029). mpmath, sympy, numpy.

    python3 relays/claims/banking/code/sm2_Q0276_register.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0276_register.py --control  # C_omega replaced by L R: the walks no longer commute with the charge, exit 1

  * The Weil register at 40 digits: every relation, the sectors, their characteristic polynomials (from power sums) against the 18 printed ones.
  * tr of the order-3 element: det(g - 1) = 3, so |tr| = sqrt 3 at every N = 3^k; the sign is read at k = 1..5.
  * The Jacobian cubic and the blow-up in sympy, exactly.
  * The five seeds: Newton on whole closed orbits (Q0277's solver), volumes, step ratios.
"""
import sys, itertools
import mpmath as mp, sympy as sp
CONTROL = "--control" in sys.argv; ok = {}; mp.mp.dps = 40; I = mp.mpc(0, 1); eps = mp.mpf(10) ** -30
def gate(name, v): ok[name] = bool(v); return ok[name]
nrm = lambda A: max(abs(A[i, j]) for i in range(A.rows) for j in range(A.cols))
def reg(N, r=1):
    z = lambda t: mp.expjpi(2 * mp.mpf(t % N) / N); h = (N + 1) // 2; G = mp.fsum(z(-r * h * b * b) for b in range(N)); L = mp.diag([z(r * h * j * j) for j in range(N)]); S = mp.matrix([[z(r * a * c) / G for c in range(N)] for a in range(N)]); R = S * L.H * S.H
    Cw = L * R.H if not CONTROL else L * R; C3 = S * S * (L * R.H); Ci = Cw.H; cj = lambda A: A + Cw * A * Ci + Cw * Cw * A * Ci * Ci; return z, L, S, R, C3, cj(L), cj(R)
w3 = mp.expjpi(mp.mpf(2) / 3); rel = True; same_dag = True; POL = {}; DIM = {}
def sectors(N):
    z, L, S, R, C3, Wp, Wm = reg(N); W6 = Wp + Wm; E = mp.eye(N); C32 = C3 * C3; out = []
    for q in range(3):
        P = (E + mp.conj(w3) ** q * C3 + mp.conj(w3) ** (2 * q) * C32) / 3; d = int(mp.nint(mp.re(sum(P[i, i] for i in range(N))))); M = P; ps = []
        for _ in range(d): M = M * W6; ps.append(mp.re(sum(M[i, i] for i in range(N))))
        e = [mp.mpf(1)]
        for k in range(1, d + 1): e.append(mp.fsum((-1) ** (j - 1) * e[k - j] * ps[j - 1] for j in range(1, k + 1)) / k)
        out.append([(-1) ** k * e[k] for k in range(d + 1)])
    return out, [len(p) - 1 for p in out], (z, L, S, R, C3, Wp, Wm)
for N in (3, 5, 7, 9, 15, 27):
    POL[N], DIM[N], (z, L, S, R, C3, Wp, Wm) = sectors(N); E = mp.eye(N); X = mp.matrix(N, N); Z = mp.diag([z(j) for j in range(N)])
    for j in range(N): X[j, (j + 1) % N] = 1
    W6 = Wp + Wm; rel &= max(nrm(X * Z - z(1) * Z * X), nrm(S * S.H - E), nrm(L * S * L - S * L.H * S), nrm(C3 * C3 * C3 - E), nrm(C3 - S.H * L.H), nrm(Wp * Wm - Wm * Wp), nrm(W6 * C3 - C3 * W6)) < eps; same_dag &= nrm(Wm - Wp.H) < eps
x = sp.symbols("x"); s5, s21 = sp.sqrt(5), sp.sqrt(21); h = sp.Rational(1, 2)
CARD = {3: (x, x**2 - 9, sp.Integer(1)), 5: (x + 2*s5, (x - (3 - s5)*h)*(x + (3 + 3*s5)*h), (x - (3 - s5)*h)*(x + (3 + 3*s5)*h)), 7: (x**2*(x + 4), x**2 - 2*x + (-9 + s21)*h, x**2 - 2*x + (-9 - s21)*h),
  9: (x*(x - 4)*(x - 6), (x**2 - x - 3)*(x**2 - 3*x - 9), (x - 1)*(x - 3)),
  15: (x**3*(x - s5 + 1)*(x + s5 + 3), (x - (3 + s5)*h)*(x - (3 - 3*s5)*h)*(x**2 - (21 - 3*s5)*h)*(x**2 + (1 - s5)*x - (3 + 3*s5)*h), (x + s5)*(x - (1 - s5)*h)*(x**2 - ((3 + 3*s5)*h)*x - (3 - 3*s5)*h)),
  27: (x**5*(x**4 - 24*x**2 - 16*x + 48), x**2*(x**8 - 30*x**6 - 10*x**5 + 300*x**4 + 126*x**3 - 1179*x**2 - 324*x + 1620), x**8 - 27*x**6 + 14*x**5 + 174*x**4 - 180*x**3 - 171*x**2 + 270*x - 81)}
hit = {}
for N, ps in CARD.items():
    for q, p in enumerate(ps): c = [mp.mpf(str(sp.N(v, 45))) for v in sp.Poly(sp.expand(p), x).all_coeffs()]; hit[N, q] = len(c) == len(POL[N][q]) and max(abs(a - b) for a, b in zip(c, POL[N][q])) < mp.mpf(10) ** -25
gate("relations", rel); gate("W_- = W_+^*", same_dag); gate("18 polynomials", len(hit) == 18 and all(hit.values()))
pair = []; prim = (3, 5, 7, 11, 13, 17, 19, 23)
for p in prim:
    P, d, (z, L, S, R, C3, Wp, Wm) = sectors(p); rel &= max(nrm(Wp * Wm - Wm * Wp), nrm((Wp + Wm) * C3 - C3 * (Wp + Wm))) < eps
    if d[1] == d[2] and max([abs(a - b) for a, b in zip(P[1], P[2])] + [0]) < mp.mpf(10) ** -18: pair.append(p)
gate("relations", rel); gate("mod 4", pair == [5, 13, 17] == [p for p in prim if p % 4 == 1])
def tr3(N): z = lambda t: mp.expjpi(2 * mp.mpf(t % N) / N); hh = (N + 1) // 2; G = mp.fsum(z(-hh * b * b) for b in range(N)); return mp.fsum(mp.conj(z(a * a) / G) * mp.conj(z(hh * a * a)) for a in range(N))      # tr S^* L^*
gate("3^k", all(abs(tr3(3 ** k) - I * mp.sqrt(3)) < eps for k in range(1, 7)) and [DIM[n] for n in (3, 9, 27)] == [[1, 2, 0], [3, 4, 2], [9, 10, 8]])
print("relations and commutators at N = 3, 5, 7, 9, 15, 27 and the eight primes: %s; W_- = W_+^*: %s; printed polynomials that match: %d of 18; q = 1, 2 pair at %s; tr = +i sqrt 3 at 3^1..3^6: %s; dimensions at 15: %s" % (ok["relations"], ok["W_- = W_+^*"], sum(hit.values()), pair, ok["3^k"], DIM[15]))
# ---------------------------------------------------------------- the Jacobian
a, b, c, t = sp.symbols("a b c t", positive=True); Lt = lambda v: (v[0], v[2], v[0] * v[2] - v[1]); Rt = lambda v: (v[2], v[1], v[1] * v[2] - v[0]); Ct = lambda v: (v[1], v[2], v[0]); Cti = lambda v: (v[2], v[0], v[1]); tot = [0, 0, 0]
for f in (Lt, Rt):
    for j in range(3):
        v = (a, b, c)
        for _ in range(j): v = Cti(v)
        v = f(v)
        for _ in range(j): v = Ct(v)
        tot = [p + q for p, q in zip(tot, v)]
J = sp.Matrix(tot).jacobian([a, b, c]); cub = sp.expand((t * sp.eye(3) - J).det()); want = sp.expand((t - 2) * (t - 2 - (a + b + c)) ** 2 - 4 * a * b * c); Dg = sp.diag(sp.sqrt(a), sp.sqrt(b), sp.sqrt(c)); sym = sp.simplify(Dg * J * Dg.inv()); sym2 = sp.simplify(Dg.inv() * J * Dg)
gate("cubic", sp.expand(cub - want) == 0); gate("symmetric form", sym == sym.T or sym2 == sym2.T)
tau, s = sp.symbols("tau s", positive=True); K = sp.symbols("K"); gate("double root", sp.factor(sp.discriminant(tau * (tau - s) ** 2 - K, tau) - K * (4 * s ** 3 - 27 * K)) == 0)      # K = 4abc: zero only at s^3 = 27abc
lev, depth = {(3, 3, 3)}, 0; T = set(lev)
for depth in range(7): lev = {tuple(sorted(u)) for v in lev for u in ((v[0], v[1], v[0] * v[1] - v[2]), (v[0], v[1] * 0 + v[0] * v[2] - v[1], v[2]), (v[1] * v[2] - v[0], v[1], v[2]))} - T; T |= lev
gate("tree", len(T) == 65 and [v for v in sorted(T) if (sum(v)) ** 3 == 27 * v[0] * v[1] * v[2]] == [(3, 3, 3)] and all(v[0] ** 2 + v[1] ** 2 + v[2] ** 2 == v[0] * v[1] * v[2] for v in T))
def ray(x0):
    y0, z0 = next((v[1], v[2]) for v in sorted(T) if v[0] == x0)
    for _ in range(60): y0, z0 = z0, x0 * z0 - y0
    ss = mp.mpf(x0 + y0 + z0); r = mp.findroot(lambda u: u * (u - ss) ** 2 - 4 * mp.mpf(x0) * y0 * z0, 4 * mp.mpf(x0) / (x0 + 2)); return abs(r + 2 - mp.mpf(6 * x0 + 4) / (x0 + 2)) < mp.mpf(10) ** -15
gate("ray", ray(3) and ray(6) and ray(15))
print("Jacobian cubic exact: %s, similar to a symmetric matrix by diag(sqrt): %s; double root only where s^3 = 27abc: %s; %d sorted triples to depth 7, degenerate only at (3, 3, 3): %s; ray limit (6x + 4)/(x + 2) at x = 3, 6, 15: %s" % (ok["cubic"], ok["symmetric form"], ok["double root"], len(T), ok["tree"], ok["ray"]))
# ---------------------------------------------------------------- the blow-up, exactly
u, v, X, Y, Zz = sp.symbols("u v X Y Z"); FL = lambda p: (p[0] / (p[1] ** 2 + 1), p[0] * p[1] / (p[1] ** 2 + 1)); FR = lambda p: (p[0] * p[1] / (p[0] ** 2 + 1), p[1] / (p[0] ** 2 + 1)); zz = (u * u + v * v + 1) / (u * v); pt = (u * zz, v * zz, zz)
conj = lambda f, g: all(sp.simplify(g(pt)[i] / g(pt)[2] - f((u, v))[i]) == 0 for i in (0, 1)); con = conj(FL, Rt) and conj(FR, Lt); asis = conj(FL, Lt) or conj(FR, Rt); om = all(sp.simplify(sp.Matrix(f((u, v))).jacobian([u, v]).det() / (f((u, v))[0] * f((u, v))[1]) - 1 / (u * v)) == 0 for f in (FL, FR))
Lm, Rm, Sm = sp.Matrix([[1, 1], [0, 1]]), sp.Matrix([[1, 0], [1, 1]]), sp.Matrix([[0, -1], [1, 0]]); am = all(Sm.inv() * Lm ** m * Rm ** m * Sm == (Lm ** m * Rm ** m).inv() for m in range(1, 6)); gate("blow-up", con and om and am); gate("the labels are crossed", con and not asis)
qrt = sp.Poly(X ** 4 - 114 * X ** 3 + 4264 * X ** 2 - 58910 * X + 192359, X); gate("quartic irreducible", qrt.is_irreducible)
print("the two maps in (u, v), the invariant form, and S^-1 (L^m R^m) S = (L^m R^m)^-1 for m = 1..5: %s; F_L is R_tr and F_R is L_tr in (u, v), and not F_L = L_tr or F_R = R_tr: %s" % (ok["blow-up"], ok["the labels are crossed"]))
# ---------------------------------------------------------------- volumes
mp.mp.dps = 60; I = mp.mpc(0, 1)
def step(c, u, v):                                          # value, Jacobian, second derivatives as [uu, uv, vv] for both components, and the shape with its derivatives
    if c == "L": d = v * v + 1; f = (u / d, u * v / d); a = 1 / d; b = -2 * v / d ** 2; c2 = (6 * v * v - 2) / d ** 3; J = ((a, u * b), (v * a, u * (1 - v * v) / d ** 2)); H = ((0, b, u * c2), (0, (1 - v * v) / d ** 2, u * 2 * v * (v * v - 3) / d ** 3)); w = v * v / d; dw = (0, 2 * v / d ** 2); hw = (0, 0, (2 - 6 * v * v) / d ** 3)
    else: d = u * u + 1; f = (u * v / d, v / d); b = -2 * u / d ** 2; c2 = (6 * u * u - 2) / d ** 3; J = ((v * (1 - u * u) / d ** 2, u / d), (v * b, 1 / d)); H = ((v * 2 * u * (u * u - 3) / d ** 3, (1 - u * u) / d ** 2, 0), (v * c2, b, 0)); w = 1 / d; dw = (b, 0); hw = (c2, 0, 0)
    return f, J, H, w, dw, hw
D = lambda w: mp.im(mp.polylog(2, w)) + mp.arg(1 - w) * mp.log(abs(w))
Dw = lambda w: I / 2 * (mp.log(abs(w)) / (1 - w) + mp.log(abs(1 - w)) / w)
Dww = lambda w: I / 2 * (1 / (2 * w * (1 - w)) + mp.log(abs(w)) / (1 - w) ** 2 - 1 / (2 * (1 - w) * w) - mp.log(abs(1 - w)) / w ** 2)
Dwb = lambda w: I / 2 * (1 / (2 * mp.conj(w) * (1 - w)) - 1 / (2 * (1 - mp.conj(w)) * w))
def run(word, p): sh = []; [(lambda r: (sh.append(r[3]), p.__setitem__(slice(None), r[0])))(step(c, *p)) for c in word]; return p, sh
def jac(word, p):
    M = mp.eye(2); p = list(p)
    for c in word: f, J, *_ = step(c, *p); M = mp.matrix(J) * M; p = list(f)
    return p, M
def newton(word, p):
    for _ in range(200):
        q, M = jac(word, p); r = mp.matrix([q[0] - p[0], q[1] - p[1]]); d = mp.lu_solve(M - mp.eye(2), r); n = mp.norm(d); s = min(1, mp.mpf("0.3") / n) if n > 0 else 1; p = [p[0] - s * d[0], p[1] - s * d[1]]
        if n < mp.mpf(10) ** -65: return p
    return None
def close(word, pts, tol=mp.mpf(10) ** -52, most=12):       # Newton on the whole orbit; returns points, first residual, steps to 1e-38
    n = len(word); first = steps = None
    for it in range(most):
        rs = [step(c, *p) for c, p in zip(word, pts)]; r = [[rs[j][0][i] - pts[(j + 1) % n][i] for i in (0, 1)] for j in range(n)]; res = max(abs(x) for t in r for x in t); first = res if first is None else first
        if steps is None and res < mp.mpf(10) ** -32: steps = it
        if res < tol: return pts, first, steps
        # d_{j+1} = J_j d_j + r_j: split the loop in the expanding and contracting directions by a banded elimination
        N = 2 * n; A = [dict() for _ in range(N)]; b = [mp.mpc(0)] * N
        for j in range(n):
            for i in (0, 1):
                k = 2 * j + i; A[k][2 * j] = rs[j][1][i][0]; A[k][2 * j + 1] = rs[j][1][i][1]; q = 2 * ((j + 1) % n) + i; A[k][q] = A[k].get(q, 0) - 1; b[k] = -r[j][i]
        rows = list(range(N)); piv = []
        for c in range(N):
            cand = [k for k in rows if A[k].get(c, 0) != 0]; k = max(cand, key=lambda k: abs(A[k][c])); rows.remove(k); piv.append(k)
            for l in cand:
                if l != k:
                    f = A[l].pop(c) / A[k][c]
                    for q, x in A[k].items():
                        if q != c: A[l][q] = A[l].get(q, 0) - f * x
                    b[l] -= f * b[k]
        x = [mp.mpc(0)] * N
        for c in range(N - 1, -1, -1): k = piv[c]; x[c] = (b[k] - sum(v * x[q] for q, v in A[k].items() if q > c)) / A[k][c]
        pts = [[pts[j][i] + x[2 * j + i] for i in (0, 1)] for j in range(n)]
    raise RuntimeError("no convergence")
def orbit(word, p):
    out = [list(p)]
    for c in word[:-1]: out.append(list(step(c, *out[-1])[0]))
    return out
vol = lambda word, pts: sum(D(step(c, *p)[3]) for c, p in zip(word, pts)); T12 = mp.mpf(10) ** 12
def orbit(word, p):
    out = [list(p)]
    for c in word[:-1]: out.append(list(step(c, *out[-1])[0]))
    return out
def polish(word, p, n=60):
    for _ in range(n):
        q, M = jac(word, p); d = mp.lu_solve(M - mp.eye(2), mp.matrix([q[0] - p[0], q[1] - p[1]])); p = [p[0] - d[0], p[1] - d[1]]
        if mp.norm(d) < mp.mpf(10) ** -55: return p
z2 = mp.sqrt(2) * (1 + I); y2 = mp.sqrt(2 + 2 * I); x2 = -y2 * z2 ** 3 / 8; sil = [x2 / z2, y2 / z2]; bz = polish("RRRLLL", run("RRRLLL", [mp.mpc(349975519057, -695930555716) / T12, mp.mpc(614137267646, -504843837449) / T12])[0]); Jz = jac("RRRLLL", bz)[1]; um = max(mp.re(r) for r in mp.polyroots([1, -114, 4264, -58910, 192359], extraprec=200) if abs(mp.im(r)) < 1e-30)
_, shS = run("RRLL", list(sil)); wantS = [1 + I, (1 + I) / 2, I, (1 + I) / 2]; gate("Silver", max(abs(p - q) for p, q in zip(shS, wantS)) < 1e-50 and abs(sum(D(q) for q in shS) - 4 * mp.catalan) < 1e-50)
gate("Bronze", abs(Jz[0, 0] + Jz[1, 1] - um) < 1e-45 and 54 < um < 55 and ok["quartic irreducible"])
print("Silver's shapes %s in the order of RRLL, volume 4 Catalan: %s; Bronze's trace is the quartic's largest root %s, the quartic irreducible: %s" % ([mp.nstr(q, 5) for q in shS], ok["Silver"], mp.nstr(um, 12), ok["Bronze"]))
lG, lS, lB = (5 + mp.sqrt(21)) / 2, 9 + 4 * mp.sqrt(5), (um + mp.sqrt(um * um - 4)) / 2; gG = [(1 - I * mp.sqrt(3)) / 2, mp.mpc(1)]
SEED = (("LLLLLLR", "LR", 1, 12, lG, gG, (536237053723, -1028232355082, 989819304517, -381265330043)), ("LLRRLLR", "LR", 2, 12, lG, gG, (496500834804, -928067324323, 962423276032, -136550055502)), ("LLLRRRRLLLR", "LR", 2, 12, lG, gG, (503876607600, -966117214907, 957619481326, -224392822176)),
        ("LLLR", "LLRR", 0, 9, lS, sil, (356251674185, -805532277159, 745889731504, -443392924755)), ("LLLLRR", "LLLRRR", 0, 8, lB, bz, (349975519057, -695930555716, 614137267646, -504843837449)))
sd_ok = st_ok = True; rat = []
for Hw, Pw, b0, k1, lam, base, sd in SEED:
    rP, rH = Pw[::-1], Hw[::-1]; bc = orbit(rP, base); VP = vol(rP, bc); s0 = [mp.mpc(sd[0], sd[1]) / T12, mp.mpc(sd[2], sd[3]) / T12]; V = {}; pts = None
    for k in range(2, k1 + 1):
        word = rP * k + rH; pts = orbit(word, s0) if pts is None else (lambda j: pts[:j] + bc + pts[j:])((k - 1) // 2 * len(Pw)); pts, r0, n = close(word, pts); sd_ok &= (n <= 4 or k > 2) and min(mp.im(step(c, *p)[3]) for c, p in zip(word, pts)) > 0
        if k == 2: sd_ok &= max(abs(p - q) for p, q in zip(pts[0], s0)) < mp.mpf(10) ** -12
        V[k] = vol(word, pts) - (k + b0) * VP
    d = abs((V[k1 - 1] - V[k1 - 2]) / (V[k1] - V[k1 - 1]) - lam); st_ok &= d < mp.mpf(10) ** -7; rat.append((Hw, Pw, k1, mp.nstr(d, 3), mp.nstr(V[k1], 10)))
gate("seeds", sd_ok); gate("settling", st_ok)
print("the five families (H, P, last k, distance of the step ratio from lambda, excess volume there): %s" % rat)
print("DECISIVE: the register's relations and commutators hold, W_- = W_+^*, and all 18 printed polynomials are the sectors' (to 1e-25): %s" % (ok["relations"] and ok["W_- = W_+^*"] and ok["18 polynomials"]))
print("DECISIVE: q = 1 and 2 pair at p = 5, 13, 17 and split at 3, 7, 11, 19, 23; at 3^k the trace is +i sqrt 3 and the index +2, for every k as |tr| = sqrt 3: %s" % (ok["mod 4"] and ok["3^k"]))
print("DECISIVE: the Jacobian cubic, its one degenerate triple (3, 3, 3) among 65, and the ray limit: %s" % all(ok[k] for k in ("cubic", "symmetric form", "double root", "tree", "ray")))
print("DECISIVE: the blow-up is exact; Silver's volume is 4 Catalan with the printed shapes; Bronze's trace has the printed irreducible quartic: %s" % all(ok[k] for k in ("blow-up", "Silver", "Bronze")))
print("DECISIVE: in the coordinates (u, v) the card's formula F_L is its map R_tr and F_R its map L_tr; the labels are crossed: %s" % ok["the labels are crossed"])
print("DECISIVE: the five printed seeds lead to closed orbits with positive shapes (the seed itself in at most four steps), and the step ratios are within 1e-7 of lambda at k = 12, 12, 12, 9, 8: %s" % (ok["seeds"] and ok["settling"]))
g = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: every number reproduces; the labels of the two maps in (u, v) are crossed against the card's own L_tr and R_tr" if g else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v])); sys.exit(0 if g else 1)
