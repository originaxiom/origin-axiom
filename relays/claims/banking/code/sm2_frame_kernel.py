r"""sm2 (fam1-v1-unset-05): main's frame C, written in. The code below is copied from main's own files (not imported,
since the rerun's static guard refuses importlib and changes to sys.path), with each piece's source named; main's data
are read as data. Nothing here is the producer's.

  * qseries (B1691's qseries.py, whole) and the Higgs triplet's series B[1] and ev (B1691's the_exponents.py, lines 24 to
    28 and 102 to 105);
  * the quaternion units, charges, sectors, the theta functions th_mp, thc_mp and the dual basis (B1723's b1656_funcs.py,
    lines 19 to 23, 72 to 80, 86, 120 to 124);
  * the canonical end L_2: B1927's canon_readout.py (lines 24 to 46), interpolating B1927's grid.json and B1667's
    the_canonical_cusp.json, read as data;
  * the extended-precision frame F-bar(tau): B1940's frame_mp.py (setup, F_u, is_zero, fbar, flat);
  * the threads of the move-count read-out: B1924's thread_average.py (word_matrix, geodesic, reduce) and B1932's
    ergodic_both_worlds.py (build, interp, thread), reading B1932's fiber_grid_t90.json as data.
"""
import json, math, pathlib
from fractions import Fraction as F
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp
from scipy.interpolate import LinearNDInterpolator, NearestNDInterpolator

ROOT = pathlib.Path(__file__).resolve().parents[4]
FRONT = ROOT / "frontier"

# ======================================================================== B1691's qseries.py (whole)
N = 240                                     # x^240 = q^30


class S:
    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if v != (0, 0)}

    @staticmethod
    def c(re, im=0, k=0): return S({k: (F(re), F(im))})

    def __add__(self, o):
        d = dict(self.d)
        for k, (a, b) in o.d.items():
            x, y = d.get(k, (F(0), F(0))); d[k] = (x + a, y + b)
        return S(d)

    def __neg__(self): return S({k: (-a, -b) for k, (a, b) in self.d.items()})
    def __sub__(self, o): return self + (-o)

    def __mul__(self, o):
        if not isinstance(o, S): o = S.c(o)
        d = {}
        for k1, (a1, b1) in self.d.items():
            for k2, (a2, b2) in o.d.items():
                k = k1 + k2
                if k > N: continue
                x, y = d.get(k, (F(0), F(0))); d[k] = (x + a1 * a2 - b1 * b2, y + a1 * b2 + b1 * a2)
        return S(d)
    __rmul__ = __mul__

    def conj(self): return S({k: (a, -b) for k, (a, b) in self.d.items()})
    def ord(self): return min(self.d) if self.d else None
    def lead(self): k = self.ord(); return None if k is None else self.d[k]

    def inv(self):
        """the recursion t_m = -(1/s0) sum_{j=1..m} s_j t_{m-j}, exact"""
        k0 = self.ord(); a0, b0 = self.d[k0]; n2 = a0 * a0 + b0 * b0
        i0 = (a0 / n2, -b0 / n2)
        mul = lambda p, q: (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])
        M = N + k0                                 # 1/self = x^-k0 sum t_m x^m, keep powers <= N
        sj = [self.d.get(k0 + j, (F(0), F(0))) for j in range(M + 1)]
        t = [i0]
        for m in range(1, M + 1):
            acc = (F(0), F(0))
            for j in range(1, m + 1):
                if sj[j] != (0, 0):
                    pr = mul(sj[j], t[m - j]); acc = (acc[0] + pr[0], acc[1] + pr[1])
            v = mul(i0, acc); t.append((-v[0], -v[1]))
        return S({m - k0: t[m] for m in range(M + 1) if m - k0 <= N})

    def qdq(self):                               # q d/dq x^m = (m/8) x^m
        return S({k: (a * F(k, 8), b * F(k, 8)) for k, (a, b) in self.d.items()})


def theta2():
    d = {}; n = 0
    while (2 * n + 1) ** 2 <= N:
        d[(2 * n + 1) ** 2] = (F(2), F(0)); n += 1
    return S(d)


def theta3(sign=1):
    d = {0: (F(1), F(0))}; n = 1
    while 4 * n * n <= N:
        d[4 * n * n] = (F(2 * (sign ** n)), F(0)); n += 1
    return S(d)


def sigma(k, n): return sum(d ** k for d in range(1, n + 1) if n % d == 0)


def eis(k, c):
    d = {0: (F(1), F(0))}
    for n in range(1, N // 8 + 1): d[8 * n] = (F(c * sigma(k - 1, n)), F(0))
    return S(d)


E2 = lambda: eis(2, -24)


def serre(f, k, e2):                             # D_k f = q df/dq - (k/12) E2 f
    return f.qdq() - e2 * f * S.c(F(k) / 12)


# ======================================================================== B1691's the_exponents.py: the triplet B[1] and ev
th2, th3, th4 = theta2(), theta3(1), theta3(-1)
di = (th2 * th3 * th4).inv()
R = [-(th2 * th2) * di, -(th4 * th4) * di, (th3 * th3) * S.c(0, 1) * di]
e2 = E2()
TRIPLET = [serre(c, F(-1, 2), e2) for c in R]                    # the_exponents' B[1]


def ev(s, tau):
    x = mp.exp(2j * mp.pi * tau / 8)
    return mp.fsum(mp.mpc(mp.mpf(a.numerator) / a.denominator, mp.mpf(b.numerator) / b.denominator) * x ** kk for kk, (a, b) in s.d.items())


# ======================================================================== B1723's b1656_funcs.py: units, charges, theta, dual basis
QI_ = np.array([[1j, 0], [0, -1j]]); QJ_ = np.array([[0, 1], [-1, 0]], dtype=complex); QK_ = QI_ @ QJ_; EPS_ = QJ_
UNITS_NP = {"1": np.eye(2, dtype=complex), "i": QI_, "j": QJ_, "k": QK_}
SIXY = {"Q": 1, "u": -4, "d": 2, "L": -3, "e": 6, "H": 3}
SECTORS = {"up": ("Q", "u"), "down": ("Q", "d"), "lep": ("L", "e")}
mp.mp.dps = 20; I = mp.mpc(0, 1)


def th_mp(n, u, t):
    q = mp.exp(I*mp.pi*t); x = mp.pi*u
    if n == 3: return mp.jtheta(3, x, q)
    if n == 4: return mp.jtheta(4, x, q)
    q4 = mp.exp(I*mp.pi*t/4); s = x + mp.pi*t/2
    if n == 2: return q4*mp.exp(I*x)*mp.jtheta(3, s, q)
    return -I*q4*mp.exp(I*x)*mp.jtheta(4, s, q)


def thc_mp(a, b, u, T): return mp.exp(I*mp.pi*a*a*T + 2*I*mp.pi*a*(u + b))*th_mp(3, u + a*T + b, T)


EC = {s: (EPS_ @ C) for s, C in UNITS_NP.items()}


def dual_basis():
    G = np.array([[np.sum(EC[t]*UNITS_NP[s]) for s in UNITS_NP] for t in UNITS_NP])                 # pair(E_s := C_s, C_t)
    Gi = np.linalg.inv(G); keys = list(UNITS_NP)
    return {keys[a]: sum(Gi[b, a]*UNITS_NP[keys[b]] for b in range(4)) for a in range(4)}


EDUAL = dual_basis()
UNITS = list(UNITS_NP)

# ======================================================================== B1927's canon_readout.py: the canonical end
_V27 = next(FRONT.glob("B1927_*")) / "verification"
_pts = json.loads((_V27 / "grid.json").read_text())["grid"]
_pts = [p for p in _pts if "L_max" in p]
_B67 = json.loads((FRONT / "B1667_the_canonical_cusp" / "verification" / "the_canonical_cusp.json").read_text())["points"]
_pts += [p for p in _B67 if "L_max" in p]
_XY = np.array([(s * p["tau"][0], p["tau"][1]) for p in _pts for s in (1, -1)])
_L2 = np.array([p["L_2"] for p in _pts for s in (1, -1)])
YMAX = float(_XY[:, 1].max())
_INTERP = (LinearNDInterpolator(_XY, _L2), NearestNDInterpolator(_XY, _L2))


def canon_L2(t):
    x, y = t.real, t.imag
    yq = min(y, YMAX)
    v = float(_INTERP[0](x, yq))
    if not np.isfinite(v):
        v = float(_INTERP[1](x, yq))
    return v


# ======================================================================== B1940's frame_mp.py: F-bar in extended precision
H = Fr(1, 2)
POINTS = [(Fr(i, 5), Fr(j, 5)) for i in range(5) for j in range(5) if (i, j) != (0, 0)]
KEYS = ["up|L_2|St", "up|L_2|S", "down|L_2|S", "down|L_2|St", "ckm|L_2|St|S", "ckm|L_2|S|St"]


def M2(A):
    return mp.matrix([[mp.mpc(complex(A[i][j]).real, complex(A[i][j]).imag) for j in range(2)] for i in range(2)])


def f2m(q):
    return mp.mpf(q.numerator) / q.denominator


def setup():
    I = mp.mpc(0, 1)
    QI = mp.matrix([[I, 0], [0, -I]]); QJ = mp.matrix([[0, 1], [-1, 0]]); QK = QI * QJ; EPS = QJ
    U = {"1": mp.eye(2), "i": QI, "j": QJ, "k": QK}
    ED = {s: M2(EDUAL[s]) for s in UNITS}            # exact halves (checked below)
    for s in UNITS:
        for i in range(2):
            for j in range(2):
                assert abs(ED[s][i, j] * 2 - mp.nint(mp.re(ED[s][i, j] * 2)) - I * mp.nint(mp.im(ED[s][i, j] * 2))) < mp.mpf(10) ** -14
                ED[s][i, j] = (mp.nint(mp.re(ED[s][i, j] * 2)) + I * mp.nint(mp.im(ED[s][i, j] * 2))) / 2
    return I, QI, QJ, QK, EPS, U, ED, [QJ, QI, QK]


def F_u(u1, u2, t, y):
    """B1919's closed form (fast_norm.F_u) in mpmath; u1, u2 exact rationals"""
    a = u1 % 1; b = u2 % 1; x = mp.re(t)
    if a != 0:
        first = -mp.pi * (2 * mp.log(2) + mp.log(y) + mp.digamma(f2m(a)) + mp.digamma(1 - f2m(a))); zero_row = 0
    else:
        first = mp.pi * (2 * mp.euler - 2 * mp.log(2) - mp.log(y))
        zero_row = y * mp.pi ** 2 / mp.sin(mp.pi * f2m(b)) ** 2 if b != 0 else mp.inf
    K = int(mp.mp.dps * 2.31 / (2 * mp.pi * y)) + 4
    tot = 0
    for k in range(-K, K + 1):
        m = f2m(a) + k
        if m == 0:
            continue
        w = mp.exp(-2 * mp.pi * abs(m) * y + 2j * mp.pi * (m * x + f2m(u2)))
        tot += (2 * mp.pi / abs(m)) * mp.re(w / (1 - w))
    return first + zero_row + tot


def is_zero(c):
    return (c[0] - H) % 1 == 0 and (c[1] - H) % 1 == 0


def fbar(tx, ty, L2=None, dps=None):
    """F-bar at tau = tx + i ty (tx, ty exact or float); L2 the end (default: the record's table at x mod 1)"""
    ty_f = float(ty); mp.mp.dps = dps or int(30 + 2 * ty_f)
    I, QI, QJ, QK, EPS, U, ED, BLOCKS = setup()
    t = mp.mpc(mp.mpf(tx), mp.mpf(ty)); y = mp.im(t)
    if L2 is None:
        xr = ((float(tx) + 0.5) % 1.0) - 0.5
        L2 = canon_L2(complex(xr, ty_f))
    L = mp.mpf(L2)
    eta = mp.exp(I * mp.pi * t / 12) * mp.qp(mp.exp(2 * I * mp.pi * t)); t1p = 2 * mp.pi * eta ** 3
    th1 = lambda z: th_mp(1, z, t)
    c3 = [ev(cc, t) for cc in TRIPLET]
    S = c3[0] * QI + c3[1] * QJ + c3[2] * QK
    conj = lambda A: mp.matrix([[mp.conj(A[i, j]) for j in range(A.cols)] for i in range(A.rows)])
    RD = {"S": S, "St": EPS * conj(S) * EPS.T}
    acc = {k: None for k in KEYS}
    for a, b in POINTS:
        Y = {}
        for sec in ("up", "down"):
            ql, qr = SIXY[SECTORS[sec][0]], SIXY[SECTORS[sec][1]]
            x = (ql * a, 2 * ql * b); yy = (qr * a, 2 * qr * b)                 # twist_of(q w, t), exact
            ap, am = x[0] + yy[0], x[0] - yy[0]; bp, bm = (x[1] + yy[1]) / 2, (x[1] - yy[1]) / 2
            e = mp.exp(-2 * I * mp.pi * f2m(x[0]))
            kap = {"1": -I * e, "i": mp.mpf(-1), "j": -e, "k": I}
            cs = {"1": (ap + H, bp + H), "i": (ap + H, bp), "j": (ap, bp + H), "k": (ap, bp)}
            ds = {"1": (am + H, bm + H), "i": (am + H, bm), "j": (am, bm + H), "k": (am, bm)}
            u = {}
            for s in UNITS:
                if is_zero(cs[s]) or is_zero(ds[s]):
                    u[s] = 0; continue
                R_ = kap[s] * thc_mp(f2m(cs[s][0]), f2m(cs[s][1]), 0, t) * thc_mp(f2m(ds[s][0]), f2m(ds[s][1]), 0, t) / t1p
                al, be = cs[s][0] - H, cs[s][1] - H; z = f2m(al) * t + f2m(be)
                a0 = 2 * I * mp.pi * f2m(al) + mp.diff(th1, z) / th1(z)
                c = F_u(cs[s][0] - H, cs[s][1] - H, t, y) + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
                c = c - mp.pi * abs(a0) ** 2 * mp.exp(-2 * L)                       # Theorem 90's form (cA_t90)
                arg = 2 * mp.pi * L + c
                u[s] = mp.sqrt(arg) * R_ if arg > 0 else 0
            Mw = sum((u[s] * ED[s] for s in UNITS), mp.zeros(2, 2))
            for rn, Sr in RD.items():
                Y[(sec, rn)] = mp.matrix([[sum(((Ca.T * EPS * Sr * Cb)[m, n] * Mw[m, n] for m in range(2) for n in range(2)), mp.mpc(0))
                                           for Cb in BLOCKS] for Ca in BLOCKS])
        out = {}; Us = {}
        for (sec, rn), Ym in Y.items():
            Uu, Sv, Vv = mp.svd_c(Ym)
            order = sorted(range(3), key=lambda i: -Sv[i])
            sv = [Sv[i] for i in order]
            out["%s|L_2|%s" % (sec, rn)] = [sv[1] / sv[0], sv[2] / sv[0]]
            Us[(sec, rn)] = mp.matrix([[Uu[r, order[2 - c]] for c in range(3)] for r in range(3)])   # columns ascending
        for ru, rd in (("St", "S"), ("S", "St")):
            Vm = conj(Us[("up", ru)]).T * Us[("down", rd)]
            out["ckm|L_2|%s|%s" % (ru, rd)] = [abs(Vm[0, 1]), abs(Vm[1, 2]), abs(Vm[0, 2])]
        for k in KEYS:
            acc[k] = out[k] if acc[k] is None else [p + q for p, q in zip(acc[k], out[k])]
    return {k: [v / len(POINTS) for v in acc[k]] for k in KEYS}


def flat(f):
    return [x for k in KEYS for x in f[k]]


# ======================================================================== B1924's thread_average.py and B1932's ergodic_both_worlds.py
LM = np.array([[1, 1], [0, 1]]); RM = np.array([[1, 0], [1, 1]])


def word_matrix(w):
    M = np.eye(2, dtype=np.int64)
    for ch in w:
        M = M @ (LM if ch == "L" else RM)
    return M


def geodesic(w):
    a, b, c, d = (int(x) for x in word_matrix(w).T.ravel())     # gamma = W^T = [[a, b], [c, d]], z -> (a z + b)/(c z + d)
    tr = a + d; D = tr * tr - 4
    assert D > 0, "not hyperbolic"
    r1 = ((a - d) + math.sqrt(D)) / (2 * c); r2 = ((a - d) - math.sqrt(D)) / (2 * c)
    beta, betap = max(r1, r2), min(r1, r2)
    lam = (abs(tr) + math.sqrt(D)) / 2
    g = lambda z: (a * z + b) / (c * z + d)
    return beta, betap, 2 * math.log(lam), g


def reduce(t, a, b, Lend):
    for _ in range(200):
        n = round(t.real)
        if n:
            t = t - n; b = b + n * a
        if abs(t) < 1 - 1e-12:
            Lend = {h: Lend[h] + math.log(abs(t)) for h in Lend}
            t, a, b = -1 / t, -b, a
        else:
            return t, a % 1.0, b % 1.0, Lend
    raise RuntimeError("reduction did not end")


CLAIMED = ["up|L_2|St", "down|L_2|S", "ckm|L_2|St|S", "up|L_2|S", "down|L_2|St", "ckm|L_2|S|St"]


def build(path):
    G = json.loads(path.read_text()); XY = np.array([g["tau"] for g in G])
    Vv = np.array([np.concatenate([np.array(g["F"]["canon"][k]) for k in CLAIMED]) for g in G])
    return LinearNDInterpolator(XY, Vv), NearestNDInterpolator(XY, Vv)


def interp(I, pts):
    v = I[0](pts); bad = ~np.all(np.isfinite(v), axis=1)
    if bad.any():
        v[bad] = I[1](pts[bad])
    return v


def thread(w, per_unit=10):
    beta, betap, ell, g = geodesic(w)
    zt = lambda s: complex((beta * 1j * math.exp(s) + betap) / (1j * math.exp(s) + 1))
    nodes = max(32, int(per_unit * abs(ell))); s0 = -ell / 2
    pts = np.array([[r.real, r.imag] for r in (reduce(zt(s0 + ell * j / nodes), 0.0, 0.0, {"x": 0.0})[0] for j in range(nodes))])
    return pts, abs(ell)


GRID_T90 = next(FRONT.glob("B1932_*")) / "verification" / "fiber_grid_t90.json"
