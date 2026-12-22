#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0212 (the refile of Q0164), the five joints' countermodels inside their classes. Standard library,
mpmath, numpy and scipy; main's frame C written in beside this script (sm2_frame_kernel.py: B1940's frame_mp with B1691's series,
B1723's units and theta functions, B1927's end). Nothing of the producer's code is used.

    python3 relays/claims/banking/code/sm2_Q0212_joints.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0212_joints.py --control  # the C07 metric taken constant diag(1, 2, 5) in place of the covariant one: C07 must fail, exit 1

Frame: tau_0 = 23/100 + 137i/100, L_0 = 5/2. A model's 7-vector is the W- reading (up|St SV ratios, down|S SV ratios,
|U_up^H U_down| entries (0,1), (1,2), (0,2)), averaged over its point pairs. "In the class" is tested as: the 7-vector unchanged
within 1e-20 under T (tau + 1, L), S (-1/tau, L + ln|tau|), the mirror (-conj tau, L) and the swap (1/conj tau, L + ln|tau|), the
generators of PGL(2, Z); GL(2, Z/N) only permutes the points of a uniform average. "Separation" is the largest difference of two
7-vectors. Constructions as the card and its pre-registration state them:
  T0   points inverted (a, b) -> (-a, -b), per point; a fixed Cayley unitary scramble Y_up -> U_L Y_up U_R1^H, Y_down -> U_L Y_down U_R2^H.
  C02  the level-N uniform average over the N^2 - 1 nonzero points (i/N, j/N), N = 2, 3, 4, 6, 7, against N = 5.
  C03  the section DR (the frame's D_{-1/2} R = 2 DR) replaced by D^2 R = D_{3/2}(DR) and by E_4 R + 3 D^2 R; the constant
       (1, 2, 3) leaves the class. The pre-registration also prints D^2 R = (-th2^10, -th4^10, i th3^10)/(96 eta^3): that form
       equals D_{3/2}(D_{-1/2} R) = 2 D^2 R in the chain's own normalisation, a factor 2 the card does not repeat. It matters only
       for the sum E_4 R + 3 D^2 R (0.53784 with the chain, 0.52844 with the printed form); both are computed and invariant.
  C04  W+ (up|S, down|St, ckm|S|St) as well as W-.
  C07  rho_gen from the section's T and S multipliers (made real by a scalar phase, put in BLOCKS order [Q_j, Q_i, Q_k]): group order
       and commutant dimension; H = I + u u^H/|u|^2 with u the section R or DR in BLOCKS order, Y -> H^-1/2 Y H^-1/2 in both
       sectors; covariance H(g tau) = rho H(tau) rho^H; the constant diag(1, 2, 5) leaves the class.
  C08  down at 2(a, b) (k_2 = 2); the decoupled average over all pairs of points; scalar rescalings Y_s(p) -> g_s(p) Y_s(p).
"""
import sys, itertools
from fractions import Fraction as Fr
import mpmath as mp
import numpy as np
import sm2_frame_kernel as K          # main's frame, written in beside this script

CONTROL = "--control" in sys.argv
DPS = 40
mp.mp.dps = DPS
I, QI, QJ, QK, EPS, U, ED, BLOCKS = K.setup()
H = Fr(1, 2)
ok = {}
conj = lambda A: mp.matrix([[mp.conj(A[i, j]) for j in range(A.cols)] for i in range(A.rows)])

# ---------------------------------------------------------------- Mw at a point (B1940's inner loop, unchanged)
_cache = {}
def Mw(t, L, a, b, sec):
    key = (mp.nstr(t, 30), mp.nstr(L, 30), a, b, sec)
    if key in _cache: return _cache[key]
    y = mp.im(t)
    eta = mp.exp(I * mp.pi * t / 12) * mp.qp(mp.exp(2 * I * mp.pi * t)); t1p = 2 * mp.pi * eta ** 3
    th1 = lambda z: K.th_mp(1, z, t)
    ql, qr = K.SIXY[K.SECTORS[sec][0]], K.SIXY[K.SECTORS[sec][1]]
    x = (ql * a, 2 * ql * b); yy = (qr * a, 2 * qr * b)
    ap, am = x[0] + yy[0], x[0] - yy[0]; bp, bm = (x[1] + yy[1]) / 2, (x[1] - yy[1]) / 2
    e = mp.exp(-2 * I * mp.pi * K.f2m(x[0]))
    kap = {"1": -I * e, "i": mp.mpf(-1), "j": -e, "k": I}
    cs = {"1": (ap + H, bp + H), "i": (ap + H, bp), "j": (ap, bp + H), "k": (ap, bp)}
    ds = {"1": (am + H, bm + H), "i": (am + H, bm), "j": (am, bm + H), "k": (am, bm)}
    u = {}
    for s in K.UNITS:
        if K.is_zero(cs[s]) or K.is_zero(ds[s]):
            u[s] = 0; continue
        R_ = kap[s] * K.thc_mp(K.f2m(cs[s][0]), K.f2m(cs[s][1]), 0, t) * K.thc_mp(K.f2m(ds[s][0]), K.f2m(ds[s][1]), 0, t) / t1p
        al, be = cs[s][0] - H, cs[s][1] - H; z = K.f2m(al) * t + K.f2m(be)
        a0 = 2 * I * mp.pi * K.f2m(al) + mp.diff(th1, z) / th1(z)
        c = K.F_u(cs[s][0] - H, cs[s][1] - H, t, y) + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
        c = c - mp.pi * abs(a0) ** 2 * mp.exp(-2 * L)
        arg = 2 * mp.pi * L + c
        u[s] = mp.sqrt(arg) * R_ if arg > 0 else 0
    M = sum((u[s] * ED[s] for s in K.UNITS), mp.zeros(2, 2))
    _cache[key] = M
    return M

# ---------------------------------------------------------------- sections
SER = {}
SER["DR"] = [c * K.S.c(Fr(1, 2)) for c in K.TRIPLET]                      # DR = D_{-1/2} R / 2
SER["D2R"] = [K.serre(c, Fr(3, 2), K.e2) for c in SER["DR"]]
E4 = K.eis(4, 240)
SER["E4R+3D2R"] = [E4 * r + K.S.c(3) * d for r, d in zip(K.R, SER["D2R"])]
SER["E4R+3closed"] = [E4 * r + K.S.c(6) * d for r, d in zip(K.R, SER["D2R"])]      # the printed form's scale
SER["R"] = list(K.R)
def section(name, t):
    if name == "const123": return [mp.mpc(1), mp.mpc(2), mp.mpc(3)]
    return [K.ev(c, t) for c in SER[name]]
# the pre-registration's printed form, against 2 D^2 R, at two points
def closed_D2R(t):
    q = mp.exp(I * mp.pi * t)
    th2, th3, th4 = mp.jtheta(2, 0, q), mp.jtheta(3, 0, q), mp.jtheta(4, 0, q)
    eta3 = th2 * th3 * th4 / 2
    return [-th2 ** 10 / (96 * eta3), -th4 ** 10 / (96 * eta3), I * th3 ** 10 / (96 * eta3)]
d2_dev = max(abs(p - q) for tt in (mp.mpc(mp.mpf(23) / 100, mp.mpf(137) / 100), mp.mpc(mp.mpf(-1) / 5, mp.mpf(9) / 10))
             for p, q in zip(section("D2R", tt), closed_D2R(tt)) for p in [2 * p])
ok["D2R closed form"] = d2_dev < mp.mpf(10) ** -25

# ---------------------------------------------------------------- the model
def Ys(t, L, a, b, sec, c3, Hm):
    S_ = c3[0] * QI + c3[1] * QJ + c3[2] * QK
    RD = {"S": S_, "St": EPS * conj(S_) * EPS.T}
    M = Mw(t, L, a, b, sec); out = {}
    for rn, Sr in RD.items():
        Y = mp.matrix([[sum(((Ca.T * EPS * Sr * Cb)[m, n] * M[m, n] for m in range(2) for n in range(2)), mp.mpc(0)) for Cb in BLOCKS] for Ca in BLOCKS])
        if Hm is not None: Y = Hm * Y * Hm
        out[rn] = Y
    return out
def svdU(Y):
    Uu, Sv, Vv = mp.svd_c(Y)
    order = sorted(range(3), key=lambda i: -Sv[i]); sv = [Sv[i] for i in order]
    return [sv[1] / sv[0], sv[2] / sv[0]], mp.matrix([[Uu[r, order[2 - c]] for c in range(3)] for r in range(3)])
def vec7(Yu, Yd):
    ru, Uu = svdU(Yu); rd, Ud = svdU(Yd)
    Vm = conj(Uu).T * Ud
    return ru + rd + [abs(Vm[0, 1]), abs(Vm[1, 2]), abs(Vm[0, 2])]
def Hhalf(kind, t):
    if kind is None: return None
    if kind == "diag125": return mp.diag([1, 1 / mp.sqrt(2), 1 / mp.sqrt(5)])
    c = section(kind, t); u = mp.matrix([c[1], c[0], c[2]])                  # BLOCKS order [Q_j, Q_i, Q_k]
    P = u * conj(u).T / (conj(u).T * u)[0]
    return mp.eye(3) + (1 / mp.sqrt(2) - 1) * P                              # (I + P)^-1/2
def points(N): return [(Fr(i, N), Fr(j, N)) for i in range(N) for j in range(N) if (i, j) != (0, 0)]
def model(t, L, N=5, sec_name="DR", Hk=None, pairing="same", world="W-", scramble=False, rescale=False, invert=False):
    c3 = section(sec_name, t); Hm = Hhalf(Hk, t); P = points(N)
    if invert: P = [((-a) % 1, (-b) % 1) for a, b in P]
    ru, rd = ("St", "S") if world == "W-" else ("S", "St")
    if pairing == "same": pairs = [(p, p) for p in P]
    elif pairing == "k2": pairs = [(p, ((2 * p[0]) % 1, (2 * p[1]) % 1)) for p in P]
    else: pairs = [(p, q) for p in P for q in P]
    UL = UR1 = UR2 = None
    if scramble:
        def cay(A): A = mp.matrix(A); return (mp.eye(3) - I * A) * mp.inverse(mp.eye(3) + I * A)
        UL = cay([[1, 2, 0], [2, -1, 1], [0, 1, 3]]); UR1 = cay([[0, 1, 1], [1, 2, 0], [1, 0, -2]]); UR2 = cay([[2, 0, 1], [0, 1, -1], [1, -1, 0]])
    acc = None
    for k_, (p, q) in enumerate(pairs):
        Yu = Ys(t, L, p[0], p[1], "up", c3, Hm)[ru]; Yd = Ys(t, L, q[0], q[1], "down", c3, Hm)[rd]
        if scramble: Yu = UL * Yu * conj(UR1).T; Yd = UL * Yd * conj(UR2).T
        if rescale:
            Yu = Yu * mp.mpc(1 + k_ % 3, -1 - k_ % 5) ; Yd = Yd * mp.mpc(-2 + k_ % 4, 3)
        v = vec7(Yu, Yd)
        acc = v if acc is None else [x + y for x, y in zip(acc, v)]
    return [x / len(pairs) for x in acc]
t0 = mp.mpc(mp.mpf(23) / 100, mp.mpf(137) / 100); L0 = mp.mpf(5) / 2
MOVES = {"T": (t0 + 1, L0), "S": (-1 / t0, L0 + mp.log(abs(t0))), "M": (-mp.conj(t0), L0), "Sw": (1 / mp.conj(t0), L0 + mp.log(abs(t0)))}
def dist(u, v): return max(abs(x - y) for x, y in zip(u, v))
def inv_dev(**kw):
    base = model(t0, L0, **kw)
    return base, max(dist(base, model(tt, LL, **kw)) for tt, LL in MOVES.values())
TOL = mp.mpf(10) ** -20
near = lambda x, card, tol=mp.mpf("0.00005"): abs(x - mp.mpf(card)) < tol

# ---------------------------------------------------------------- T0
base, dev0 = inv_dev()
ok["T0"] = (dev0 < TOL and dist(base, model(t0, L0, invert=True)) < TOL and dist(base, model(t0, L0, scramble=True)) < TOL
            and dist(base, model(t0, L0, rescale=True)) < TOL)
print("T0: frame invariant under T, S, mirror, swap: %s; points inverted, scramble, scalar rescaling unchanged: %s, %s, %s"
      % (mp.nstr(dev0, 3), mp.nstr(dist(base, model(t0, L0, invert=True)), 3), mp.nstr(dist(base, model(t0, L0, scramble=True)), 3), mp.nstr(dist(base, model(t0, L0, rescale=True)), 3)))
# ---------------------------------------------------------------- C02
lev = {}
for N in (2, 3, 4, 6, 7):
    v, d = inv_dev(N=N); lev[N] = (v, d)
    print("C02: level %d, invariance %s, separation from level 5 %s" % (N, mp.nstr(d, 3), mp.nstr(dist(v, base), 6)))
seps = [dist(lev[a][0], lev[b][0]) for a, b in itertools.combinations(lev, 2)] + [dist(lev[N][0], base) for N in lev]
ok["C02"] = (all(lev[N][1] < TOL for N in lev) and near(dist(lev[3][0], base), "0.16686") and near(dist(lev[7][0], base), "0.056902")
             and min(seps) > mp.mpf("0.001"))
print("C02: smallest pairwise separation among the levels %s" % mp.nstr(min(seps), 5))
# ---------------------------------------------------------------- C03
v_d2, dd2 = inv_dev(sec_name="D2R"); v_e4, de4 = inv_dev(sec_name="E4R+3D2R"); v_c, dc = inv_dev(sec_name="const123"); v_cl, dcl = inv_dev(sec_name="E4R+3closed")
ok["C03"] = (ok["D2R closed form"] and dd2 < TOL and de4 < TOL and near(dist(v_d2, base), "0.096202") and near(dist(v_e4, base), "0.53784")
             and near(dc, "0.024716") and dcl < TOL and near(dist(v_cl, base), "0.52844"))
print("C03: printed form minus 2 D^2 R %s; with the printed form's scale the sum is invariant to %s, separation %s; D^2 R invariance %s, separation %s; E_4 R + 3 D^2 R invariance %s, separation %s; constant (1, 2, 3) leaves by %s"
      % (mp.nstr(d2_dev, 3), mp.nstr(dcl, 3), mp.nstr(dist(v_cl, base), 6), mp.nstr(dd2, 3), mp.nstr(dist(v_d2, base), 6), mp.nstr(de4, 3), mp.nstr(dist(v_e4, base), 6), mp.nstr(dc, 6)))
# ---------------------------------------------------------------- C04
v_wp, dwp = inv_dev(world="W+")
tm = mp.mpc(0, mp.mpf(3) / 2)
sep_m = dist(model(tm, L0), model(tm, L0, world="W+"))
ok["C04"] = dwp < TOL and near(dist(v_wp, base), "0.06007") and near(sep_m, "0.095633", mp.mpf("0.0000005"))
print("C04: W+ invariance %s; separations %s at tau_0 and %s at 3i/2" % (mp.nstr(dwp, 3), mp.nstr(dist(v_wp, base), 6), mp.nstr(sep_m, 6)))
# ---------------------------------------------------------------- C07
def mult(name, w):
    taus = [mp.mpc(mp.mpf(1) / 7, mp.mpf(11) / 10), mp.mpc(mp.mpf(-2) / 9, mp.mpf(13) / 10), mp.mpc(mp.mpf(3) / 10, mp.mpf(9) / 8)]
    C = mp.matrix([[section(name, tt)[i] for tt in taus] for i in range(3)])
    CT = mp.matrix([[section(name, tt + 1)[i] for tt in taus] for i in range(3)])
    CS = mp.matrix([[section(name, -1 / tt)[i] * mp.power(tt, -w) for tt in taus] for i in range(3)])
    return CT * mp.inverse(C), CS * mp.inverse(C)
def realify(M):
    k = max(((i, j) for i in range(3) for j in range(3)), key=lambda ij: abs(M[ij[0], ij[1]]))
    ph = M[k[0], k[1]] / abs(M[k[0], k[1]]); M = M / ph
    P = [1, 0, 2]                                                             # to BLOCKS order
    return [[M[P[i], P[j]] for j in range(3)] for i in range(3)]
gens = []; real_ok = True
for Mx in mult("DR", mp.mpf(3) / 2):
    G = realify(Mx)
    real_ok &= all(abs(mp.im(G[i][j])) < mp.mpf(10) ** -25 and abs(mp.re(G[i][j]) - mp.nint(mp.re(G[i][j]))) < mp.mpf(10) ** -25 for i in range(3) for j in range(3))
    gens.append(tuple(tuple(int(mp.nint(mp.re(G[i][j]))) for j in range(3)) for i in range(3)))
def mm(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)) for i in range(3))
E3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1)); grp = {E3}; fr = [E3]
while fr:
    nx = []
    for g in fr:
        for h in gens:
            x = mm(g, h)
            if x not in grp: grp.add(x); nx.append(x)
    fr = nx
rows = []
for g in gens:
    for i in range(3):
        for j in range(3):
            rows.append([(g[i][k] if l == j else 0) - (g[l][j] if k == i else 0) for k in range(3) for l in range(3)])   # (g H - H g)_ij in H_kl
comm_dim = 9 - np.linalg.matrix_rank(np.array(rows, dtype=float))
covs = []
for kind in ("R", "DR"):
    for (tt, LL), G in zip((MOVES["T"], MOVES["S"]), gens):
        Gm = mp.matrix(G); h0 = Hhalf(kind, t0); h1 = Hhalf(kind, tt)
        covs.append(mp.mnorm(h1 - Gm * h0 * Gm.T, 1))
cov_dev = max(covs)
v_hr, dhr = inv_dev(Hk="R"); v_hd, dhd = inv_dev(Hk="DR"); v_h125, dh125 = inv_dev(Hk="diag125")
if CONTROL: v_hr, dhr = v_h125, dh125
ok["C07"] = (real_ok and len(grp) == 48 and comm_dim == 1 and cov_dev < mp.mpf(10) ** -22 and dhr < TOL and dhd < TOL
             and near(dist(v_hr, base), "0.093586") and near(dist(v_hd, base), "0.039558") and near(dh125, "0.051857"))
print("C07: rho_gen real signed permutations %s, order %d, commutant dimension %d; covariance of H %s; H_R invariance %s, shift %s; H_DR invariance %s, shift %s; diag(1, 2, 5) leaves by %s"
      % (real_ok, len(grp), comm_dim, mp.nstr(cov_dev, 3), mp.nstr(dhr, 3), mp.nstr(dist(v_hr, base), 6), mp.nstr(dhd, 3), mp.nstr(dist(v_hd, base), 6), mp.nstr(dh125, 6)))
# ---------------------------------------------------------------- C08
v_k2, dk2 = inv_dev(pairing="k2"); v_dc, ddc = inv_dev(pairing="all")
sv_same = max(dist(v[:4], base[:4]) for v in (v_k2, v_dc))
ok["C08"] = (dk2 < TOL and ddc < TOL and sv_same < TOL and near(dist(v_k2, base), "0.46466") and near(dist(v_dc, base), "0.39013")
             and dist(base, model(t0, L0, rescale=True)) < TOL)
print("C08: k_2 = 2 invariance %s, shift %s; decoupled invariance %s, shift %s; SV ratios unchanged %s"
      % (mp.nstr(dk2, 3), mp.nstr(dist(v_k2, base), 6), mp.nstr(ddc, 3), mp.nstr(dist(v_dc, base), 6), mp.nstr(sv_same, 3)))
print("DECISIVE: T0, the frame is unchanged by T, S, mirror and swap, by inverting the points, by a unitary scramble and by scalar rescalings: %s" % ok["T0"])
print("DECISIVE: C02, levels 2, 3, 4, 6, 7 are each invariant and pairwise separated from level 5 (0.16686 at N = 3, 0.056902 at N = 7): %s; C03, D^2 R (the Serre chain's; the printed closed form is twice it) and E_4 R + 3 D^2 R are invariant and separated by 0.096202 and 0.53784, the constant (1, 2, 3) leaves the class: %s"
      % (ok["C02"], ok["C03"]))
print("DECISIVE: C04, W+ is invariant like W- and separated by 0.06007 and 0.095633: %s; C07, rho_gen has order 48 and commutant dimension 1, H = I + u u^H/|u|^2 for R and DR is covariant and invariant with shifts 0.093586 and 0.039558, diag(1, 2, 5) leaves: %s; C08, k_2 = 2 and the decoupled average are invariant with the SV ratios unchanged and overlap shifts 0.46466 and 0.39013: %s"
      % (ok["C04"], ok["C07"], ok["C08"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every countermodel lies in its class and separates as stated" if good else "the checks do not reproduce: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
