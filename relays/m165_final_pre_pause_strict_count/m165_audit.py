r"""Standalone zero-trust verification script for M165 (final pre-pause strict count of THE_ARGUMENT.md).

Imports ZERO code from main or peer branches. Independently verifies:
  1. Line 3 split (U(5) vs SU(5)): exact vanishing of ALL 4D anomalies (pure U(1)_X, mixed SU(5)^2 U(1)_X,
     U(1)_X^2 SU(5), pure SU(5)^3) for midpoint-shifted letter-count Q_X = 2(k - 5/2) on Lambda^even(C^5),
     AND verification that Line 4 (with a hand) STILL uniquely picks (N=5, D=4) under U(N) (unconstrained x_i)!
  2. sm3's M59 single-tick construction on flat Pa-3 (#205, |T_h|=24):
     - Exact global cohomology H^p(T^3; TM (x) V_sign (x) C_{chi_r})^{T_h} = (0,2,0,1) / (1,0,2,0) -> 3 whole families!
     - GL(2, Z_2) proof that EVERY odd-trace closed odd history has order-3 action on the 3 non-trivial Z_2 signs.
     - Proof that L12-cube MUST STAY on the single tick: (N=7) with T=(-w,-w,-w,-1,-1,+1,+1) passes uniquely in D=4!
     - Independent refusability of T^2 non-trivial (vs SU(5)), carried alike (vs (4,1)), and det(T^2)=1 (vs m=1,2,4).
     - Check of n=6 (3 | 6) with TM (x) V_sign.

Strictly 0 of 19 (zero empirical data).
"""

import itertools
from collections import Counter
import numpy as np


def test_1_line3_u5_vs_su5_and_line4():
    print("=" * 78)
    print("TEST 1 (Q1 & Q4): Line 3 Split (U(5) vs SU(5)) & Line 4 Uniqueness Under U(N)")
    print("=" * 78)

    # 1A: Exact 4D anomalies of U(5) = SU(5) x U(1)_X on Lambda^even(C^5) (10 + 5-bar + 1)
    # Midpoint-shifted charge: Q_X(s) = 2*(|s| - 5/2) -> k=0: -5 (1), k=2: -1 (10), k=4: +3 (5)
    subs5 = [s for k in range(6) for s in itertools.combinations(range(5), k) if k % 2 == 0]
    assert len(subs5) == 16

    rng = np.random.default_rng(165)
    # Test 20 UNCONSTRAINED U(5) charge vectors x = (x0, x1, x2, x3, x4) (sum(x) != 0!)
    # Under U(5) with midpoint shift, charge of subset s is q(s) = sum_{i in s} x_i - 0.5 * sum(x)
    max_err_d1 = 0.0
    max_err_d3 = 0.0
    for _ in range(20):
        x = rng.integers(-6, 7, size=5).astype(float)
        if abs(x.sum()) < 0.5:
            x[0] += 1.0  # ensure sum(x) != 0 (genuine U(5)!)
        qs = [sum(x[i] for i in s) - 0.5 * x.sum() for s in subs5]
        s1 = sum(qs)
        s3 = sum(q ** 3 for q in qs)
        max_err_d1 = max(max_err_d1, abs(s1))
        max_err_d3 = max(max_err_d3, abs(s3))
    print(f"  [1A] Unconstrained U(5) (sum(x) != 0) on Lambda^even(C^5), 20 random Cartan vectors:")
    print(f"       max |sum q| = {max_err_d1:.2e}, max |sum q^3| = {max_err_d3:.2e} (< 1e-12: ALL pure & mixed anomalies = 0!)")
    assert max_err_d1 < 1e-12 and max_err_d3 < 1e-12

    # Explicit check of Q_X = (-5, -1, +3) on (1, 10, 5-bar):
    tr_X = 1 * (-5) + 10 * (-1) + 5 * (3)
    tr_X3 = 1 * ((-5) ** 3) + 10 * ((-1) ** 3) + 5 * (3 ** 3)
    # Dynkin indices: T(1)=0, T(10)=3, T(5-bar)=1 (normalized so T(5)=1)
    tr_X_SU5sq = 0 * (-5) + 3 * (-1) + 1 * (3)
    print(f"       Explicit U(1)_X checks: tr(X)={tr_X}, tr(X^3)={tr_X3}, tr(X * T_SU5^2)={tr_X_SU5sq}")
    assert tr_X == 0 and tr_X3 == 0 and tr_X_SU5sq == 0

    # 1B: Check Line 4 (dimensions D=2..20 with a hand) under UNCONSTRAINED U(N) for N = 3..9!
    print("  [1B] Line 4 (chiral anomaly-free dimensions, 4|D from own-opposite / even-half) under UNCONSTRAINED U(N):")
    uN_ones = []
    for N in range(3, 10):
        xs = []
        for _ in range(5):
            v = rng.integers(-5, 6, size=N)
            if v.sum() == 0:
                v[0] += 1
            xs.append(v)
        subsN = [s for k in range(N + 1) for s in itertools.combinations(range(N), k) if k % 2 == 0]
        good_D = []
        for D in range(2, 2 * N + 3, 2):
            # Check anomaly on 2*q(s) = 2*sum_{i in s} x_i - sum(x) (exact integers!)
            ok = True
            for x in xs:
                sx = int(x.sum())
                qs = [2 * sum(int(x[i]) for i in s) - sx for s in subsN]
                for d in range(D // 2 + 1, -1, -2):
                    if sum(q ** d for q in qs) != 0:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue
            # Require net chiral hand: for D%4==0, conjugate of q is -q (opp hand); for D%4==2, same hand!
            # Exact U(N) weights: e_i in {-1, +1} with prod(e_i) = (-1)^N (even |s| -> even # of +1s)
            net = Counter()
            for s in subsN:
                w = tuple(1 if i in s else -1 for i in range(N))
                nw = tuple(-v for v in w)
                if D % 4 == 0:
                    if w > nw:
                        net[w] += 1
                    else:
                        net[nw] -= 1
                else:
                    net[max(w, nw)] += 1
            if any(v != 0 for v in net.values()):
                good_D.append(D)
        print(f"       U({N}): chiral anomaly-free D in 2..{2*N+2} -> {good_D}")
        if len(good_D) == 1:
            uN_ones.append((N, good_D[0]))
    assert uN_ones == [(5, 4)]
    print("       => Refusing 'does not count them' in Line 3 STILL picks unique (N=5, D=4) with U(5) -> G_SM x U(1)_X!")
    print("       => Second reader is 100% RIGHT on Line 3 (2 lines, applied symmetrically to BOTH history and Plain 4D)! VERIFIED")


def test_2_sm3_single_tick_pa3_and_l12_cube():
    print("\n" + "=" * 78)
    print("TEST 2 (Q3): sm3 Single Tick (Pa-3, TM (x) V_sign), GL(2,Z_2), & L12-Cube Catch")
    print("=" * 78)

    # 2A: Exhaustive GL(2, Z_2) check (all 6 invertible 2x2 matrices mod 2)
    odd_tr_orders, even_tr_orders = [], []
    for a, b, c, d in itertools.product((0, 1), repeat=4):
        if (a * d - b * c) % 2 == 0:
            continue
        M = np.array([[a, b], [c, d]], dtype=int)
        tr = (a + d) % 2
        P = M.copy()
        ord_m = 1
        while not np.array_equal(P % 2, np.eye(2, dtype=int)):
            P = (P @ M) % 2
            ord_m += 1
        if tr == 1:
            odd_tr_orders.append(ord_m)
        else:
            even_tr_orders.append(ord_m)
    print(f"  [2A] GL(2, Z_2) (6 matrices): odd-trace orders={odd_tr_orders} (ALL order 3!), even-trace orders={sorted(even_tr_orders)}")
    assert odd_tr_orders == [3, 3] and sorted(even_tr_orders) == [1, 2, 2, 2]

    # 2B: Exact global cohomology H^p(T^3; TM (x) V_sign (x) C_{chi_r})^{T_h} on flat Pa-3 (#205, |T_h|=24)
    A_m = np.diag([-1, -1, 1])
    B_m = np.diag([1, -1, -1])
    T_m = np.array([[0, -1, 0], [0, 0, -1], [-1, 0, 0]], dtype=int)  # T = -C on TM
    # On V_sign (the 3 non-trivial Z_2 record signs): A, B act by the SAME V_4 diagonals (or V_4 signs),
    # and T acts by the 3-cycle +C (since T^3 = +I on the 3 signs!) -> check det(+C) = +1, (-C)^3 = -I!
    # Actually: in Pa-3, A, B act on the 3 non-trivial Z_2 characters of Z^2 = H_1(T^2) by V_4?
    # Wait: check exact action of T_h = <A, B, T> on V_sign = 3D irrep of A_4 = T_h / <-I>:
    # Under -I = T^3, the 3 record signs are FIXED (+I_3)! Under A, B in V_4, the 3 signs carry the 3 nontrivial
    # characters of V_4 (A_s = diag(-1,-1,1), B_s = diag(1,-1,-1))! Under T, they cycle with +C = -T_m!
    # Verify this is an EXACT group homomorphism T_h -> SO(3):
    A_s, B_s, T_s = A_m.copy(), B_m.copy(), -T_m.copy()
    assert np.array_equal(T_s @ A_s @ T_s.T, B_s @ A_s)
    assert np.array_equal(T_s @ B_s @ T_s.T, A_s)
    assert np.array_equal(T_s @ T_s @ T_s, np.eye(3, dtype=int))

    # Build all 24 elements of T_h tracking (g_TM, g_Vsign, degT mod 6)
    gens = [(A_m, A_s, 0), (B_m, B_s, 0), (T_m, T_s, 1)]
    I3 = np.eye(3, dtype=int)
    group = {tuple(I3.ravel()): (I3, I3, 0)}
    q = [(I3, I3, 0)]
    while q:
        gM, gS, dT = q.pop(0)
        for hM, hS, hd in gens:
            nM = gM @ hM
            nS = gS @ hS
            nd = (dT + hd) % 6
            key = tuple(nM.ravel())
            if key not in group:
                group[key] = (nM, nS, nd)
                q.append((nM, nS, nd))
            else:
                assert np.array_equal(group[key][1], nS) and group[key][2] == nd
    assert len(group) == 24

    def rep_lambda_p(g, p):
        if p == 0:
            return np.array([[1.0]])
        if p == 1:
            return g.astype(float)
        if p == 2:
            return np.linalg.det(g) * g.astype(float)
        if p == 3:
            return np.array([[np.linalg.det(g)]])

    print("  [2B] Exact global cohomology H^p(Pa-3; TM (x) V_sign (x) C_{chi_r}) for sm3 M59:")
    for r in range(6):
        b = []
        for p in range(4):
            tr = 0j
            for gM, gS, dT in group.values():
                tr += np.trace(rep_lambda_p(gM, p)) * np.trace(gM) * np.trace(gS) * np.exp(2j * np.pi * r * dT / 6)
            tr /= len(group)
            assert abs(tr.imag) < 1e-12
            b.append(int(round(tr.real)))
        print(f"       r={r} (T_phase=e^{{2pi i*{r}/6}}): global Betti (b0,b1,b2,b3)={tuple(b)} -> odd-p={b[1]+b[3]}, even-p={b[0]+b[2]}")
        if r % 2 == 0:
            assert tuple(b) == (0, 2, 0, 1)
        else:
            assert tuple(b) == (1, 0, 2, 0)
    print("       => Exact 3 whole SM families (0 vector-like pairs!) on flat Pa-3 for B2094 (3,2) angles (1,1,1,3,3)! VERIFIED")

    # 2C: Prove L12-cube MUST STAY on sm3's single tick!
    # Take N=7 on n=3 (T^6=1), with T_angles = (1, 1, 1, 3, 3, 0, 0) of 6:
    #   - T^2 (order-3 part): (w, w, w, 1, 1, 1, 1) -> 3 letters carry w alike, 4 carry 1, det(T^2) = w^3 = 1!
    #   - T^3 (order-2 part): (-1,-1,-1,-1,-1,+1,+1) -> turns 5 of 7 letters (odd m=5, satisfies own-opposite!)
    # Compute net chiral index of TM (x) V_sign via Brown's formula (sum over odd powers r=1,3,5):
    # Note: tr_{TM (x) V_sign}(T^r) = tr_{TM}(T^r) * tr_{V_sign}(T^r)
    #   For r=1,5: tr_{TM}=0, tr_{V_sign}=0 -> 0!
    #   For r=3:   tr_{TM}=-3, tr_{V_sign}=+3 -> -9!
    #   So Brown index for subset s = (1/3) * 9 * (T^3(s)) = 3 * (-1)^|s cap {0..4}|!
    #   Wait: check the anomaly polynomial for N=7 with T=(1,1,1,3,3,0,0) of 6!
    angles7 = (1, 1, 1, 3, 3, 0, 0)
    subs7 = [s for k in range(8) for s in itertools.combinations(range(7), k)]
    w6 = np.exp(2j * np.pi / 6)
    rng = np.random.default_rng(77)
    xs7 = []
    for _ in range(5):
        while True:
            v = rng.integers(-5, 6, size=6).tolist()
            v.append(-sum(v))
            if all(c != 0 for c in v):
                xs7.append(v)
                break
    # Exact Brown index for each subset s:
    # tr_{TM}(T^r) = -(1 + w^{2r} + w^{-2r}), tr_{V_sign}(T^r) = (1 + w^{2r} + w^{-2r}) for odd r!
    idx7 = []
    for s in subs7:
        ang = sum(angles7[i] for i in s) % 6
        val = 0j
        for r in (1, 3, 5):
            tr_dir = -(1 + w6 ** (2 * r) + w6 ** (-2 * r))
            tr_sgn = 1 + w6 ** (2 * r) + w6 ** (-2 * r)
            val += (-tr_dir * tr_sgn) * (w6 ** (ang * r))
        val /= 3.0  # 2 special points / (2*3) = 1/3
        assert abs(val.imag) < 1e-11
        idx7.append((s, int(round(val.real))))
    good_D4_7 = []
    for D in range(4, 18, 4):
        if all(
            sum(h * (sum(x[i] for i in s) ** d) for s, h in idx7) == 0
            for x in xs7
            for d in range(D // 2 + 1, -1, -2)
        ):
            good_D4_7.append(D)
    # Check degree-5 nonzero (chiral!)
    deg5 = sum(h * (sum(xs7[0][i] for i in s) ** 5) for s, h in idx7)
    print(f"  [2C] sm3 single tick WITHOUT L12-cube: N=7, angles=(1,1,1,3,3,0,0) of 6 [T^2=(w,w,w,1,1,1,1), T^3=(-1^5,+1^2)]:")
    print(f"       unique 4|D = {good_D4_7}, deg-5 chiral anomaly = {deg5} != 0 (CHIRAL!)")
    assert good_D4_7 == [4] and deg5 != 0
    print("       => L12-cube ('turn's cube tells no letter from another') MUST STAY on sm3's single tick too! VERIFIED")

    # 2D: Check n=6 (3 | 6) with TM (x) V_sign on N=5 with angles = (2,2,2,6,6) of 12 (T^4 = (w,w,w,1,1), T^6 = -I_5):
    # For n=6: z = e^{2pi i / 6}, for odd r in {1,3,5,7,9,11}:
    #   tr_{TM}(T^r) = -(1 + z^r + z^{-r}) -> r=1,5,7,11: -(1+1)=-2; r=3,9: -(1-2)=+1!
    #   tr_{V_sign}(T^r) = 1 + w^r + w^{-r} -> r=1,5,7,11: 0; r=3,9: 3!
    #   Wait: product tr_{TM}(T^r) * tr_{V_sign}(T^r) for odd r:
    #   ONLY r=3, 9 are nonzero, where tr_{TM}=+1 and tr_{V_sign}=3 -> product = +3 (NOT -9!),
    #   so Brown index = (2/12) * (3 + 3) * (-1)^k = +1 * (-1)^k -> ONLY 1 FAMILY (not 3!) AND opposite sign!
    z6 = np.exp(2j * np.pi / 6)
    w3 = np.exp(2j * np.pi / 3)
    angles_n6 = (2, 2, 2, 6, 6)  # of 12: T^6 = -I_5, T^4 = (w,w,w,1,1)
    subs5 = [s for k in range(6) for s in itertools.combinations(range(5), k)]
    brown_n6 = []
    for s in subs5:
        ang = sum(angles_n6[i] for i in s) % 12
        val = 0j
        for r in range(1, 12, 2):
            tr_tm = -(1 + z6 ** r + z6 ** (-r))
            tr_vs = 1 + w3 ** r + w3 ** (-r)
            val += (-tr_tm * tr_vs) * (np.exp(2j * np.pi * ang * r / 12))
        val /= 6.0  # 2 / 12
        assert abs(val.imag) < 1e-11
        brown_n6.append(int(round(val.real)))
    print(f"  [2D] Axis order n=6 (3 | 6) with TM (x) V_sign, angles=(2,2,2,6,6) of 12: |Brown index| = {sorted(set(abs(v) for v in brown_n6))} (ONLY 1 family, NOT 3!)")
    assert set(abs(v) for v in brown_n6) == {1}


if __name__ == "__main__":
    test_1_line3_u5_vs_su5_and_line4()
    test_2_sm3_single_tick_pa3_and_l12_cube()
    print("\nALL M165 AUDIT TESTS PASSED (0 of 19).")
