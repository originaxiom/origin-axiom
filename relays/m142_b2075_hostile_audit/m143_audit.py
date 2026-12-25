#!/usr/bin/env python3
"""
Standalone zero-trust verification for Card M143 (B2075 Sec 4a addendum, P-920).
Zero main/builder/SM code imported. Strictly 0 of 19.
"""
import itertools
import math


def odd_part(m):
    while m % 2 == 0 and m > 0:
        m //= 2
    return m


def main():
    print("=" * 74)
    print("[M143] B2075 Sec 4a: history levels, #(D), and 4D 1-loop beta bound")
    print("=" * 74)

    # 1. History levels N = odd(t^2 + 4) for t = 0..40
    levels = sorted({odd_part(t * t + 4) for t in range(0, 41)})
    print(f"  History levels odd(t^2 + 4) (t=0..40, first 12): {levels[:12]}")
    # Traces giving level 5 up to t = 200 (check exact B2067 list: t in {1, 4, 6})
    t_lvl5 = [t for t in range(0, 201) if odd_part(t * t + 4) == 5]
    print(f"  Traces with exact level 5 (t=0..200): {t_lvl5} (5 runs: LP, F^3, L^4P, LLPLPLP, L^6P)")
    t_lvl1 = [t for t in range(0, 201) if odd_part(t * t + 4) == 1]
    print(f"  Traces with level 1 (t=0..200):       {t_lvl1} (P, LLP -> trivial SU(1))")

    # 2. Direct Cartan-weight calculation of Dynkin index T(Lambda^even(C^N)) for N = 3..13
    # Using generator H = diag(1, -1, 0, ..., 0): Tr_fund(H^2) = 2 (T_fund = 1/2),
    # so T(R) = (1/4) * sum_{w in R} (w . H)^2 = (1/4) * sum (w_0 - w_1)^2.
    print("\n  4D 1-loop SU(N) asymptotic-freedom bound n_g < 11*N / 2^(N-3) (computed from weights):")
    print(f"  {'N':3s} | {'#(D=0 mod 4)':12s} | {'T(Lambda^even)':14s} | {'2^(N-4)':8s} | {'11N / 2^(N-3)':13s} | {'max copies'}")
    print("  " + "-" * 72)
    for N in [3, 5, 7, 9, 11, 13]:
        # Compute sum (w_0 - w_1)^2 over all even subsets of {0..N-1}
        # Only subsets containing exactly one of {0, 1} contribute 1 to (w_0 - w_1)^2!
        # Count directly by explicit iteration for N <= 13 (at most 2^12 = 4096 subsets):
        s_h2 = 0
        for k in range(0, N + 1, 2):
            for comb in itertools.combinations(range(N), k):
                w0 = 1 if 0 in comb else 0
                w1 = 1 if 1 in comb else 0
                s_h2 += (w0 - w1) ** 2
        T_rep = s_h2 / 4.0
        T_exact = 2 ** (N - 4)
        assert abs(T_rep - T_exact) < 1e-13
        bound = (11.0 * N) / (2 ** (N - 3))
        max_copies = int(math.floor(bound - 1e-12)) if bound > 0 else 0
        n_D = (N - 3) // 2
        print(f"  {N:3d} | {n_D:12d} | {T_rep:14.4f} | {T_exact:8.4f} | {bound:13.6f} | {max_copies:10d}")

    print("\nALL M143 INDEPENDENT VERIFICATIONS COMPLETE.")


if __name__ == "__main__":
    main()
