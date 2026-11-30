"""sm2 (fam1-v1-unset-05): recomputation of Q0120 from the card's definitions (numpy, sympy, mpmath, standard library).
Run: python3 relays/claims/banking/code/sm2_Q0120_periodic.py [--control]   (from the repository root)
B1785's 662 lines are read from the working tree (frontier/B1785_the_slope_sets_the_exponents/verification/exponents.json,
SHA-256 checked: 541552c89269f6bc). B1788's per-line domain follows its torsion_deg and zero_theta as read on main at 88a1e947
(classify.py dad9bc54cd9f7c0e, domain.py 97757824082084dc), re-implemented here; the tropical prediction is written from
Q0109's definitions, as in my Q0109 script. Decisive lines print counts, sets and booleans only.
Control: y computed with ln lambda_(m+1) in place of ln lambda_m, and every sector read tropically (no domain)."""
import sys, json, hashlib, math, itertools
from fractions import Fraction as F
import numpy as np
import sympy as sp
import mpmath as mp
mp.mp.dps = 50
CTRL = '--control' in sys.argv
ok = {}
# ---------- the periodic points ----------
def Mm(m): return np.array([[0, 1], [1, m]], dtype=object)
def mpow(A, p):
    R = np.array([[1, 0], [0, 1]], dtype=object)
    for _ in range(p): R = R.dot(A)
    return R
def det2(A): return A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]
def group_sizes(m, p):
    P = mpow(Mm(m), p); I = np.array([[1, 0], [0, 1]], dtype=object)
    return abs(det2(P - I)), abs(det2(P + I))
PMAX_CARD = {1: 6, 2: 6, 3: 6, 4: 5, 5: 4, 6: 4, 7: 3, 8: 3}
# the card's scope: period p <= 6, and each p whose two solution groups hold at most 3000 points together
pmax = {m: max(p for p in range(1, 7) if sum(group_sizes(m, p)) <= 3000) for m in range(1, 9)}
def solutions(m, p):
    """v in [0,1)^2 with M^p v = +-v mod Z^2, exactly in Fractions"""
    P = mpow(Mm(m), p); out = set()
    for s in (1, -1):
        A = P - s * np.array([[1, 0], [0, 1]], dtype=object); d = det2(A)
        adj = np.array([[A[1, 1], -A[0, 1]], [-A[1, 0], A[0, 0]]], dtype=object)
        D = abs(d)
        for w0 in range(D):
            for w1 in range(D):
                v0 = F(adj[0, 0] * w0 + adj[0, 1] * w1, d) % 1; v1 = F(adj[1, 0] * w0 + adj[1, 1] * w1, d) % 1
                out.add((v0, v1))
    return out
def Tm(m, X):
    x, y, z = X
    U = [mp.mpf(-1), mp.mpf(0)]          # U_{-2}, U_{-1}
    for n in range(0, m + 1): U.append(2 * y * U[-1] - U[-2])
    u = lambda n: U[n + 2]
    return (y, u(m - 1) * z - u(m - 2) * x, u(m) * z - u(m - 1) * x)
# Jacobian of T_m symbolically once per m
JAC = {}
for m in range(1, 9):
    x, y, z = sp.symbols('x y z')
    Us = [sp.Integer(-1), sp.Integer(0)]
    for n in range(0, m + 1): Us.append(sp.expand(2 * y * Us[-1] - Us[-2]))
    u = lambda n: Us[n + 2]
    T = sp.Matrix([y, u(m - 1) * z - u(m - 2) * x, u(m) * z - u(m - 1) * x])
    JAC[m] = sp.lambdify((x, y, z), T.jacobian([x, y, z]), modules='mpmath')
CONES = {(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)}
tol = mp.mpf(10) ** -40
spec, npts, s1_bad, cones_found = {}, {}, [], {}
for m in range(1, 9):
    lam = (m + 1 + math.sqrt((m + 1) ** 2 + 4)) / 2 if CTRL else (m + math.sqrt(m * m + 4)) / 2
    lnl = mp.log((mp.mpf(m + 1) + mp.sqrt((m + 1) ** 2 + 4)) / 2) if CTRL else mp.log((mp.mpf(m) + mp.sqrt(m * m + 4)) / 2)
    pts = {}
    for p in range(1, PMAX_CARD[m] + 1):
        for (a, b) in solutions(m, p):
            key = min((a, b), ((-a) % 1, (-b) % 1))
            if key not in pts: pts[key] = p
    ys_smooth, ys_cone, cf = set(), set(), set()
    for (a, b), p in pts.items():
        X = (mp.cos(2 * mp.pi * a), mp.cos(2 * mp.pi * b), mp.cos(2 * mp.pi * (a + b)))
        Y = X; q = None; J = mp.eye(3)
        for k in range(1, p + 1):
            J = mp.matrix(JAC[m](*Y)) * J; Y = Tm(m, Y)
            if max(abs(Y[i] - X[i]) for i in range(3)) < tol: q = k; break
        if q is None: s1_bad.append((m, str(a), str(b))); continue
        ev = mp.eig(J, left=False, right=False)
        ys = sorted({int(mp.nint(mp.log(abs(e)) / (q * lnl))) if abs(mp.log(abs(e)) / (q * lnl) - mp.nint(mp.log(abs(e)) / (q * lnl))) < mp.mpf(10) ** -20 else 'non-integer' for e in ev}, key=str)
        rnd = tuple(int(mp.nint(c)) if abs(c - mp.nint(c)) < tol else None for c in X)
        if rnd in CONES: ys_cone.update(ys); cf.add(rnd)
        else: ys_smooth.update(ys)
    spec[m] = (sorted(ys_smooth, key=str), sorted(ys_cone, key=str)); npts[m] = len(pts); cones_found[m] = len(cf)
print('DECISIVE: periods searched (the card / p <= 6 with the 3000-point rule): %s / %s; points on the torus up to +-: %s' % (PMAX_CARD, pmax, npts))
print('DECISIVE: S1 points not periodic in (x, y, z) within their period, to 1e-40: %d; cone points found per m: %s' % (len(s1_bad), cones_found))
print('DECISIVE: spectra y (smooth points; cone points) per m: %s' % spec)
ok['periodic points'] = (pmax == PMAX_CARD and not s1_bad and all(v == 4 for v in cones_found.values())
                         and all(spec[m] == ([-1, 0, 1], [-2, 0, 2]) for m in range(1, 9)))
# ---------- the lines and the exponents ----------
try:
    raw = open('frontier/B1785_the_slope_sets_the_exponents/verification/exponents.json', 'rb').read()
except OSError:
    raw = b''
if not hashlib.sha256(raw).hexdigest().startswith('541552c89269f6bc'):
    print('CANNOT COMPUTE: B1785 exponents.json with SHA-256 541552c89269f6bc not found in the working tree'); sys.exit(1)
lines = [(F(e['alpha']), F(e['b'])) for e in json.loads(raw)]
pin = hashlib.sha256((';'.join('%s,%s' % (e['alpha'], e['b']) for e in json.loads(raw))).encode()).hexdigest()[:16]
# the tropical prediction (my Q0109 code's definitions)
I2 = sp.I
qi = sp.Matrix([[I2, 0], [0, -I2]]); qj = sp.Matrix([[0, 1], [-1, 0]]); qk = sp.Matrix([[0, I2], [I2, 0]])
Bq = [qj, qi, qk]; eps = qj
s_, p_, r_ = sp.symbols('s p r'); mm = sp.symbols('m00 m01 m10 m11'); Mmat = [[mm[0], mm[1]], [mm[2], mm[3]]]
gens = [s_, p_, r_] + list(mm)
def exps(poly): return [mon for mon, c in sp.Poly(sp.expand(poly), *gens).terms() if c != 0]
polys = {}
for rd in ('S', 'St'):
    S = sp.Matrix([[s_, p_], [r_, -s_]]) if rd == 'S' else sp.Matrix([[s_, r_], [p_, -s_]])
    Y = sp.zeros(3, 3)
    for a_ in range(3):
        for b_ in range(3):
            K = Bq[a_].T * eps * S * Bq[b_]; Y[a_, b_] = sp.expand(sum(K[i, j] * Mmat[i][j] for i in range(2) for j in range(2)))
    ent = [exps(Y[a_, b_]) for a_ in range(3) for b_ in range(3)]
    mins = [exps(Y.extract(list(r1), list(c1)).det()) for r1 in [(0, 1), (0, 2), (1, 2)] for c1 in [(0, 1), (0, 2), (1, 2)]]
    polys[rd] = (ent, mins, exps(Y.det()))
def nn(t): t = t % 1; return min(t, 1 - t)
Qc = {'Q': 1, 'u': -4, 'd': 2, 'L': -3, 'e': 6}
SECT = [('up', 'Q', 'u'), ('down', 'Q', 'd'), ('lep', 'L', 'e')]
W = [F(1, 8), F(-1, 8), F(3, 8)]
def wt(ml, w): v = [sum(e * wi for e, wi in zip(mon, w)) for mon in ml]; return min(v) if v else None
cache = {}
def tropical(al, L, R):
    k = (al, L, R)
    if k not in cache:
        aL, aR = Qc[L] * al, Qc[R] * al
        Mw = [nn(aL + F(i, 2)) ** 2 + nn(aR + F(j, 2)) ** 2 - F(1, 8) for i in (0, 1) for j in (0, 1)]
        w = W + Mw; out = {}
        for rd in ('S', 'St'):
            ent, mins, det = polys[rd]
            e1 = min(v for v in (wt(t, w) for t in ent) if v is not None); e12 = min(v for v in (wt(t, w) for t in mins) if v is not None)
            e123 = wt(det, w); out[rd] = (e12 - 2 * e1, e123 - e12 - e1)
        cache[k] = (out, F(1, 2) - (nn(2 * aL) + nn(2 * aR)) / 2)
    return cache[k]
def torsion_deg(a, b, ql, qr):
    kt = lambda q, k: (k * q * a).denominator == 1 and (k * q * b).denominator == 1
    ex4 = lambda q: kt(q, 4) and not kt(q, 2)
    return (ex4(ql) and kt(qr, 2)) or (ex4(qr) and kt(ql, 2))
def zero_theta(a, b, q): return (q * a) % F(1, 2) == 0 and (2 * q * b - F(1, 2)) % 1 == 0
deg_ls = excl_ls = trop_ls = 0; deg_lines, excl_lines = set(), set(); s3_bad = 0
def line_sets(a, b, domain):
    global deg_ls, excl_ls, trop_ls, s3_bad
    E2, E23 = set(), set()
    for sec, L, R in SECT:
        ql, qr = Qc[L], Qc[R]
        if domain and torsion_deg(a, b, ql, qr):
            E2.add(F(1, 2)); E23.add(F(1, 2)); deg_ls += 1; deg_lines.add((a, b)); continue
        if domain and (zero_theta(a, b, ql) or zero_theta(a, b, qr)):
            excl_ls += 1; excl_lines.add((a, b)); continue
        out, cf = tropical(a, L, R); trop_ls += 1
        if any(out[rd][0] != cf for rd in out): s3_bad += 1
        for rd in out:
            E2.add(out[rd][0]); E23.update(out[rd])
    return {e for e in E2 if e > 0}, {e for e in E23 if e > 0}
def lies_in(E, A):
    if not E: return True
    for e in E:
        for a_ in A:
            u = e / a_
            if all(any(x == u * c for c in A) for x in E): return True
    return False
ONE, TOG = [F(1), F(2)], [F(1), F(2), F(3), F(6)]
def counts(domain):
    c = [0, 0, 0, 0]; passing = []; empty = 0; U2, U23 = set(), set()
    for a, b in lines:
        E2, E23 = line_sets(a, b, domain); U2 |= E2; U23 |= E23
        if not E23: empty += 1
        c[0] += lies_in(E2, ONE); c[1] += lies_in(E2, ONE) or lies_in(E2, TOG)
        c[2] += lies_in(E23, ONE); t = lies_in(E23, ONE) or lies_in(E23, TOG); c[3] += t
        if t: passing.append((a, b))
    return c, passing, empty, (lies_in(U23, ONE) or lies_in(U23, TOG))
cd, pas, empty, one_unit = counts(not CTRL)
dom = (deg_ls, len(deg_lines), excl_ls, len(excl_lines), trop_ls, s3_bad)
slopes = sorted({a for a, b in pas}); full = {a: sum(1 for x, y in lines if x == a) for a in slopes}
all_of_slope = all(sum(1 for x, y in pas if x == a) == full[a] for a in slopes)
deg_ls = excl_ls = trop_ls = 0; s3_bad_dom = s3_bad
cn, pas_n, _, _ = counts(False)
print('DECISIVE: B1785 lines: %d (the alpha,b string hashes %s); domain: %d degenerate line-sectors on %d lines, %d excluded on %d, %d tropical; S3 tropical m2/m3 off the closed form: %d'
      % (len(lines), pin, dom[0], dom[1], dom[2], dom[3], dom[4], dom[5]))
print('DECISIVE: lines whose positive exponents lie in u{1,2} (one direction) and in u{1,2} or u{1,2,3,6} (together): m2/m3 %d, %d; with m1/m3 %d, %d; read per slope with no domain: %s; lines with no positive exponent: %d'
      % (cd[0], cd[1], cd[2], cd[3], cn, empty))
print('DECISIVE: the %d lines that lie in the spectrum together are every line of the slopes %s (%s lines each): %s; one unit for all lines: %s'
      % (len(pas), [str(a) for a in slopes], [full[a] for a in slopes], all_of_slope, one_unit))
ok['lines'] = (len(lines) == 662 and pin == '388810db7649c422' and dom == (66, 54, 16, 8, 1904, 0) and cd == [207, 358, 46, 96]
               and cn == [207, 358, 41, 96] and len(pas) == 96 and [str(a) for a in slopes] == ['0', '1/4', '1/2'] and all_of_slope
               and not one_unit)
print('RESULT:', ', '.join('%s %s' % (k, 'holds' if v else 'fails') for k, v in ok.items()))
sys.exit(0 if all(ok.values()) else 1)
