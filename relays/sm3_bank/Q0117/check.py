"""sm3 (fam1-v1-unset-06): banking recomputation for Q0117, from the card's definitions (numpy for the matrices,
mpmath for Gauss sums, exact Jacobi symbols in the standard library).

All coprime (N, r), N odd from 3 to 49: tr C_{3,omega}, d_1 - d_2, the flip trace, S_inv^2 = (-1/N) P_flip,
G_r^2 / N = (-1/N), C^3 = I. The trace law from Gauss sums alone for odd N up to 301. The proof's lemmas on instances.
For odd N from 3 to 35 and every r: W_hat_6's spectra on Pi_1 and Pi_2, and for N with every prime 1 mod 4 the mirror
M_a's commutations and the swap. At N = 15 the CRT and scaling equivalences. Residuals are printed as bounds only.
Plain run: DECISIVE lines, exit 0. --control plants inv2 = (N - 1)/2 (not an inverse of 2); the trace law fails and
the run exits 1.
"""
import sys
from math import gcd
import numpy as np
import mpmath as mp
import weilN_mine as W

mp.mp.dps = 40


def bound(x):
    for n in (12, 10, 8, 6):
        if x < 10.0 ** -n:
            return "below 1e-%d" % n
    return "above 1e-6"


def primes_of(n):
    out, p = set(), 2
    while p * p <= n:
        while n % p == 0:
            out.add(p)
            n //= p
        p += 1
    if n > 1:
        out.add(n)
    return out


def main(control):
    if control:
        orig = W.mats

        def planted(N, r):
            inv2 = (N - 1) // 2
            z = lambda e: np.exp(2j * np.pi * (e % N) / N)
            j = np.arange(N)
            Gr = complex(W.gauss(N, (-r * inv2) % N))
            L = np.diag(z(r * inv2 * j * j))
            S = z(r * np.outer(j, j)) / Gr
            C = S.conj().T @ L.conj().T
            P = np.zeros((N, N))
            P[(-j) % N, j] = 1
            return L, S, C, P, Gr
        W.mats = planted
    pairs = 0
    worst = {"trC": 0.0, "flip": 0.0, "S2": 0.0, "G2": 0.0, "C3": 0.0, "d": 0.0}
    for N in range(3, 50, 2):
        for r in range(1, N):
            if gcd(r, N) != 1:
                continue
            pairs += 1
            L, S, C, P, Gr = W.mats(N, r)
            I = np.eye(N)
            trC = np.trace(C)
            want = 1j * np.sqrt(3) * W.jacobi(r, 3) if N % 3 == 0 else None
            worst["trC"] = max(worst["trC"], abs(trC - want) if want is not None else abs(trC.imag))
            Pi = W.projectors(C)
            dd = np.trace(Pi[1]).real - np.trace(Pi[2]).real
            worst["d"] = max(worst["d"], abs(dd - (2 * W.jacobi(r, 3) if N % 3 == 0 else 0)),
                             abs(dd - 2 / np.sqrt(3) * trC.imag))
            worst["flip"] = max(worst["flip"], abs(np.trace(P @ C) - 1))
            worst["S2"] = max(worst["S2"], float(np.max(np.abs(S @ S - W.jacobi(-1, N) * P))))
            worst["G2"] = max(worst["G2"], abs(Gr * Gr / N - W.jacobi(-1, N)))
            worst["C3"] = max(worst["C3"], float(np.max(np.abs(np.linalg.matrix_power(C, 3) - I))))
    print("DECISIVE: %d coprime pairs (N, r), N odd 3..49: tr C_{3,omega} = i sqrt 3 (r/3) when 3 | N and real otherwise %s; "
          "d_1 - d_2 = 2 (r/3) or 0, = (2/sqrt 3) Im tr C %s; tr(P_flip C) = 1 %s; S_inv^2 = (-1/N) P_flip %s; "
          "G_r^2 / N = (-1/N) %s; C^3 = I %s" % (pairs, bound(worst["trC"]), bound(worst["d"]), bound(worst["flip"]),
                                                 bound(worst["S2"]), bound(worst["G2"]), bound(worst["C3"])))
    # the trace law from Gauss sums alone, further out
    far = mp.mpf(0)
    nfar = 0
    for N in range(51, 302, 2):
        inv2 = ((N - 1) // 2) if control else (N + 1) // 2
        for r in (1, 2, N - 1, N - 2):
            if gcd(r, N) != 1:
                continue
            a = (-r * inv2) % N
            t = W.gauss(N, (3 * a) % N) / mp.conj(W.gauss(N, a))
            far = max(far, abs(t - 1j * mp.sqrt(3) * W.jacobi(r, 3)) if N % 3 == 0 else abs(mp.im(t)))
            nfar += 1
    # the lemmas on instances
    lem = mp.mpf(0)
    for N in range(9, 100, 6):          # 3 | N
        for a in (1, 2, 4, 5, 7):
            if gcd(a, N) == 1:
                lem = max(lem, abs(W.gauss(N, 3 * a % N) - 3 * W.gauss(N // 3, a % (N // 3))))
    for (m, n) in ((3, 5), (9, 7), (27, 11), (5, 13), (81, 5)):
        for a in (1, 2):
            lem = max(lem, abs(W.gauss(m * n, a) - W.gauss(m, a * n % m) * W.gauss(n, a * m % n)))
    for t in (2, 3, 4, 5):
        for u in (1, 2, 4, 5):
            lem = max(lem, abs(W.gauss(3 ** t, u) - 3 * (W.gauss(3 ** (t - 2), u) if t > 2 else 1)))
    for u in (1, 2):
        lem = max(lem, abs(W.gauss(3, u) - 1j * mp.sqrt(3) * W.jacobi(u, 3)))
    for N in range(3, 100, 2):          # the Jacobi law G_{N,u} = (u/N) G_{N,1}
        g1 = W.gauss(N, 1)
        for u in range(1, N):
            if gcd(u, N) == 1:
                lem = max(lem, abs(W.gauss(N, u) - W.jacobi(u, N) * g1))
    recip = all(W.jacobi(-3, m) * W.jacobi(m, 3) == 1 for m in range(1, 100, 2) if m % 3)
    print("DECISIVE: the trace law from Gauss sums at %d pairs with N odd 51..301 %s; the lemmas (periodicity, CRT, "
          "3-power recursion, G_{3,u}, G_{N,u} = (u/N) G_{N,1} for odd N <= 99) %s; (-3/m)(m/3) = 1 for odd m <= 99 prime to 3: %s"
          % (nfar, bound(float(far)), bound(float(lem)), recip))
    # the mirror dichotomy
    iso, split, mirror = [], [], 0.0
    first_r2 = {}
    for N in range(3, 36, 2):
        all_iso = True
        for r in range(1, N):
            if gcd(r, N) != 1:
                continue
            L, S, C, P, Gr = W.mats(N, r)
            Pi = W.projectors(C)
            W6 = W.what6(L, C)
            s1, s2 = W.sector_spec(W6, Pi[1]), W.sector_spec(W6, Pi[2])
            same = len(s1) == len(s2) and np.allclose(s1, s2, atol=1e-8)
            all_iso &= same
            if r == 1 and not same:
                first_r2[N] = round(float(np.sum(s1 ** 2) - np.sum(s2 ** 2)), 6)
            if all(p % 4 == 1 for p in primes_of(N)):
                a = next(x for x in range(1, N) if (x * x + 1) % N == 0)
                U = np.zeros((N, N))
                U[(a * np.arange(N)) % N, np.arange(N)] = 1
                for X in (L, S, C, W6):
                    mirror = max(mirror, float(np.max(np.abs(U @ X.conj() @ U.T - X))))
                mirror = max(mirror, float(np.max(np.abs(U @ Pi[1].conj() @ U.T - Pi[2]))), abs(Gr.imag))
        (iso if all_iso else split).append(N)
    one_mod_4 = [N for N in range(3, 36, 2) if all(p % 4 == 1 for p in primes_of(N))]
    least = min(abs(v) for v in first_r2.values() if abs(v) > 1e-6)
    print("DECISIVE: odd N 3..35, every r: W_hat_6 iso-spectral on Pi_1, Pi_2 at %s, split at %s; every prime 1 mod 4 "
          "exactly at %s; the mirror commutes with L, S_inv, C, W_hat_6, swaps Pi_1, Pi_2, G_r real %s; least nonzero "
          "|second-moment split| at r = 1: %s (a reading of 'min split chiral moment')"
          % (iso, split, one_mod_4, bound(mirror), least))
    # CRT at N = 15
    L15, S15, C15, _, _ = W.mats(15, 1)
    L3, S3, _, _, _ = W.mats(3, 2)
    L5, S5, _, _, _ = W.mats(5, 2)
    Pc = np.zeros((15, 15))
    for x in range(3):
        for y in range(5):
            j = next(t for t in range(15) if t % 3 == x and t % 5 == y)
            Pc[j, 5 * x + y] = 1
    crt = max(float(np.max(np.abs(Pc @ np.kron(L3, L5) @ Pc.T - L15))), float(np.max(np.abs(Pc @ np.kron(S3, S5) @ Pc.T - S15))))
    L154, S154, _, _, _ = W.mats(15, 4)
    U2 = np.zeros((15, 15))
    U2[(2 * np.arange(15)) % 15, np.arange(15)] = 1
    sc = max(float(np.max(np.abs(U2 @ L15 @ U2.T - L154))), float(np.max(np.abs(U2 @ S15 @ U2.T - S154))))
    print("DECISIVE: N = 15: P_crt (rho_{3,2} (x) rho_{5,2}) P_crt^-1 = rho_{15,1} on L and S_inv %s; U_2 rho_{15,1} U_2^-1 "
          "= rho_{15,4} %s" % (bound(crt), bound(sc)))
    holds = (pairs == 510 and all(v < 1e-10 for v in worst.values()) and far < 1e-30 and lem < 1e-30 and recip
             and iso == [5, 13, 17, 25, 29] and iso == one_mod_4 and mirror < 1e-10 and crt < 1e-10 and sc < 1e-10)
    print("DECISIVE: the card's statements hold on these instances: %s" % holds)
    return holds


if __name__ == "__main__":
    control = "--control" in sys.argv
    holds = main(control)
    sys.exit((0 if holds else 1) if control else 0)
