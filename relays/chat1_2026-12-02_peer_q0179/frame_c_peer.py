"""Frame C's averaged frame F-bar, written by this seat from the definitions (roadmap step 2's second computation, for
its peer notes on Q0163 and Q0149). It imports nothing of main's or of any producer's code; main's files are read only
as data: B1927's and B1667's tables of the canonical end L_2 (the definitional input every computation of frame C uses),
copied byte for byte into main_inputs/ and pinned by SHA-256 in the check scripts.

The frame at tau, for each of the 24 points (a, b) of order 5, (i/5, j/5) with (i, j) != (0, 0), and each sector
(up: charges (1, -4); down: (1, 2)):
  twists x = (q_l a, 2 q_l b), y = (q_r a, 2 q_r b); a+ = x0 + y0, a- = x0 - y0, b+ = (x1 + y1)/2, b- = (x1 - y1)/2;
  characteristics c_s and d_s for the units s = 1, i, j, k: (a+ + 1/2, b+ + 1/2), (a+ + 1/2, b+), (a+, b+ + 1/2),
  (a+, b+), and the same with a-, b-; kappa = (-i e, -1, -e, i), e = exp(-2 pi i x0);
  a channel is zero when c_s or d_s is (1/2, 1/2) mod 1 (an odd theta at 0), exactly, by rationals;
  R_s = kappa_s theta[c_s](0) theta[d_s](0) / theta_1'(0);
  alpha, beta = c_s - (1/2, 1/2), z = alpha tau + beta; a0_s = 2 pi i alpha + theta_1'(z) / theta_1(z) (computed with
  alpha reduced mod 1, which leaves it unchanged);
  c_s = F_u(alpha, beta) + pi log y - 2 pi (gamma + log pi) - pi |a0_s|^2 exp(-2 L) (B1919's closed form with Theorem
  90's term), F_u as B1919 states it;
  u_s = sqrt(2 pi L + c_s) R_s when 2 pi L + c_s > 0, else 0; M = sum_s u_s E^s, E^s the basis dual to the units C_s
  under the pairing sum (eps C_t) o C_s;
  S = DR_1 QI + DR_2 QJ + DR_3 QK, DR = D_{-1/2} R = q dR/dq + E_2 R / 24, R = (-th2^2, -th4^2, i th3^2) / (th2 th3 th4)
  (q = e^(2 pi i tau); q d/dq theta = -theta''/8 in mpmath's z, by the heat equation); S~ = eps conj(S) eps^T;
  Y(S_r)_ab = sum (B_a^T eps S_r B_b) o M over the blocks B = (QJ, QI, QK);
  outputs: per sector and reading, the singular values s_max >= s_mid >= s_min give [s_mid/s_max, s_min/s_max]; the
  mixing [|V_01|, |V_12|, |V_02|] of V = U_up^H U_down, U's columns the left singular vectors in ascending order.
F-bar is the mean over the 24 points. Keys: up|St, up|S, down|S, down|St, ckm|St|S, ckm|S|St (14 numbers). W-: up St,
down S, ckm St|S; W+: up S, down St, ckm S|St.
Two implementations: fbar_np (double precision, numpy; for Im tau <= 6) and fbar_mp (mpmath at 30 + 2 Im tau digits).
"""
import json
import math
import pathlib
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np
from scipy.interpolate import LinearNDInterpolator, NearestNDInterpolator
from scipy.special import digamma

HERE = pathlib.Path(__file__).resolve().parent
H = Fr(1, 2)
POINTS = [(Fr(i, 5), Fr(j, 5)) for i in range(5) for j in range(5) if (i, j) != (0, 0)]
SECT = {"up": (1, -4), "down": (1, 2)}
UNITS = ["1", "i", "j", "k"]
KEYS = ["up|St", "up|S", "down|S", "down|St", "ckm|St|S", "ckm|S|St"]
W_KEYS = {"W-": ("up|St", "down|S", "ckm|St|S"), "W+": ("up|S", "down|St", "ckm|S|St")}

# ---------------------------------------------------------------- the quaternion units and the dual basis (exact)
QI = np.array([[1j, 0], [0, -1j]])
QJ = np.array([[0, 1], [-1, 0]], dtype=complex)
QK = QI @ QJ
EPS = QJ
CU = {"1": np.eye(2, dtype=complex), "i": QI, "j": QJ, "k": QK}
BLOCKS = [QJ, QI, QK]
_G = np.array([[np.sum((EPS @ CU[t]) * CU[s]) for s in UNITS] for t in UNITS])
_Gi = np.linalg.inv(_G)
EDUAL = {UNITS[a]: sum(_Gi[b, a] * CU[UNITS[b]] for b in range(4)) for a in range(4)}
# Y is linear in M: Y_ab = sum_mn T[a, b, m, n] M_mn with T = (B_a^T eps S B_b)_mn; S = sum_m DR_m Q_m, so
# T is linear in S's components: precompute P[r][a, b, m, n] for S = Q_r
QS = [QI, QJ, QK]
P = np.array([[[(Ba.T @ EPS @ Qr @ Bb) for Bb in BLOCKS] for Ba in BLOCKS] for Qr in QS])   # (3, 3, 3, 2, 2)


def _channels():
    """per point, sector and unit: the exact characteristics, kappa's x0, and whether the channel is zero"""
    out = []
    for a, b in POINTS:
        for sec, (ql, qr) in SECT.items():
            x = (ql * a, 2 * ql * b)
            y = (qr * a, 2 * qr * b)
            ap, am = x[0] + y[0], x[0] - y[0]
            bp, bm = (x[1] + y[1]) / 2, (x[1] - y[1]) / 2
            cs = {"1": (ap + H, bp + H), "i": (ap + H, bp), "j": (ap, bp + H), "k": (ap, bp)}
            ds = {"1": (am + H, bm + H), "i": (am + H, bm), "j": (am, bm + H), "k": (am, bm)}
            for s in UNITS:
                zero = any((c[0] - H) % 1 == 0 and (c[1] - H) % 1 == 0 for c in (cs[s], ds[s]))
                out.append({"pt": (a, b), "sec": sec, "s": s, "x0": x[0], "c": cs[s], "d": ds[s], "zero": zero})
    return out


CH = _channels()


# ---------------------------------------------------------------- the canonical end, the record's table
def _end_table():
    g = json.loads((HERE / "main_inputs" / "grid.json").read_text())["grid"]
    pts = [p for p in g if "L_max" in p]
    b = json.loads((HERE / "main_inputs" / "the_canonical_cusp.json").read_text())["points"]
    pts += [p for p in b if "L_max" in p]
    XY = np.array([(s * p["tau"][0], p["tau"][1]) for p in pts for s in (1, -1)])
    L2 = np.array([p["L_2"] for p in pts for s in (1, -1)])
    return LinearNDInterpolator(XY, L2), NearestNDInterpolator(XY, L2), float(XY[:, 1].max())


_LIN, _NEAR, YMAX = _end_table()


def L2_at(x, y):
    """B1927's canonical end, read at x reduced mod 1 into [-1/2, 1/2) and Im tau capped at the table's top"""
    xr = ((float(x) + 0.5) % 1.0) - 0.5
    yq = min(float(y), YMAX)
    v = float(_LIN(xr, yq))
    return v if np.isfinite(v) else float(_NEAR(xr, yq))


# ---------------------------------------------------------------- double precision
def _thc_np(a, b, t, M=14):
    """theta[a, b](0 | t) = sum_k exp(i pi (k + a)^2 t + 2 pi i (k + a) b), summed around k = -a"""
    k0 = -round(float(a))
    n = np.arange(k0 - M, k0 + M + 1) + float(a)
    return np.sum(np.exp(1j * math.pi * n * n * t + 2j * math.pi * n * float(b)))


def _th1_np(z, t, M=14):
    """theta_1(z | t) and its z-derivative, -i sum_k (-1)^k exp(i pi t (k + 1/2)^2 + i pi (2k + 1) z)"""
    k = np.arange(-M, M + 1)
    h = k + 0.5
    e = (-1.0) ** k * np.exp(1j * math.pi * t * h * h + 1j * math.pi * (2 * k + 1) * z)
    return -1j * np.sum(e), -1j * np.sum(e * 1j * math.pi * (2 * k + 1))


def _F_u_np(u1, u2, x, y):
    a, b = u1 % 1, u2 % 1
    if a != 0:
        first = -math.pi * (2 * math.log(2) + math.log(y) + digamma(float(a)) + digamma(1 - float(a)))
        zero_row = 0.0
    else:
        first = math.pi * (2 * np.euler_gamma - 2 * math.log(2) - math.log(y))
        zero_row = y * math.pi ** 2 / math.sin(math.pi * float(b)) ** 2
    K = int(16 * 2.31 / (2 * math.pi * y)) + 4
    tot = 0.0
    for k in range(-K, K + 1):
        m = float(a) + k
        if m == 0:
            continue
        w = np.exp(-2 * math.pi * abs(m) * y + 2j * math.pi * (m * x + float(u2)))
        tot += (2 * math.pi / abs(m)) * (w / (1 - w)).real
    return first + zero_row + tot


def _dr_np(t):
    q = np.exp(1j * math.pi * t)                       # mpmath's nome
    th = {}
    for n in (2, 3, 4):
        v = complex(mp.jtheta(n, 0, q))
        d2 = complex(mp.jtheta(n, 0, q, 2))
        th[n] = (v, -d2 / 8)                            # (theta, q d/dq theta) with q = e^(2 pi i tau)
    num = [(-th[2][0] ** 2, -2 * th[2][0] * th[2][1]), (-th[4][0] ** 2, -2 * th[4][0] * th[4][1]),
           (1j * th[3][0] ** 2, 2j * th[3][0] * th[3][1])]
    den = th[2][0] * th[3][0] * th[4][0]
    dden = th[2][1] * th[3][0] * th[4][0] + th[2][0] * th[3][1] * th[4][0] + th[2][0] * th[3][0] * th[4][1]
    qq = np.exp(2j * math.pi * t)
    n = np.arange(1, 200)
    e2 = 1 - 24 * np.sum(n * qq ** n / (1 - qq ** n))
    return np.array([(dv / den - v * dden / den ** 2) + e2 * (v / den) / 24 for v, dv in num])


def _outputs(Ys):
    """Ys[(sec, r)] 3 x 3 -> the 14 outputs of one point"""
    out, Us = {}, {}
    for (sec, r), Y in Ys.items():
        U, s, _ = np.linalg.svd(Y)                      # descending
        out["%s|%s" % (sec, r)] = [s[1] / s[0], s[2] / s[0]]
        Us[(sec, r)] = U[:, ::-1]                       # ascending
    for ru, rd in (("St", "S"), ("S", "St")):
        V = Us[("up", ru)].conj().T @ Us[("down", rd)]
        out["ckm|%s|%s" % (ru, rd)] = [abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2])]
    return np.array([v for k in KEYS for v in out[k]])


def fbar_np(x, y, L2=None, plant=None):
    """F-bar at tau = x + i y in double precision (14 numbers in KEYS order)"""
    t = complex(x, y)
    L = L2_at(x, y) if L2 is None else L2
    t1p = _th1_np(0.0, t)[1]
    DR = _dr_np(t)
    if plant == "dr":
        DR = DR * np.array([1.0, 1.0, 1.01])            # wrong on purpose (a plant of the check scripts)
    S = DR[0] * QI + DR[1] * QJ + DR[2] * QK
    St = EPS @ S.conj() @ EPS.T
    TS = np.tensordot(DR, P, axes=1)                    # (3, 3, 2, 2) for S
    DRt = np.array([np.sum(St * Q) / np.sum(Q * Q) for Q in QS])   # St in the same basis
    TSt = np.tensordot(DRt, P, axes=1)
    acc = 0
    by_pt = {}
    for ch in CH:
        if ch["zero"]:
            u = 0
        else:
            e = np.exp(-2j * math.pi * float(ch["x0"]))
            kap = {"1": -1j * e, "i": -1.0, "j": -e, "k": 1j}[ch["s"]]
            R = kap * _thc_np(*ch["c"], t) * _thc_np(*ch["d"], t) / t1p
            al, be = ch["c"][0] - H, ch["c"][1] - H
            alr = al % 1
            z = float(alr) * t + float(be)
            th, dth = _th1_np(z, t)
            a0 = 2j * math.pi * float(alr) + dth / th
            c = _F_u_np(al, be, x, y) + math.pi * math.log(y) - 2 * math.pi * (np.euler_gamma + math.log(math.pi))
            c -= math.pi * abs(a0) ** 2 * math.exp(-2 * L)
            arg = 2 * math.pi * L + c
            u = math.sqrt(arg) * R if arg > 0 else 0
        key = (ch["pt"], ch["sec"])
        by_pt[key] = by_pt.get(key, 0) + u * EDUAL[ch["s"]]
    for (a, b) in POINTS:
        Ys = {}
        for sec in SECT:
            Mw = by_pt[((a, b), sec)]
            Ys[(sec, "S")] = np.einsum("abmn,mn->ab", TS, Mw)
            Ys[(sec, "St")] = np.einsum("abmn,mn->ab", TSt, Mw)
        acc = acc + _outputs(Ys)
    return acc / len(POINTS)


# ---------------------------------------------------------------- extended precision
def _f2m(q):
    return mp.mpf(q.numerator) / q.denominator


def _thc_mp(a, b, t):
    k0 = -int(round(float(a)))
    M = int(mp.sqrt(mp.mp.dps * 2.31 / (mp.pi * mp.im(t)))) + 3
    s = 0
    for k in range(k0 - M, k0 + M + 1):
        n = k + _f2m(a)
        s += mp.exp(1j * mp.pi * n * n * t + 2j * mp.pi * n * _f2m(b))
    return s


def _F_u_mp(u1, u2, x, y):
    a, b = u1 % 1, u2 % 1
    if a != 0:
        first = -mp.pi * (2 * mp.log(2) + mp.log(y) + mp.digamma(_f2m(a)) + mp.digamma(1 - _f2m(a)))
        zero_row = 0
    else:
        first = mp.pi * (2 * mp.euler - 2 * mp.log(2) - mp.log(y))
        zero_row = y * mp.pi ** 2 / mp.sin(mp.pi * _f2m(b)) ** 2
    K = int(mp.mp.dps * 2.31 / (2 * mp.pi * y)) + 4
    tot = 0
    for k in range(-K, K + 1):
        m = _f2m(a) + k
        if m == 0:
            continue
        w = mp.exp(-2 * mp.pi * abs(m) * y + 2j * mp.pi * (m * x + _f2m(u2)))
        tot += (2 * mp.pi / abs(m)) * mp.re(w / (1 - w))
    return first + zero_row + tot


def _mat(A):
    return mp.matrix([[mp.mpc(complex(v)) for v in row] for row in A])


def fbar_mp(x, y, L2=None, dps=None, plant=None):
    """F-bar at tau = x + i y in extended precision (x, y exact or float; 14 mpf numbers in KEYS order)"""
    mp.mp.dps = dps or int(30 + 2 * float(y))
    X, Y_ = mp.mpf(x), mp.mpf(y)
    t = mp.mpc(X, Y_)
    L = mp.mpf(L2_at(float(x), float(y)) if L2 is None else L2)
    q = mp.exp(1j * mp.pi * t)
    t1p = mp.pi * mp.jtheta(1, 0, q, 1)                # d/dz theta_1(pi z) at 0
    th = {n: (mp.jtheta(n, 0, q), -mp.jtheta(n, 0, q, 2) / 8) for n in (2, 3, 4)}
    num = [(-th[2][0] ** 2, -2 * th[2][0] * th[2][1]), (-th[4][0] ** 2, -2 * th[4][0] * th[4][1]),
           (1j * th[3][0] ** 2, 2j * th[3][0] * th[3][1])]
    den = th[2][0] * th[3][0] * th[4][0]
    dden = th[2][1] * th[3][0] * th[4][0] + th[2][0] * th[3][1] * th[4][0] + th[2][0] * th[3][0] * th[4][1]
    qq = mp.exp(2j * mp.pi * t)
    e2 = 1 - 24 * mp.nsum(lambda n: n * qq ** n / (1 - qq ** n), [1, mp.inf])
    DR = [(dv / den - v * dden / den ** 2) + e2 * (v / den) / 24 for v, dv in num]
    if plant == "dr":
        DR[2] = DR[2] * mp.mpf("1.01")
    I = mp.mpc(0, 1)
    qi, qj = mp.matrix([[I, 0], [0, -I]]), mp.matrix([[0, 1], [-1, 0]])
    qk = qi * qj
    eps = qj
    S = DR[0] * qi + DR[1] * qj + DR[2] * qk
    St = eps * mp.matrix([[mp.conj(S[i, j]) for j in range(2)] for i in range(2)]) * eps.T
    blocks = [qj, qi, qk]
    ED = {s: _mat(EDUAL[s]) for s in UNITS}
    by_pt = {}
    for ch in CH:
        if ch["zero"]:
            u = 0
        else:
            e = mp.exp(-2 * I * mp.pi * _f2m(ch["x0"]))
            kap = {"1": -I * e, "i": mp.mpf(-1), "j": -e, "k": I}[ch["s"]]
            R = kap * _thc_mp(*ch["c"], t) * _thc_mp(*ch["d"], t) / t1p
            al, be = ch["c"][0] - H, ch["c"][1] - H
            alr = al % 1
            z = _f2m(alr) * t + _f2m(be)
            a0 = 2 * I * mp.pi * _f2m(alr) + mp.pi * mp.jtheta(1, mp.pi * z, q, 1) / mp.jtheta(1, mp.pi * z, q)
            c = _F_u_mp(al, be, X, Y_) + mp.pi * mp.log(Y_) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
            c -= mp.pi * abs(a0) ** 2 * mp.exp(-2 * L)
            arg = 2 * mp.pi * L + c
            u = mp.sqrt(arg) * R if arg > 0 else 0
        key = (ch["pt"], ch["sec"])
        by_pt[key] = by_pt.get(key, mp.zeros(2, 2)) + u * ED[ch["s"]]
    acc = None
    for (a, b) in POINTS:
        out, Us = {}, {}
        for sec in SECT:
            Mw = by_pt[((a, b), sec)]
            for r, Sr in (("S", S), ("St", St)):
                Ym = mp.matrix(3, 3)
                for ia, Ba in enumerate(blocks):
                    for ib, Bb in enumerate(blocks):
                        T = Ba.T * eps * Sr * Bb
                        Ym[ia, ib] = sum((T[m, n] * Mw[m, n] for m in range(2) for n in range(2)), mp.mpc(0))
                U, sv, _ = mp.svd_c(Ym)
                order = sorted(range(3), key=lambda i: -sv[i])
                s = [sv[i] for i in order]
                out["%s|%s" % (sec, r)] = [s[1] / s[0], s[2] / s[0]]
                Us[(sec, r)] = mp.matrix([[U[rr, order[2 - cc]] for cc in range(3)] for rr in range(3)])
        for ru, rd in (("St", "S"), ("S", "St")):
            Uu = Us[("up", ru)]
            V = mp.matrix([[mp.conj(Uu[j, i]) for j in range(3)] for i in range(3)]) * Us[("down", rd)]
            out["ckm|%s|%s" % (ru, rd)] = [abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2])]
        vec = [v for k in KEYS for v in out[k]]
        acc = vec if acc is None else [p + w for p, w in zip(acc, vec)]
    return [v / len(POINTS) for v in acc]


def pick(vec, world):
    """the seven positions of a Higgs world from the 14 numbers in KEYS order"""
    sl = {"up|St": (0, 2), "up|S": (2, 4), "down|S": (4, 6), "down|St": (6, 8), "ckm|St|S": (8, 11),
          "ckm|S|St": (11, 14)}
    return [vec[i] for k in W_KEYS[world] for i in range(*sl[k])]
