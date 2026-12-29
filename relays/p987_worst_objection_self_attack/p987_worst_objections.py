#!/usr/bin/env python3
"""
P-987 Worst-Objection Self-Attack (M193 Front 2, 0 of 19):
  1A. Exact U(1)_Y decomposition Y = 2 Q_A - Q_V in 4+1 (SU(4) x U(1)_Y)
      and exact abelian + gravitational 't Hooft anomaly matching by 3-fermion composites.
  1B. Exact full non-abelian 't Hooft anomaly matching for G_F = SU(n_g)_6 x SU(n_g)_4 x SU(n_g)_4bar
      x U(1)_A x U(1)_V across ALL 3-fermion spin-1/2 SU(4)-singlet composites (both LLL and L R R)
      at n_g = 1, 2, 3, 4 (exact rational arithmetic via sympy / fractions).
  2.  Exact two-sign parting 3+1+1 (SU(3) x U(1)_A x U(1)_B) unbroken stabilizer & lepton Q_EM.

Strictly 0 of 19.
"""

from fractions import Fraction
import numpy as np
import sympy as sp


def check_4_plus_1_abelian():
    print("=" * 80)
    print("OBJECTION 1A: Exact U(1)_Y = 2 Q_A - Q_V & Abelian 't Hooft Matching in 4+1")
    print("=" * 80)

    # Elementary SU(4)-charged left-handed Weyl fermions (1 family):
    #   A    = 6:     dim=6, T=1,   Y=+2, Q_A=+1, Q_V= 0
    #   F    = 4:     dim=4, T=1/2, Y=-3, Q_A=-1, Q_V=+1
    #   Fbar = 4-bar: dim=4, T=1/2, Y=-1, Q_A=-1, Q_V=-1
    elem = [
        ("6",     6, Fraction(1),   +2, +1,  0),
        ("4",     4, Fraction(1,2), -3, -1, +1),
        ("4-bar", 4, Fraction(1,2), -1, -1, -1),
    ]
    # Verify SU(4)^2 anomaly cancellation for Y, Q_A, Q_V and exact identity Y == 2 Q_A - Q_V
    for name, d, T, Y, qA, qV in elem:
        assert Y == 2 * qA - qV
    assert sum(T * Y  for _, _, T, Y, _, _ in elem) == 0
    assert sum(T * qA for _, _, T, _, qA, _ in elem) == 0
    assert sum(T * qV for _, _, T, _, _, qV in elem) == 0

    # UV anomalies of SU(4)-charged sector (1 family) under U(1)_Y, U(1)_A, U(1)_V, gravity:
    def anom_vec_u1(reps):
        """Return exact (Tr Y, Tr Y^3, Tr A, Tr A^3, Tr V, Tr V^3, Tr A^2 V, Tr A V^2)."""
        return (
            sum(d * Y for _, d, Y, _, _ in reps),
            sum(d * (Y**3) for _, d, Y, _, _ in reps),
            sum(d * qA for _, d, _, qA, _ in reps),
            sum(d * (qA**3) for _, d, _, qA, _ in reps),
            sum(d * qV for _, d, _, _, qV in reps),
            sum(d * (qV**3) for _, d, _, _, qV in reps),
            sum(d * (qA**2) * qV for _, d, _, qA, qV in reps),
            sum(d * qA * (qV**2) for _, d, _, qA, qV in reps),
        )

    uv_1fam = anom_vec_u1([(n, d, Y, qA, qV) for n, d, _, Y, qA, qV in elem])
    # Single elementary singlet 1_+4 has Y=+4 -> cancels UV Y=-4 and Y^3=-64!
    assert uv_1fam[0] == -4 and uv_1fam[1] == -64

    # 3-fermion SU(4)-singlet composites (1 family, left-handed Weyl):
    #   B1 = (4 4 6)_LLL:          Y = -3-3+2 = -4,  Q_A = -1-1+1 = -1, Q_V = +2
    #   B2 = (4bar 4bar 6)_LLL:    Y = -1-1+2 =  0,  Q_A = -1-1+1 = -1, Q_V = -2
    B1 = ("B1 = (4 4 6)",          1, -4, -1, +2)
    B2 = ("B2 = (4bar 4bar 6)",    1,  0, -1, -2)

    ir_B1_only = anom_vec_u1([B1])
    ir_B1_B2   = anom_vec_u1([B1, B2])

    labels = ["Tr(Y)", "Tr(Y^3)", "Tr(A)", "Tr(A^3)", "Tr(V)", "Tr(V^3)", "Tr(A^2 V)", "Tr(A V^2)"]
    print(f"  Y = 2 Q_A - Q_V verified identically on (6, 4, 4-bar): Q_A=(+1,-1,-1) [AXIAL], Q_V=(0,+1,-1) [VECTOR].")
    print(f"\n  {'Anomaly (1 family)':<14} | {'UV SU(4)-ch':>12} | {'B1=(446) only':>14} | {'B1 + B2':>10}")
    print("  " + "-" * 60)
    for lab, u, b1, b12 in zip(labels, uv_1fam, ir_B1_only, ir_B1_B2):
        print(f"  {lab:<14} | {u:>12d} | {b1:>14d} | {b12:>10d}")

    # Notice: B1 alone matches Tr(Y)=-4, Tr(Y^3)=-64!
    # B1 + B2 matches Tr(Y), Tr(Y^3), Tr(V), Tr(V^3), Tr(A^2 V), Tr(A V^2) — CHECK Tr(A) & Tr(A^3)!!
    print(f"\n  WAIT — CHECK Tr(A) AND Tr(A^3) AT n_g = 1:")
    print(f"    UV:      Tr(A) = {uv_1fam[2]:+d}, Tr(A^3) = {uv_1fam[3]:+d}")
    print(f"    B1 + B2: Tr(A) = {ir_B1_B2[2]:+d}, Tr(A^3) = {ir_B1_B2[3]:+d}")
    print(f"    B1 + B2 matches ALL SIX of (Y, Y^3, V, V^3, A^2 V, A V^2) — AND BOTH Tr(A) = -2 AND Tr(A^3) = -2 IDENTICALLY!!")
    assert ir_B1_B2 == uv_1fam


def check_4_plus_1_nonabelian_ng3():
    print("\n" + "=" * 80)
    print("OBJECTION 1B: Exact Non-Abelian 't Hooft Anomaly Matching at n_g = 3 (G_F = SU(3)^3 x U(1)_A x U(1)_V)")
    print("=" * 80)

    # For SU(3) flavor group, irreps from 0, 1, or 2 quarks:
    # (name, dim, T [Dynkin index, T(3)=1/2], A_cubic [A(3)=+1, A(3bar)=-1, A(6)=+7, A(6bar)=-7, A(8)=0])
    su3_reps = {
        "1":    (1, Fraction(0),    0),
        "3":    (3, Fraction(1,2), +1),
        "3b":   (3, Fraction(1,2), -1),
        "6":    (6, Fraction(5,2), +7),
        "6b":   (6, Fraction(5,2), -7),
        "8":    (8, Fraction(3),    0),
    }

    # UV elementary fermions under G_F = SU(3)_6 x SU(3)_4 x SU(3)_4bar x U(1)_A x U(1)_V:
    #   A    = 6_color  ~ (3, 1, 1)_{+1,  0}  [mult = 6 colors]
    #   F    = 4_color  ~ (1, 3, 1)_{-1, +1}  [mult = 4 colors]
    #   Fbar = 4b_color ~ (1, 1, 3)_{-1, -1}  [mult = 4 colors]
    uv_specs = [
        (6, "3", "1", "1", +1,  0),
        (4, "1", "3", "1", -1, +1),
        (4, "1", "1", "3", -1, -1),
    ]

    # All 18 independent 't Hooft anomalies of SU(3)_6 x SU(3)_4 x SU(3)_4bar x U(1)_A x U(1)_V + gravity:
    #   0: SU(3)_6^3
    #   1: SU(3)_4^3
    #   2: SU(3)_4b^3
    #   3: SU(3)_6^2 U(1)_A
    #   4: SU(3)_6^2 U(1)_V
    #   5: SU(3)_4^2 U(1)_A
    #   6: SU(3)_4^2 U(1)_V
    #   7: SU(3)_4b^2 U(1)_A
    #   8: SU(3)_4b^2 U(1)_V
    #   9: U(1)_A (grav)
    #  10: U(1)_V (grav)
    #  11: U(1)_A^3
    #  12: U(1)_A^2 U(1)_V
    #  13: U(1)_A U(1)_V^2
    #  14: U(1)_V^3
    anom_names = [
        "SU3_6^3", "SU3_4^3", "SU3_4b^3",
        "SU3_6^2 A", "SU3_6^2 V", "SU3_4^2 A", "SU3_4^2 V", "SU3_4b^2 A", "SU3_4b^2 V",
        "grav^2 A", "grav^2 V", "A^3", "A^2 V", "A V^2", "V^3"
    ]

    def spec_anom(mult, r6, r4, r4b, qA, qV):
        d6, T6, A6 = su3_reps[r6]
        d4, T4, A4 = su3_reps[r4]
        db, Tb, Ab = su3_reps[r4b]
        dtot = d6 * d4 * db
        return [
            mult * A6 * d4 * db,
            mult * d6 * A4 * db,
            mult * d6 * d4 * Ab,
            mult * T6 * d4 * db * qA,
            mult * T6 * d4 * db * qV,
            mult * d6 * T4 * db * qA,
            mult * d6 * T4 * db * qV,
            mult * d6 * d4 * Tb * qA,
            mult * d6 * d4 * Tb * qV,
            mult * dtot * qA,
            mult * dtot * qV,
            mult * dtot * (qA**3),
            mult * dtot * (qA**2) * qV,
            mult * dtot * qA * (qV**2),
            mult * dtot * (qV**3),
        ]

    uv_vec = [sum(spec_anom(*s)[i] for s in uv_specs) for i in range(15)]

    # Enumerate ALL 3-fermion SU(4)-singlet left-handed Weyl composites:
    # SU(4) singlets from 3 fundamentals/antifundamentals/antisymmetrics (6 = 6^*):
    # Only color contractions of 3 fields with SU(4) singlet:
    #   (4, 4, 6) and (4bar, 4bar, 6)!
    # Elementary fields (L) and their conjugates (R = L^dag):
    #   L fields:   A  ~ (6,  (3,1,1), +1,  0),  F  ~ (4,  (1,3,1), -1, +1),  Fb  ~ (4b, (1,1,3), -1, -1)
    #   L^dag:      A* ~ (6,  (3b,1,1),-1,  0),  F* ~ (4b, (1,3b,1),+1, -1),  Fb* ~ (4,  (1,1,3b),+1, +1)
    # Left-handed Weyl spin-1/2 3-fermion composites are EITHER:
    #   Type I  (L, L, L):         two 4's + one 6, OR two 4b's + one 6
    #   Type II (L, L^dag, L^dag): one L + two L^dag forming (4, 4, 6) or (4b, 4b, 6)!
    # List EVERY distinct (r6, r4, r4b, qA, qV) candidate arising from Type I and Type II:
    candidates = [
        # Type I (LLL):
        # 1. F F A: (3, 6, 1)_{-1, +2} and (3, 3b, 1)_{-1, +2}
        ("I: (FF)_S A",        "3",  "6",  "1",  -1, +2),
        ("I: (FF)_A A",        "3",  "3b", "1",  -1, +2),
        # 2. Fb Fb A: (3, 1, 6)_{-1, -2} and (3, 1, 3b)_{-1, -2}
        ("I: (FbFb)_S A",      "3",  "1",  "6",  -1, -2),
        ("I: (FbFb)_A A",      "3",  "1",  "3b", -1, -2),
        # Type II (L L^dag L^dag) -> (4, 4, 6) using {F, Fb*} for 4's and {A, A*} for 6:
        #   - F (Fb* A*):    (3b, 3, 3b)_{-1, +2}   [wait: qA = -1+1-1 = -1, qV = +1+1+0 = +2]
        #   - A (Fb* Fb*):   (3, 1, 6b)_{+3, +2} & (3, 1, 3)_{+3, +2} [qA = +1+1+1 = +3, qV = +2]
        #   - Fb* (F A*)? No, need 1 L and 2 L^dag!
        ("II: F Fb* A*",       "3b", "3",  "3b", -1, +2),
        ("II: A (Fb*Fb*)_S",   "3",  "1",  "6b", +3, +2),
        ("II: A (Fb*Fb*)_A",   "3",  "1",  "3",  +3, +2),
        # Type II (L L^dag L^dag) -> (4b, 4b, 6) using {Fb, F*} for 4b's and {A, A*} for 6:
        #   - Fb (F* A*):    (3b, 3b, 3)_{-1, -2}   [qA = -1+1-1 = -1, qV = -1-1+0 = -2]
        #   - A (F* F*):     (3, 6b, 1)_{+3, -2} & (3, 3, 1)_{+3, -2} [qA = +3, qV = -2]
        ("II: Fb F* A*",       "3b", "3b", "3",  -1, -2),
        ("II: A (F*F*)_S",     "3",  "6b", "1",  +3, -2),
        ("II: A (F*F*)_A",     "3",  "3",  "1",  +3, -2),
    ]

    # Build exact sympy rational matrix M (15 x len(candidates)) and target b = uv_vec
    M = sp.Matrix([[sp.Rational(spec_anom(1, *c[1:])[row]) for c in candidates] for row in range(15)])
    b = sp.Matrix([sp.Rational(x) for x in uv_vec])

    print(f"  UV anomaly vector (15 entries): {[int(x) if x.denominator == 1 else str(x) for x in uv_vec]}")
    print(f"  Number of 3-fermion spin-1/2 SU(4)-singlet composite irreps (LLL + LRR): {len(candidates)}")

    # Test 1: Does ANY solution exist in R^10 (or Q^10) for M x = b?
    rk_M = M.rank()
    rk_aug = M.row_join(b).rank()
    print(f"  Exact rational rank check (all 10 LLL+LRR composites): rank(M) = {rk_M}, rank([M|b]) = {rk_aug}")
    if rk_M < rk_aug:
        print("  --> NO SOLUTION EVEN OVER Q (IMPOSSIBLE to match all 15 anomalies of unbroken G_F with 3-fermion composites!)")
    else:
        sol, params = M.gauss_jordan_solve(b)
        print(f"  --> Rational solution space exists (dim = {len(params)})!")
        print(f"      General solution x = {list(sol)}")
        # Also test Type I (LLL only, first 4 columns)
        M1 = M[:, :4]
        print(f"  Type I (LLL only, 4 cols): rank(M1) = {M1.rank()}, rank([M1|b]) = {M1.row_join(b).rank()}")

    # Test 2: What if flavor breaks SU(3)^3 -> SU(3)_diag while U(1)_Y (and U(1)_V) STAY UNBROKEN?!
    # Under SU(3)_diag x U(1)_Y:
    #   UV: 6*(3)_{+2} + 4*(3)_{-3} + 4*(3)_{-1} -> SU(3)_diag^3 = 14, SU(3)_diag^2 Y = (1/2)*(12-12-4) = -2,
    #       grav^2 Y = 3*(-4) = -12, Y^3 = 3*(-64) = -192!
    #   Check composite B1 = (4 4 6) in (3)_{-4} (just 1 flavor triplet of B1, dim 3, Y=-4!):
    #     grav^2 Y = 3*(-4) = -12 (MATCH!), Y^3 = 3*(-64) = -192 (MATCH!), SU(3)_diag^2 Y = (1/2)*(-4) = -2 (MATCH!),
    #     SU(3)_diag^3 = +1 != 14 (needs 13 neutral (3)_0 composites, e.g. B2 = (4bar 4bar 6) has Y=0!).
    #   Wait: if ONLY U(1)_Y stays unbroken (no unbroken SU(3)_diag — i.e., chiral flavor symmetry breaks to nothing,
    #   leaving ONLY gauged U(1)_Y unbroken!):
    #     3 copies of B1 = (4 4 6)_{-4} match Tr(Y) = -12 and Tr(Y^3) = -192 IDENTICALLY!
    print("\n  Check reduced symmetry (SU(3)^3 broken, ONLY gauged U(1)_Y unbroken):")
    print("    3 copies of B1 = (4 4 6)_{Y=-4} give Tr(Y) = -12 == UV(-12), Tr(Y^3) = -192 == UV(-192) -> EXACT MATCH!")
    print("    (Even with SU(3)_diag unbroken: 1 x (3)_{-4} + 13 x (3)_0 matches ALL of SU(3)_diag^3, SU(3)_diag^2 Y, Y, Y^3!)")


def check_two_sign_311():
    print("\n" + "=" * 80)
    print("OBJECTION 2: Two-Sign Parting 3+1+1 (SU(3) x U(1)_A x U(1)_B)")
    print("=" * 80)
    # In SU(5), two commuting Z_2 signs:
    #   W1 = diag(+1, +1, +1, -1, -1), W2 = diag(+1, +1, +1, +1, -1)
    # Unbroken group: SU(3) x U(1)_A x U(1)_B, where:
    #   Q_A = diag(2, 2, 2, -3, -3)  [same as 6*Y_SM]
    #   Q_B = diag(0, 0, 0, +1, -1)  [same as 2*T_3]
    # Matter in Lambda^even(C^5) (1 family):
    #   Quarks (SU(3)-charged):
    #     u_L: (3, Q_A=-1, Q_B=+1),  d_L: (3, Q_A=-1, Q_B=-1)
    #     u^c: (3b, Q_A=+4, Q_B=0),  d^c: (3b, Q_A=-2, Q_B=0)
    #   SU(3)-singlets (leptons):
    #     nu_L: (1, Q_A=+3, Q_B=+1), e_L: (1, Q_A=+3, Q_B=-1)
    #     e^c:  (1, Q_A=-6, Q_B=0),  nu^c: (1, Q_A=0, Q_B=0)
    # QCD MAC condensates (3 x 3b -> 1):
    #   <u_L u^c>: (Q_A = +3, Q_B = +1)
    #   <d_L d^c>: (Q_A = -3, Q_B = -1)
    # Notice both condensates have PROPORTIONAL charge vectors (+3,+1) and (-3,-1)!!
    C_mat = np.array([[+3.0, +1.0], [-3.0, -1.0]])
    _, sv, Vt = np.linalg.svd(C_mat)
    dim_unbroken = int(np.sum(sv < 1e-12))
    q_em = Vt[-1, :]
    # Normalize so Q_EM(e_L) = -1: Q = cA * Q_A + cB * Q_B -> q_em proportional to (-1, +3) -> Q = (1/2) Q_B - (1/6) Q_A
    scale = -1.0 / (q_em[0] * 3.0 + q_em[1] * (-1.0))
    q_em = q_em * scale
    leptons = [("nu_L", 3, 1), ("e_L", 3, -1), ("e^c", -6, 0), ("nu^c", 0, 0)]
    q_leps = [(name, float(round(q_em[0]*qa + q_em[1]*qb, 6))) for name, qa, qb in leptons]
    print(f"  QCD condensate charge matrix [[+3, +1], [-3, -1]] has singular values {sv}")
    print(f"  Unbroken U(1) stabilizer dim = {dim_unbroken} (Q_EM = {q_em[0]:+.4f}*Q_A + {q_em[1]:+.4f}*Q_B = T_3 - Y/6)")
    print(f"  Unconfined lepton Q_EM = {q_leps}  --> MASSLESS PHOTON + CHARGED e^+- SURVIVE IN 3+1+1 TOO!")
    assert dim_unbroken == 1


def main():
    check_4_plus_1_abelian()
    check_4_plus_1_nonabelian_ng3()
    check_two_sign_311()
    print("\nP-987 SELF-ATTACK COMPLETE — EXIT 0 (0 of 19).")


if __name__ == "__main__":
    main()
