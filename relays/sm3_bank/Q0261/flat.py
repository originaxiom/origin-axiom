"""r(K_0, I_3) from the card's formulas alone, at 50 digits: the ratios s_2/s_1, s_3/s_1 of A_a^(+1). J_3^(+1) is unitary
and K_0 a multiple of I_3, so only Psi^(+1) and the Szego factors enter. The singular values are the roots of the
characteristic polynomial of A^H A, with no eigenvalue routine and nothing shared with bs.py."""
import mpmath as mp


def flat_ratios(digits=50):
    with mp.workdps(digits + 15):
        tau, s = 2j * mp.sqrt(3), 1
        psi = lambda j, z: mp.fsum(mp.exp(3j * mp.pi * tau * (n + mp.mpf(j) / 3) ** 2 + 2j * mp.pi * (3 * n + j) * z)
                                   for n in range(-10, 11))
        J1 = lambda z: mp.fsum(2 * (-1) ** n * mp.exp(1j * mp.pi * tau * (n + mp.mpf(1) / 2) ** 2) * mp.sin((2 * n + 1) * mp.pi * z)
                               for n in range(22))
        J1p = mp.fsum(2 * (-1) ** n * mp.exp(1j * mp.pi * tau * (n + mp.mpf(1) / 2) ** 2) * (2 * n + 1) * mp.pi for n in range(22))
        S = lambda z, p: J1p * J1(z + p) / (2 * mp.pi * J1(z) * J1(p))
        z = [(s * k + (k + 1) * tau) / 6 for k in range(3)]
        p = (s + tau) / 6
        out = []
        for f in (lambda k: S(-z[k] - mp.mpf(s) / 12, p), lambda k: S(z[k] + mp.mpf(1) / 2, p), lambda k: S(z[k] + mp.mpf(s) / 6, p)):
            A = mp.matrix(3, 3)
            for j in range(3):
                for k in range(3):
                    A[j, k] = psi(j, z[k]) * f(k)
            G = A.H * A
            t1 = mp.re(G[0, 0] + G[1, 1] + G[2, 2])
            G2 = G * G
            t2 = mp.re(G2[0, 0] + G2[1, 1] + G2[2, 2])
            rt = sorted((mp.re(x) for x in mp.polyroots([1, -t1, (t1 ** 2 - t2) / 2, -mp.re(mp.det(G))], maxsteps=500, extraprec=400)),
                        reverse=True)
            out += [mp.sqrt(rt[1] / rt[0]), mp.sqrt(rt[2] / rt[0])]
        return [+x for x in out]
