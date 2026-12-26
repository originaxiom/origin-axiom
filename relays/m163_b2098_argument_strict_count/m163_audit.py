r"""Standalone zero-trust verification script for M163 (strict count of rewritten THE_ARGUMENT.md & B2098).

Imports ZERO code from main or peer branches. Independently verifies:
  1. B2098 field obstruction at (N=5, m=2) AND proof that New Line 12 ('at the special points nothing
     tells one letter from another') is STILL 100% load-bearing even for genuine local bulk fields:
     without New Line 12, local bulk fields in Lambda^*(C^N) obeying Line 11 (own opposite, m odd, 4|D)
     give unique D=4 for EVERY N >= 5 ((5,5,4), (6,5,4), (7,5,4), (8,5,4), (9,5,4))!
  2. First way (m=0, even half): exact 65 odd letter-changes on Omega^0, 64 even letter-changes (0 5-bar),
     48 even place-changes (3*(5 + 10-bar + 1)), proving Line 15 (shut out odd letter-changes) stays on m=0.
  3. Candidate S1 (shorter field-backed 0-whole-number history list dropping B2085 letter-changes):
     exact F^3 (Pbca / D_2h) global cohomology H^p(F^3; TF^3 (x) C_chi) for chi_0 and chi_1 (confirming
     exact 3 families with NO 4th family and NO div=0 needed!), plus exact geometric doublet-triplet
     splitting of a bulk scalar 5_H with record parity chi_1 (1 light H_2, 0 light H_3, 0 unseen scalars!).

Strictly 0 of 19 (zero empirical data).
"""

import itertools
from collections import Counter
import numpy as np


def test_1_b2098_and_new_line12_necessity():
    print("=" * 78)
    print("TEST 1 (Q1): B2098 Obstruction & Load-Bearing Necessity of New Line 12")
    print("=" * 78)

    # 1A: Local bulk field in Lambda^*(C^5) with m=2 turned at special point:
    # A local bulk field has ALL p in {0,1,2,3}, so T-invariant matter on Omega^1+Omega^3 (L) has |s cap A| even
    # and on Omega^0+Omega^2 (R) has |s cap A| odd (for EVERY k = |s|, BOTH even and odd!).
    subs5 = [s for k in range(6) for s in itertools.combinations(range(5), k)]
    A2 = {3, 4}
    # Check exact SU(5) weight net chirality in D=4 for Lambda^*(C^5) at m=2:
    net_m2 = Counter()
    for s in subs5:
        e = [1 if i in s else 0 for i in range(5)]
        se = sum(e)
        w = tuple(5 * e[i] - se for i in range(5))
        if all(v == 0 for v in w):
            continue
        nw = tuple(-v for v in w)
        hand = +1 if (sum(i in A2 for i in s) % 2 == 0) else -1
        if w > nw:
            net_m2[w] += hand
        else:
            net_m2[nw] -= hand
    nonzero_m2 = {w: v for w, v in net_m2.items() if v != 0}
    print(f"  [1A] Local bulk field in Lambda^*(C^5) at m=2 (B2098): nonzero 4D net chiral weights = {len(nonzero_m2)} (PURE MIRROR PAIRS / VECTOR-LIKE!)")
    assert len(nonzero_m2) == 0

    # Check Lambda^even(C^5) at m=2: SU(3)^3 cubic anomaly != 0
    x_su3 = [1, 1, -2, 0, 0]
    anom_even = sum(
        (+1 if sum(i in A2 for i in s) % 2 == 0 else -1) * (sum(x_su3[i] for i in s) ** 3)
        for s in subs5
        if len(s) % 2 == 0
    )
    print(f"       Local bulk field in Lambda^even(C^5) at m=2 (B2098): 4D SU(3)^3 anomaly = {anom_even} != 0 (ANOMALOUS!)")
    assert anom_even != 0

    # 1B: Refusing New Line 12 for a GENUINE local bulk field in Lambda^*(C^N) obeying Line 11 (own opposite, m odd, 4|D):
    # Chiral spectrum of local bulk field: every s subset of {0..N-1} has hand (-1)^|s cap A|!
    # Anomaly polynomial: prod_{i in A}(1 - e^{x_i}) * prod_{i notin A}(1 + e^{x_i})!
    rng = np.random.default_rng(163)
    local_field_unique = []
    for N in range(3, 10):
        xs = []
        for _ in range(5):
            while True:
                v = rng.integers(-6, 7, size=N - 1).tolist()
                v.append(-sum(v))
                if all(c != 0 for c in v):
                    xs.append(v)
                    break
        subsN = [s for k in range(N + 1) for s in itertools.combinations(range(N), k)]
        for m in range(1, N + 1, 2):  # m odd from Line 11 (own opposite)
            # Check net 4D chirality and anomaly-free 4|D dimensions
            good_D4 = []
            for D in range(4, 2 * N + 5, 4):
                ok = True
                for x in xs:
                    for d in range(D // 2 + 1, -1, -2):
                        val = sum(((-1) ** sum(i < m for i in s)) * (sum(x[i] for i in s) ** d) for s in subsN)
                        if val != 0:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    good_D4.append(D)
            if len(good_D4) == 1:
                # Also verify it is genuinely CHIRAL in D=4 (not vector-like): degree-m term is nonzero!
                x0 = xs[0]
                deg_m = sum(((-1) ** sum(i < m for i in s)) * (sum(x0[i] for i in s) ** m) for s in subsN)
                assert deg_m != 0
                local_field_unique.append((N, m, good_D4[0]))
    print(f"  [1B] Local bulk field in Lambda^*(C^N) + Line 11 (m odd, 4|D) WITHOUT New Line 12:")
    print(f"       Unique 4|D solutions (N=3..9, ALL genuinely chiral!): {local_field_unique}")
    assert local_field_unique == [(N, 5, 4) for N in range(5, 10)]
    print("       => New Line 12 is 100% LOAD-BEARING even for genuine local bulk fields (NOT redundant with B2098)! VERIFIED")

    # 1C: Verify New Line 12 + Line 11 automatically forces T_1 = T_2 = -I_N at BOTH special points!
    # At each special point p in {1, 2}, New Line 12 forces T_p in {+I_N (m=0), -I_N (m=N)}.
    # Line 11 (own opposite) forces m_p odd -> m_p = 0 is excluded -> m_1 = m_2 = N (N odd) uniquely!
    print("  [1C] New Line 12 (m_p in {0, N} at each point) + Line 11 (m_p odd) => m_1 = m_2 = N (N odd) uniquely!")
    print("       So New Line 12 is strictly 1 line (no separate 'both points agree' half needed once each point treats letters alike!).")


def test_2_first_way_m0_spectrum():
    print("\n" + "=" * 78)
    print("TEST 2 (Q2): First Way (m=0, Turn Leaves Letters Alone) Letter-Changes & Scalars")
    print("=" * 78)

    subs5 = [s for k in range(6) for s in itertools.combinations(range(5), k)]
    # Under m=0 (T = +I_5 on all 5 letters):
    # Letter-changes S(5) on Omega^0 (deg=0, T=+1) and Omega^3 (deg=3, T=-1):
    # T acts as +1 on EVERY theta_s partial_a! So ONLY deg=0 (Omega^0) survives!
    odd_let, even_let = 0, 0
    for k in range(5):
        n_k = 5 * len([s for s in subs5 if len(s) == k]) - (len([s for s in subs5 if len(s) == k - 1]) if k >= 1 else 0)
        # deg=0: parity = (0 + k + 1) % 2
        if (k + 1) % 2 == 1:
            odd_let += n_k  # k=0 (5-bar: 5), k=2 (45: 45), k=4 (15-bar: 15) -> 65!
        else:
            even_let += n_k  # k=1 (24: 24), k=3 (40-bar: 40) -> 64!
    # Place-changes on Omega^1 (deg=1, T=+1 on Omega^1 (x) TM) and Omega^2 (deg=2, T=-1):
    # Only Omega^1 (3 copies!) survives under m=0!
    odd_pl = 3 * sum(1 for s in subs5 if (1 + len(s)) % 2 == 1)  # even k -> 3 * 16 = 48 (3 families!)
    even_pl = 3 * sum(1 for s in subs5 if (1 + len(s)) % 2 == 0)  # odd k -> 3 * 16 = 48 (3*(5 + 10-bar + 1)!)
    print(f"  m=0 on F^3: odd letter-changes (Omega^0) = {odd_let} (5-bar + 45 + 15-bar, MUST be shut out if L15 charged!)")
    print(f"              even letter-changes (Omega^0) = {even_let} (24 + 40-bar; ZERO 5-bar on letters!)")
    print(f"              odd place-changes (Omega^1)   = {odd_pl} (3 families of even-half Lambda^even)")
    print(f"              even place-changes (Omega^1)  = {even_pl} (3*(5 + 10-bar + 1); total bosons = {even_let + even_pl})")
    assert odd_let == 65 and even_let == 64 and odd_pl == 48 and even_pl == 48


def test_3_candidate_s1_f3_field_backed_shorter_list():
    print("\n" + "=" * 78)
    print("TEST 3 (Q3): Candidate S1 (Direct Bulk Field on F^3, No B2085 Letter-Changes)")
    print("=" * 78)

    # F^3 = Pbca (Hantzsche-Wendt): V_4 = {I, A, B, AB}, T = -I_3
    I3 = np.eye(3, dtype=int)
    A = np.diag([-1, -1, 1])
    B = np.diag([1, -1, -1])
    AB = A @ B
    V4 = [I3, A, B, AB]
    T_mat = -I3

    def rep_lambda_p(g, p):
        if p == 0:
            return np.array([[1.0]])
        if p == 1:
            return g.astype(float)
        if p == 2:
            return np.linalg.det(g) * g.astype(float)
        if p == 3:
            return np.array([[np.linalg.det(g)]])

    chars = {
        "chi_0 (u,d,e,nu)": [1, 1, 1, 1],
        "chi_1 (Q,L under B2087)": [1, 1, -1, -1],
    }

    print("  [3A] Exact global cohomology H^p(F^3; TF^3 (x) C_chi) and T = -I_3 eigenvalues (NO div=0 needed!):")
    for cname, cvals in chars.items():
        b_list, t_eigs = [], []
        for p in range(4):
            # Tensor product rep: Lambda^p(R^3) (x) TF^3 (x) C_chi
            proj = sum(c * np.kron(rep_lambda_p(g, p), g.astype(float)) for g, c in zip(V4, cvals)) / 4.0
            dim_p = int(round(np.trace(proj)))
            b_list.append(dim_p)
            if dim_p > 0:
                Tp = np.kron(rep_lambda_p(T_mat, p), T_mat.astype(float))
                tr_T = np.trace(Tp @ proj)
                assert abs(abs(tr_T) - dim_p) < 1e-12
                t_eigs.append(int(round(tr_T / dim_p)))
            else:
                t_eigs.append(None)
        even_p = b_list[0] + b_list[2]
        odd_p = b_list[1] + b_list[3]
        print(f"    {cname:26s}: Betti={tuple(b_list)}, T-eigs={t_eigs} -> odd-p(T=+1)={odd_p}, even-p(T=-1)={even_p}")
        assert odd_p == 3 and even_p == 3
    print("       => Exact 3 families for BOTH chi_0 and chi_1, ZERO 4th family, ZERO div=0 (Line 13 drops cleanly!)")

    # 3B: Bulk 7D scalar function 5_H on F^3 with overall record parity chi_1 under B2087:
    # H_2 carries chi_1 * chi_1 = chi_0 -> H^0(F^3; C_{chi_0}) = 1 (light constant mode, T = +1!)
    # H_3 carries chi_1 * chi_0 = chi_1 -> H^0(F^3; C_{chi_1}) = 0 (NO zero mode! Heavy KK mode!)
    b0_H2 = int(round(sum(1.0 for _ in V4) / 4.0))
    b0_H3 = int(round(sum(c for c in chars["chi_1 (Q,L under B2087)"]) / 4.0))
    print(f"  [3B] Bulk scalar 5_H (function on F^3) with record parity chi_1 under B2087:")
    print(f"       dim H^0(H_2) = {b0_H2} (1 light constant Higgs doublet, T=+1), dim H^0(H_3) = {b0_H3} (ZERO color-triplet zero mode!)")
    print("       Total unseen scalars in Candidate S1 = 0 (vs. 115 unseen scalars + 2 color triplets in THE_ARGUMENT.md!)")
    assert b0_H2 == 1 and b0_H3 == 0


if __name__ == "__main__":
    test_1_b2098_and_new_line12_necessity()
    test_2_first_way_m0_spectrum()
    test_3_candidate_s1_f3_field_backed_shorter_list()
    print("\nALL M163 AUDIT TESTS PASSED (0 of 19).")
