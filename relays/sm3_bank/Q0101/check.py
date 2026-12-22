"""sm3 (fam1-v1-unset-06): banking computation for Q0101 (refiling Q0089), m004's cusp at tau_c = 2 i sqrt 3.
My own code from the card's definitions: Riley's holonomy over Z[w] (sympy); psi_j, theta_1 and the Szego kernel at 50
digits (mpmath); H_f = Y_f Y_f^dagger (the left-handed mass-squared matrix, whose eigenbasis carries the CKM); the
Reynolds average under W(M); 72 basis scramblings Y_u -> L_q Y_u R_u, Y_d -> L_q Y_d R_d, Y_e -> L_l Y_e R_e by
unitaries of my own (QR of fixed pseudo-random matrices at 50 digits). Plain run: DECISIVE lines, exit 0. --control
plants a wrong cusp modulus (tau_c = 2 i sqrt 2); its tau_c^2 is then not -12 and the run exits 1."""
import sys
from fractions import Fraction as Fr
from math import lcm

import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 50


def riley():
    w = sp.Symbol("w")
    red = lambda M: M.applyfunc(lambda e: sp.rem(sp.expand(e), w ** 2 + w + 1, w))
    a, b = sp.Matrix([[1, 1], [0, 1]]), sp.Matrix([[1, 0], [-w, 1]])
    A, B = a.inv(), b.inv()
    relation = red(a * B * A * b * a - b * a * B * A * b) == sp.zeros(2, 2)
    l = red(b * A * B * a * a * B * A * b)
    commute = red(a * l - l * a) == sp.zeros(2, 2)
    parabolic = l[0, 0] == -1 and l[1, 1] == -1 and l[1, 0] == 0
    tc = sp.expand(l[0, 1].subs(w, sp.Rational(-1, 2) + sp.sqrt(3) * sp.I / 2))
    tc = -tc                                      # l = -[[1, tau_c], [0, 1]]
    return relation, commute, parabolic, sp.expand(l[0, 1]), sp.nsimplify(tc), sp.expand(tc ** 2)


def main(control):
    relation, commute, parabolic, upper, tc_exact, tc_sq = riley()
    tau = mp.mpc(0, 2 * mp.sqrt(2)) if control else mp.mpc(0, 2 * mp.sqrt(3))
    tau_sq_ok = abs(tau ** 2 + 12) < mp.mpf(10) ** -40 and tc_sq == -12
    nome = lambda tt: mp.exp(1j * mp.pi * tt)
    th1 = lambda z: mp.jtheta(1, mp.pi * z, nome(tau))
    th1p = mp.pi * mp.jtheta(1, 0, nome(tau), 1)
    S = lambda z, p: th1p * th1(z + p) / (2 * mp.pi * th1(z) * th1(p))

    def psi(j, z):
        return mp.fsum(mp.exp(1j * mp.pi * (3 * tau) * (n + mp.mpf(j) / 3) ** 2 + 2j * mp.pi * (3 * n + j) * z)
                       for n in range(-10, 11))
    H = lambda Y: Y * Y.H
    # the wall: pure-imaginary points
    zim = [(k + 1) * tau / 6 for k in range(3)]
    Yuw, Ydw = mp.matrix(3, 3), mp.matrix(3, 3)
    for j in range(3):
        for k in range(3):
            Yuw[j, k] = psi(j, zim[k]) * S(-zim[k] + tau / 4, tau / 6)
            Ydw[j, k] = psi(j, zim[k]) * S(zim[k] + tau / 4, tau / 6)
    wall = abs(mp.det(-1j * (H(Yuw) * H(Ydw) - H(Ydw) * H(Yuw)))) < mp.mpf(10) ** -40
    orders = [lcm(Fr(k, 6).denominator, Fr(k + 1, 6).denominator) for k in range(3)]   # s = +-1 give the same

    def yukawas(s):
        z = [(s * k + (k + 1) * tau) / 6 for k in range(3)]
        p6 = (s + tau) / 6
        Psi = mp.matrix(3, 3)
        for j in range(3):
            for k in range(3):
                Psi[j, k] = psi(j, z[k])
        D = lambda f: mp.diag([f(x) for x in z])
        Du = D(lambda x: S(-x - mp.mpf(s) / 12, p6))
        Dd = D(lambda x: S(x + mp.mpf(1) / 2, p6))
        De = D(lambda x: S(x + mp.mpf(s) / 6, p6))
        om = mp.exp(2j * mp.pi * s / 3)
        JH = mp.diag([1, om, om ** 2]) * mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
        return Psi * Du, JH * Psi * Dd, JH * Psi * De

    def svs(Y):
        return sorted(mp.svd_c(Y, compute_uv=False))

    def jarlskog(Yu, Yd):
        _, Uu = mp.eighe(H(Yu))
        _, Ud = mp.eighe(H(Yd))                  # eigenvalues ascending
        V = Uu.H * Ud
        return mp.im(V[0, 1] * V[1, 2] * mp.conj(V[0, 2]) * mp.conj(V[1, 1]))

    def readout(Ys):
        sv = [svs(Y) for Y in Ys]
        ranks = [sum(1 for x in v if x > mp.mpf(10) ** -30 * v[-1]) for v in sv]
        return ranks, [v[0] / v[-1] for v in sv], jarlskog(Ys[0], Ys[1])

    Yp, Ym = yukawas(1), yukawas(-1)
    ranks, rat, Jp = readout(Yp)
    _, rat_m, Jm = readout(Ym)
    split = abs(rat[2] - rat[1]) / rat[1]
    torsor = abs(Jp + Jm) < mp.mpf(10) ** -40
    W = mp.matrix([[0, 1, 0], [0, 0, -1], [-1, 0, 0]])
    W3 = W * W * W == mp.eye(3)
    churn = []
    for Y in Yp:
        Hf = H(Y)
        Hb = (Hf + W * Hf * W.H + W * W * Hf * (W * W).H) / 3
        ev = sorted(mp.re(e) for e in mp.eighe(Hb)[0])
        churn.append(mp.sqrt(ev[0] / ev[-1]))
    rng = np.random.default_rng(20261222)

    def unitary():
        X = rng.standard_normal((3, 3)) + 1j * rng.standard_normal((3, 3))
        Q, R = mp.qr(mp.matrix([[mp.mpc(complex(x)) for x in row] for row in X]))
        return Q * mp.diag([R[i, i] / abs(R[i, i]) for i in range(3)])
    drift = mp.mpf(0)
    for _ in range(72):
        Lq, Ru, Rd, Ll, Re = (unitary() for _ in range(5))
        r2, rat2, J2 = readout([Lq * Yp[0] * Ru, Lq * Yp[1] * Rd, Ll * Yp[2] * Re])
        drift = max([drift, abs(J2 - Jp)] + [abs(x - y) for x, y in zip(rat2, rat)])
    haar = drift < mp.mpf(10) ** -12
    f = lambda x: mp.nstr(x, 5)
    print("DECISIVE: Riley's relation holds %s; l = b a^-1 b^-1 a^2 b^-1 a^-1 b has upper-right %s, commutes with a %s, "
          "parabolic %s; tau_c = %s, tau_c^2 = %s; the run's tau_c^2 = -12 %s"
          % (relation, upper, commute, parabolic, tc_exact, tc_sq, tau_sq_ok))
    print("DECISIVE: pure-imaginary wall |det(-i[H_u, H_d])| < 1e-40 %s; torsion orders %s; ranks %s; s3/s1 (u, d, e) "
          "[%s, %s, %s], each < 1e-3 %s; lepton-down split %s (> 0.035 %s)"
          % (wall, orders, ranks, f(rat[0]), f(rat[1]), f(rat[2]), all(x < mp.mpf(10) ** -3 for x in rat), f(split),
             split > mp.mpf("0.035")))
    print("DECISIVE: |J(+1)| = %s, |J(+1) + J(-1)| < 1e-40 %s; s = -1 gives the same s3/s1 %s; 72 scramblings drift "
          "< 1e-12 %s; W(M)^3 = I %s; Reynolds-averaged s3/s1 [%s, %s, %s], each > 30 times the unaveraged %s"
          % (f(abs(Jp)), torsor, all(abs(x - y) < mp.mpf(10) ** -40 for x, y in zip(rat, rat_m)), haar, W3,
             f(churn[0]), f(churn[1]), f(churn[2]), all(c > 30 * r for c, r in zip(churn, rat))))
    ok = (relation and commute and parabolic and tau_sq_ok and wall and orders == [6, 6, 6] and ranks == [3, 3, 3]
          and all(x < mp.mpf(10) ** -3 for x in rat) and split > mp.mpf("0.035") and torsor and haar
          and all(c > 30 * r for c, r in zip(churn, rat)))
    print("DECISIVE: every statement of the card agrees: %s" % ok)
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((1 if not ok else 0) if control else 0)
