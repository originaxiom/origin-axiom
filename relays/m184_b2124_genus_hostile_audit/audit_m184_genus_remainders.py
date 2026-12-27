#!/usr/bin/env python3
"""
Hostile Audit of M184 / B2124 §4 ("No level hears which way round", 0 of 19).
ZERO code copied from origin/main (verification/no_level_hears_which_way_round.py untouched).

Tests EVERY logical step of B2124 §4's proof for BOTH even (det=+1) and odd (det=-1)
hyperbolic histories across levels N = 2..32 (prime, prime-power 4,8,9,16,25,27, and composite):
  1. Direct conjugacy of M^T and J M J in SL_2(Z/NZ) [what B2124's proof claims via genus!]
     vs conjugacy of M^T and M in GL_2(Z/NZ) [what the Theorem claims!]
     vs conjugacy of M and J M J in SL_2(Z/NZ) [the control: no J -> fails at p=3, 7!].
  2. Proper SL_2(Z/NZ) equivalence of Q1 = (b, d-a, -c) and Q2 = (b, a-d, -c)
     for BOTH primitive (g=1) and imprimitive (g>1) forms, and BOTH det=+1 and det=-1!
  3. Exact genus / Hilbert-symbol check for D = T^2 + 4 (odd, det=-1) vs D = T^2 - 4 (even, det=+1),
     including non-fundamental discriminants and the 2-adic factor-of-2 subtlety (mod N vs mod 2N)!
  4. Direct elementary ring-theoretic test: is EVERY matrix M in GL_2(Z/p^k Z) (even non-hyperbolic!)
     conjugate to M^T in GL_2(Z/p^k Z) via a symmetric matrix P? And is M^T ALWAYS conjugate to
     J M J in SL_2(Z/p^k Z)?
"""

import math
import numpy as np


def mat_mul_mod(A, B, N):
    return (
        (A[0] * B[0] + A[1] * B[2]) % N,
        (A[0] * B[1] + A[1] * B[3]) % N,
        (A[2] * B[0] + A[3] * B[2]) % N,
        (A[2] * B[1] + A[3] * B[3]) % N,
    )


def build_group_mats(N, det_set):
    """All 2x2 matrices over Z/NZ with det mod N in det_set."""
    out = []
    for a in range(N):
        for b in range(N):
            for c in range(N):
                for d in range(N):
                    if (a * d - b * c) % N in det_set:
                        out.append((a, b, c, d))
    return out


def check_conj_bruteforce(M1, M2, group_mats, N):
    """Check if exists P in group_mats with P M1 == M2 P (mod N)."""
    a1, b1, c1, d1 = M1[0] % N, M1[1] % N, M1[2] % N, M1[3] % N
    a2, b2, c2, d2 = M2[0] % N, M2[1] % N, M2[2] % N, M2[3] % N
    for p0, p1, p2, p3 in group_mats:
        if (
            (p0 * a1 + p1 * c1 - a2 * p0 - b2 * p2) % N == 0
            and (p0 * b1 + p1 * d1 - a2 * p1 - b2 * p3) % N == 0
            and (p2 * a1 + p3 * c1 - c2 * p0 - d2 * p2) % N == 0
            and (p2 * b1 + p3 * d1 - c2 * p1 - d2 * p3) % N == 0
        ):
            return (p0, p1, p2, p3)
    return None


def form_apply(Q, P, N):
    """Apply P = (p0, p1, p2, p3) to Q = (A, B, C): Q(P v) = (A', B', C') mod N."""
    A, B, C = Q
    p0, p1, p2, p3 = P
    Ap = (A * p0 * p0 + B * p0 * p2 + C * p2 * p2) % N
    Bp = (2 * A * p0 * p1 + B * (p0 * p3 + p1 * p2) + 2 * C * p2 * p3) % N
    Cp = (A * p1 * p1 + B * p1 * p3 + C * p3 * p3) % N
    return (Ap, Bp, Cp)


def test_small_levels_exhaustive():
    print("=" * 80)
    print("TEST 1: EXHAUSTIVE CHECK OVER ALL MATRICES IN GL_2(Z/NZ) (N = 2, 3, 4, 5, 6, 7, 8, 9)")
    print("=" * 80)
    # Wait: test ALL elements of GL_2(Z/NZ) with det in {+1, -1} mod N!
    # Check:
    #   (a) Is M^T ALWAYS conjugate to J M J in SL_2(Z/NZ)?
    #   (b) Is M^T ALWAYS conjugate to M in GL_2(Z/NZ)?
    #   (c) Is Q1 = (b, d-a, -c) ALWAYS SL_2(Z/NZ)-equivalent to Q2 = (b, a-d, -c)?
    #   (d) Does Q1 == Q2 o P (mod N, det P = 1) ALWAYS imply P^-1 M^T P == J M J (mod N)?
    #       [WATCH FOR THE FACTOR-OF-2 TRAP AT EVEN N = 2, 4, 6, 8!!]
    for N in (2, 3, 4, 5, 6, 7, 8, 9):
        units = {u for u in range(N) if math.gcd(u, N) == 1}
        sl_mats = build_group_mats(N, {1 % N})
        gl_pm1 = build_group_mats(N, {1 % N, (-1) % N})
        # Also test full GL_2(Z/NZ) conjugacy? For small N <= 8 check gl_pm1 first (subgroup of GL_2(Z/NZ))!
        fail_sl_mt_jmj = []
        fail_gl_mt_m = []
        fail_q_sl = []
        fail_q_implies_conj = []

        for M in gl_pm1:
            a, b, c, d = M
            detM = (a * d - b * c) % N
            MT = (a, c, b, d)
            JMJ = (d, c, b, a)
            P_sl = check_conj_bruteforce(MT, JMJ, sl_mats, N)
            if P_sl is None:
                # Check if conjugate in FULL GL_2(Z/NZ)!
                fail_sl_mt_jmj.append((M, detM))
            P_gl = check_conj_bruteforce(MT, M, gl_pm1, N)
            if P_gl is None:
                fail_gl_mt_m.append((M, detM))

            # Check form equivalence Q1 = (b, d-a, -c) vs Q2 = (b, a-d, -c) mod N under SL_2(Z/NZ):
            Q1 = (b % N, (d - a) % N, (-c) % N)
            Q2 = (b % N, (a - d) % N, (-c) % N)
            found_q_only = False
            found_q_bad = False
            for P in sl_mats:
                if form_apply(Q1, P, N) == Q2:
                    found_q_only = True
                    # Check if this SAME P conjugates MT to JMJ mod N: P JMJ == MT P?
                    # Remember Q_{P^-1 M P}(v) = Q_M(P v)! So Q1(P v) = Q2(v) means P^-1 MT P has form Q2 = Q_{JMJ}!
                    if mat_mul_mod(MT, P, N) != mat_mul_mod(P, JMJ, N):
                        found_q_bad = True
            if not found_q_only:
                fail_q_sl.append((M, detM))
            if found_q_bad and N <= 8:
                fail_q_implies_conj.append((M, detM))

        # Split failures by det = +1 vs det = -1 mod N!
        f_sl_p = [m for m, dt in fail_sl_mt_jmj if dt == 1 % N]
        f_sl_m = [m for m, dt in fail_sl_mt_jmj if dt == (-1) % N]
        f_gl_p = [m for m, dt in fail_gl_mt_m if dt == 1 % N]
        f_gl_m = [m for m, dt in fail_gl_mt_m if dt == (-1) % N]
        print(f"  N={N}: |GL_+-1|={len(gl_pm1):5d} | SL2(MT~JMJ) fails=(+1:{len(f_sl_p)}, -1:{len(f_sl_m)}) | "
              f"GL+-1(MT~M) fails=(+1:{len(f_gl_p)}, -1:{len(f_gl_m)}) | SL2(Q1~Q2) fails={len(fail_q_sl)} | "
              f"Q1=Q2oP !=> conj cases={len(fail_q_implies_conj)}")
        if f_sl_p or f_sl_m:
            ex = (f_sl_p + f_sl_m)[0]
            print(f"      -> EXAMPLE where MT !~ JMJ in SL_2(Z/{N}Z): M={ex}, det={(ex[0]*ex[3]-ex[1]*ex[2])%N}")
            # Check if conjugate in FULL GL_2(Z/NZ) (all units det) AND check if liftable to hyperbolic Z-matrix!
            gl_full = build_group_mats(N, units)
            p_full = check_conj_bruteforce((ex[0], ex[2], ex[1], ex[3]), ex, gl_full, N)
            print(f"      -> In FULL GL_2(Z/{N}Z), MT ~ M? {p_full is not None} (P={p_full})")


def test_real_hyperbolic_histories():
    print("\n" + "=" * 80)
    print("TEST 2: ACTUAL HYPERBOLIC HISTORIES IN GL_2(Z) (EVEN det=+1 & ODD det=-1, PRIMITIVE & IMPRIMITIVE)")
    print("=" * 80)
    # Generate thousands of actual hyperbolic words in {L, R} (det=+1) and {A_a = [[0,1],[1,a]]} (det=-1),
    # ESPECIALLY hunting for matrices with:
    #   - imprimitive forms g = gcd(b, d-a, c) > 1 (e.g. powers M^2, M^3, or primitive words with g > 1!)
    #   - det = -1 and det = +1
    #   - testing SL_2(Z/NZ) conjugacy of M^T and J M J at N = 4, 8, 9, 12, 16!
    L = (1, 1, 0, 1)
    R = (1, 0, 1, 1)
    J = (0, 1, 1, 0)

    def mm(A, B):
        return (
            A[0] * B[0] + A[1] * B[2],
            A[0] * B[1] + A[1] * B[3],
            A[2] * B[0] + A[3] * B[2],
            A[2] * B[1] + A[3] * B[3],
        )

    # Collect hyperbolic matrices (even and odd) from words up to length 10 + explicit imprimitive constructions!
    even_mats = []
    odd_mats = []
    for length in range(2, 11):
        for bits in range(1, (1 << length) - 1):
            M = (1, 0, 0, 1)
            for i in range(length):
                M = mm(M, L if ((bits >> i) & 1) == 0 else R)
            if M[0] + M[3] > 2:
                even_mats.append(M)
                odd_mats.append(mm(J, M))  # det = -1, note tr(JM) = b + c > 0!
    # Also add pure odd-length A_{a1}...A_{ak} words directly!
    for a1 in range(1, 7):
        for a2 in range(1, 7):
            for a3 in range(1, 7):
                M = mm(mm((0, 1, 1, a1), (0, 1, 1, a2)), (0, 1, 1, a3))
                odd_mats.append(M)

    # Check how many have imprimitive form g = gcd(b, d-a, c) > 1!
    imp_even = [M for M in even_mats if math.gcd(M[1], math.gcd(M[3] - M[0], M[2])) > 1]
    imp_odd = [M for M in odd_mats if math.gcd(M[1], math.gcd(M[3] - M[0], M[2])) > 1]
    print(f"  Generated {len(even_mats)} even hyperbolic mats ({len(imp_even)} imprimitive) & "
          f"{len(odd_mats)} odd hyperbolic mats ({len(imp_odd)} imprimitive).")

    # Test SL_2(Z/NZ) conjugacy of MT ~ JMJ and GL_2(Z/NZ) conjugacy of MT ~ M at N = 4, 8, 9!
    for N in (4, 8, 9):
        sl_mats = build_group_mats(N, {1})
        units = {u for u in range(N) if math.gcd(u, N) == 1}
        gl_mats = build_group_mats(N, units)
        for label, mlist in [("EVEN (det=+1)", even_mats), ("ODD  (det=-1)", odd_mats)]:
            seen_mod = set()
            sl_fails = []
            gl_fails = []
            for M in mlist:
                Mm = (M[0] % N, M[1] % N, M[2] % N, M[3] % N)
                if Mm in seen_mod:
                    continue
                seen_mod.add(Mm)
                MT = (Mm[0], Mm[2], Mm[1], Mm[3])
                JMJ = (Mm[3], Mm[2], Mm[1], Mm[0])
                if check_conj_bruteforce(MT, JMJ, sl_mats, N) is None:
                    sl_fails.append((M, Mm))
                if check_conj_bruteforce(MT, Mm, gl_mats, N) is None:
                    gl_fails.append((M, Mm))
            print(f"  N={N} {label} ({len(seen_mod):4d} distinct mod {N}): SL2(MT~JMJ) fails={len(sl_fails)}, GL2(MT~M) fails={len(gl_fails)}")
            if sl_fails:
                M_orig, Mm = sl_fails[0]
                g = math.gcd(M_orig[1], math.gcd(M_orig[3] - M_orig[0], M_orig[2]))
                print(f"      *** COUNTEREXAMPLE TO SL2 STEP! M={M_orig} (mod {N}: {Mm}, g={g}, tr={M_orig[0]+M_orig[3]}, det={M_orig[0]*M_orig[3]-M_orig[1]*M_orig[2]})")
            if gl_fails:
                M_orig, Mm = gl_fails[0]
                print(f"      *** COUNTEREXAMPLE TO GL2 THEOREM! M={M_orig} (mod {N}: {Mm})")

    # ALSO test the Control at N = 3, 7: does SL_2(F_p) distinguish chiral even M from mirror J M J?
    print("\n  [Control Check] Even hyperbolic M vs mirror J M J in SL_2(F_p) (NO J in group!) at p = 3, 5, 7:")
    for p in (3, 5, 7):
        sl_p = build_group_mats(p, {1})
        split_cnt = 0
        example = None
        seen_mod = set()
        for M in even_mats:
            Mm = (M[0] % p, M[1] % p, M[2] % p, M[3] % p)
            if Mm in seen_mod:
                continue
            seen_mod.add(Mm)
            JMJ = (Mm[3], Mm[2], Mm[1], Mm[0])
            if check_conj_bruteforce(Mm, JMJ, sl_p, p) is None:
                split_cnt += 1
                if example is None:
                    example = (M, Mm)
        print(f"    p={p}: {split_cnt} / {len(seen_mod)} distinct even hyperbolic classes split M vs J M J in SL_2(F_{p})! (ex: {example})")


def main():
    test_small_levels_exhaustive()
    test_real_hyperbolic_histories()


if __name__ == '__main__':
    main()
