#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0112: an own recomputation from the claim card's definitions alone, sharing nothing
with the producer's code. Derivation only: no value is compared with a measured one.
  Q exact Q[[q^(1/15)]] through q^4: A D + B C, B T_{A2,0} - D T_{A2,1}, A T_{A2,0} + C T_{A2,1};
  R 50-digit CRT 3 x 5 matrices of Th^even, Th^odd for L_15 and L'_15 at tau_0: sv_2/sv_0;
  P the swap j -> -4j for L'_15's even vector and its action on the CRT grid;
  I invariance of the ratios and |V| under T, S and fixed U(3) x U(5) x U(5) scramblings; J.
    python3 relays/claims/banking/q0112_own.py               the decisive run
    python3 relays/claims/banking/q0112_own.py --control     the failing control: D = ser[7] - ser[2]
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from fractions import Fraction
import mpmath as mp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


EMAX = 60                                       # exponents in units of 1/15; q^4 = 60


def ser(j):
    out = {}
    for a in range(-6, 7):
        for b in range(-6, 7):
            U, V = 15 * a + 8 * j, 15 * b - j
            num = U * U + U * V + 4 * V * V
            assert num % 15 == 0
            E = num // 15
            if E <= EMAX:
                out[E] = out.get(E, 0) + Fraction(V, 15)
    return out


def ta2(j):
    out = {}
    for a in range(-8, 9):
        for b in range(-8, 9):
            U, V = 3 * a + 2 * j, 3 * b - j
            num = U * U + U * V + V * V
            assert (5 * num) % 3 == 0
            E = 5 * num // 3
            if E <= EMAX:
                out[E] = out.get(E, 0) + 1
    return out


def add(x, y, s=1):
    out = dict(x)
    for k, v in y.items():
        out[k] = out.get(k, 0) + s * v
    return out


def mul(x, y):
    out = {}
    for k1, v1 in x.items():
        for k2, v2 in y.items():
            if k1 + k2 <= EMAX:
                out[k1 + k2] = out.get(k1 + k2, 0) + v1 * v2
    return out


S_ = {j: ser(j) for j in range(15)}
A, B = S_[6], S_[3]
C = add(S_[1], S_[4], -1)
D = add(S_[7], S_[2], -1 if CONTROL else 1)
T0, T1 = ta2(0), ta2(1)
nz = lambda x: sum(1 for v in x.values() if v != 0)
res = (nz(add(mul(A, D), mul(B, C))), nz(add(mul(B, T0), mul(D, T1), -1)), nz(add(mul(A, T0), mul(C, T1))))
show("Q non-zero coefficients through q^4 of A D + B C, B T_A2,0 - D T_A2,1, A T_A2,0 + C T_A2,1:", res, res == (0, 0, 0))

mp.mp.dps = 50
LAT = {"L_15": (1, 1, 4, (8, -1), (1 + 1j * mp.sqrt(15)) / 2), "L'_15": (2, 1, 2, (4, -1), (1 + 1j * mp.sqrt(15)) / 4)}


def thetas(name, tau, R=14):
    a, b, c, (g0, g1), gam = LAT[name]
    ev, od = [], []
    for j in range(15):
        se, so = mp.mpc(0), mp.mpc(0)
        for uu in range(-R, R + 1):
            for vv in range(-R, R + 1):
                u = uu + mp.mpf(g0 * j) / 15; v = vv + mp.mpf(g1 * j) / 15
                t = mp.exp(2j * mp.pi * tau * (a * u * u + b * u * v + c * v * v))
                se += t; so += (u + v * gam) * t
        ev.append(se); od.append(so)
    return ev, od


def crt(vec):
    M = mp.matrix(3, 5)
    for j in range(15):
        M[j % 3, j % 5] = vec[j]
    return M


def frame(M):
    U, Sv, _ = mp.svd_c(M, compute_uv=True)          # descending singular values, left singular frame
    return [Sv[i] for i in range(3)], U


def readout(name, tau, Ul=None, Ue=None, Uo_=None):
    ev, od = thetas(name, tau)
    Me, Mo = crt(ev), crt(od)
    if Ul is not None:
        Me, Mo = Ul * Me * Ue, Ul * Mo * Uo_
    sve, Fe = frame(Me)
    svo, Fo = frame(Mo)
    V = Fe.H * Fo
    J = mp.im(V[0, 0] * V[1, 1] * mp.conj(V[0, 1]) * mp.conj(V[1, 0]))
    absV = [[abs(V[i, k]) for k in range(3)] for i in range(3)]
    return sve[2] / sve[0], svo[2] / svo[0], absV, J, ev


tau0 = mp.mpf("0.23") + mp.mpf("1.37") * 1j
base = {nm: readout(nm, tau0) for nm in LAT}
r = {nm: (mp.nstr(base[nm][0], 10), mp.nstr(base[nm][1], 10)) for nm in LAT}
rank_ok = (abs(base["L_15"][0] - mp.mpf("0.5684718084")) < 5e-11 and base["L_15"][1] < mp.mpf(10) ** -18
           and abs(base["L'_15"][1] - mp.mpf("0.5971020071")) < 5e-11 and base["L'_15"][0] < mp.mpf(10) ** -18)
show("R sv_2/sv_0 (even, odd) at tau_0: L_15, L'_15 (the rank-2 ones below 1e-18):",
     {nm: (r[nm][0] if base[nm][0] > 1e-18 else "<1e-18", r[nm][1] if base[nm][1] > 1e-18 else "<1e-18") for nm in LAT},
     rank_ok)
evp = base["L'_15"][4]
swap = max(abs(evp[(-4 * j) % 15] - evp[j]) for j in range(15))
grid = all(((-4 * j) % 15) % 3 == (-(j % 3)) % 3 and ((-4 * j) % 15) % 5 == j % 5 for j in range(15))
show("P L'_15 even vector invariant under j -> -4j (< 1e-35); j -> -4j is P_flip (x) I_5 on the grid:",
     (bool(swap < mp.mpf(10) ** -35), grid), swap < mp.mpf(10) ** -35 and grid)


def drift(x, y):
    return max([abs(x[0] - y[0]), abs(x[1] - y[1])] + [abs(x[2][i][k] - y[2][i][k]) for i in range(3) for k in range(3)])


dT = {nm: drift(base[nm], readout(nm, tau0 + 1)) for nm in LAT}
dS = {nm: drift(base[nm], readout(nm, -1 / tau0)) for nm in LAT}


def unitary(n, seed):
    Z = mp.matrix([[mp.mpc(mp.sin(seed * 7 + 3 * i + j + 1), mp.cos(seed * 5 + 5 * i - 2 * j)) for j in range(n)] for i in range(n)])
    Q, _ = mp.qr(Z)
    return Q


dH = {nm: max(drift(base[nm], readout(nm, tau0, unitary(3, s), unitary(5, s + 11), unitary(5, s + 23))) for s in (1, 2, 3))
      for nm in LAT}
Js = {nm: abs(base[nm][3]) for nm in LAT}
inv_ok = (all(dT[nm] < mp.mpf(10) ** -35 and dS[nm] < mp.mpf(10) ** -35 for nm in LAT)
          and all(dH[nm] < mp.mpf(10) ** -32 for nm in LAT))
show("I ratios and |V| invariant under T and S (< 1e-35) and three U(3) x U(5) x U(5) scramblings (< 1e-32):", bool(inv_ok), inv_ok)
show("I |J| < 1e-40 on L_15, L'_15:", {nm: bool(Js[nm] < mp.mpf(10) ** -40) for nm in LAT}, all(Js[nm] < mp.mpf(10) ** -40 for nm in LAT))
print("drifts T %s, S %s, Haar %s; |J| %s (not decisive)" % ({k: mp.nstr(v, 3) for k, v in dT.items()},
      {k: mp.nstr(v, 3) for k, v in dS.items()}, {k: mp.nstr(v, 3) for k, v in dH.items()}, {k: mp.nstr(v, 3) for k, v in Js.items()}))
sys.exit(0 if not CONTROL else (1 if not ok else 0))
