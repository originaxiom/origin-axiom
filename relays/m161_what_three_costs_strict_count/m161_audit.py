r"""Standalone zero-trust verification script for M161 (strict count: what does the three cost?).

Imports ZERO code from main or peer branches. Independently builds and verifies:
  1. 1-Fold S^1/Z_2 derivation algebra (matter, 65 odd letter-changes, 80 bosonic changes + SM irreps)
     and standard 5D Kawamura S^1/Z_2 orbifold (A_mu/A_5, bulk 5_H parity sign, bulk fermions in Lambda^even & Lambda^*).
  2. Matter definitions A (odd place-changes), B (even-half things), and C (all odd changes incl. letters)
     for BOTH directions = 3 (B2095) AND directions = 1 (1-Fold derivation theory) over N = 3..8.
  3. Rule C (cancelling/vector-like dimensions count as anomaly-free) vs Rule H (net chiral hand required)
     over N = 3..10, both SU(N) (even m) and non-SU(N) (odd m).
  4. Two-endpoint Wilson-line check on S^1/Z_2 (Line 12 necessity on 1-Fold).

Strictly 0 of 19 (zero empirical data).
"""

import itertools
from collections import Counter
import numpy as np


def sm_weight(s, a=None):
    e = [0] * 5
    for i in s:
        e[i] += 1
    if a is not None:
        e[a] -= 1
    # Letters 0,1,2 = color (unturned); letters 3,4 = weak (turned)
    return (e[0] - e[1], e[1] - e[2], e[3] - e[4], -2 * sum(e[:3]) + 3 * sum(e[3:]))


def su3_weights(p, q):
    l1, l2, l3 = p + q, q, 0
    W = Counter()
    for a in range(l2, l1 + 1):
        for b in range(l3, l2 + 1):
            for c in range(b, a + 1):
                w1, w2, w3 = c, a + b - c, l1 + l2 + l3 - a - b
                W[(w1 - w2, w2 - w3)] += 1
    return W


def decompose_sm(W_in):
    W = +Counter(W_in)
    out = Counter()
    while W:
        p, q, t, y = max(W, key=lambda w: (w[0] + w[1], w[2], w[0]))
        n = W[(p, q, t, y)]
        for (a, b), mult in su3_weights(p, q).items():
            for j in range(-t, t + 1, 2):
                W[(a, b, j, y)] -= n * mult
        assert min(W.values()) >= 0
        W = +W
        dim3 = (p + 1) * (q + 1) * (p + q + 2) // 2
        name3 = f"{dim3}bar" if q > p else f"{dim3}"
        out[(dim3, name3, t + 1, y)] += n
    return out


def fmt_sm(irreps):
    return ", ".join(
        f"{'' if m == 1 else str(m) + ' '}({nm},{d2})_{{{y6}}}"
        for (_, nm, d2, y6), m in sorted(irreps.items(), key=lambda kv: (-kv[0][0] * kv[0][2], kv[0][3]))
    )


def test_1_one_fold_spectra_and_kawamura():
    print("=" * 78)
    print("TEST 1 (Q1): 1-Fold S^1/Z_2 Derivation Algebra vs Standard 5D Kawamura Orbifold")
    print("=" * 78)

    # Letters 0,1,2 unturned (+1); letters 3,4 turned (-1) -> P = diag(+1,+1,+1,-1,-1) in SU(5)
    def parity_P(s):
        return (-1) ** sum(i >= 3 for i in s)

    subs = [s for k in range(6) for s in itertools.combinations(range(5), k)]

    # (1A) 1-Fold Derivation Algebra: Omega^*(S^1/Z_2) (x) Lambda^*(C^5)
    # Omega^0(S^1): deg=0, T=+1; Omega^1(S^1): deg=1, T=-1; partial_y: T=-1
    # Place-changes: Omega^p (x) Lambda^k (x) partial_y -> T-eigenvalue = (-1)^p * (-1) * parity_P(s)
    #   T-invariant iff parity_P(s) == (-1)^(p+1). Total parity = (p + k) mod 2.
    place_odd = Counter()
    place_even = Counter()
    for p in (0, 1):
        req_P = -1 if p == 0 else +1
        for s in subs:
            if parity_P(s) == req_P:
                if (p + len(s)) % 2 == 1:
                    place_odd[(p, len(s))] += 1
                else:
                    place_even[sm_weight(s)] += 1
    n_place_odd = sum(place_odd.values())
    n_place_even = sum(place_even.values())
    place_even_irreps = decompose_sm(place_even)
    print(f"  [1A] 1-Fold S^1/Z_2 Derivation Algebra (N=5, m=2):")
    print(f"       Odd place-changes (matter): {n_place_odd} states (1 whole SM gen: p=0 odd-k={sum(v for (p,_),v in place_odd.items() if p==0)}, p=1 even-k={sum(v for (p,_),v in place_odd.items() if p==1)})")
    print(f"       Even place-changes (scalars): {n_place_even} states -> {fmt_sm(place_even_irreps)}")
    assert n_place_odd == 16 and n_place_even == 16

    # Letter-changes S(5) on Omega^0 (deg=0, T=+1) and Omega^1 (deg=1, T=-1):
    # Note: identical degree-parity and T-sign to Omega^0 and Omega^3 on B2095!
    let_even = Counter()
    let_odd_total = 0
    for deg, req_P in ((0, +1), (1, -1)):
        for k in range(5):
            subs_k = list(itertools.combinations(range(5), k))
            subs_km1 = list(itertools.combinations(range(5), k - 1)) if k >= 1 else []
            W = Counter()
            for s in subs_k:
                for a in range(5):
                    if parity_P(s) * (-1 if a >= 3 else +1) == req_P:
                        W[sm_weight(s, a)] += 1
            for s in subs_km1:
                if parity_P(s) == req_P:
                    W[sm_weight(s)] -= 1
            W = +W
            if (deg + k + 1) % 2 == 0:
                let_even += W
            else:
                let_odd_total += sum(W.values())
    n_let_even = sum(let_even.values())
    let_even_irreps = decompose_sm(let_even)
    all_even_1fold = let_even + place_even
    all_even_irreps = decompose_sm(all_even_1fold)
    dbl_1fold = sum(m for (d3, _, d2, y6), m in all_even_irreps.items() if d3 == 1 and d2 == 2 and abs(y6) == 3)
    tri_1fold = sum(m for (d3, _, d2, y6), m in all_even_irreps.items() if d3 == 3 and d2 == 1 and abs(y6) == 2)
    print(f"       Odd letter-changes (MUST be shut out!): {let_odd_total} states (IDENTICAL to B2095's 65!)")
    print(f"       Even letter-changes: {n_let_even} states -> {fmt_sm(let_even_irreps)}")
    print(f"       TOTAL 1-Fold ordinary changes: {n_let_even + n_place_even} ({n_let_even} letters + {n_place_even} places = 12 gauge + {n_let_even + n_place_even - 12} scalars)")
    print(f"       1-Fold Higgs-charge doublets: {dbl_1fold} (2 letters + 1 place); colored Higgs-partner triplets: {tri_1fold} (0 letters + 1 place)")
    assert let_odd_total == 65 and n_let_even == 64 and (n_let_even + n_place_even) == 80
    assert dbl_1fold == 3 and tri_1fold == 1

    # (1B) Standard 5D Kawamura Orbifold on S^1/Z_2 (NO derivation algebra):
    print(f"\n  [1B] Standard 5D Kawamura S^1/Z_2 Orbifold (NO derivation algebra):")
    # Gauge A_mu (P-even in 24) and A_5 (P-odd in 24):
    W_Amu, W_A5 = Counter(), Counter()
    for a in range(5):
        for b in range(5):
            if a == b and a == 4:
                continue  # traceless 24: 4 Cartans + 20 roots
            sgn = (-1 if a >= 3 else 1) * (-1 if b >= 3 else 1)
            w = sm_weight((a,), b)
            if sgn == +1:
                W_Amu[w] += 1
            else:
                W_A5[w] += 1
    print(f"       5D Gauge A_mu (P=+1): {sum(W_Amu.values())} states -> {fmt_sm(decompose_sm(W_Amu))}")
    print(f"       5D Gauge A_5  (P=-1): {sum(W_A5.values())} states -> {fmt_sm(decompose_sm(W_A5))} (0 doublets, 0 color triplets!)")
    assert sum(W_Amu.values()) == 12 and sum(W_A5.values()) == 12

    # Bulk 5_H under +P vs -P:
    W_5plus = Counter(sm_weight((i,)) for i in range(5) if (-1 if i >= 3 else 1) == +1)
    W_5minus = Counter(sm_weight((i,)) for i in range(5) if (-1 if i >= 3 else 1) == -1)
    print(f"       Bulk 5_H with +P: {fmt_sm(decompose_sm(W_5plus))} (color triplet ONLY — kills Higgs doublet!)")
    print(f"       Bulk 5_H with -P: {fmt_sm(decompose_sm(W_5minus))} (weak doublet ONLY — Kawamura DT splitting!)")

    # Bulk 5D fermion in Lambda^even(C^5): L has P=+1, R has P=-1!
    # Check 4D SU(3)_c^3 anomaly: weight of color quark is (1,0) -> A(3)=+1, A(3bar)=-1
    # Use trace of (x_0 - x_1)^3 on (x0,x1,x2,x3,x4) = (1, -1, 0, 0, 0) [wait: tr(T3^3)=0 for SU(3), use (1,1,-2,0,0)!]
    x_su3 = [1, 1, -2, 0, 0]
    anom_even_5d = 0
    for s in subs:
        if len(s) % 2 == 0:
            hand = +1 if parity_P(s) == +1 else -1
            anom_even_5d += hand * (sum(x_su3[i] for i in s) ** 3)
    print(f"       Bulk 5D Dirac fermion in Lambda^even(C^5) at (N=5,m=2): SU(3)^3 anomaly (x=(1,1,-2,0,0)) = {anom_even_5d} != 0 (ANOMALOUS!)")
    assert anom_even_5d != 0

    # Bulk 5D Dirac fermion in ALL of Lambda^*(C^5) with intrinsic parity (-1)^k * P:
    # L keeps (-1)^k P = +1; R keeps (-1)^k P = -1 -> check net 4D chirality!
    # Wait: for every s with (-1)^|s| P(s) = +1 (L), its complement s_bar has |s_bar|=5-|s| (opp parity) and P(s_bar)=P(s) (m=2 even!),
    # so (-1)^|s_bar| P(s_bar) = -1 (R), and charge(s_bar) = -charge(s) -> R(s_bar) = L(s)!!
    # WAIT A SECOND! Check BOTH intrinsic parities for Lambda^*(C^5) in 5D!
    for label, sign_fn in [
        ("uniform +P on Lambda^*", lambda s: parity_P(s)),
        ("graded (-1)^|s| P on Lambda^*", lambda s: ((-1) ** len(s)) * parity_P(s)),
    ]:
        # L has sign_fn == +1; R has sign_fn == -1 -> 4D left-handed equivalent charge is +q(L) and -q(R)
        rng = np.random.default_rng(7)
        x = rng.integers(-5, 6, size=4).tolist()
        x.append(-sum(x))
        net_L = Counter()
        for s in subs:
            q = sum(x[i] for i in s)
            if sign_fn(s) == +1:
                net_L[q] += 1
            else:
                net_L[-q] += 1  # right-handed of charge q == left-handed of charge -q!
        # Wait: for net chiral spectrum (L - R_conj = L - L_bar), check c vs -c!
        chiral_net = Counter()
        for q, mult in net_L.items():
            if q > 0:
                chiral_net[q] += mult
            elif q < 0:
                chiral_net[-q] -= mult
        chiral_net = {q: v for q, v in chiral_net.items() if v != 0}
        anom3 = sum(mult * (q ** 3) for q, mult in net_L.items())
        print(f"       Bulk 5D Dirac fermion in Lambda^*(C^5) [{label}]: nonzero chiral states={len(chiral_net)}, cubic_anom={anom3}")


def test_2_and_3_matter_defs_and_ruleC_vs_ruleH():
    print("\n" + "=" * 78)
    print("TEST 2 & 3 (Q3): Matter Defs A/B/C (dirs=3 & dirs=1) and Rule C vs Rule H")
    print("=" * 78)

    rng = np.random.default_rng(99)

    def get_matter(N, m, mode, directions=3):
        # mode 'A': odd place-changes; 'B': even-half things; 'C': all odd changes (places + div-free letters)
        subs = [s for k in range(N + 1) for s in itertools.combinations(range(N), k)]
        sg = lambda s: (-1) ** sum(i < m for i in s)
        M = []
        for s in subs:
            k = len(s)
            if mode == "B":
                if k % 2 == 0:
                    M.append((s, None, +1 if sg(s) == 1 else -1, 1))
                continue
            if k % 2 == 0 and sg(s) == 1:
                M.append((s, None, +1, directions))
            if k % 2 == 1 and sg(s) == -1:
                M.append((s, None, -1, directions))
            if mode == "C":
                for a in range(N):
                    t = sg(s) * (-1 if a < m else 1)
                    if k % 2 == 0 and t == 1:
                        M.append((s, a, -1, 1))
                    if k % 2 == 1 and t == -1:
                        M.append((s, a, +1, 1))
        if mode == "C":
            for s in subs:
                k = len(s) + 1
                if k > N:
                    continue
                if k % 2 == 0 and sg(s) == 1:
                    M.append((s, None, -1, -1))
                if k % 2 == 1 and sg(s) == -1:
                    M.append((s, None, +1, -1))
        return M

    def good_dims(N, m, mode, xs, max_D, require_chiral=False, directions=3):
        M = get_matter(N, m, mode, directions)
        out = []
        for D in range(2, max_D + 1, 2):
            ok = True
            for x in xs:
                q_list = [(sum(x[i] for i in s) - (x[a] if a is not None else 0), h * mult) for s, a, h, mult in M]
                for d in range(D // 2 + 1, -1, -2):
                    if sum(w * (q ** d) for q, w in q_list) != 0:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue
            if require_chiral:
                # Use exact SU(N) weight vectors (zero possibility of accidental integer collisions!)
                net = Counter()
                for s, a, h, mult in M:
                    e = [0] * N
                    for i in s:
                        e[i] += 1
                    if a is not None:
                        e[a] -= 1
                    # Project onto SU(N) Cartan: w_i = N*e_i - sum(e)
                    se = sum(e)
                    wvec = tuple(N * e[i] - se for i in range(N))
                    if all(v == 0 for v in wvec):
                        continue
                    neg_wvec = tuple(-v for v in wvec)
                    w = h * mult
                    if D % 4 == 0:
                        # Conjugation flips hand: (wvec, w) == (-wvec, -w)
                        if wvec > neg_wvec:
                            net[wvec] += w
                        else:
                            net[neg_wvec] -= w
                    else:
                        # D = 2 mod 4: conjugation preserves hand!
                        canon = max(wvec, neg_wvec)
                        net[canon] += w
                if not any(v != 0 for v in net.values()):
                    continue
            out.append(D)
        return out

    # [2A] Compare modes A, B, C for BOTH directions = 3 (B2095) AND directions = 1 (1-Fold Derivation)
    for dirs, label in [(3, "B2095 (directions=3)"), (1, "1-Fold Derivation (directions=1)")]:
        print(f"\n  [2] {label}, SU(N) turns (m even), N = 3..8:")
        for mode, mname in [("A", "A: odd place-changes"), ("B", "B: even-half things"), ("C", "C: all odd changes (places + letters)")]:
            if dirs == 1 and mode == "B":
                continue
            top = 7 if mode == "C" else 8
            ones = []
            for N in range(3, top + 1):
                xs = []
                for _ in range(4):
                    v = rng.integers(-5, 6, size=N - 1).tolist()
                    v.append(-sum(v))
                    xs.append(v)
                for m in range(0, N + 1, 2):
                    r = good_dims(N, m, mode, xs, 2 * N + 2, require_chiral=False, directions=dirs)
                    if len(r) == 1:
                        ones.append((N, m, r[0]))
            print(f"    {mname:40s} -> unique (N,m,D): {ones}")
            if dirs == 3 and mode == "A":
                assert ones == [(5, 0, 4), (5, 2, 4)]
            if dirs == 3 and mode == "B":
                assert ones == [(5, 0, 4), (5, 4, 2), (7, 2, 4), (7, 4, 2)]
            if dirs == 3 and mode == "C":
                assert ones == [(5, 4, 4), (7, 4, 4)]
            if dirs == 1 and mode == "A":
                assert ones == [(5, 0, 4), (5, 2, 4)]

    # [3] Rule C (cancelling dims count) vs Rule H (require net chiral hand) for mode A, N = 3..10
    print("\n  [3] Q3(a) Rule C (literal no-anomaly) vs Rule H (net chiral hand required), N = 3..10:")
    for parity_name, m_parity in [("SU(N) turns (m even)", 0), ("Non-SU(N) turns (m odd)", 1)]:
        ruleC_ones, ruleH_ones = [], []
        for N in range(3, 11):
            xs = []
            for _ in range(4):
                v = rng.integers(-5, 6, size=N - 1).tolist()
                v.append(-sum(v))
                xs.append(v)
            for m in range(m_parity, N + 1, 2):
                rC = good_dims(N, m, "A", xs, 2 * N + 2, require_chiral=False, directions=3)
                rH = good_dims(N, m, "A", xs, 2 * N + 2, require_chiral=True, directions=3)
                if len(rC) == 1:
                    ruleC_ones.append((N, m, rC[0]))
                if len(rH) == 1:
                    ruleH_ones.append((N, m, rH[0]))
        print(f"    {parity_name}:")
        print(f"      Rule C (cancelling dims count):  {ruleC_ones}")
        print(f"      Rule H (net chiral hand asked):  {ruleH_ones}")
        if m_parity == 0:
            assert ruleC_ones == [(5, 0, 4), (5, 2, 4)]
            assert ruleH_ones == [(4, 4, 2), (5, 0, 4), (5, 2, 4), (6, 4, 2), (8, 4, 2), (10, 4, 2)]
        else:
            assert ruleC_ones == [(4, 1, 2), (4, 3, 2)]
            # Under Rule H, EVERY odd N >= 5 with m = 5 gives unique chiral D = 4!
            assert ruleH_ones == [(4, 1, 2), (4, 3, 2), (5, 5, 4), (7, 5, 4), (9, 5, 4)]


def test_4_one_fold_wilson_line_two_endpoints():
    print("\n" + "=" * 78)
    print("TEST 4 (Q1/Q2): S^1/Z_2 Two-Endpoint Check (Wilson Line P_1 != P_2 -> N=7, D=4)")
    print("=" * 78)

    # On S^1/Z_2 with P_1 at y=0 (turning A) and P_2 at y=pi*R (turning B),
    # a 1-fold place-change mode stands globally iff it is invariant under BOTH P_1 and P_2!
    # That is: even k needs |s cap A| even AND |s cap B| even; odd k needs |s cap A| odd AND |s cap B| odd.
    # Identical to B2095 Sec 1a (just multiplicity 1 instead of 3)!
    rng = np.random.default_rng(314)
    xs = []
    for _ in range(5):
        v = rng.integers(-4, 5, size=6).tolist()
        v.append(-sum(v))
        xs.append(v)

    for label, A, B in [
        ("N=7 (0,0,2): A=empty, B={0,1}", set(), {0, 1}),
        ("N=7 (1,1,1): A={0,1}, B={0,2}", {0, 1}, {0, 2}),
        ("N=7 (2,0,2): A={0,1}, B={0,1,2,3}", {0, 1}, {0, 1, 2, 3}),
    ]:
        modes = []
        for k in range(8):
            for s in itertools.combinations(range(7), k):
                pa = sum(i in A for i in s) % 2
                pb = sum(i in B for i in s) % 2
                if pa == pb == k % 2:
                    modes.append((s, -1 if k % 2 else 1))
        good_D = []
        for D in range(2, 18, 2):
            ok = all(
                sum(h * (sum(x[i] for i in s) ** d) for s, h in modes) == 0
                for x in xs
                for d in range(D // 2 + 1, -1, -2)
            )
            if ok:
                good_D.append(D)
        print(f"  S^1/Z_2 with {label}: modes={len(modes)}, unique D={good_D}")
        assert good_D == [4]
    print("  => Line 12 ('no Wilson line along S^1') is 100% load-bearing on 1-Fold too! VERIFIED")


if __name__ == "__main__":
    test_1_one_fold_spectra_and_kawamura()
    test_2_and_3_matter_defs_and_ruleC_vs_ruleH()
    test_4_one_fold_wilson_line_two_endpoints()
    print("\nALL M161 AUDIT TESTS PASSED (0 of 19).")
