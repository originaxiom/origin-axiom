#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0192, frame C's joint covariance under T, S and the act, recomputed by my own mpmath evaluator.
Standard library and mpmath.

    python3 relays/claims/banking/code/sm2_Q0192_covariance.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0192_covariance.py --control  # the point left unmoved at the image (v in place of v g^-1): the invariants move, exit 1

Frame C is main's code at 223abc58d: B1945's determinant_law.parts(...)[2]["S"] on B1940's frame_mp, and B1945's
cusp_mixing.U_of (columns ascending). I wrote it again here from main's files (nothing imported, nothing read at run time):
  - the triplet direction S = c . (QI, QJ, QK) with c = D_{-1/2} R = q dR/dq + E2 R/24, R = (-th2^2, -th4^2, i th3^2)/(th2 th3 th4)
    (the_exponents' B[1]), from theta series and E2;
  - per sector (up (Q, u), down (Q, d), lepton (L, e), the charges SIXY = Q 1, u -4, d 2, L -3, e 6):
    - the twists x = (ql a, 2 ql b), y = (qr a, 2 qr b) and the characteristics cs, ds;
    - per unit, the residue R_s = kap_s thc(cs) thc(ds)/(2 pi eta^3) and a0 = 2 pi i alpha + th1'(z)/th1(z);
    - B1919's closed form F_u, c_s = F_u + pi log y - 2 pi (gamma + log pi) - pi |a0|^2 e^(-2L), and u_s = sqrt(2 pi L + c_s) R_s
      where positive;
    - M = sum u_s Edual_s, and Y_ab = <C_a^T eps S C_b, M>.
  - The invariants are s1/s3, s2/s3 per sector (descending singular values) and |V| for V = U_up^H U_down.
My values were checked, outside this script, against main's own parts() at 223abc58d. They agree to 20 digits at Im tau = 2
and to 3e-17 relative at Im tau = 1.2, where main works at 32 digits. The pinned reference rows below are main's.
The base end L is main's canonical end (B1927's canon at the three moduli, |Re tau| < 1/2 so no reduction), computed
outside the script and pinned. At the image the end is L + log|c tau + d| (B1927's covariance law), as the card supplies.

Points:
  - the act's orbit of (4/15, 1/30) (under v -> v M^-1, mod 1);
  - the four order-5 points (a, 2a)/5 on the act's eigenline mod 5;
  - all 24 points of exact order 6 (the card names four without saying which).
At the image the point is (a, b) g^-1 exactly, not reduced mod 1.
Plants, on the first six points at each modulus:
  - the point unmoved (v at g tau);
  - the end unshifted (L at g tau), for S and the act; for T the shift is log 1 = 0, so only the point plant applies there.
"""
import sys, math
from fractions import Fraction as Fr
import mpmath as mp

CONTROL = "--control" in sys.argv
mp.mp.dps = 50
I = mp.mpc(0, 1); H = Fr(1, 2)
QI = mp.matrix([[I, 0], [0, -I]]); QJ = mp.matrix([[0, 1], [-1, 0]]); QK = QI * QJ; EPS = QJ
UN = {"1": mp.eye(2), "i": QI, "j": QJ, "k": QK}; UNITS = ["1", "i", "j", "k"]; BLOCKS = [QJ, QI, QK]
def tr_(A): return A[0, 0] + A[1, 1]
Gm = mp.matrix(4, 4)
for a_, t_ in enumerate(UNITS):
    for b_, s_ in enumerate(UNITS):
        E = EPS * UN[t_]; Gm[a_, b_] = sum(E[m, n] * UN[s_][m, n] for m in range(2) for n in range(2))
Gi = Gm ** -1
ED = {UNITS[a_]: sum((Gi[b_, a_] * UN[UNITS[b_]] for b_ in range(4)), mp.zeros(2, 2)) for a_ in range(4)}
SIXY = {"Q": 1, "u": -4, "d": 2, "L": -3, "e": 6}
SECT = {"up": ("Q", "u"), "down": ("Q", "d"), "lep": ("L", "e")}
f2m = lambda q: mp.mpf(q.numerator) / q.denominator
NT = 60
def thc(a, b, T):
    a = f2m(a); b = f2m(b)
    return mp.fsum(mp.exp(I * mp.pi * T * (n + a) ** 2 + 2 * I * mp.pi * (n + a) * b) for n in range(-NT, NT + 1))
def th1(z, t, der=0):
    return -I * mp.fsum((-1) ** (k % 2) * (I * mp.pi * (2 * k + 1)) ** der * mp.exp(I * mp.pi * t * (k + mp.mpf(1) / 2) ** 2 + I * mp.pi * (2 * k + 1) * z) for k in range(-NT, NT))
def eta(t):
    q = mp.exp(2 * I * mp.pi * t)
    return mp.exp(I * mp.pi * t / 12) * mp.fsum((-1) ** (n % 2) * q ** (n * (3 * n - 1) // 2) for n in range(-40, 41))
def thetas(t, der=0):
    f = lambda n, h: (h ** 2 / 2) ** der * mp.exp(I * mp.pi * t * h ** 2)   # q d/dq of exp(i pi t h^2) = (h^2/2) exp
    t2 = mp.fsum(f(n, n + mp.mpf(1) / 2) for n in range(-NT, NT))
    t3 = mp.fsum(f(n, mp.mpf(n)) for n in range(-NT, NT + 1))
    t4 = mp.fsum((-1) ** (n % 2) * f(n, mp.mpf(n)) for n in range(-NT, NT + 1))
    return t2, t3, t4
def E2(t):
    q = mp.exp(2 * I * mp.pi * t)
    return 1 - 24 * mp.fsum(n * q ** n / (1 - q ** n) for n in range(1, 400))
def DR(t):
    (t2, t3, t4), (d2, d3, d4) = thetas(t), thetas(t, 1)
    p = t2 * t3 * t4; dp = d2 * t3 * t4 + t2 * d3 * t4 + t2 * t3 * d4
    num = [-t2 ** 2, -t4 ** 2, I * t3 ** 2]; dnum = [-2 * t2 * d2, -2 * t4 * d4, 2 * I * t3 * d3]
    e2 = E2(t)
    return [(dnum[j] * p - num[j] * dp) / p ** 2 + e2 * num[j] / p / 24 for j in range(3)]
def F_u(u1, u2, t, y):
    a = u1 % 1; b = u2 % 1; x = mp.re(t)
    if a != 0:
        first = -mp.pi * (2 * mp.log(2) + mp.log(y) + mp.digamma(f2m(a)) + mp.digamma(1 - f2m(a))); zr = 0
    else:
        first = mp.pi * (2 * mp.euler - 2 * mp.log(2) - mp.log(y))
        zr = y * mp.pi ** 2 / mp.sin(mp.pi * f2m(b)) ** 2
    K = int(mp.mp.dps * 2.31 / (2 * mp.pi * y)) + 4; tot = 0
    for k in range(-K, K + 1):
        m = f2m(a) + k
        if m == 0: continue
        w = mp.exp(-2 * mp.pi * abs(m) * y + 2j * mp.pi * (m * x + f2m(u2)))
        tot += (2 * mp.pi / abs(m)) * mp.re(w / (1 - w))
    return first + zr + tot
def is_zero(c): return (c[0] - H) % 1 == 0 and (c[1] - H) % 1 == 0
_cache = {}
def Sdir(t):
    key = (str(t.real), str(t.imag))
    if key not in _cache:
        c = DR(t); _cache[key] = c[0] * QI + c[1] * QJ + c[2] * QK
    return _cache[key]
def Y(t, a, b, sec, L):
    y = mp.im(t); L = mp.mpf(L)
    t1p = 2 * mp.pi * eta(t) ** 3; S = Sdir(t)
    ql, qr = SIXY[SECT[sec][0]], SIXY[SECT[sec][1]]
    x = (ql * a, 2 * ql * b); yy = (qr * a, 2 * qr * b)
    ap, am = x[0] + yy[0], x[0] - yy[0]; bp, bm = (x[1] + yy[1]) / 2, (x[1] - yy[1]) / 2
    e = mp.exp(-2 * I * mp.pi * f2m(x[0])); kap = {"1": -I * e, "i": mp.mpf(-1), "j": -e, "k": I}
    cs = {"1": (ap + H, bp + H), "i": (ap + H, bp), "j": (ap, bp + H), "k": (ap, bp)}
    ds = {"1": (am + H, bm + H), "i": (am + H, bm), "j": (am, bm + H), "k": (am, bm)}
    Mw = mp.zeros(2, 2)
    for s in UNITS:
        if is_zero(cs[s]) or is_zero(ds[s]): continue
        R = kap[s] * thc(cs[s][0], cs[s][1], t) * thc(ds[s][0], ds[s][1], t) / t1p
        al, be = cs[s][0] - H, cs[s][1] - H; z = f2m(al) * t + f2m(be)
        a0 = 2 * I * mp.pi * f2m(al) + th1(z, t, 1) / th1(z, t)
        c = F_u(al, be, t, y) + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi)) - mp.pi * abs(a0) ** 2 * mp.exp(-2 * L)
        arg = 2 * mp.pi * L + c
        if arg > 0: Mw += mp.sqrt(arg) * R * ED[s]
    return mp.matrix([[sum(((Ca.T * EPS * S * Cb)[m, n] * Mw[m, n] for m in range(2) for n in range(2)), mp.mpc(0)) for Cb in BLOCKS] for Ca in BLOCKS])
def Uasc(Ym):
    U, Sv, V = mp.svd_c(Ym); o = sorted(range(3), key=lambda i: -Sv[i])
    return [Sv[i] for i in o], mp.matrix([[U[r, o[2 - c]] for c in range(3)] for r in range(3)])
def invariants(t, a, b, L):
    out = []; Us = {}
    for sec in ("up", "down", "lep"):
        sv, U = Uasc(Y(t, a, b, sec, L)); Us[sec] = U
        out += [sv[0] / sv[2], sv[1] / sv[2]] if sv[2] != 0 else [mp.inf, mp.inf]
    V = Us["up"].H * Us["down"]
    return out + [abs(V[r, c]) for r in range(3) for c in range(3)]
# ---------------------------------------------------------------- main's parts() at 223abc58d, pinned (descending singular values of Y["S"])
REF = [(("-0.2", "2.0"), 2.4404164470745435, (Fr(1, 5), Fr(2, 5)), "up", ("1.394662073087029954", "0.12006390103785633788", "0.016327138397155809355")),
       (("-0.2", "2.0"), 2.4404164470745435, (Fr(1, 5), Fr(2, 5)), "lep", ("1.0597021312860308839", "0.095719999975675747438", "0.04014966918913158696")),
       (("-0.2", "2.0"), 2.4404164470745435, (Fr(4, 15), Fr(1, 30)), "up", ("1.2487320047171126952", "0.068110451872157153102", "0.0039565507087326872901")),
       (("-0.2", "2.0"), 2.4404164470745435, (Fr(4, 15), Fr(1, 30)), "lep", ("1.118782154479806746", "0.079750195268976266246", "0.019288476798400998417")),
       (("0.13", "1.2"), 2.6338741535716963, (Fr(1, 5), Fr(2, 5)), "up", ("0.7409620694790711778", "0.20101208789481305318", "0.050316027351253633457"))]
TE = (("0.13", "1.2"), "-0.1304242064421036563820583", "-0.01483593015312207415798427")   # the_exponents' ev(B[1][0]) at 0.13 + 1.2i
ok = {}
worst_ref = max(abs(s - mp.mpf(r)) / mp.mpf(r) for (tx, ty), L, (a, b), sec, row in REF for s, r in zip(Uasc(Y(mp.mpc(tx, ty), a, b, sec, L))[0], row))
c0 = DR(mp.mpc(*TE[0]))[0]
ok["main's frame"] = worst_ref < 1e-15 and abs(c0 - mp.mpc(TE[1], TE[2])) < mp.mpf(10) ** -24
# ---------------------------------------------------------------- the cases
MODULI = [(mp.mpc("0.13", "1.2"), 2.6338741535716963), (mp.mpc("0.31", "1.5"), 2.539417467755581), (mp.mpc("-0.2", "2.0"), 2.4404164470745435)]
G = {"T": ((1, 1), (0, 1)), "S": ((0, -1), (1, 0)), "M": ((2, 1), (1, 1))}
def inv2(g): (a, b), (c, d) = g; return ((d, -b), (-c, a))          # determinant 1
def rmul(v, g): return (v[0] * g[0][0] + v[1] * g[1][0], v[0] * g[0][1] + v[1] * g[1][1])
def mob(g, t): (a, b), (c, d) = g; return (a * t + b) / (c * t + d)
orbit = [(Fr(4, 15), Fr(1, 30))]
while True:
    v = rmul(orbit[-1], inv2(G["M"])); v = (v[0] % 1, v[1] % 1)
    if v == orbit[0]: break
    orbit.append(v)
line5 = [(Fr(a, 5), Fr(2 * a % 5, 5)) for a in range(1, 5)]
six = [(Fr(i, 6), Fr(j, 6)) for i in range(6) for j in range(6) if math.lcm(Fr(i, 6).denominator, Fr(j, 6).denominator) == 6]
POINTS = orbit + line5 + six
worst = {g: 0 for g in G}; plants = {}
for t, L in MODULI:
    for pi_, v in enumerate(POINTS):
        base = invariants(t, v[0], v[1], L)
        for gn, g in G.items():
            (a, b), (c, d) = g; t2 = mob(g, t); L2 = mp.mpf(L) + mp.log(abs(c * t + d))
            v2 = v if CONTROL else rmul(v, inv2(g))
            img = invariants(t2, v2[0], v2[1], L2)
            worst[gn] = max(worst[gn], max(abs(p - q) for p, q in zip(base, img)))
            if pi_ < 6:
                pl = [("point unmoved", v, L2)] + ([("end unshifted", rmul(v, inv2(g)), mp.mpf(L))] if gn != "T" else [])
                for nm, vv, LL in pl:
                    if nm == "point unmoved" and vv == rmul(v, inv2(g)): continue
                    d_ = max(abs(p - q) for p, q in zip(base, invariants(t2, vv[0], vv[1], LL)))
                    plants[(gn, nm)] = min(plants.get((gn, nm), mp.inf), d_)
ok["covariant"] = all(w < 1e-15 for w in worst.values())
ok["plants fail"] = all(d_ > 1e-6 for d_ in plants.values()) and len(plants) == 5
print("my frame C against main's parts() at 223abc58d: worst relative difference %.1e over %d pinned values; the direction against the_exponents' ev: %.1e"
      % (worst_ref, 3 * len(REF), abs(c0 - mp.mpc(TE[1], TE[2]))))
print("points: the act's orbit of (4/15, 1/30) has %d points, the order-5 line %s, %d points of exact order 6; %d points at each of 3 moduli"
      % (len(orbit), [(str(a), str(b)) for a, b in line5], len(six), len(POINTS)))
print("largest change of the 15 invariants (6 ratios, 9 |V_ij|) at (g tau, v g^-1, L + log|c tau + d|): %s"
      % ", ".join("%s %.1e" % (g, w) for g, w in worst.items()))
print("plants (least change over the first six points at each modulus): %s" % ", ".join("%s/%s %.2e" % (g, n, d_) for (g, n), d_ in sorted(plants.items())))
print("DECISIVE: my frame C reproduces main's parts() at 223abc58d (worst relative %.0e) and the triplet direction to 24 digits: %s" % (worst_ref, ok["main's frame"]))
print("DECISIVE: at 3 moduli and %d points, frame C's invariants at (g tau, v g^-1, L + log|c tau + d|) equal those at (tau, v, L) within 1e-15 for T, S and the act: %s"
      % (len(POINTS), ok["covariant"]))
print("DECISIVE: the plants (point unmoved; end unshifted) move the invariants by more than 1e-6: %s" % ok["plants fail"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
