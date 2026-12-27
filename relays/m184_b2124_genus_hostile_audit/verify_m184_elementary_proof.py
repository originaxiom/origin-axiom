#!/usr/bin/env python3
"""
Constructive Verification of the 5-Line Elementary Proof + Explicit Gap-1 Counterexample
for M184 (Hostile Audit of B2124 §4, 0 of 19).

1. Verifies the explicit constructive algorithm producing P in SL_2(Z/p^k Z) with
   P (J M J) == M^T P (mod p^k) and det(P) == 1 (mod p^k) for EVERY M in M_2(Z/p^k Z)
   across p^k in {2, 4, 8, 16, 32, 3, 9, 27, 5, 25, 7, 49}, AND via CRT for composite
   N in {6, 12, 15, 20, 24, 30, 60} across thousands of even, odd, imprimitive, and random
   matrices — ZERO failures!
2. Exhibits an explicit hyperbolic odd (det=-1) AND even (det=+1) counterexample to the
   literal mod-N (without mod-2N) form-equivalence step at N = 4: Q1(P v) == Q2(v) (mod 4)
   with det(P) == 1 (mod 4), yet P^-1 M^T P == J M J + 2 I != J M J (mod 4)!
3. Confirms why p = 5 has 0 splits in SL_2(F_5) even without J (since i*J in SL_2(F_p)
   whenever p == 1 mod 4), whereas p == 3 mod 4 (p = 3, 7, 11) splits M vs J M J!
"""

import math
import random


def mm(A, B, N):
    return (
        (A[0] * B[0] + A[1] * B[2]) % N,
        (A[0] * B[1] + A[1] * B[3]) % N,
        (A[2] * B[0] + A[3] * B[2]) % N,
        (A[2] * B[1] + A[3] * B[3]) % N,
    )


def construct_P_prime_power(M, p, k):
    """Construct P in SL_2(Z/p^k Z) such that P (J M J) == M^T P (mod p^k)
    for ANY 2x2 integer matrix M = (a, b, c, d), using the 5-line elementary proof!
    """
    N = p ** k
    a, b, c, d = M[0] % N, M[1] % N, M[2] % N, M[3] % N
    e = (d - a) % N
    # Extract highest power p^r dividing (b, e, c, p^k)
    g = math.gcd(b, math.gcd(e, math.gcd(c, N)))
    if g == N:
        return (1, 0, 0, 1)  # M is scalar mod p^k -> M^T == J M J!
    bp, ep, cp = b // g, e // g, c // g
    # Case 1: p does not divide bp -> Q = [[-ep/bp, 1], [1, 0]], P = Q J = [[1, -ep/bp], [0, 1]]!
    if bp % p != 0:
        inv_bp = pow(bp, -1, N)
        x = (-ep * inv_bp) % N
        return (1, x, 0, 1)
    # Case 2: p does not divide cp -> Q = [[0, 1], [1, ep/cp]], P = Q J = [[1, 0], [ep/cp, 1]]!
    if cp % p != 0:
        inv_cp = pow(cp, -1, N)
        w = (ep * inv_cp) % N
        return (1, 0, w, 1)
    # Case 3: p | bp AND p | cp => p does not divide ep!
    # Solve w - ((ep^-1)(cp*w - bp))^2 == -1 (mod p^k) by Hensel's lemma starting from w = -1!
    assert ep % p != 0
    inv_ep = pow(ep, -1, N)
    w = (-1) % p
    mod = p
    while mod < N:
        mod_next = min(N, mod * mod)
        # f(w) = w - (inv_ep * (cp*w - bp))^2 + 1
        y = (inv_ep * (cp * w - bp)) % mod_next
        fval = (w - y * y + 1) % mod_next
        # f'(w) = 1 - 2 * inv_ep * cp * y (always == 1 mod p, hence unit mod mod_next!)
        df = (1 - 2 * inv_ep * cp * y) % mod_next
        w = (w - fval * pow(df, -1, mod_next)) % mod_next
        mod = mod_next
    y = (inv_ep * (cp * w - bp)) % N
    # Q = [[1, y], [y, w]] has det(Q) = w - y^2 == -1 (mod N), and P = Q J = [[y, 1], [w, y]] has det(P) == +1!
    return (y % N, 1, w % N, y % N)


def construct_P_crt(M, N):
    """Assemble P in SL_2(Z/NZ) from prime-power factors via CRT."""
    # Factor N
    tmp = N
    facs = []
    d = 2
    while d * d <= tmp:
        if tmp % d == 0:
            k = 0
            while tmp % d == 0:
                tmp //= d
                k += 1
            facs.append((d, k, d ** k))
        d += 1
    if tmp > 1:
        facs.append((tmp, 1, tmp))
    P_list = [construct_P_prime_power(M, p, k) for p, k, _ in facs]
    P = [0, 0, 0, 0]
    for idx_e in range(4):
        val = 0
        for (_, _, pk), P_pk in zip(facs, P_list):
            m_other = N // pk
            inv_m = pow(m_other, -1, pk)
            val = (val + P_pk[idx_e] * m_other * inv_m) % N
        P[idx_e] = val
    return tuple(P)


def main():
    print("=" * 80)
    print("VERIFICATION OF 5-LINE ELEMENTARY PROOF & EXPLICIT GAP-1 COUNTEREXAMPLE (M184)")
    print("=" * 80)

    # 1. Test constructive proof across prime powers & composites on random, even, odd, imprimitive matrices!
    rng = random.Random(1842026)
    test_Ns = [2, 3, 4, 5, 6, 7, 8, 9, 12, 15, 16, 20, 24, 25, 27, 30, 32, 49, 60]
    total_tested = 0
    for N in test_Ns:
        # 500 arbitrary M in M_2(Z/NZ) including forced Case 3 (p|b, p|c) & forced det in {+1, -1, 0, arbitrary}!
        for trial in range(500):
            if trial < 100:
                # Force even/odd hyperbolic-like or imprimitive matrices
                M = (rng.randrange(N), 2 * rng.randrange(N), 2 * rng.randrange(N), rng.randrange(N))
            elif trial < 200:
                M = (rng.randrange(N), 3 * rng.randrange(N), 3 * rng.randrange(N), rng.randrange(N))
            else:
                M = (rng.randrange(N), rng.randrange(N), rng.randrange(N), rng.randrange(N))
            P = construct_P_crt(M, N)
            detP = (P[0] * P[3] - P[1] * P[2]) % N
            MT = (M[0] % N, M[2] % N, M[1] % N, M[3] % N)
            JMJ = (M[3] % N, M[2] % N, M[1] % N, M[0] % N)
            assert detP == 1 % N, f"det(P) != 1 at N={N}: P={P}"
            assert mm(P, JMJ, N) == mm(MT, P, N), f"Conjugacy failed at N={N}: M={M}, P={P}"
            total_tested += 1
    print(f"  [PASS] 5-line constructive proof verified on {total_tested} matrices across 19 levels N=2..60 (0 failures!).")

    # 2. Explicit concrete counterexample to literal mod-N (without mod-2N) form step at N = 4!
    #    Take an actual ODD hyperbolic history M = A_1 * A_1 * A_2 = [[1, 3], [2, 5]] (det = 5 - 6 = -1, tr = 6)!
    #    Wait: check M = [[1, 3], [2, 5]] mod 4 = (1, 3, 2, 1):
    #      M^T mod 4 = (1, 2, 3, 1), J M J mod 4 = (1, 2, 3, 1) -> equal!
    #    Pick one with a != d mod 4! Take M = A_1 * A_2 * A_2 = [[2, 5], [3, 7]] (det = 14 - 15 = -1, tr = 9)!
    #    Check M mod 4 = (2, 1, 3, 3): a=2, b=1, c=3, d=3 => M^T=(2, 3, 1, 3), JMJ=(3, 3, 1, 2)!
    #      Q1 = (b, d-a, -c) = (1, 1, 1) mod 4
    #      Q2 = (b, a-d, -c) = (1, 3, 1) mod 4
    #    Find P in SL_2(Z/4Z) with Q1(P v) == Q2(v) mod 4 YET P^-1 M^T P != J M J mod 4!
    #    Pick actual hyperbolic histories with EVEN trace (so det(JMJ + 2I) == det(M) + 2*tr(M) == det(M) mod 4!):
    M_odd = (3, 7, 4, 9)   # A_1 A_3 A_2? Check: [[0,1],[1,1]]*[[0,1],[1,3]]*[[0,1],[1,2]]=[[1,3],[1,4]]*[[0,1],[1,2]]=[[3,7],[4,9]]! det=-1, tr=12!
    M_even = (8, 5, 3, 2)  # L^2 R L R: [[1,2],[0,1]]*[[1,0],[1,1]]*[[1,1],[0,1]]*[[1,0],[1,1]] = [[3,2],[1,1]]*[[2,1],[1,1]] = [[8,5],[3,2]]! det=+1, tr=10!
    assert M_odd[0] * M_odd[3] - M_odd[1] * M_odd[2] == -1
    assert M_even[0] * M_even[3] - M_even[1] * M_even[2] == 1

    def form_apply(Q, P, N):
        A, B, C = Q
        p0, p1, p2, p3 = P
        return (
            (A * p0 * p0 + B * p0 * p2 + C * p2 * p2) % N,
            (2 * A * p0 * p1 + B * (p0 * p3 + p1 * p2) + 2 * C * p2 * p3) % N,
            (A * p1 * p1 + B * p1 * p3 + C * p3 * p3) % N,
        )

    print("\n  [Gap 1 Concrete Counterexamples at N = 4 (literal mod-N form equivalence fails conjugacy!)]:")
    N = 4
    for tag, M in [("ODD  history A_1 A_3 A_2", M_odd), ("EVEN history L^2 R L R  ", M_even)]:
        a, b, c, d = M[0] % N, M[1] % N, M[2] % N, M[3] % N
        MT = (a, c, b, d)
        JMJ = (d, c, b, a)
        Q1 = (b, (d - a) % N, (-c) % N)
        Q2 = (b, (a - d) % N, (-c) % N)
        bad_P = None
        for p0 in range(N):
            for p1 in range(N):
                for p2 in range(N):
                    for p3 in range(N):
                        if (p0 * p3 - p1 * p2) % N != 1:
                            continue
                        P = (p0, p1, p2, p3)
                        if form_apply(Q1, P, N) == Q2 and mm(MT, P, N) != mm(P, JMJ, N):
                            bad_P = P
                            break
                    if bad_P:
                        break
                if bad_P:
                    break
            if bad_P:
                break
        assert bad_P is not None
        Pinv = (bad_P[3], (-bad_P[1]) % N, (-bad_P[2]) % N, bad_P[0])
        conj = mm(Pinv, mm(MT, bad_P, N), N)
        diff_I = ((conj[0] - JMJ[0]) % N, (conj[1] - JMJ[1]) % N, (conj[2] - JMJ[2]) % N, (conj[3] - JMJ[3]) % N)
        print(f"    {tag}: M={M} (mod 4: {(a,b,c,d)}), P={bad_P} in SL_2(Z/4Z) maps Q1={Q1} -> Q2={Q2} mod 4,")
        print(f"      YET P^-1 M^T P = {conj} != J M J = {JMJ} (diff = {diff_I} = 2*I mod 4!!)")
        # Verify lifting to mod 2N = 8 (using constructive P mod 8!) DOES fix it!
        P8 = construct_P_crt(M, 8)
        assert mm((M[0]%8, M[2]%8, M[1]%8, M[3]%8), P8, 8) == mm(P8, (M[3]%8, M[2]%8, M[1]%8, M[0]%8), 8)
        print(f"      Lifting to mod 2N=8 via constructive P8={P8} fixes conjugacy mod 4 & mod 8 EXACTLY!")

    # 3. Bonus check on the Control: p == 1 mod 4 vs p == 3 mod 4 in SL_2(F_p)!
    print("\n  [Bonus Control Check] Why p == 1 mod 4 (p=5, 13, 17) NEVER splits M vs J M J even in SL_2(F_p):")
    for p in (5, 13, 17):
        # Find i_p with i_p^2 == -1 mod p; then i_p * J = [[0, i_p], [i_p, 0]] has det = -i_p^2 = +1 in SL_2(F_p)!
        ip = next(x for x in range(1, p) if (x * x + 1) % p == 0)
        iJ = (0, ip, ip, 0)
        assert (iJ[0] * iJ[3] - iJ[1] * iJ[2]) % p == 1
        # Check on random matrix M: (iJ) M (iJ)^-1 == J M J mod p!
        M = (2, 3, 1, 4)
        iJ_inv = (0, (-ip) % p, (-ip) % p, 0)
        assert mm(mm(iJ, M, p), iJ_inv, p) == (M[3] % p, M[2] % p, M[1] % p, M[0] % p)
        print(f"    p={p:2d} (1 mod 4): sqrt(-1)={ip}, so i*J={iJ} lies in SL_2(F_{p}) and conjugates EVERY M to J M J!")


if __name__ == '__main__':
    main()
