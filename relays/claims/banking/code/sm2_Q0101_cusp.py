#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0101, recomputed from the card's own definitions. Standard library, sympy and mpmath.

    python3 relays/claims/banking/code/sm2_Q0101_cusp.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0101_cusp.py --control  # s3/s1 read off the Reynolds-averaged bar(H) (Frame C's deck kept): the < 10^-3 claim fails, exit 1

  * Exact, over Q(w) with w^2 + w + 1 = 0 (sympy):
    - Riley's relation;
    - the longitude l = b a^-1 b^-1 a^2 b^-1 a^-1 b = [[-1, -2 - 4w], [0, -1]] and [a, l] = I;
    - tau_c = 2 + 4w with tau_c^2 = -12;
    - the torsion orders of z_k = (s k + (k + 1) tau_c)/6, each the lcm of its two denominators.
  * Numeric, at 50 digits (mpmath):
    - theta_1(z|tau) = jtheta(1, pi z, e^(i pi tau)), and S(z; p) as on the card. An overall constant in S scales each
      Y_f and moves neither a singular-value ratio nor J;
    - psi_j summed over n = -10..10;
    - Y_u, Y_d, Y_e for s = +1 and -1, with ranks and s3/s1 from their singular values;
    - H_f = Y_f Y_f^dagger (left-handed), and J = Im(V_12 V_23 V_13^* V_22^*) with V = U_u^dagger U_d in ascending
      eigenbases;
    - the imaginary-axis wall's det(-i[H_u, H_d]);
    - 72 seeded Haar U(3)^5 scramblings, Y_u -> A Y_u B_u, Y_d -> A Y_d B_d, Y_e -> C Y_e B_e;
    - the Reynolds average of H_f under W(M), with s3/s1 = sqrt(lambda_min/lambda_max) of bar(H)_f, the same reading
      as s3/s1 of Y_f.
    The other reading (H = Y^dagger Y) gives J ~ 1.4e-9 and churn ~ 0.98, so the card's numbers are the left-handed
    reading; this is printed.
"""
import sys, random
import sympy as sp
import mpmath as mp

CONTROL = "--control" in sys.argv
mp.mp.dps = 50
ok = {}
w = sp.Symbol("w")
def red(M): return M.applyfunc(lambda e: sp.rem(sp.expand(e), w ** 2 + w + 1, w))
a = sp.Matrix([[1, 1], [0, 1]]); b = sp.Matrix([[1, 0], [-w, 1]])
ai, bi = red(a.inv()), red(b.inv())
l = red(b * ai * bi * a * a * bi * ai * b)
tc = 2 + 4 * w
ok["Riley"] = (red(a * bi * ai * b * a - b * a * bi * ai * b) == sp.zeros(2, 2) and l == sp.Matrix([[-1, -2 - 4 * w], [0, -1]])
               and red(a * l * ai * red(l.inv())) == sp.eye(2) and sp.rem(sp.expand(tc ** 2), w ** 2 + w + 1, w) == -12
               and sp.simplify(tc.subs(w, sp.Rational(-1, 2) + sp.I * sp.sqrt(3) / 2) - 2 * sp.I * sp.sqrt(3)) == 0)
orders = [[sp.ilcm(sp.Rational(s * k, 6).q, sp.Rational(k + 1, 6).q) for k in range(3)] for s in (1, -1)]
ok["torsion"] = orders == [[6, 6, 6], [6, 6, 6]]
tau = 2j * mp.sqrt(3); q = mp.exp(1j * mp.pi * tau)
th = lambda z: mp.jtheta(1, mp.pi * z, q)
thp0 = mp.pi * mp.jtheta(1, 0, q, 1)
S = lambda z, p: thp0 * th(z + p) / (2 * mp.pi * th(z) * th(p))
psi = lambda j, z: mp.fsum(mp.exp(1j * mp.pi * 3 * tau * (n + mp.mpf(j) / 3) ** 2 + 2j * mp.pi * (3 * n + j) * z) for n in range(-10, 11))
def mats(s):
    p = (s + tau) / 6; z = [(s * k + (k + 1) * tau) / 6 for k in range(3)]
    Psi = mp.matrix([[psi(j, z[k]) for k in range(3)] for j in range(3)])
    Du = mp.diag([S(-z[k] - mp.mpf(s) / 12, p) for k in range(3)])
    Dd = mp.diag([S(z[k] + mp.mpf(1) / 2, p) for k in range(3)])
    De = mp.diag([S(z[k] + mp.mpf(s) / 6, p) for k in range(3)])
    e = mp.exp(2j * mp.pi * s / 3)
    JH = mp.diag([1, e, e ** 2]) * mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    return [Psi * Du, JH * Psi * Dd, JH * Psi * De]
W = mp.matrix([[0, 1, 0], [0, 0, -1], [-1, 0, 0]])
def H(Y, left=True): return Y * Y.H if left else Y.H * Y
def reyn(Hf): return (Hf + W * Hf * W.H + W * W * Hf * (W * W).H) / 3
def ratio_H(Hm):
    ev = sorted(abs(x) for x in mp.eighe(Hm)[0]); return mp.sqrt(ev[0] / ev[2])
def ratios(Ys):
    out = []
    for Y in Ys:
        out.append(ratio_H(reyn(H(Y))) if CONTROL else ratio_H(H(Y)))
    return out
def rank(Y):
    sv = mp.svd_c(Y, compute_uv=False); return sum(1 for x in sv if x > mp.mpf(10) ** -30 * max(sv))
def J(Yu, Yd, left=True):
    Eu, Uu = mp.eighe(H(Yu, left)); Ed, Ud = mp.eighe(H(Yd, left))
    iu = sorted(range(3), key=lambda i: mp.re(Eu[i])); idd = sorted(range(3), key=lambda i: mp.re(Ed[i]))
    Uu = mp.matrix([[Uu[r, c] for c in iu] for r in range(3)]); Ud = mp.matrix([[Ud[r, c] for c in idd] for r in range(3)])
    V = Uu.H * Ud
    return mp.im(V[0, 1] * V[1, 2] * mp.conj(V[0, 2]) * mp.conj(V[1, 1]))
Yp, Ym = mats(1), mats(-1)
rp, rm = ratios(Yp), ratios(Ym)
ranks = [rank(Y) for Y in Yp] + [rank(Y) for Y in Ym]
split = abs(rp[2] - rp[1]) / rp[1]
Jp, Jm = J(Yp[0], Yp[1]), J(Ym[0], Ym[1])
Jr = J(Yp[0], Yp[1], left=False)
zi = [(k + 1) * tau / 6 for k in range(3)]
Yuw = mp.matrix([[psi(j, zi[k]) * S(-zi[k] + tau / 4, tau / 6) for k in range(3)] for j in range(3)])
Ydw = mp.matrix([[psi(j, zi[k]) * S(zi[k] + tau / 4, tau / 6) for k in range(3)] for j in range(3)])
Hu, Hd = H(Yuw), H(Ydw)
wall = abs(mp.det(-1j * (Hu * Hd - Hd * Hu)))
ok["ranks"] = ranks == [3] * 6
ok["s3/s1"] = all(x < mp.mpf(10) ** -3 for x in rp + rm) and [round(float(x), 7) for x in rp] == [0.0002611, 0.0004804, 0.0004991]
ok["split"] = split > 0.035 and round(float(split), 6) == 0.039049
ok["J"] = round(float(abs(Jp)), 8) == 0.00019191 and abs(Jp + Jm) < mp.mpf(10) ** -40
ok["wall"] = wall < mp.mpf(10) ** -40
rng = random.Random(20261222)
def haar():
    Z = mp.matrix([[mp.mpc(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(3)] for _ in range(3)])
    Q, R = mp.qr(Z)
    for c in range(3):
        ph = R[c, c] / abs(R[c, c])
        for r in range(3): Q[r, c] *= ph
    return Q
drift = mp.mpf(0)
for t in range(72):
    A, C, Bu, Bd, Be = (haar() for _ in range(5))
    Ys = [A * Yp[0] * Bu, A * Yp[1] * Bd, C * Yp[2] * Be]
    rs = [ratio_H(H(Y)) for Y in Ys]
    drift = max(drift, max(abs(x - y) for x, y in zip(rs, [ratio_H(H(Y)) for Y in Yp])), abs(abs(J(Ys[0], Ys[1])) - abs(Jp)))
ok["Haar"] = drift < mp.mpf(10) ** -12
churn = [ratio_H(reyn(H(Y))) for Y in Yp]
Wb = all(mp.mnorm(W * reyn(H(Y)) * W.H - reyn(H(Y)), 1) < mp.mpf(10) ** -40 * mp.mnorm(H(Y), 1) for Y in Yp)
ok["churn"] = Wb and [round(float(x), 5) for x in churn] == [0.01462, 0.01539, 0.01538] and all(c > 30 * r for c, r in zip(churn, rp))
print("Riley relation, l = [[-1, -2 - 4w], [0, -1]], [a, l] = I, tau_c = 2 + 4w = 2 i sqrt(3), tau_c^2 = -12: %s; torsion orders %s" % (ok["Riley"], orders))
print("ranks %s; s3/s1 (s = +1) %s, (s = -1) %s; split %s; |J(+1)| %s, |J(+1) + J(-1)| < 1e-40: %s; wall |det| < 1e-40: %s; Haar drift < 1e-12 over 72: %s"
      % (ranks, [mp.nstr(x, 4) for x in rp], [mp.nstr(x, 4) for x in rm], mp.nstr(split, 5), mp.nstr(abs(Jp), 5), abs(Jp + Jm) < mp.mpf(10) ** -40, ok["wall"], ok["Haar"]))
print("Reynolds churn s3/s1 %s, W-invariant: %s; with H = Y^dagger Y instead, |J| would be %s" % ([mp.nstr(x, 4) for x in churn], Wb, mp.nstr(abs(Jr), 2)))
print("DECISIVE: Riley's m004 holonomy has longitude [[-1, -2 - 4w], [0, -1]] commuting with the meridian, tau_c = 2 i sqrt(3) with tau_c^2 = -12,"
      " and the six points z_k^(s) have order 6: %s" % (ok["Riley"] and ok["torsion"]))
print("DECISIVE: on the card's definitions (H = Y Y^dagger), ranks [3, 3, 3], s3/s1 = [0.0002611, 0.0004804, 0.0004991] < 1e-3 for both s, split 0.039049,"
      " |J| = 0.00019191 with J(+1) + J(-1) = 0, the wall determinant zero and the 72 scramblings invariant: %s"
      % all(ok[k] for k in ("ranks", "s3/s1", "split", "J", "wall", "Haar")))
print("DECISIVE: the order-3 W(M) Reynolds average raises s3/s1 to [0.01462, 0.01539, 0.01538], over 30 times: %s" % ok["churn"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
