#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0088. In E_8 scaled by 2: the matter and Higgs roots by U(1)_q, the Yukawa root triples before and after
+P_5, the shared family triplet and the hypercharge forcing; at tau = 0.25 + 1.35i the Dolbeault bound and the Fricke law of E_2^(2); the
Szego oddness and the C04 swap. mpmath and the standard library.

    python3 relays/claims/banking/code/sm2_Q0088_e8.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0088_e8.py --control  # -P_5 = +1 in place of +P_5 = +1: the 192 must fail
"""
import itertools, sys
import mpmath as mp
CONTROL = "--control" in sys.argv
ok = {}
D8 = [r for r in itertools.product((-2, 0, 2), repeat=8) if sum(1 for t in r if t) == 2]
SP = [r for r in itertools.product((1, -1), repeat=8) if r.count(-1) % 2 == 0]
roots = D8 + SP; rs = set(roots)
q = lambda r: r[5] + r[6] + r[7]
F = [r for r in roots if q(r) == -1]
charges = sorted({q(r) for r in roots})
active = [c for c in charges if any(tuple(-(a + b) for a, b in zip(ra, rb)) in rs and q(tuple(-(a + b) for a, b in zip(ra, rb))) == c for ra in F for rb in F)]
H = [r for r in roots if q(r) == 2]
def triples(Hset):
    return sum(1 for ra in F for rb in F if tuple(-(a + b) for a, b in zip(ra, rb)) in Hset)
t_all = triples(set(H))
keep = (lambda r: any(r[k] for k in range(3))) if CONTROL else (lambda r: r[0] == r[1] == r[2] == 0 and abs(r[3]) + abs(r[4]) == 2)
Hp = [r for r in H if keep(r)]
dbl = [r for r in H if r[0] == r[1] == r[2] == 0 and abs(r[3]) + abs(r[4]) == 2]
t_p = triples(set(Hp))
Y6 = lambda r: (2 * (r[0] + r[1] + r[2]) - 3 * (r[3] + r[4])) / 2
Hu = [r for r in dbl if Y6(r) == 3]; Hd = [r for r in dbl if Y6(r) == -3]
fam = lambda S: sorted({r[5:] for r in S})
shared = fam(Hu) == fam(Hd) == sorted([(2, 0, 0), (0, 2, 0), (0, 0, 2)])
# hypercharge forcing on the surviving triples: 6Y(r_H) + 6Y(r_a) + 6Y(r_b) = 0
pairs = sorted({(Y6(tuple(-(a + b) for a, b in zip(ra, rb))), tuple(sorted((Y6(ra), Y6(rb))))) for ra in F for rb in F
                if tuple(-(a + b) for a, b in zip(ra, rb)) in set(dbl)})
conserve = all(abs(h + a + b) < 1e-12 for h, (a, b) in pairs)
print("DECISIVE: |E_8| = %d; |F| = %d (q = -1), |H_all| = %d (q = +2), charges closing r_H + r_a + r_b = 0 with r_a, r_b in F: %s; Yukawa "
      "triples %d; under the filter %d Higgs roots (%d doublet, %d triplet) and %d triples" % (len(roots), len(F), len(H), active, t_all, len(Hp),
      len(dbl), len(H) - len(dbl), t_p))
print("DECISIVE: H_u (6Y = +3) %d roots, H_d (6Y = -3) %d roots, family weights shared %s; (6Y(H), sorted 6Y of the pair) over the "
      "surviving triples %s, each summing to 0: %s" % (len(Hu), len(Hd), shared, pairs, conserve))
ok["e8"] = len(roots) == 240 and len(F) == 48 and len(H) == 30 and active == [2] and t_all == 480 and len(dbl) == 12 \
           and len(H) - len(dbl) == 18 and t_p == 192 and shared and conserve and len(Hu) == len(Hd) == 6 \
           and {(3.0, (-4.0, 1.0)), (-3.0, (1.0, 2.0)), (-3.0, (-3.0, 6.0))} <= set(pairs) \
           and not any(p_[1] in ((-4.0, 1.0),) and p_[0] != 3.0 for p_ in pairs) and not any(p_[1] in ((1.0, 2.0), (-3.0, 6.0)) and p_[0] != -3.0 for p_ in pairs)
mp.mp.dps = 50
tau = mp.mpc("0.25", "1.35")
dmin = min(abs(m * tau - n) ** 2 for m in range(-6, 7) for n in range(-6, 7) if (m, n) != (0, 0))
def E2(t):
    qq = mp.exp(2j * mp.pi * t)
    return 1 - 24 * mp.nsum(lambda n: mp.mpf(sum(d for d in range(1, int(n) + 1) if int(n) % d == 0)) * qq ** n, [1, mp.inf])
E22 = lambda t: 2 * E2(2 * t) - E2(t)
fr = abs(E22(-1 / (2 * tau)) - (-2 * tau ** 2 * E22(tau)))
qn = mp.exp(1j * mp.pi * tau)
th1 = lambda z: mp.jtheta(1, mp.pi * z, qn)
S = lambda z, p: mp.pi * mp.jtheta(1, 0, qn, 1) * th1(z + p) / (2 * mp.pi * th1(z) * th1(p))
pts = [(mp.mpc("0.11", "0.07"), mp.mpc("0.23", "0.31")), (mp.mpc("-0.37", "0.42"), mp.mpc("0.19", "-0.28"))]
odd = max(abs(S(z, -p) + S(-z, p)) for z, p in pts)
zs = [mp.mpc("0.05", "0.1") + k * mp.mpf("0.29") for k in range(3)]; ws = [mp.mpc("-0.2", "0.33") + k * mp.mpf("0.17") * tau for k in range(3)]
p0 = mp.mpc("0.21", "0.13")
Y = lambda p, Z, W: mp.matrix([[S(Z[i] - W[j], p) for j in range(3)] for i in range(3)])
Yp, Ym = Y(p0, zs, ws), Y(-p0, zs, ws)
Yp2, Ym2 = Y(p0, [-x for x in zs], [-x for x in ws]), Y(-p0, [-x for x in zs], [-x for x in ws])
swap = max(mp.norm(Ym2 + Yp), mp.norm(Yp2 + Ym))
def ratios(Yu, Yd):
    s = lambda M: sorted(mp.svd_c(M, compute_uv=False))
    Hu, Hd = Yu * Yu.H, Yd * Yd.H
    return [s(Yu)[0] / s(Yu)[-1], s(Yd)[0] / s(Yd)[-1], mp.det(-1j * (Hu * Hd - Hd * Hu))]
r1, r2 = ratios(Ym, Yp), ratios(Ym2, Yp2)
# the swap exchanges the two roles: the pair of ratios is exchanged and det(-i [H_u, H_d]) changes sign
rat_ok = abs(r1[0] - r2[1]) < 1e-14 and abs(r1[1] - r2[0]) < 1e-14
det_ok = abs(r1[2] + r2[2]) < 1e-14
print("DECISIVE: tau = 0.25 + 1.35i: min |m tau - n|^2 = %s; |E_2^(2)(-1/(2 tau)) + 2 tau^2 E_2^(2)(tau)| = %s; Szego oddness %s; negating "
      "(z, w) sends (Y(-p), Y(p)) to (-Y(p), -Y(-p)) to %s; the ratios (r_u, r_d) = (%s, %s) become (%s, %s) (exchanged: %s) and "
      "det_CP = %s becomes %s (sign flipped: %s)" % (mp.nstr(dmin, 6), mp.nstr(fr, 3), mp.nstr(odd, 3), mp.nstr(swap, 3), mp.nstr(r1[0], 6),
      mp.nstr(r1[1], 6), mp.nstr(r2[0], 6), mp.nstr(r2[1], 6), rat_ok, mp.nstr(r1[2], 6), mp.nstr(r2[2], 6), det_ok))
ok["analytic"] = dmin > 0.5 and fr < mp.mpf(10) ** -40 and odd < mp.mpf(10) ** -44 and swap < 1e-14 and rat_ok and det_ok
print("NOT COMPUTED: the 12 Haar trials (the card does not place its U(3)^3); the points z_i, w_j and p_0 of the C04 swap are mine, since "
      "the card does not fix them")
print("RESULT: %s" % ", ".join("%s %s" % (k, "holds" if v else "fails") for k, v in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
