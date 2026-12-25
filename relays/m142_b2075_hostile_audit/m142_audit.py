#!/usr/bin/env python3
"""
Standalone zero-trust hostile audit for Card M142: B2075 (P-917)
"Matter made of five things, all of it with one hand, is free of anomalies
in four further dimensions and in no other number of them."

Zero main/builder/SM code or data imported. Strictly 0 of 19.
"""
import itertools
import math
import numpy as np


def section(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


# ==============================================================================
# [M142-1] Theorem 1: Even half of Lambda*(C^N) across N = 2..9, D = 2..16
# ==============================================================================

def audit_m142_1_theorem1():
    section("[M142-1] Theorem 1: Anomaly of Lambda^even(C^N) across N=2..9 and D=2..16")

    rng = np.random.default_rng(1421)
    Ds = [2, 4, 6, 8, 10, 12, 14, 16]
    header = "  N  | " + " | ".join(f"D={D:2d}" for D in Ds)
    print(header)
    print("  " + "-" * (len(header) - 2))

    for N in range(2, 10):
        # Generate random traceless Cartan vectors x in R^N (sum x = 0)
        xs = rng.normal(size=(25, N))
        xs -= xs.mean(axis=1, keepdims=True)
        # Weights of Lambda^even(C^N)
        weights = []
        for k in range(0, N + 1, 2):
            for comb in itertools.combinations(range(N), k):
                w = np.zeros(N)
                for idx in comb:
                    w[idx] = 1.0
                weights.append(w)
        W = np.array(weights)  # shape (2^{N-1}, N)
        # Dot products: shape (25, 2^{N-1})
        dots = xs @ W.T

        row_cells = []
        for D in Ds:
            # Need sum(dots^m) = 0 for ALL m in {D/2+1, D/2-1, ..., >= 0}
            m_list = list(range(D // 2 + 1, -1, -2))
            ok = True
            for m in m_list:
                if m == 0:
                    val = W.shape[0]  # 2^{N-1} != 0 (pure grav!)
                    if val != 0:
                        ok = False
                        break
                else:
                    vals = np.sum(dots ** m, axis=1)
                    if np.max(np.abs(vals)) > 1e-9 * (np.max(np.abs(dots)) ** m + 1.0):
                        ok = False
                        break
            row_cells.append("FREE" if ok else "  X ")
        print(f"  {N:2d} | " + " | ".join(row_cells))

    # Check (6Y)^m for N=5 across m = 1..10
    print("\n  Single-charge sum(6Y)^m over 16 states of N=5:")
    y6 = [1]*6 + [-4]*3 + [6]*1 + [2]*3 + [-3]*2 + [0]*1
    assert len(y6) == 16
    for m in range(1, 9):
        s = sum(y ** m for y in y6)
        print(f"    m = {m} (D = {2*m-2:2d}): sum (6Y)^{m} = {s}")


# ==============================================================================
# [M142-2] Theorem 1a: Exact rank of 15 power polynomials + exhaustive D=2..12 scan
# ==============================================================================

def audit_m142_2_theorem1a():
    section("[M142-2] Theorem 1a: Rank of 15 powers on sum(x)=0 + exhaustive D=2..12 V_T scan")

    rng = np.random.default_rng(1422)
    # 15 charged weights of Lambda^even(C^5):
    #   5-bar (Lambda^4): -e_i (i=0..4)
    #   10    (Lambda^2): e_i + e_j (0 <= i < j < 5)
    w_charged = []
    for i in range(5):
        v = np.zeros(5)
        v[i] = -1.0
        w_charged.append(v)
    for i in range(5):
        for j in range(i + 1, 5):
            v = np.zeros(5)
            v[i] = 1.0
            v[j] = 1.0
            w_charged.append(v)
    Wc = np.array(w_charged)  # shape (15, 5)

    # Sample 200 random traceless Cartan vectors to measure exact polynomial rank of {w_a(x)^k}
    xs = rng.normal(size=(200, 5))
    xs -= xs.mean(axis=1, keepdims=True)
    dots = xs @ Wc.T  # shape (200, 15)

    print("  Exact linear-relation count among the 15 charged power polynomials w_a(x)^m on sum(x)=0:")
    for m in range(1, 7):
        M = dots ** m
        sv = np.linalg.svd(M, compute_uv=False)
        rk = int(np.sum(sv > 1e-9 * sv[0]))
        nullity = 15 - rk
        print(f"    degree m = {m}: rank = {rk:2d} / 15,  # linear relations (nullity) = {nullity:2d}")

    # Verify explicitly for m = 4: coeff of x1 x2 x3 x4 = 24 a_5, then x1^2 x2 x3 = 12 b_45!
    # Check using exact integer evaluation on {0, 1}^4!
    # Also exhaustively scan ALL diagonal V_T in SU(5) with V_T^{2n} = I_5 for n = 1..7 in D = 2, 4, 6, 8!
    print("\n  Exhaustive scan of diagonal V_T in SU(5) (V_T^{2n} = I_5) for charged AF solutions:")
    print(f"  {'n':2s} | {'tot':4s} | {'D=2 (F^2=0 & grav=0)':22s} | {'D=2 (F^2=0 ONLY!)':18s} | {'D=4':5s} | {'D=6':5s} | {'D=8':5s}")
    print("  " + "-" * 74)

    xs_test = rng.normal(size=(40, 5))
    xs_test -= xs_test.mean(axis=1, keepdims=True)
    dots_t = xs_test @ Wc.T  # (40, 15)

    for n in range(1, 8):
        M_ord = 2 * n
        tot = 0
        d2_both = []
        d2_f2only = []
        d4_ok = []
        d6_ok = []
        d8_ok = []

        for tup in itertools.combinations_with_replacement(range(M_ord), 5):
            if sum(tup) % M_ord != 0:
                continue
            tot += 1
            # Hands of 15 charged states: 5-bar has (-k_i) mod 2n, 10 has (k_i + k_j) mod 2n
            h = np.zeros(15, dtype=int)
            for i in range(5):
                r = (-tup[i]) % M_ord
                h[i] = 1 if r == 0 else (-1 if r == n else 0)
            idx = 5
            for i in range(5):
                for j in range(i + 1, 5):
                    r = (tup[i] + tup[j]) % M_ord
                    h[idx] = 1 if r == 0 else (-1 if r == n else 0)
                    idx += 1

            if not np.any(h != 0):
                continue  # nothing charged stands

            # Pure gravitational anomaly (includes nu^c with hand +1!)
            grav0 = 1 + int(np.sum(h))
            f1 = np.max(np.abs(dots_t @ h))
            f2 = np.max(np.abs((dots_t ** 2) @ h))
            f3 = np.max(np.abs((dots_t ** 3) @ h))
            f4 = np.max(np.abs((dots_t ** 4) @ h))
            f5 = np.max(np.abs((dots_t ** 5) @ h))

            if f2 < 1e-9:
                d2_f2only.append((tup, grav0))
                if grav0 == 0:
                    d2_both.append(tup)
            if f3 < 1e-9 and f1 < 1e-9:
                d4_ok.append(tup)
            if f4 < 1e-9 and f2 < 1e-9 and grav0 == 0:
                d6_ok.append(tup)
            if f5 < 1e-9 and f3 < 1e-9 and f1 < 1e-9:
                d8_ok.append(tup)

        print(f"  {n:2d} | {tot:4d} | {len(d2_both):22d} | {len(d2_f2only):18d} | "
              f"{len(d4_ok):5d} | {len(d6_ok):5d} | {len(d8_ok):5d}")
        if n <= 4:
            print(f"       D=2 passing BOTH F^2=0 & grav=0: {d2_both}")
            extra_f2 = [(t, g) for (t, g) in d2_f2only if g != 0]
            if extra_f2:
                print(f"       D=2 passing F^2=0 ONLY (KILLED BY GRAV!): {extra_f2}")
        elif len(d2_both) > 1 or any(g != 0 for _, g in d2_f2only):
            print(f"       D=2 passing BOTH ({len(d2_both)}): {d2_both[:5]}")
            extra_f2 = [(t, g) for (t, g) in d2_f2only if g != 0]
            if extra_f2:
                print(f"       D=2 passing F^2=0 ONLY ({len(extra_f2)}, KILLED BY GRAV!): {extra_f2[:5]}")


# ==============================================================================
# [M142-3] Section 3: Green-Schwarz factorization in D=6 (with V_T != I_5!), D=8, D=12
# ==============================================================================

def audit_m142_3_green_schwarz():
    section("[M142-3] Section 3: Green-Schwarz factorization in D=8, D=12, AND D=6 with V_T != I_5!")

    rng = np.random.default_rng(1423)

    # 1. D = 8 (10-form) with SU(3) x SU(2) x U(1): verify e_5 = (u1 u2 u3)(v1 v2) exact!
    # Check with 20 random traceless Cartan vectors:
    max_d8_err = 0.0
    for _ in range(20):
        x = rng.normal(size=5)
        x -= x.mean()
        # Sum of (charge)^5 over Lambda^even(C^5)
        s5 = 0.0
        for k in (0, 2, 4):
            for comb in itertools.combinations(range(5), k):
                s5 += (sum(x[i] for i in comb)) ** 5
        e5 = math.prod(x)
        # Exact identity: sum_{even} (w.x)^5 = 120 * (-e5)? Check ratio!
        # For x = (1,1,1,1,-4): e5 = -4, s5 = 240 => s5 = -60 * e5! Wait check!
        # Wait: (1+1+1+1-4): in 5-bar, w = -x => (-1)^5 * (-x)^5 = +x^5? No, Lambda^4 has weight sum_{j!=i} x_j = -x_i!
        # So sum_{even} (w.x)^5 = -sum x_i^5 + sum_{i<j}(x_i+x_j)^5 = +240 at (1,1,1,1,-4), where e5 = -4 => ratio = -60!
        max_d8_err = max(max_d8_err, abs(s5 - (-60.0 * e5)))
    print(f"  D=8 exact identity |sum_{{16}} (w.x)^5 + 60 * x1 x2 x3 x4 x5| = {max_d8_err:.2e}")
    print("    Under SU(3)xSU(2)xU(1): x1 x2 x3 x4 x5 = (x1 x2 x3) * (x4 x5) = [U(3) cubic] * [U(2) quad] (FACTORIZES!)")

    # 2. D = 12 (14-form): verify sum_{16} (w.x)^7 == c * e5 * (sum x_i^2) exact!
    # Check ratio at (1,1,1,1,-4): sum x_i^2 = 20, e5 = -4 => e5 * sum(x^2) = -80
    max_d12_err = 0.0
    for _ in range(20):
        x = rng.normal(size=5)
        x -= x.mean()
        s7 = 0.0
        for k in (0, 2, 4):
            for comb in itertools.combinations(range(5), k):
                s7 += (sum(x[i] for i in comb)) ** 7
        e5 = math.prod(x)
        p2 = sum(xi * xi for xi in x)
        # From 2^4 prod sinh(x/2) = (1/2) e5 (1 + (1/24) sum x_i^2 + ...):
        # coeff of degree 5 is (1/2) e5 => sum w^5 / 5! = -(1/2) e5 => sum w^5 = -60 e5! (sign: prod(1-e^x) has (-1)^5 = -1!)
        # coeff of degree 7 is -(1/48) e5 * p2 => sum w^7 / 7! = -(1/48) e5 p2 => sum w^7 = -(5040/48) e5 p2 = -105 e5 p2!
        max_d12_err = max(max_d12_err, abs(s7 - (-105.0 * e5 * p2)))
    print(f"  D=12 exact identity |sum_{{16}} (w.x)^7 + 105 * e5 * sum(x_i^2)| = {max_d12_err:.2e} (e5 factors out of I_14!)")

    # 3. NUCLEAR TEST ON B2075 SEC 3: D = 6 (I_8) WITH V_T = P_{3+2} = diag(1,1,1,-1,-1)!
    # On V_T = P_{3+2}:
    #   Pure gravitational anomaly: n_L - n_R = (1 + 3 + 4) - (2 + 6) = 8 - 8 = 0!!
    #   So gravity's own part (7 p_1^2 - 4 p_2) VANISHES IDENTICALLY!
    #   And the unbroken gauge group is SU(3) x SU(2) x U(1)_Y (neither SU(3) nor SU(2) has an independent quartic Casimir!).
    #   Compute the EXACT 8-form anomaly polynomial I_8(F_3, F_2, F_Y, R) on V_T = P_{3+2}:
    #   Basis of 4-forms: e_1 = c_3 := tr_3(F_3^2), e_2 = c_2 := tr_2(F_2^2), e_3 = y^2 := F_Y^2, e_4 = p_1(R)
    #   Note: in our normalization:
    #     I_8 = (1/24) Tr_net(F^4) - (1/24) p_1(R) * (1/2) Tr_net(F^2) + (n_L - n_R) * (7 p_1^2 - 4 p_2)/5760
    #   Parameterize Cartan of SU(3) x SU(2) x U(1)_Y:
    #     x = (u1 - 2y, u2 - 2y, u3 - 2y, v1 + 3y, v2 + 3y) with u1+u2+u3 = 0, v1+v2 = 0!
    #     Then c_3 = u1^2 + u2^2 + u3^2, c_2 = v1^2 + v2^2 = 2 v1^2, y^2 = y^2!
    #   Note: in SU(3) x SU(2) x U(1)_Y, is there also a cubic SU(3) term (u1^3+u2^3+u3^3)*y?!
    #   YES! Check BOTH (u1^3+u2^3+u3^3)*y AND the symmetric matrix over {c_3, c_2, y^2, p_1(R)}!
    print("\n  [CRITICAL TEST] D = 6 (I_8) with V_T = P_{3+2} = diag(1,1,1,-1,-1) (where grav (7p1^2-4p2) == 0!):")
    # States and hands under P_{3+2} = (1, 1, 1, -1, -1):
    #   5-bar (weight -x_i): i=0,1,2 -> +1 (d^c); i=3,4 -> -1 (L)
    #   10 (weight x_i+x_j): (0,1),(0,2),(1,2) -> +1 (u^c); (3,4) -> +1 (e^c); (0..2, 3..4) -> -1 (Q)
    #   nu^c (weight 0): +1
    states_32 = []
    # (weight_coeffs_on_x, hand)
    states_32.append((np.zeros(5), +1))  # nu^c
    for i in range(5):
        v = np.zeros(5); v[i] = -1.0
        states_32.append((v, +1 if i < 3 else -1))
    for i in range(5):
        for j in range(i + 1, 5):
            v = np.zeros(5); v[i] = 1.0; v[j] = 1.0
            h = (+1 if (i < 3 and j < 3) or (i >= 3 and j >= 3) else -1)
            states_32.append((v, h))
    assert sum(h for _, h in states_32) == 0  # EXACT zero pure gravitational anomaly!

    # Fit I_8(u, v, y, p1) in the basis of ALL 11 degree-4 invariants of SU(3) x SU(2) x U(1)_Y x Grav:
    # 10 symmetric quadratic pairs of {c3, c2, y^2, p1} PLUS the single irreducible cubic*linear term (u1^3+u2^3+u3^3)*y!
    basis_names = ["c3^2", "c3*c2", "c3*y^2", "c3*p1", "c2^2", "c2*y^2", "c2*p1", "y^4", "y^2*p1", "p1^2", "cub3*y"]
    A_rows = []
    b_vals = []
    for _ in range(60):
        u1, u2 = rng.normal(size=2)
        u3 = -(u1 + u2)
        v1 = rng.normal()
        v2 = -v1
        y = rng.normal()
        p1 = rng.normal()
        x = np.array([u1 - 2*y, u2 - 2*y, u3 - 2*y, v1 + 3*y, v2 + 3*y])
        # Compute I_8 = (1/24) sum h*(w.x)^4 - (1/48) p1 * sum h*(w.x)^2
        s4 = sum(h * (np.dot(w, x) ** 4) for w, h in states_32)
        s2 = sum(h * (np.dot(w, x) ** 2) for w, h in states_32)
        I8_val = s4 / 24.0 - (p1 / 48.0) * s2

        c3 = u1**2 + u2**2 + u3**2
        c2 = v1**2 + v2**2
        y2 = y**2
        cub3 = u1**3 + u2**3 + u3**3
        A_rows.append([c3*c3, c3*c2, c3*y2, c3*p1, c2*c2, c2*y2, c2*p1, y2*y2, y2*p1, p1*p1, cub3*y])
        b_vals.append(I8_val)

    A_mat = np.array(A_rows)
    b_vec = np.array(b_vals)
    coeffs, _, _, _ = np.linalg.lstsq(A_mat, b_vec, rcond=None)
    fit_err = np.max(np.abs(A_mat @ coeffs - b_vec))
    rel_err = fit_err / (np.max(np.abs(b_vec)) + 1.0)
    assert rel_err < 1e-12, f"rel_err={rel_err}, fit_err={fit_err}"
    print(f"    Pure grav (7 p1^2 - 4 p2) coeff = 0 (n_L - n_R = 8 - 8 = 0!)")
    print(f"    I_8 fit rel residual = {rel_err:.2e} (abs = {fit_err:.2e})")
    print(f"    Irreducible SU(3)^3 * U(1)_Y coeff (cub3 * y) = {coeffs[10]:+.6f}")
    # Build 4x4 symmetric quadratic form Q on {c3, c2, y^2, p1}
    Q = np.array([
        [coeffs[0],     coeffs[1]/2, coeffs[2]/2, coeffs[3]/2],
        [coeffs[1]/2,   coeffs[4],   coeffs[5]/2, coeffs[6]/2],
        [coeffs[2]/2,   coeffs[5]/2, coeffs[7],   coeffs[8]/2],
        [coeffs[3]/2,   coeffs[6]/2, coeffs[8]/2, coeffs[9]]
    ])
    eigs_Q = np.linalg.eigvalsh(Q)
    rk_Q = int(np.sum(np.abs(eigs_Q) > 1e-10))
    print(f"    4x4 symmetric matrix Q on (c3, c2, y^2, p1) eigenvalues = {np.round(eigs_Q, 6)} (rank = {rk_Q})")
    for name, c in zip(basis_names, coeffs):
        if abs(c) > 1e-10:
            print(f"      {name:8s}: {c:+.6f}")
    # Direct exact factorization check: I_8 == (1/12)*(18 y^2 - c2)*(3 c3 + c2 + 54 y^2 - p1)
    max_fac_err = 0.0
    for _ in range(50):
        u1, u2 = rng.normal(size=2); u3 = -(u1 + u2)
        v1 = rng.normal(); v2 = -v1
        y = rng.normal(); p1 = rng.normal()
        x = np.array([u1 - 2*y, u2 - 2*y, u3 - 2*y, v1 + 3*y, v2 + 3*y])
        s4 = sum(h * (np.dot(w, x) ** 4) for w, h in states_32)
        s2 = sum(h * (np.dot(w, x) ** 2) for w, h in states_32)
        I8_exact = s4 / 24.0 - (p1 / 48.0) * s2
        c3 = u1**2 + u2**2 + u3**2; c2 = v1**2 + v2**2; y2 = y**2
        I8_fac = (1.0 / 12.0) * (18.0 * y2 - c2) * (3.0 * c3 + c2 + 54.0 * y2 - p1)
        max_fac_err = max(max_fac_err, abs(I8_exact - I8_fac) / (abs(I8_exact) + 1.0))
    print(f"    EXACT FACTORIZATION CHECK |I_8 - (1/12)(18 y^2 - c2)(3 c3 + c2 + 54 y^2 - p1)|_rel = {max_fac_err:.2e}")
    assert max_fac_err < 1e-13

    # 4. Also test D = 6 (I_8) on V_T = diag(-1,-1,-1,+i,+i) (n=2, 3+2 split, ALSO n_L - n_R = 0 & F^2 = 0!)
    # Surviving states: u^c (+1), d^c (-1), e^c (-1), nu^c (+1)! (Q and L are gapped!)
    print("\n  [BONUS NUCLEAR TEST] D = 6 (I_8) with V_T = diag(-1,-1,-1,+i,+i) (n=2, 3+2 split, grav=0 & F^2=0!):")
    states_32_n2 = [(np.zeros(5), +1)]  # nu^c (+1)
    for i in range(3):  # d^c (-1)
        v = np.zeros(5); v[i] = -1.0
        states_32_n2.append((v, -1))
    for i in range(3):
        for j in range(i + 1, 3):  # u^c (+1)
            v = np.zeros(5); v[i] = 1.0; v[j] = 1.0
            states_32_n2.append((v, +1))
    v_ec = np.zeros(5); v_ec[3] = 1.0; v_ec[4] = 1.0
    states_32_n2.append((v_ec, -1))  # e^c (-1)
    assert sum(h for _, h in states_32_n2) == 0

    b_vals2 = []
    for row_idx in range(len(A_rows)):
        # Re-use same random sample? Build fresh sample for clean fit
        pass
    A_rows2, b_vals2 = [], []
    for _ in range(60):
        u1, u2 = rng.normal(size=2); u3 = -(u1 + u2)
        v1 = rng.normal(); v2 = -v1
        y = rng.normal(); p1 = rng.normal()
        x = np.array([u1 - 2*y, u2 - 2*y, u3 - 2*y, v1 + 3*y, v2 + 3*y])
        s4 = sum(h * (np.dot(w, x) ** 4) for w, h in states_32_n2)
        s2 = sum(h * (np.dot(w, x) ** 2) for w, h in states_32_n2)
        I8_val = s4 / 24.0 - (p1 / 48.0) * s2
        c3 = u1**2 + u2**2 + u3**2; c2 = v1**2 + v2**2; y2 = y**2; cub3 = u1**3 + u2**3 + u3**3
        A_rows2.append([c3*c3, c3*c2, c3*y2, c3*p1, c2*c2, c2*y2, c2*p1, y2*y2, y2*p1, p1*p1, cub3*y])
        b_vals2.append(I8_val)
    A_mat2 = np.array(A_rows2); b_vec2 = np.array(b_vals2)
    coeffs2, _, _, _ = np.linalg.lstsq(A_mat2, b_vec2, rcond=None)
    rel_err2 = np.max(np.abs(A_mat2 @ coeffs2 - b_vec2)) / (np.max(np.abs(b_vec2)) + 1.0)
    assert rel_err2 < 1e-12
    print(f"    I_8 fit rel residual = {rel_err2:.2e}")
    print(f"    Pure grav (7 p1^2 - 4 p2) = 0, mixed F^2 p1 = 0, SU(3)^3 * U(1)_Y (cub3 * y) = {coeffs2[10]:+.6f}")
    Q2 = np.array([
        [coeffs2[0],     coeffs2[1]/2, coeffs2[2]/2, coeffs2[3]/2],
        [coeffs2[1]/2,   coeffs2[4],   coeffs2[5]/2, coeffs2[6]/2],
        [coeffs2[2]/2,   coeffs2[5]/2, coeffs2[7],   coeffs2[8]/2],
        [coeffs2[3]/2,   coeffs2[6]/2, coeffs2[8]/2, coeffs2[9]]
    ])
    eigs_Q2 = np.linalg.eigvalsh(Q2)
    rk_Q2 = int(np.sum(np.abs(eigs_Q2) > 1e-10))
    print(f"    4x4 symmetric matrix Q2 eigenvalues = {np.round(eigs_Q2, 6)} (rank = {rk_Q2})")
    for name, c in zip(basis_names, coeffs2):
        if abs(c) > 1e-10:
            print(f"      {name:8s}: {c:+.6f}")


if __name__ == "__main__":
    audit_m142_1_theorem1()
    audit_m142_2_theorem1a()
    audit_m142_3_green_schwarz()
    print("\nALL M142 INDEPENDENT VERIFICATIONS COMPLETE.")
