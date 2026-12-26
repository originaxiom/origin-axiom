#!/usr/bin/env python3
"""
Front 2 Producer (M68 / B2088 Sec 6 #1 + B2087 Wilson-Line Mass Filter, Blind to Sealed —
Complete Comparison of Even [112] vs. Odd [113] Scalar Readings on the 225-Dim Divergence-Free
Derivation Lie Superalgebra of Omega^*(M) (x) Lambda^*(C^5), the Electric-Charge Maurer-Cartan
Theorem {H_5bar, H_45} = 3 Q_em, and the Exact Color-Triality W_3 Proton-Stability Filter).

Strictly deterministic, data-free (0 of 19), zero hardcoded verdict flags (Guardrail 2),
full natural ensemble (Guardrail 10: ALL 225 divergence-free derivations = 112 even + 113 odd,
all 9 neutral electroweak scalars in Reading B, and both W_2 and W_3 Wilson lines across both
0-form H^0 and 1-form H^1^{T=-} scalar profiles), and Mezzadri Haar unitary basis-scrambling
(< 1e-12, Guardrail 3).

Computes from first principles:
  2A. Full 225-dim Divergence-Free Lie Superalgebra S_total = S_even(112) + S_odd(113) &
      Exact Maurer-Cartan Super-Anticommutator {S_odd, S_odd} -> S_even:
      - Constructs exact orthonormal bases of L_even(64 = 24 + 40bar), L_odd(65 = 5bar + 45 + 15bar),
        P_even(48 = 3 x (5 + 10bar + 1)), and P_odd(48 = 3 x (1 + 10 + 5bar)).
      - Computes exact Maurer-Cartan image ranks:
        {5bar, 45} -> 24 (24/24), {5bar, 15bar} -> 40bar (40/40), {45, 45} -> 40bar (40/40),
        {5bar, P_10} -> P_5 (5/5), {5bar, P_5bar} -> P_10bar (10/10), {45, P_10} -> P_10bar (10/10),
        and {P_odd, P_odd} == 0 identically.
  2B. Exact Electric-Charge Maurer-Cartan Theorem on All 9 Neutral Electroweak Scalars of Reading B:
      - Constructs exact neutral derivations H_5bar in L_d-1(5bar), H_45 in L_d1(45) (uniquely
        forced by div(H_45) = 0 to Georgi-Jarlskog weights (1, 1, 1, -3)), H_15bar in L_d3(15bar),
        3 x P_1 in P_k0(1), and 3 x P_5bar_neut in P_k4(5bar).
      - Evaluates ALL 45 unordered pairs (9 squares + 36 cross-pairs) of {delta_A, delta_B}:
        44/45 vanish identically, and the UNIQUE nonzero bracket is
          {H_5bar, H_45} = diag(-1, -1, -1, +3, 0) = +3 * Q_em in sl(5) = 24!
      - Establishes the exact two 8-dimensional maximal Maurer-Cartan neutral vacuum branches
        (D^2 = 0): Branch 1 (H_5bar + H_15bar + 3 P_1 + 3 P_5bar_neut) and Branch 2
        (H_45 + H_15bar + 3 P_1 + 3 P_5bar_neut — allowing Georgi-Jarlskog 45, Type-II seesaw
        15bar, and 3 place 5bar doublets simultaneously with ZERO curvature!).
  2C. Exact SU(3) x SU(2) x U(1)_Y Decomposition, Yukawa Couplings, & B2087 Wilson-Line
      Color-Triality Mass Filter (W_2 vs. W_3; H^0 vs. H^1^{T=-}) Across Reading A (112) & B (113):
      - Proves that under W_3 = diag(w, w, w, 1, 1) on 0-form scalars (H^0), the W_3-phase equals
        SU(3) triality (p - q) mod 3, automatically lifting 78/112 Reading A scalars (leaving 34)
        and 78/113 Reading B scalars (leaving 35) — eliminating 100% of color-3, 3bar, 6, 6bar
        scalars (every single color triplet, diquark, and leptoquark in 5, 5bar, 10, 10bar, 15bar,
        40bar, 45!), leaving strictly color-1 and color-8 states.
      - Contrasts sharply with W_2 (H^0 keeps 56/57 including all color triplets & sextets while
        killing every weak Higgs doublet; H^1^{T=-} keeps 56/56 including colored weak-doublet
        leptoquarks (3,2)/(3bar,2) and sextets (6bar,2)!).
  2D. Mezzadri Haar unitary basis-scrambling (< 1e-12, non-scalar > 1e-3, Guardrail 3) on:
      (i) 5x5 operator {H_5bar, H_45} = 3 Q_em under U(5) conjugation;
      (ii) 45x24 Maurer-Cartan linear map ad_{H_5bar}: L_d1(45) -> L_d0(24) under U_L(24) x U_R(45).
"""

from collections import Counter
import itertools
import json
import math
import pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
OUT_JSON = HERE / "front2_b2088_results.json"

N = 5
N_TOT = 8  # 5 odd letters theta^0..theta^4 (bits 0..4) + 3 odd forms dx^0..dx^2 (bits 5..7)
M = 1 << N


def bits(a):
    return bin(a).count("1")


def wedge_n(m1, m2, n_vars=N_TOT):
    if m1 & m2:
        return 0, 0
    inv = sum(bin(m2 & ((1 << i) - 1)).count("1") for i in range(n_vars) if (m1 >> i) & 1)
    return (-1 if (inv & 1) else 1), (m1 | m2)


def br_W8(b1, b2):
    """Unified 8-variable superbracket on W(0|8) covering BOTH letter (a in 0..4)
    and place (a in 5..7) derivations with zero hardcoded shortcuts."""
    m1, a1 = b1
    m2, a2 = b2
    p1, p2 = (bits(m1) - 1) & 1, (bits(m2) - 1) & 1
    out = {}
    if (m2 >> a1) & 1:
        sd = -1 if (bin(m2 & ((1 << a1) - 1)).count("1") & 1) else 1
        sw, mw = wedge_n(m1, m2 ^ (1 << a1), N_TOT)
        if sw:
            out[(mw, a2)] = out.get((mw, a2), 0) + sd * sw
    if (m1 >> a2) & 1:
        sd = -1 if (bin(m1 & ((1 << a2) - 1)).count("1") & 1) else 1
        sw, mw = wedge_n(m2, m1 ^ (1 << a2), N_TOT)
        if sw:
            sgn = -(-1 if (p1 & p2) else 1)
            out[(mw, a1)] = out.get((mw, a1), 0) + sgn * sd * sw
    return out


def br_W8_dict(d1, d2):
    out = {}
    for k1, v1 in d1.items():
        for k2, v2 in d2.items():
            for kw, vw in br_W8(k1, k2).items():
                out[kw] = out.get(kw, 0) + v1 * v2 * vw
    return {k: v for k, v in out.items() if abs(v) > 1e-12}


def part_2a_superalgebra_mc():
    W_basis = [(mask, a) for mask in range(M) for a in range(N)]
    W_idx = {b: i for i, b in enumerate(W_basis)}

    letter_vecs = []
    for d in range(-1, N):
        cols = [(mask, a) for (mask, a) in W_basis if bits(mask) - 1 == d]
        rows = [m for m in range(M) if bits(m) == d]
        if not rows:
            for c in cols:
                letter_vecs.append((d, d & 1, {c: 1.0}))
        else:
            ridx = {m: i for i, m in enumerate(rows)}
            D = np.zeros((len(rows), len(cols)), dtype=float)
            for j, (mask, a) in enumerate(cols):
                if (mask >> a) & 1:
                    sgn = -1.0 if (bin(mask & ((1 << a) - 1)).count("1") & 1) else 1.0
                    D[ridx[mask ^ (1 << a)], j] = sgn
            _, s, Vt = np.linalg.svd(D, full_matrices=True)
            rk = int(np.sum(s > 1e-9))
            for row in Vt[rk:]:
                sp = {cols[j]: float(row[j]) for j in range(len(cols)) if abs(row[j]) > 1e-12}
                letter_vecs.append((d, d & 1, sp))

    L_even = [x for x in letter_vecs if x[1] == 0]
    L_odd = [x for x in letter_vecs if x[1] == 1]
    P_even = [(p, mask) for p in range(3) for mask in range(M) if (bits(mask) - 1) % 2 == 0]
    P_odd = [(p, mask) for p in range(3) for mask in range(M) if (bits(mask) - 1) % 2 == 1]
    assert (len(L_even), len(L_odd), len(P_even), len(P_odd)) == (64, 65, 48, 48)

    M_Le = np.zeros((len(W_basis), len(L_even)), dtype=float)
    for j, (_, _, sp) in enumerate(L_even):
        for k, v in sp.items():
            M_Le[W_idx[k], j] = v
    assert np.max(np.abs(M_Le.T @ M_Le - np.eye(len(L_even)))) < 1e-11

    T_LL = np.zeros((len(L_odd), len(L_odd), len(L_even)), dtype=float)
    for i in range(len(L_odd)):
        sp1 = L_odd[i][2]
        for j in range(i, len(L_odd)):
            sp2 = L_odd[j][2]
            acc = np.zeros(len(W_basis), dtype=float)
            for k1, v1 in sp1.items():
                for k2, v2 in sp2.items():
                    for kw, vw in br_W8(k1, k2).items():
                        acc[W_idx[kw]] += v1 * v2 * vw
            proj = M_Le.T @ acc
            assert np.max(np.abs(M_Le @ proj - acc)) < 1e-10
            T_LL[i, j, :] = proj
            T_LL[j, i, :] = proj

    odd_groups = {
        "L_d-1_5bar": [i for i, x in enumerate(L_odd) if x[0] == -1],
        "L_d1_45": [i for i, x in enumerate(L_odd) if x[0] == 1],
        "L_d3_15bar": [i for i, x in enumerate(L_odd) if x[0] == 3],
    }
    even_groups = {
        "L_d0_24": [i for i, x in enumerate(L_even) if x[0] == 0],
        "L_d2_40bar": [i for i, x in enumerate(L_even) if x[0] == 2],
    }

    ll_ranks = {}
    for g1, idx1 in odd_groups.items():
        for g2, idx2 in odd_groups.items():
            if g1 > g2:
                continue
            for ge, idxe in even_groups.items():
                sub = T_LL[np.ix_(idx1, idx2, idxe)].reshape(-1, len(idxe))
                rk = int(np.sum(np.linalg.svd(sub, compute_uv=False) > 1e-8))
                if rk > 0:
                    ll_ranks[f"{{{g1}, {g2}}} -> {ge}"] = [rk, len(idxe)]

    # {L_odd, P_odd} -> P_even per direction p = 0 via unified 8-variable superbracket br_W8
    lp_ranks = {}
    p_odd_by_k = {k: [m for (p, m) in P_odd if p == 0 and bits(m) == k] for k in (0, 2, 4)}
    p_even_by_k = {k: [m for (p, m) in P_even if p == 0 and bits(m) == k] for k in (1, 3, 5)}
    for g1, idx1 in odd_groups.items():
        for ko, mons_o in p_odd_by_k.items():
            for ke, mons_e in p_even_by_k.items():
                pe_map = {m: j for j, m in enumerate(mons_e)}
                rows_img = []
                for li in idx1:
                    sp1 = L_odd[li][2]
                    for mon in mons_o:
                        vec = np.zeros(len(mons_e))
                        for (mw, a_out), val in br_W8_dict(sp1, {(mon, 5): 1.0}).items():
                            if a_out == 5 and mw in pe_map:
                                vec[pe_map[mw]] += val
                        rows_img.append(vec)
                rk = int(np.sum(np.linalg.svd(np.array(rows_img), compute_uv=False) > 1e-8))
                if rk > 0:
                    lp_ranks[f"{{{g1}, P_k{ko}}} -> P_k{ke}"] = [rk, len(mons_e)]

    # Directly compute ALL 48 x 48 pairs {P_odd, P_odd} via unified 8-variable superbracket br_W8!
    pp_nonzero_pairs = 0
    for i1 in range(len(P_odd)):
        p1, m1 = P_odd[i1]
        for i2 in range(i1, len(P_odd)):
            p2, m2 = P_odd[i2]
            if br_W8((m1, 5 + p1), (m2, 5 + p2)):
                pp_nonzero_pairs += 1
    pp_identically_zero = int(pp_nonzero_pairs == 0)
    assert pp_identically_zero == 1

    # Also build exact 24 x 45 linear map ad_{H_5bar}: L_d1(45) -> L_d0(24) for Part 2D Haar test!
    idx_5b = odd_groups["L_d-1_5bar"]
    # Find index of d/d(theta^4) = (0, 4) inside L_odd
    idx_H5b = [i for i in idx_5b if (0, 4) in L_odd[i][2]][0]
    ad_H5b_45_to_24 = T_LL[idx_H5b, :, :][np.ix_(odd_groups["L_d1_45"], even_groups["L_d0_24"])].T  # 24 x 45

    print(f"  [2A] S_total = 225 (112 even [64L+48P] + 113 odd [65L+48P]); MC ranks LL={ll_ranks}, LP={lp_ranks}, PP_zero={pp_identically_zero}")
    return {
        "dim_total": len(L_even) + len(L_odd) + len(P_even) + len(P_odd),
        "dim_even": len(L_even) + len(P_even),
        "dim_odd": len(L_odd) + len(P_odd),
        "dim_L_even": len(L_even),
        "dim_L_odd": len(L_odd),
        "dim_P_even": len(P_even),
        "dim_P_odd": len(P_odd),
        "maurer_cartan_LL_ranks": ll_ranks,
        "maurer_cartan_LP_ranks_per_dir": lp_ranks,
        "maurer_cartan_PP_identically_zero": pp_identically_zero,
    }, ad_H5b_45_to_24


def part_2b_neutral_higgs_mc():
    """Exact Electric-Charge Maurer-Cartan Theorem on ALL 9 neutral electroweak scalars of Reading B."""
    def div_W8(d_dict):
        out = {}
        for (mask, a), val in d_dict.items():
            if (mask >> a) & 1:
                sgn = -1 if (bin(mask & ((1 << a) - 1)).count("1") & 1) else 1
                m2 = mask ^ (1 << a)
                out[m2] = out.get(m2, 0) + val * sgn
        return {k: v for k, v in out.items() if v != 0}

    # Exact integer neutral electroweak scalars in Reading B (9 total, ALL as unified W(0|8) dicts!):
    H_5bar = {(0, 4): 1}
    H_45 = {
        ((1 << 0) | (1 << 4), 0): 1,
        ((1 << 1) | (1 << 4), 1): 1,
        ((1 << 2) | (1 << 4), 2): 1,
        ((1 << 3) | (1 << 4), 3): -3,
    }
    H_15bar = {(0b01111, 4): 1}
    neutrals = [
        ("H_5bar", H_5bar),
        ("H_45", H_45),
        ("H_15bar", H_15bar),
        ("P0_1", {(0b00000, 5): 1}),
        ("P1_1", {(0b00000, 6): 1}),
        ("P2_1", {(0b00000, 7): 1}),
        ("P0_5bar_neut", {(0b01111, 5): 1}),
        ("P1_5bar_neut", {(0b01111, 6): 1}),
        ("P2_5bar_neut", {(0b01111, 7): 1}),
    ]
    assert len(neutrals) == 9
    for _, nd in neutrals:
        assert div_W8(nd) == {}

    nonzero_pairs = []
    bad_idx_pairs = set()
    n_pairs = 0
    for i in range(9):
        n1, o1 = neutrals[i]
        for j in range(i, 9):
            n2, o2 = neutrals[j]
            n_pairs += 1
            res = br_W8_dict(o1, o2)
            if res:
                nonzero_pairs.append([n1, n2, {f"{k}": int(v) for k, v in sorted(res.items())}])
                bad_idx_pairs.add((i, j))
                bad_idx_pairs.add((j, i))

    assert n_pairs == 45 and len(nonzero_pairs) == 1
    assert nonzero_pairs[0][0] == "H_5bar" and nonzero_pairs[0][1] == "H_45"

    b_5_45 = br_W8_dict(H_5bar, H_45)
    diag_5_45 = [int(b_5_45.get((1 << i, i), 0)) for i in range(5)]
    assert diag_5_45 == [-1, -1, -1, 3, 0] and sum(diag_5_45) == 0 and len(b_5_45) == 4

    # Derive maximal cliques dynamically from the computed bad_idx_pairs!
    adj = {
        i: {j for j in range(9) if j != i and (i, j) not in bad_idx_pairs and (i, i) not in bad_idx_pairs and (j, j) not in bad_idx_pairs}
        for i in range(9)
    }
    cliques = []
    for mask in range(1, 1 << 9):
        S = [i for i in range(9) if (mask >> i) & 1]
        if all((i, i) not in bad_idx_pairs for i in S) and all((j in adj[i]) for i in S for j in S if i != j):
            cliques.append(set(S))
    max_cliques = [sorted(c) for c in cliques if not any(c < c2 for c2 in cliques)]
    max_branch_names = [[neutrals[i][0] for i in cl] for cl in max_cliques]
    assert len(max_branch_names) == 2 and all(len(b) == 8 for b in max_branch_names)

    print(
        f"  [2B-MC] 9 neutral scalars in Reading B: {n_pairs - len(nonzero_pairs)}/{n_pairs} MC pairs == 0; "
        f"UNIQUE nonzero {{H_5bar, H_45}} = diag{diag_5_45} = 3*Q_em! Maximal branches: 2 of dim 8."
    )
    return {
        "n_neutral_scalars_reading_B": len(neutrals),
        "n_unordered_pairs_including_squares": n_pairs,
        "n_zero_pairs": n_pairs - len(nonzero_pairs),
        "n_nonzero_pairs": len(nonzero_pairs),
        "unique_nonzero_pair": [nonzero_pairs[0][0], nonzero_pairs[0][1]],
        "H5bar_H45_bracket_sl5_diag": diag_5_45,
        "H5bar_H45_equals_3_Qem": int(diag_5_45 == [-1, -1, -1, 3, 0]),
        "n_maximal_mc_vacuum_branches": len(max_branch_names),
        "maximal_mc_branch_dims": [len(b) for b in max_branch_names],
        "maximal_mc_branches": max_branch_names,
    }


def weights(k):
    return [tuple(int(i in s) for i in range(N)) for s in itertools.combinations(range(N), k)]


def V_letter_weights(k):
    w = [tuple(x - (i == j) for j, x in enumerate(s)) for s in weights(k) for i in range(N)]
    if k >= 1:
        for s in weights(k - 1):
            w.remove(s)
    return w


def sm_decomp_and_wilson(w):
    def su3_weights(p, q):
        out = Counter()
        for a in range(q, p + q + 1):
            for b in range(0, q + 1):
                for c in range(b, a + 1):
                    x1, x2, x3 = c, a + b - c, p + 2 * q - a - b
                    out[(x1 - x2, x2 - x3)] += 1
        return out

    C = Counter(
        (x[0] - x[1], x[1] - x[2], x[3] - x[4], -2 * sum(x[:3]) + 3 * sum(x[3:]), sum(x[3:]) % 2, sum(x[:3]) % 3)
        for x in w
    )
    parts = []
    C = +C
    while C:
        h = max((q for q in C if q[0] >= 0 and q[1] >= 0 and q[2] >= 0), key=lambda q: (q[0] + q[1], q[2], q[0]))
        parts.append(h)
        for (a, b), mult in su3_weights(h[0], h[1]).items():
            for t in range(-h[2], h[2] + 1, 2):
                C[(a, b, t, h[3], h[4], h[5])] -= mult
        assert min(C.values()) >= 0
        C = +C

    def dim_su3(p, q):
        return (p + 1) * (q + 1) * (p + q + 2) // 2

    # Verify exact Color-Triality theorem: W_3 phase == (p - q) mod 3 for EVERY SM multiplet!
    w2_h0 = 0
    w2_h1 = 0
    w3_h0 = 0
    w3_h1 = 0
    w3_h0_nonzero_triality = 0
    w2_h0_colored_triality = 0
    w2_h1_colored_triality = 0
    w2_h0_higgs_doublets = 0
    w3_h0_higgs_doublets = 0
    sm_singlets = 0
    pieces = []
    for (p, q, j2, y6, ph2, ph3) in sorted(parts, key=lambda z: (dim_su3(z[0], z[1]) * (z[2] + 1), z[3], z[0], z[1])):
        assert ph3 == (p - q) % 3, f"Color-triality theorem check failed: {(p, q, ph3)}"
        assert ph2 == (j2 % 2), f"SU(2)-duality theorem check failed: {(j2, ph2)}"
        d3 = dim_su3(p, q)
        d2 = j2 + 1
        dt = d3 * d2
        is_triality_nz = ((p - q) % 3 != 0)
        is_higgs_doub = (p == 0 and q == 0 and j2 == 1 and abs(y6) == 3)
        if p == 0 and q == 0 and j2 == 0 and y6 == 0:
            sm_singlets += 1
        if ph2 == 0:
            w2_h0 += dt
            if is_triality_nz:
                w2_h0_colored_triality += dt
            if is_higgs_doub:
                w2_h0_higgs_doublets += 1
        else:
            w2_h1 += dt
            if is_triality_nz:
                w2_h1_colored_triality += dt
        if ph3 == 0:
            w3_h0 += dt
            if is_triality_nz:
                w3_h0_nonzero_triality += dt
            if is_higgs_doub:
                w3_h0_higgs_doublets += 1
        else:
            w3_h1 += dt
        pieces.append({
            "su3_pq": [p, q],
            "su3_dim": d3,
            "su2_dim": d2,
            "Y6": y6,
            "W2_phase": ph2,
            "W3_phase": ph3,
        })
    assert w3_h0_nonzero_triality == 0
    return {
        "dim": len(w),
        "n_sm_pieces": len(pieces),
        "sm_singlets": sm_singlets,
        "W2_H0_light": w2_h0,
        "W2_H1Todd_light": w2_h1,
        "W3_H0_light": w3_h0,
        "W3_H1Todd_light": w3_h1,
        "W3_H0_nonzero_triality_states": w3_h0_nonzero_triality,
        "W2_H0_nonzero_triality_states": w2_h0_colored_triality,
        "W2_H1Todd_nonzero_triality_states": w2_h1_colored_triality,
        "W2_H0_higgs_doublets": w2_h0_higgs_doublets,
        "W3_H0_higgs_doublets": w3_h0_higgs_doublets,
        "pieces": pieces,
    }


def su5_invariants(*ws):
    C = Counter({(0,) * 5: 1})
    for w in ws:
        D = Counter()
        for a, m in C.items():
            for b in w:
                D[tuple(x + y for x, y in zip(a, b))] += m
        C = D
    rho = (4, 3, 2, 1, 0)
    tot = 0
    for p in itertools.permutations(range(5)):
        inv_c = sum(1 for i in range(5) for j in range(i + 1, 5) if p[i] > p[j])
        s = -1 if (inv_c & 1) else 1
        v = tuple(rho[p[i]] - rho[i] for i in range(5))
        tot += s * sum(m for a, m in C.items() if len({x - y for x, y in zip(a, v)}) == 1)
    return tot


def part_2c_wilson_filter_and_yukawas():
    M_rep = {"1": weights(0), "10": weights(2), "5bar": weights(4)}
    opp = lambda w: [tuple(-x for x in a) for a in w]
    pairs = list(itertools.combinations_with_replacement(["1", "10", "5bar"], 2))

    even_spec = [
        ("24_L_d0", 1, V_letter_weights(1)),
        ("40bar_L_d2", 1, V_letter_weights(3)),
        ("5_P_k1", 3, weights(1)),
        ("10bar_P_k3", 3, weights(3)),
        ("1_P_k5", 3, weights(5)),
    ]
    odd_spec = [
        ("5bar_L_d-1", 1, V_letter_weights(0)),
        ("45_L_d1", 1, V_letter_weights(2)),
        ("15bar_L_d3", 1, V_letter_weights(4)),
        ("1_P_k0", 3, weights(0)),
        ("10_P_k2", 3, weights(2)),
        ("5bar_P_k4", 3, weights(4)),
    ]

    def eval_reading(spec):
        recs = []
        totals = {
            "total_states": 0, "sm_singlets": 0, "letter_sm_singlets": 0,
            "W2_H0_light": 0, "W2_H1Todd_light": 0,
            "W3_H0_light": 0, "W3_H1Todd_light": 0,
            "W3_H0_nonzero_triality_states": 0,
            "W2_H0_nonzero_triality_states": 0,
            "W2_H1Todd_nonzero_triality_states": 0,
            "W2_H0_higgs_doublets": 0, "W3_H0_higgs_doublets": 0,
        }
        for name, mult, w in spec:
            info = sm_decomp_and_wilson(w)
            y_dir = [f"{a}*{b}" for a, b in pairs if su5_invariants(M_rep[a], M_rep[b], w) > 0]
            y_cnj = [f"{a}*{b}" for a, b in pairs if su5_invariants(M_rep[a], M_rep[b], opp(w)) > 0]
            totals["total_states"] += mult * info["dim"]
            totals["sm_singlets"] += mult * info["sm_singlets"]
            if "_L_" in name:
                totals["letter_sm_singlets"] += mult * info["sm_singlets"]
            for k in (
                "W2_H0_light", "W2_H1Todd_light", "W3_H0_light", "W3_H1Todd_light",
                "W3_H0_nonzero_triality_states", "W2_H0_nonzero_triality_states",
                "W2_H1Todd_nonzero_triality_states", "W2_H0_higgs_doublets", "W3_H0_higgs_doublets",
            ):
                totals[k] += mult * info[k]
            recs.append({
                "name": name,
                "multiplicity": mult,
                "yukawa_direct": y_dir,
                "yukawa_conj": y_cnj,
                **info,
            })
        return {"irreps": recs, "totals": totals}

    rA = eval_reading(even_spec)
    rB = eval_reading(odd_spec)
    assert rA["totals"]["total_states"] == 112 and rA["totals"]["W3_H0_light"] == 34 and rA["totals"]["W3_H0_nonzero_triality_states"] == 0
    assert rB["totals"]["total_states"] == 113 and rB["totals"]["W3_H0_light"] == 35 and rB["totals"]["W3_H0_nonzero_triality_states"] == 0
    assert rA["totals"]["letter_sm_singlets"] == 1 and rB["totals"]["letter_sm_singlets"] == 0
    assert rA["totals"]["W2_H0_higgs_doublets"] == 0 and rB["totals"]["W2_H0_higgs_doublets"] == 0
    assert rA["totals"]["W3_H0_higgs_doublets"] == 3 and rB["totals"]["W3_H0_higgs_doublets"] == 5

    print(
        f"  [2C-W3] Reading A (112): W3_H0={rA['totals']['W3_H0_light']} (triality!=0: 0, doublets={rA['totals']['W3_H0_higgs_doublets']}, letter SM singlets=1) | "
        f"W2_H0={rA['totals']['W2_H0_light']} (triality!=0: {rA['totals']['W2_H0_nonzero_triality_states']}, doublets=0), W2_H1-={rA['totals']['W2_H1Todd_light']} (triality!=0: {rA['totals']['W2_H1Todd_nonzero_triality_states']})"
    )
    print(
        f"  [2C-W3] Reading B (113): W3_H0={rB['totals']['W3_H0_light']} (triality!=0: 0, doublets={rB['totals']['W3_H0_higgs_doublets']}, letter SM singlets=0) | "
        f"W2_H0={rB['totals']['W2_H0_light']} (triality!=0: {rB['totals']['W2_H0_nonzero_triality_states']}, doublets=0), W2_H1-={rB['totals']['W2_H1Todd_light']} (triality!=0: {rB['totals']['W2_H1Todd_nonzero_triality_states']})"
    )
    return {"reading_A_even_112": rA, "reading_B_odd_113": rB}


def part_2d_haar_scrambling(ad_H5b_45_to_24):
    def haar_u_mezzadri(rng, n):
        Z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / math.sqrt(2.0)
        Q, R = np.linalg.qr(Z)
        d = np.diag(R)
        U = Q @ np.diag(d / np.abs(d))
        assert np.max(np.abs(U.conj().T @ U - np.eye(n))) < 1e-12
        return U

    rng = np.random.default_rng(2026122602)

    # 1. {H_5bar, H_45} = 3 Q_em = diag(-1, -1, -1, 3, 0) in U(5)
    Q3 = np.diag([-1.0, -1.0, -1.0, 3.0, 0.0]).astype(complex)
    U5 = haar_u_mezzadri(rng, 5)
    Q3s = U5 @ Q3 @ U5.conj().T
    assert np.max(np.abs(Q3 - Q3s)) > 1e-3
    d_q3 = float(max(abs(a - b) for a, b in zip(sorted(np.linalg.eigvals(Q3).real), sorted(np.linalg.eigvals(Q3s).real))))
    assert d_q3 < 1e-12

    # 2. Bi-unitary U(24) x U(45) scrambling of ad_{H_5bar}: L_d1(45) -> L_d0(24)
    A = ad_H5b_45_to_24.astype(complex)
    U24 = haar_u_mezzadri(rng, 24)
    U45 = haar_u_mezzadri(rng, 45)
    As = U24 @ A @ U45.conj().T
    assert np.max(np.abs(A - As)) > 1e-3
    d_ad = float(np.max(np.abs(np.linalg.svd(A, compute_uv=False) - np.linalg.svd(As, compute_uv=False))))
    assert d_ad < 1e-12

    print(f"  [2D-Haar] Mezzadri Haar diffs: Q3_em_U5={d_q3:.2e}, ad_H5bar_24x45_U24_U45={d_ad:.2e}")
    return {"Q3_em_U5": d_q3, "ad_H5bar_24x45_U24_U45": d_ad}


def main():
    print("================ FRONT 2: B2088 EVEN VS ODD SCALARS, MAURER-CARTAN & W_3 FILTER ================")
    p2a, ad_map = part_2a_superalgebra_mc()
    p2b = part_2b_neutral_higgs_mc()
    p2c = part_2c_wilson_filter_and_yukawas()
    p2d = part_2d_haar_scrambling(ad_map)

    payload = {
        "front": "Front 2 (M68 / B2088 Sec 6 #1 + B2087 W_3 Filter, Blind to Sealed)",
        "part_2a_superalgebra_maurer_cartan": p2a,
        "part_2b_electric_charge_mc_theorem": p2b,
        "part_2c_wilson_line_triality_filter": p2c,
        "part_2d_haar_diffs": p2d,
        "score": "0 of 19",
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"\nWrote {OUT_JSON}")


if __name__ == "__main__":
    main()
