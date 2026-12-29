#!/usr/bin/env python3
"""
Standalone Hostile Audit of B2130 (especially §2: the force that counts letters),
plus verification of row 2565 (N=5, D=2, t=1), B2130 §3 (plain copies), and B2130 §5 (P-981).
Strictly 0 of 19. Pure exact rational / integer algebra.
"""
from itertools import combinations, product
from fractions import Fraction
import math


def exterior_states(N, parity=0):
    return [c for k in range(N + 1) if (parity is None or k % 2 == parity) for c in combinations(range(N), k)]


def audit_section2_letter_counting_force():
    print("=" * 92)
    print("AUDIT 1: B2130 SECTION 2 — THE FORCE THAT COUNTS LETTERS Q_c(k) = k + c ON Lambda^even(C^N)")
    print("=" * 92)
    # 1. Exact check for N = 5 in D = 4:
    #    Q_c(k) = k + c on Lambda^even(C^5) = {k=0 (1), k=2 (10), k=4 (5)}.
    #    Compute Tr(Q_c), Tr(Q_c^3), Tr(Q_c * H_SU5^2) as exact polynomials in c!
    #    Also verify c = -N/2 is the UNIQUE real solution for ALL odd N >= 5 in D = 4,
    #    AND check whether U(1)_X with c = -N/2 is anomaly-free in D = 4, 8, 12 for N = 3, 5, 7, 9!
    for N in (3, 5, 7, 9):
        states = exterior_states(N, parity=0)
        # Check c = 0 ("state without letters hears nothing"):
        tr1_0 = sum(len(S) for S in states)
        tr3_0 = sum(len(S) ** 3 for S in states)
        trH2_0 = sum(len(S) * (((1 if 0 in S else 0) - (1 if 1 in S else 0)) ** 2) for S in states)
        # Check c = -N/2 (Clifford / Fock / Majorana-conjugate / Berezin half-density charge Q_X = k - N/2):
        # Use integer 2*Q_X = 2*k - N to keep everything exact integers!
        tr1_X = sum(2 * len(S) - N for S in states)
        tr3_X = sum((2 * len(S) - N) ** 3 for S in states)
        tr5_X = sum((2 * len(S) - N) ** 5 for S in states)
        trH2_X = sum((2 * len(S) - N) * (((1 if 0 in S else 0) - (1 if 1 in S else 0)) ** 2) for S in states)
        trH4_X = sum((2 * len(S) - N) * (((1 if 0 in S else 0) - (1 if 1 in S else 0)) ** 4) for S in states)
        trQ3H2_X = sum(((2 * len(S) - N) ** 3) * (((1 if 0 in S else 0) - (1 if 1 in S else 0)) ** 2) for S in states)
        print(f"  N = {N}:")
        print(f"    c = 0     (Q = k):        Tr(Q)={tr1_0:6d}, Tr(Q^3)={tr3_0:8d}, Tr(Q*H^2)={trH2_0:6d}")
        print(f"    c = -N/2  (2Q = 2k - N):  Tr(2Q)={tr1_X:5d}, Tr((2Q)^3)={tr3_X:5d}, Tr(2Q*H^2)={trH2_X:5d} | "
              f"D=8 checks: Tr((2Q)^5)={tr5_X:7d}, Tr((2Q)^3*H^2)={trQ3H2_X:7d}, Tr(2Q*H^4)={trH4_X:5d}")

    # Verify exact algebraic factorization for N = 5:
    #   Tr(Q_c)   = 16*(c + 5/2)
    #   Tr(Q_c^3) = 16*(c + 5/2)*(c^2 + 5c + 10)  [discriminant 25 - 40 = -15 < 0 => UNIQUE real root c = -5/2!]
    #   Tr(Q_c*H^2) = 4*(c + 5/2)
    states5 = exterior_states(5, parity=0)
    for c_num in range(-10, 11):
        c = Fraction(c_num, 2)
        t1 = sum(len(S) + c for S in states5)
        t3 = sum((len(S) + c) ** 3 for S in states5)
        th = sum((len(S) + c) * (((1 if 0 in S else 0) - (1 if 1 in S else 0)) ** 2) for S in states5)
        assert t1 == 16 * (c + Fraction(5, 2))
        assert t3 == 16 * (c + Fraction(5, 2)) * (c * c + 5 * c + 10)
        assert th == 8 * (c + Fraction(5, 2))
    print("\n  [EXACT POLYNOMIAL IDENTITIES VERIFIED FOR N = 5]:")
    print("    Tr(Q_c)     = 16*(c + 5/2)")
    print("    Tr(Q_c*H^2) =  8*(c + 5/2)")
    print("    Tr(Q_c^3)   = 16*(c + 5/2)*(c^2 + 5c + 10)   [disc = -15 < 0 => c = -5/2 is UNIQUE real root!]")
    print("    Charge-conjugation / own-opposite law Q(5 - k) = -Q(k) => (5 - k + c) = -(k + c) => c = -5/2 UNIQUELY!")
    print("    Berezin half-density law on d(theta_1...theta_5): scales as e^{5i*alpha} => half-density shifts vacuum by -5/2!")
    print("    WAIT: Notice ALSO that at N = 7 in D = 4, c = -7/2 cancels ALL D=4 anomalies (0, 0, 0),")
    print("          AND at N = 7 in D = 8, Tr((2Q)^5) = 0, Tr((2Q)^3 H^2) = 0, Tr(2Q H^4) = 0 -> ANOMALY-FREE IN D=8 TOO!")


def audit_row2565_d2_t1():
    print("\n" + "=" * 92)
    print("AUDIT 2: ROW 2565 (M191 CORRECTION) — N = 5, D = 2 WITH t = 1 LETTER TURNED (-4, 1, 1, 1, 1)")
    print("=" * 92)
    # In D = 2 dimensions, perturbative anomalies are:
    #   deg 0 (gravitational): Tr_chiral(1) = n_+ - n_-
    #   deg 2 (pure gauge):    Tr_chiral(H^2) for every Cartan generator H of unbroken S(U(t) x U(5-t))!
    # Check ALL t = 0..5 for N = 5, Lambda^even(C^5) in D = 2!
    states5 = exterior_states(5, parity=0)
    for t in range(6):
        hands = [(S, 1 if sum(1 for i in S if i < t) % 2 == 0 else -1) for S in states5]
        grav0 = sum(h for _, h in hands)
        # Check ALL traceless Cartan vectors of SU(5) (since diagonal T commutes with all Cartan generators!)
        # Wait: in D=2, chiral gauge anomaly is Tr_chiral(H^2) for EVERY generator H of the unbroken group S(U(t)xU(5-t))!
        # Test a basis of diagonal traceless vectors (which span the Cartan of S(U(t) x U(5-t))!):
        vecs = [[1,-1,0,0,0],[0,1,-1,0,0],[0,0,1,-1,0],[0,0,0,1,-1],[1,1,1,1,-4],[1,2,3,-1,-5]]
        deg2_vals = [sum(h * (sum(v[i] for i in S) ** 2) for S, h in hands) for v in vecs]
        # Also check if spectrum is CHIRAL in D = 2:
        # In D = 2 (D = 4k+2), conjugate of left-handed R is LEFT-handed R^*, so R_+ and R_- are vector-like
        # iff R_+ == R_- as representations (NOT R_+ == R_-^*!).
        # For t = 1 (split 1 + 4, SU(4) x U(1)_Y with Y = diag(-4, 1, 1, 1, 1)):
        #   a = 0 (hand +1): (Lambda^0, Y=0) + (Lambda^2, Y=2) + (Lambda^4, Y=4)  [dim 1 + 6 + 1 = 8]
        #   a = 1 (hand -1): (Lambda^1, Y=-3) + (Lambda^3, Y=-1)                 [dim 4 + 4 = 8]
        #   R_+ != R_- (different SU(4) reps AND different Y charges!) => GENUINELY CHIRAL IN D = 2!!
        ok_d2 = (grav0 == 0) and all(x == 0 for x in deg2_vals)
        print(f"  N=5, D=2, t={t} (split {t}+{5-t}): grav(deg0)={grav0:+3d}, max|Tr(H^2)|={max(abs(x) for x in deg2_vals):3d} -> {'PASS (ANOMALY-FREE CHIRAL IN D=2!)' if ok_d2 else 'FAIL'}")


def audit_section3_plain_copies():
    print("\n" + "=" * 92)
    print("AUDIT 3: B2130 SECTION 3 — PLAIN COPIES SU(3)_fam & U(3)_fam ANOMALY CHECK (SU(5) vs SM)")
    print("=" * 92)
    # 1. SU(5) with 3 copies of 16 = 10 (+) 5-bar (+) 1, each block assigned 3 (+1) or 3-bar (-1) of SU(3)_fam:
    su5_sums = sorted({10 * s10 + 5 * s5 + 1 * s1 for s10, s5, s1 in product((1, -1), repeat=3)})
    print(f"  SU(5) blocks (10, 5, 1) with +-1 in SU(3)_fam: possible A(SU(3)_fam^3) = {su5_sums} (0 in list? {0 in su5_sums})")
    assert 0 not in su5_sums

    # 2. Direct SM blocks: Q(3,2,1/6)[6], u^c(3*,1,-2/3)[3], d^c(3*,1,1/3)[3], L(1,2,-1/2)[2], e^c(1,1,1)[1], nu^c(1,1,0)[1]
    #    Check ALL assignments s in {+1, -1}^6 for:
    #      (a) SU(3)_fam^3 == 0  (6 sQ + 3 su + 3 sd + 2 sL + 1 se + 1 snu == 0)
    #      (b) Mixed U(1)_Y * SU(3)_fam^2 == 0  (sum dim_i * Y_i * 1 == 0 — ALWAYS 0 because Tr(Y)=0!)
    #      (c) ALSO CHECK U(3)_fam = SU(3)_fam x U(1)_fam (where 3 has Q_f = +1 and 3* has Q_f = -1):
    #          Does U(1)_fam ALSO cancel ALL mixed anomalies with SU(3)_c, SU(2)_L, U(1)_Y?!
    sm_blocks = [
        ("Q",  6, Fraction(1, 6), 2, 3),   # (name, dim, Y, T_SU3c_mult=2*(1/2)=1, T_SU2L_mult=3*(1/2)=3/2)
        ("uc", 3, Fraction(-2, 3), 1, 0),  # T_SU3c = 1/2
        ("dc", 3, Fraction(1, 3), 1, 0),   # T_SU3c = 1/2
        ("L",  2, Fraction(-1, 2), 0, 1),  # T_SU2L = 1/2
        ("ec", 1, Fraction(1, 1), 0, 0),
        ("nc", 1, Fraction(0, 1), 0, 0),
    ]
    su3_fam_pass = []
    u3_fam_pass = []
    for signs in product((1, -1), repeat=6):
        # (a) SU(3)_fam^3 (and Tr Q_f, Tr Q_f^3 since s^3 = s)
        a_su3f3 = sum(s * b[1] for s, b in zip(signs, sm_blocks))
        if a_su3f3 != 0:
            continue
        su3_fam_pass.append(signs)
        # Check ALL U(1)_fam mixed anomalies:
        #   Q_f * SU(3)_c^2:  sum s_i * (2*T_3(i))  where Q has 2 doublets -> 2*(1/2)=1, uc -> 1/2, dc -> 1/2
        a_qf_c2 = sum(s * b[3] for s, b in zip(signs, sm_blocks))
        #   Q_f * SU(2)_L^2:  Q has 3 colors -> 3*(1/2), L has 1 -> 1/2
        a_qf_w2 = sum(s * b[4] for s, b in zip(signs, sm_blocks))
        #   Q_f * U(1)_Y^2:   sum s_i * dim_i * Y_i^2
        a_qf_y2 = sum(s * b[1] * (b[2] ** 2) for s, b in zip(signs, sm_blocks))
        #   Q_f^2 * U(1)_Y:   sum (s_i^2) * dim_i * Y_i = Tr(Y) == 0 always!
        a_qf2_y = sum((s ** 2) * b[1] * b[2] for s, b in zip(signs, sm_blocks))
        if a_qf_c2 == 0 and a_qf_w2 == 0 and a_qf_y2 == 0 and a_qf2_y == 0:
            u3_fam_pass.append(signs)
    print(f"  Direct SM (with nu^c): {len(su3_fam_pass)}/64 sign assignments cancel SU(3)_fam^3 (Kribs 2003);")
    print(f"    of those, {len(u3_fam_pass)}/64 ALSO cancel ALL mixed U(1)_fam x SM anomalies (full U(3)_fam anomaly-free!):")
    for s in u3_fam_pass:
        print(f"      signs (Q, uc, dc, L, ec, nc) = {s}")
    # Also check WITHOUT nu^c (15 states):
    sm15_pass = [signs for signs in product((1, -1), repeat=5)
                 if sum(s * b[1] for s, b in zip(signs, sm_blocks[:5])) == 0]
    print(f"  Direct SM (WITHOUT nu^c, 15 states): {len(sm15_pass)}/32 sign assignments cancel SU(3)_fam^3 -> IMPOSSIBLE without nu^c!")
    assert len(sm15_pass) == 0


def audit_section5_p981_reopened():
    print("\n" + "=" * 92)
    print("AUDIT 4: B2130 SECTION 5 — P-981 REOPENED AMONG SOUND 4D WORLDS (N = 5, 7, 9, 11, ...)")
    print("=" * 92)
    # Sound 4D chiral anomaly-free ranks for Lambda^even(C^N): odd N >= 5!
    # f(N) = c * 2^{N-1} - (N^2 - 1)
    # Compare N = 5 (16c - 24) vs N = 7 (64c - 48):
    #   f(5) < f(7) <=> 48c > 24 <=> c > 1/2!
    # Check if for all c > 1/2, f(5) < f(N) for ALL odd N >= 7:
    #   f(N) - f(5) = c*(2^{N-1} - 16) - (N^2 - 25).
    #   Ratio (N^2 - 25)/(2^{N-1} - 16):
    #     N=7: 24/48 = 1/2 = 0.5000
    #     N=9: 56/240 = 7/30 = 0.2333
    #     N=11: 96/1008 = 2/21 = 0.0952 (strictly decreasing!)
    for N in (7, 9, 11, 13):
        crit = Fraction(N * N - 25, 2 ** (N - 1) - 16)
        print(f"  Crossover N = 5 vs N = {N:2d}: c_crit = {crit} = {float(crit):.6f}")
    print("  => Among sound 4D chiral worlds (odd N >= 5), N = 5 is the UNIQUE global minimum iff c > 1/2!")
    hist_c = [
        ("FLFLFLLL", 4.1849), ("LLFFLFFF", 3.6853), ("LLFLFFFF", 2.8339),
        ("LLFLLFLF", 1.7046), ("FFFFFL", 0.9690),
        ("LFLFLFFF", 0.2264), ("LFLFFFF", 0.1492), ("LFLFLF", -0.7218),
    ]
    n5_wins = 0
    for name, c in hist_c:
        if c <= 0:
            best = "none (N -> inf)"
        else:
            best_N = min(range(5, 25, 2), key=lambda N: c * (2 ** (N - 1)) - (N * N - 1))
            best = f"N = {best_N}"
            if best_N == 5:
                n5_wins += 1
        print(f"    {name:>10s} (c_all = {c:+7.4f}): best sound odd N >= 5 -> {best}")
    print(f"  Summary: N = 5 wins on {n5_wins}/8 histories (all with c > 0.5), loses on 3/8 (LFLFLFFF, LFLFFFF, LFLFLF)!")


if __name__ == "__main__":
    audit_section2_letter_counting_force()
    audit_row2565_d2_t1()
    audit_section3_plain_copies()
    audit_section5_p981_reopened()
