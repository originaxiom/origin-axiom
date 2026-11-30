"""The instrument's checks of sm3's frame C against main's published numbers, made before it is used (K8):
  V1 the Higgs triplet's leading terms, B1945 section 2: S ~ (1/12) q^(-1/8) E12 - (i/3) q^(1/8) diag(1, -1)
     - (5/3) q^(3/8) E21, q = e^(2 pi i tau);
  V2 F_u at u = 0 is the standard Kronecker limit 2 pi (gamma - ln 2 - ln(sqrt(y) |eta|^2)), and F_u(g tau) = F_(u g)(tau);
  V3 B1945 section 1's rates of m2/m3 and m1/m3 (in |q|) at the order-5 points, reading S, x = 0.13, heights 24, 32, 40:
     a = +-1/5: up (1/10, 3/5), down (1/5, 11/20); a = +-2/5: up (3/10, 1/2), down (1/5, 11/20);
  V4 B1945 section 3b's mixing at height 30 on the pairing (S~ up, S down): |V13| = 1 at the 14 points with a = 0 or
     +-1/5, |V12| = |V23| = 1 at the 10 points with a = +-2/5."""
from fractions import Fraction as Fr
import mpmath as mp
import fc_mine as fc


def run():
    out = {}
    mp.mp.dps = 60
    t = mp.mpc("0.13", 8)
    S = fc.higgs(t)
    qq = mp.exp(2 * mp.pi * mp.mpc(0, 1) * t)
    e = max(abs(S[0, 1] * 12 * qq ** (mp.mpf(1) / 8) - 1), abs(S[0, 0] / (-(mp.mpc(0, 1) / 3) * qq ** (mp.mpf(1) / 8)) - 1),
            abs(S[1, 0] / (-(mp.mpf(5) / 3) * qq ** (mp.mpf(3) / 8)) - 1))
    out["V1"] = e < mp.mpf(10) ** -15
    mp.mp.dps = 50
    t = mp.mpc("0.21", "1.3")
    std = 2 * mp.pi * (mp.euler - mp.log(2) - mp.log(mp.sqrt(mp.im(t)) * abs(fc.eta(t)) ** 2))
    worst = abs(fc.F_u(mp.mpf(0), mp.mpf(0), t) - std)
    for u1, u2 in ((mp.mpf(3) / 10, -mp.mpf(3) / 20), (mp.mpf(0), mp.mpf(2) / 5)):
        for a, b, c, d in ((0, -1, 1, 0), (2, 1, 1, 1)):
            tg = (a * t + b) / (c * t + d)
            worst = max(worst, abs(fc.F_u(u1, u2, tg) - fc.F_u(u1 * a + u2 * c, u1 * b + u2 * d, t)))
    out["V2"] = worst < mp.mpf(10) ** -40
    want = {1: ((Fr(1, 10), Fr(3, 5)), (Fr(1, 5), Fr(11, 20))), 2: ((Fr(3, 10), Fr(1, 2)), (Fr(1, 5), Fr(11, 20)))}
    ok3 = True
    for (i, j) in ((1, 2), (2, 1), (4, 3), (2, 4)):
        vals = {}
        for y in (24, 32, 40):
            mp.mp.dps = 30 + 2 * y
            tt = mp.mpc("0.13", y)
            v = (mp.mpf(i) / 5, mp.mpf(j) / 5)
            Sh = fc.higgs(tt)
            for sec in ("up", "down"):
                s, _ = fc.svd_sorted(fc.coupling(tt, v, mp.mpf("2.66"), sec, "S", Sh))
                vals[(sec, y)] = (s[1] / s[2], s[0] / s[2])
        a = min(i, 5 - i)
        for n, sec in enumerate(("up", "down")):
            for k in (0, 1):
                r = -(mp.log(vals[(sec, 40)][k]) - mp.log(vals[(sec, 32)][k])) / (2 * mp.pi * 8)
                w = want[a][n][k]
                ok3 = ok3 and abs(r - mp.mpf(w.numerator) / w.denominator) < mp.mpf("1e-3")
    out["V3"] = ok3
    mp.mp.dps = 95
    tt = mp.mpc("0.13", 30)
    ok4 = True
    for i in range(5):
        for j in range(5):
            if i == 0 and j == 0:
                continue
            V = fc.invariants(tt, (mp.mpf(i) / 5, mp.mpf(j) / 5), mp.mpf("2.66"), ("S~", "S", "S"))["V"]
            a = min(i, 5 - i)
            if a in (0, 1):
                ok4 = ok4 and V[0][2] > mp.mpf("0.999")
            else:
                ok4 = ok4 and V[0][1] > mp.mpf("0.999") and V[1][2] > mp.mpf("0.999")
    out["V4"] = ok4
    return out
