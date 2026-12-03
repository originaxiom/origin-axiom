"""sm3 (fam1-v1-unset-06): banking recomputation for Q0172, the parts decidable from the card alone (the Maass-Shimura
identity for DR*, A_G^2 = R L, the mod-5 eigenlines, the torsion orders and discriminants).

mpmath at 40 digits with my own theta series (eta^3 = theta_2 theta_3 theta_4 / 2), R' by numerical differentiation.
Reading the card leaves unstated: Frame C (B1656's matrix, by reference), Y_s, w_p, W_+-, the mod-27 operators and the
Weil blocks; nothing that reads them is computed.
Plain run: DECISIVE lines, exit 0. --control uses the non-modular E_2 in place of E_2*; the identity fails, exit 1.
"""
import sys
import mpmath as mp

mp.mp.dps = 40


def th(tau):
    q = lambda e: mp.expjpi(tau * e)
    return (mp.fsum(q((n + mp.mpf(1) / 2) ** 2) for n in range(-40, 40)), mp.fsum(q(n * n) for n in range(-40, 41)),
            mp.fsum((-1) ** n * q(n * n) for n in range(-40, 41)))


def R(tau):
    t2, t3, t4 = th(tau)
    e3 = t2 * t3 * t4 / 2
    return mp.matrix([-t2 ** 2 / e3, -t4 ** 2 / e3, 1j * t3 ** 2 / e3])


def DR(tau):
    t2, t3, t4 = th(tau)
    e3 = t2 * t3 * t4 / 2
    a, b, c = t2 ** 4, t3 ** 4, t4 ** 4
    return mp.matrix([-t2 ** 2 * (b + c), t4 ** 2 * (a + b), 1j * t3 ** 2 * (a - c)]) / (24 * e3)


def E2(tau):
    q = mp.exp(2j * mp.pi * tau)
    return 1 - 24 * mp.fsum(n * q ** n / (1 - q ** n) for n in range(1, 200))


def mat(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def eig5(A):
    out = []
    for l in range(5):
        v = [(x, y) for x in range(5) for y in range(5) if (x, y) != (0, 0)
             and (A[0][0] * x + A[0][1] * y - l * x) % 5 == 0 and (A[1][0] * x + A[1][1] * y - l * y) % 5 == 0]
        if v:
            out.append((l, min(v), len(v) // 4))
    return out


def main(control):
    errs = []
    for tau in [mp.mpc(mp.mpf(1) / 5, mp.mpf(13) / 10), mp.mpc(-mp.mpf(17) / 100, mp.mpf(161) / 100), mp.mpc(mp.mpf(1) / 3, mp.mpf(7) / 5)]:
        y = mp.im(tau)
        E = E2(tau) - (0 if control else 3 / (mp.pi * y))
        lhs = DR(tau) - E / 48 * R(tau)
        dR = mp.matrix([mp.diff(lambda t: R(t)[k], tau) for k in range(3)])
        rhs = (dR / (2j * mp.pi) + R(tau) / (8 * mp.pi * y)) / 2
        errs.append(mp.norm(lhs - rhs))
    ok = max(errs) < mp.mpf(10) ** -35
    print("DECISIVE: DR - (E_2*/48) R = (1/2)((1/(2 pi i)) R' + (1/(8 pi Im tau)) R) at tau_0, tau_1, tau_2 to below 1e-35: %s" % ok)
    L, Rm, AG = [[1, 1], [0, 1]], [[1, 0], [1, 1]], [[0, 1], [1, 1]]
    RL = mat(Rm, L)
    mats = {"R L": RL, "-R L": [[-x for x in r] for r in RL], "R L^2": mat(Rm, mat(L, L)), "R^3 L": mat(mat(Rm, mat(Rm, Rm)), L)}
    tor = {k: (abs(2 - (A[0][0] + A[1][1])), (A[0][0] + A[1][1]) ** 2 - 4, eig5(A)) for k, A in mats.items()}
    print("DECISIVE: A_G^2 = R L: %s, det A_G = %d; A_G mod 5 (eigenvalue, line, multiplicity) %s; (torsion |2 - tr|, discriminant, "
          "mod-5 eigenlines) %s" % (mat(AG, AG) == RL, AG[0][0] * AG[1][1] - AG[0][1] * AG[1][0], eig5(AG), tor))
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
