"""B2124, section 2. One sum for the chance and for the tones (agy had it first, M71 and M72 of 2026-12-26; this is main's own second computation): (G_s t)(x) = the sum over k from 1 of (x + k)^(-2 s) t(1/(x + k)), the sum of B2123, theorem 1. At s = 1 it gives 1/(1 + x) back, which is the rule for the next letter.
For which other s does it give something back, as it is or with the other sign? In books (Mayer 1991; Efrat 1993; Lewis and Zagier 2001): just at the tones of the surface of all shapes, the even and the odd. t is written in N powers of x - 1.
python3 one_sum.py [sign start] : one tone; without arguments the check at s = 1"""
import sys
from mpmath import mp, mpf, mpc, zeta, binomial, matrix, det, eye, findroot
mp.dps = 40


def G(s, N):
    Z = [zeta(2 * s + a, 2) for a in range(2 * N)]; B, C = matrix(N, N), matrix(N, N)
    for j in range(N):
        r = mpf(1)
        for m in range(N): B[m, j] = (-1)**m * r * Z[j + m]; r = r * (2 * s + j + m) / (m + 1)
        for n in range(j, N): C[j, n] = binomial(n, j) * (-1)**(n - j)
    return B * C


def D(s, sign, N): return det(eye(N) - sign * G(s, N))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        N = 40; A = G(mpf(1), N); v = matrix([(-1)**n / mpf(2)**(n + 1) for n in range(N)]); w = A * v
        print("at s = 1 the sum gives 1/(1 + x) back: the first ten coefficients are off by less than 1e-12:", max(abs(w[i] - v[i]) for i in range(10)) < mpf(10)**-12)
    else:
        sign, r0 = int(sys.argv[1]), float(sys.argv[2]); N = int(sys.argv[3]) if len(sys.argv) > 3 else 40
        z = findroot(lambda z: D(z, sign, N), (mpc(0.5, r0), mpc(0.5, r0 + .01), mpc(0.501, r0)), solver='muller', tol=1e-20, maxsteps=14, verify=False)
        print("%s: s = %s + %s i, s (1 - s) = %s" % ("back as it is     " if sign > 0 else "with the other sign", mp.nstr(z.real, 7), mp.nstr(z.imag, 10), mp.nstr((z * (1 - z)).real, 9)))
