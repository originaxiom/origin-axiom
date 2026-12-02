"""card Q0126's Weil-lattice Gram pair and Jarlskog invariant (sm3)"""
import mpmath as mp

FORMS = {"L15": (lambda x, y: x * x + x * y + 4 * y * y, (8, -1)), "L15p": (lambda x, y: 2 * x * x + x * y + 2 * y * y, (4, -1))}


def theta(form, r, tau, R=22):
    Q, (g1, g2) = FORMS[form]
    sx, sy = mp.mpf(r * g1) / 15, mp.mpf(r * g2) / 15
    return mp.fsum(mp.exp(2j * mp.pi * tau * Q(x + sx, y + sy)) for x in range(-R, R + 1) for y in range(-R, R + 1))


def gram(form, tau):
    th = {r: theta(form, r, tau) for r in range(15)}
    M = mp.matrix([[th[(10 * a3 + 6 * a5) % 15] for a5 in range(5)] for a3 in range(3)])
    return M * M.H


def dch():
    T = mp.matrix([[1 if r == (c + 1) % 3 else 0 for c in range(3)] for r in range(3)])
    return (1j / mp.sqrt(3)) * (T - T.T)


def herm_exp(H, s):
    E, Q = mp.eighe(H)
    return Q * mp.diag([mp.exp(s * e) for e in E]) * Q.H


def J(Hu, Hd):
    eu = sorted(mp.re(x) for x in mp.eighe(Hu)[0])
    ed = sorted(mp.re(x) for x in mp.eighe(Hd)[0])
    du = (eu[1] - eu[0]) * (eu[2] - eu[0]) * (eu[2] - eu[1])
    dd = (ed[1] - ed[0]) * (ed[2] - ed[0]) * (ed[2] - ed[1])
    return -mp.im(mp.det(Hu * Hd - Hd * Hu)) / (2 * du * dd)


def bridges(tau, kappa):
    H15, H15p = gram("L15", tau), gram("L15p", tau)
    D = dch()
    K = mp.eye(3) + kappa * D
    U = herm_exp(D, 1j * kappa)
    return (K * H15 * K, H15p), (U * H15 * U.H, H15p)
