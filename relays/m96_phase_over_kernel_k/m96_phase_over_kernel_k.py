#!/usr/bin/env python3
r"""Card M96 (blind, P-900, 0 of 19): One phase over all of K = ker(PGL_2(Z) -> S_4).

1. Uses exact Reidemeister-Schreier abelianization of K = ker(PGL_2(Z) -> O ~= S_4)
   (PGL_2(Z) = <S, U, P | S^2=1, U^3=1, P^2=1, PSP=S, PUP=U^-1>, L = SU, R = SU^-1)
   to prove H_1(K; Z) ~= Z^3 (rank 3, torsion-free), compute the exact S_4 action (3_rot on the
   BCC lattice), and locate [(LP)^3] (and all its conjugates) and [L^4] (and all its conjugates).
2. Exhaustively checks all 125 homomorphisms psi: K -> mu_5 for which every shortest odd run
   carries one whole generation of either hand.
3. Computes the exact action of the tick LP on those psi (orbits and fixed points).
4. Determines the minimum tick-invariant collection of whole-generation copies and its exact
   net generation count on each of the shortest odd runs.
5. Solves the exact continuous-circle hypercharge problem phi: K -> R/Z inside B2056's open
   range (1/6, 1/4) U (3/4, 5/6) AND at its edge {1/4, 3/4}.
6. Evaluates the 3-copy tick-invariant collection across ALL 132 cube-unturned odd runs up to N = 15.
"""

import itertools
import json
import math
import pathlib
from collections import Counter
import numpy as np

REPO = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = pathlib.Path(__file__).resolve().parent


def build_pgl2_to_S4():
    """Exact homomorphism PGL_2(Z) = <S, U, P> -> O ~= S_4 via the common point 2O / {+-I}."""
    UL = (np.eye(2, dtype=complex) - np.array([[0, 1j], [1j, 0]], dtype=complex)) / math.sqrt(2.0)
    UP = (np.array([[0, 1j], [1j, 0]], dtype=complex) + np.array([[0, 1], [-1, 0]], dtype=complex)) / math.sqrt(2.0)
    UR = UP @ UL @ UP.conj().T
    # In PGL_2(Z): S = L R^-1 L, U = S^-1 L = S L, P = P
    US = UL @ UR.conj().T @ UL
    UU = US @ UL

    def psl_eq(A, B):
        return min(np.max(np.abs(A - B)), np.max(np.abs(A + B))) < 1e-10

    assert psl_eq(US @ US, np.eye(2))
    assert psl_eq(UU @ UU @ UU, np.eye(2))
    assert psl_eq(UP @ UP, np.eye(2))
    assert psl_eq(UP @ US @ UP, US)
    assert psl_eq(UP @ UU @ UP, UU.conj().T)
    assert psl_eq(US @ UU, UL)

    def key_s4(M):
        k1 = tuple(int(round(x * 1e5)) for x in np.concatenate([M.real.ravel(), M.imag.ravel()]))
        k2 = tuple(int(round(-x * 1e5)) for x in np.concatenate([M.real.ravel(), M.imag.ravel()]))
        return min(k1, k2)

    gens = {"S": US, "U": UU, "u": UU.conj().T, "P": UP}
    el = [np.eye(2, dtype=complex)]
    idx = {key_s4(el[0]): 0}
    parent = {0: None}
    for g_id in range(24):
        if g_id >= len(el):
            break
        g = el[g_id]
        for gnm in ("S", "U", "P"):
            h = g @ gens[gnm]
            k = key_s4(h)
            if k not in idx:
                idx[k] = len(el)
                el.append(h)
                parent[idx[k]] = (g_id, gnm)
    assert len(el) == 24
    # Right multiplication table on 0..23
    rmul = {gnm: [idx[key_s4(g @ mat)] for g in el] for gnm, mat in gens.items()}
    return el, idx, key_s4, rmul, parent


def reidemeister_schreier_H1():
    """Compute EXACT H_1(K; Z) = Z^3, word -> H_1(K; Z) map, and exact S_4 action via Reidemeister-Schreier."""
    el, idx, key_s4, rmul, parent = build_pgl2_to_S4()
    # Tree edges: (c, gnm) where c -> rmul[gnm][c] is in spanning tree
    tree_edges = set()
    for v, par in parent.items():
        if par is not None:
            u, gnm = par
            tree_edges.add((u, gnm))

    # Schreier generators: all directed edges (c, g) for g in ('S', 'U', 'P') not in tree_edges
    # Map each directed edge (c, g) [and its inverse (c', g^-1)] to a signed generator index (or 0 for tree)
    edge_id = {}
    gen_list = []
    for c in range(24):
        for g in ("S", "U", "P"):
            if (c, g) in tree_edges:
                edge_id[(c, g)] = (0, 0)
            else:
                gid = len(gen_list)
                gen_list.append((c, g))
                edge_id[(c, g)] = (gid, +1)
    n_gens = len(gen_list)
    assert n_gens == 24 * 3 - 23  # 49

    def rewrite_to_vec(start_c, word_str):
        """Rewrite a loop starting at start_c in Schreier generators (abelianized vector in Z^n_gens)."""
        vec = np.zeros(n_gens, dtype=int)
        c = start_c
        for ch in word_str:
            if ch in ("S", "U", "P"):
                gid, sgn = edge_id[(c, ch)]
                if sgn != 0:
                    vec[gid] += sgn
                c = rmul[ch][c]
            elif ch == "u":
                # Reverse of U edge from c_prev to c: c_prev = rmul['u'][c]
                c_prev = rmul["u"][c]
                gid, sgn = edge_id[(c_prev, "U")]
                if sgn != 0:
                    vec[gid] -= sgn
                c = c_prev
            else:
                raise ValueError(ch)
        assert c == start_c, (start_c, word_str, c)
        return vec

    # Build relator matrix from all 24 cosets x 5 relators of PGL_2(Z):
    # S^2, U^3, P^2, P S P S, P U P U  (since S^-1=S, P^-1=P, (PUP)U = 1 <=> PUP = U^-1!)
    relators = ["SS", "UUU", "PP", "PSPS", "PUPU"]
    rows = []
    for c in range(24):
        for rel in relators:
            rows.append(rewrite_to_vec(c, rel))
    Rmat = np.array(rows, dtype=int)

    # Exact integer Smith Normal Form (or unimodular reduction) of Rmat over Z!
    # Using exact Python big-int row/col operations so there is ZERO floating-point error!
    A = [[int(x) for x in r] for r in Rmat]
    m, n = len(A), len(A[0])
    # Track right unimodular matrix V (n x n) such that U A V = D (diagonal) =>
    # rowspace(A) is annihilated by the last (n - r_piv) columns of V: A @ V[:, r_piv:] == 0!
    V = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    r_piv = 0
    for col in range(n):
        while True:
            best = None
            for i in range(r_piv, m):
                for j in range(col, n):
                    val = abs(A[i][j])
                    if val > 0 and (best is None or val < best[0]):
                        best = (val, i, j)
            if best is None:
                break
            _, bi, bj = best
            if bi != r_piv:
                A[r_piv], A[bi] = A[bi], A[r_piv]
            if bj != col:
                for i in range(m):
                    A[i][col], A[i][bj] = A[i][bj], A[i][col]
                for i in range(n):
                    V[i][col], V[i][bj] = V[i][bj], V[i][col]
            if A[r_piv][col] < 0:
                for j in range(col, n):
                    A[r_piv][j] = -A[r_piv][j]
            piv = A[r_piv][col]
            changed = False
            for i in range(r_piv + 1, m):
                if A[i][col] != 0:
                    q = A[i][col] // piv
                    for j in range(col, n):
                        A[i][j] -= q * A[r_piv][j]
                    if A[i][col] != 0:
                        changed = True
            for j in range(col + 1, n):
                if A[r_piv][j] != 0:
                    q = A[r_piv][j] // piv
                    for i in range(r_piv, m):
                        A[i][j] -= q * A[i][col]
                    for i in range(n):
                        V[i][j] -= q * V[i][col]
                    if A[r_piv][j] != 0:
                        changed = True
            if not changed:
                break
        if A[r_piv][col] == 0:
            break
        r_piv += 1

    diag = [A[i][i] for i in range(r_piv)]
    free_rank = n - r_piv
    assert all(d == 1 for d in diag), diag  # Torsion-free!!
    assert free_rank == 3, free_rank
    # Exact projection matrix P_H1 (3 x 49): transpose of last 3 columns of V!
    V_free = np.array([[V[i][j] for j in range(r_piv, n)] for i in range(n)], dtype=int)
    assert np.all(Rmat @ V_free == 0)  # Exact relator annihilation check!
    P_H1 = V_free.T

    def word_to_H1(w_str):
        """Map any word in K (written in S, U, u, P) to its exact vector in H_1(K; Z) ~= Z^3."""
        return P_H1 @ rewrite_to_vec(0, w_str)

    # Helper to convert move words in ('L', 'R', 'P') into ('S', 'U', 'u', 'P'):
    # L = SU, R = Su, P = P
    def move_to_sup(mv_str):
        mp = {"L": "SU", "R": "Su", "P": "P"}
        return "".join(mp[c] for c in mv_str)

    # Compute exact homology classes of (LP)^3 and all its conjugates under S_4, and L^4 and all its conjugates!
    # Also compute exact 3x3 integer matrices of L, P, LP acting by conjugation on H_1(K; Z)!
    # Build coset representative words from spanning tree
    coset_word = [""] * 24
    for v in range(1, 24):
        path = []
        cur = v
        while cur != 0:
            u, gnm = parent[cur]
            path.append(gnm)
            cur = u
        coset_word[v] = "".join(reversed(path))

    def inv_sup(w):
        mp = {"S": "S", "P": "P", "U": "u", "u": "U"}
        return "".join(mp[c] for c in reversed(w))

    # Collect all distinct conjugates of (LP)^3 and L^4 in H_1(K; Z)
    lp3_sup = move_to_sup("LPLPLP")
    l4_sup = move_to_sup("LLLL")
    lp3_orb = sorted(set(tuple(int(x) for x in word_to_H1(cw + lp3_sup + inv_sup(cw))) for cw in coset_word))
    l4_orb = sorted(set(tuple(int(x) for x in word_to_H1(cw + l4_sup + inv_sup(cw))) for cw in coset_word))
    v_lp3 = tuple(int(x) for x in word_to_H1(lp3_sup))
    v_l4 = tuple(int(x) for x in word_to_H1(l4_sup))

    # Change basis of H_1(K; Z) to the canonical BCC coordinates where L^4 conjugates are (+-2,0,0),(0,+-2,0),(0,0,+-2)
    # and (LP)^3 conjugates are (+-1,+-1,+-1)!
    # Pick 3 independent axes from l4_orb (one from each +- pair), oriented so v_lp3 has all positive coords (+1,+1,+1)!
    axes = []
    for v in l4_orb:
        neg_v = tuple(-x for x in v)
        if neg_v not in axes and v not in axes:
            axes.append(v)
    assert len(axes) == 3
    # Express v_lp3 in terms of (axes[0]/2, axes[1]/2, axes[2]/2)
    B_axes = np.array(axes, dtype=float).T / 2.0  # columns are e_1, e_2, e_3
    c_lp3 = np.linalg.solve(B_axes, np.array(v_lp3, dtype=float))
    # Flip signs of axes so c_lp3 = (+1, +1, +1)
    for j in range(3):
        if c_lp3[j] < 0:
            B_axes[:, j] = -B_axes[:, j]
    # Also ensure det(B_axes) > 0 (or match right-handed cube)
    B_inv = np.linalg.inv(B_axes)

    def to_bcc(vec3):
        v = B_inv @ np.array(vec3, dtype=float)
        iv = tuple(int(round(x)) for x in v)
        assert np.max(np.abs(v - np.array(iv))) < 1e-9, (vec3, v)
        return iv

    # Verify ALL lp3_orb map to (+-1, +-1, +-1) and ALL l4_orb map to (+-2, 0, 0), (0, +-2, 0), (0, 0, +-2)!
    bcc_lp3_orb = sorted(set(to_bcc(v) for v in lp3_orb))
    bcc_l4_orb = sorted(set(to_bcc(v) for v in l4_orb))
    assert bcc_lp3_orb == sorted(itertools.product([-1, 1], repeat=3)), bcc_lp3_orb
    assert bcc_l4_orb == [(-2, 0, 0), (0, -2, 0), (0, 0, -2), (0, 0, 2), (0, 2, 0), (2, 0, 0)], bcc_l4_orb

    # Compute exact 3x3 action matrices of L, P, LP in BCC coordinates!
    # Pick 3 basis elements of K: 3 conjugates of (LP)^3 forming a Z-basis
    basis_words = []
    basis_bcc = []
    for cw in coset_word:
        w = cw + lp3_sup + inv_sup(cw)
        b = to_bcc(word_to_H1(w))
        if b in ((1, 1, 1), (1, -1, -1), (-1, 1, -1)) and b not in basis_bcc:
            basis_words.append(w)
            basis_bcc.append(b)
    assert len(basis_words) == 3
    M_bas = np.array(basis_bcc, dtype=float).T

    def action_matrix_bcc(g_sup):
        ig = inv_sup(g_sup)
        imgs = [to_bcc(word_to_H1(g_sup + w + ig)) for w in basis_words]
        M_act = np.array(imgs, dtype=float).T @ np.linalg.inv(M_bas)
        M_int = np.round(M_act).astype(int)
        assert np.max(np.abs(M_act - M_int)) < 1e-9
        return M_int

    M_L = action_matrix_bcc(move_to_sup("L"))
    M_P = action_matrix_bcc(move_to_sup("P"))
    M_LP = action_matrix_bcc(move_to_sup("LP"))
    # Verify M_LP is a 3-cycle of the axes (order 3, det +1, fixes (1,1,1))!
    assert np.array_equal(M_LP @ M_LP @ M_LP, np.eye(3, dtype=int))
    assert int(round(np.linalg.det(M_LP))) == 1
    assert np.array_equal(M_LP @ np.array([1, 1, 1]), np.array([1, 1, 1]))
    assert int(round(np.linalg.det(M_L))) == 1 and int(round(np.linalg.det(M_P))) == 1

    return {
        "free_rank": free_rank,
        "bcc_lp3": to_bcc(v_lp3),
        "bcc_l4": to_bcc(v_l4),
        "bcc_lp3_orbit": bcc_lp3_orb,
        "bcc_l4_orbit": bcc_l4_orb,
        "M_L": M_L, "M_P": M_P, "M_LP": M_LP,
        "word_to_bcc": lambda mv_str: to_bcc(word_to_H1(move_to_sup(mv_str))),
    }


def q2_q3_q4_mu5(H1):
    """Exhaustive check of all 125 homomorphisms psi: K -> mu_5, tick LP orbits, and net counts."""
    # The 4 shortest odd run axes (up to sign): v1=(1,1,1), v2=(1,-1,-1), v3=(-1,1,-1), v4=(-1,-1,1)
    v4_list = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    good_psi = []
    for a, b, c in itertools.product(range(5), repeat=3):
        vals = [(a * v[0] + b * v[1] + c * v[2]) % 5 for v in v4_list]
        if all(r in (2, 3) for r in vals):
            good_psi.append((a, b, c))
    assert len(good_psi) == 6, good_psi

    # Action of tick LP on dual space Hom(K, mu_5): (LP * psi)(v) = psi(LP^-1 v) => M_LP^T (since M_LP is orthogonal!)
    M_LP = H1["M_LP"]
    def act_tick(psi):
        v = (M_LP @ np.array(psi, dtype=int)) % 5
        return tuple(int(x) for x in v)

    fixed = [p for p in good_psi if act_tick(p) == p]
    assert len(fixed) == 0
    # Decompose into orbits
    orbits = []
    seen = set()
    for p in good_psi:
        if p in seen:
            continue
        orb = []
        cur = p
        while cur not in seen:
            seen.add(cur)
            orb.append(cur)
            cur = act_tick(cur)
        orbits.append(orb)
    assert len(orbits) == 2 and all(len(o) == 3 for o in orbits)

    # Net generation count on each of the 4 shortest odd runs for each 3-cycle orbit:
    # r = 2 => hand +1 (or -1), r = 3 => hand -1 (or +1). Convention: hand(r=2) = +1, hand(r=3) = -1.
    orbit_nets = []
    for orb in orbits:
        nets = []
        for v in v4_list:
            net = sum((+1 if (p[0] * v[0] + p[1] * v[1] + p[2] * v[2]) % 5 == 2 else -1) for p in orb)
            nets.append(net)
        orbit_nets.append({"orbit": orb, "net_on_4_shortest_runs": nets})
    return {"total_psi": 125, "good_psi": good_psi, "fixed_by_LP": fixed, "orbits": orbit_nets}


def q5_continuous_circle(H1):
    """Exact analysis of phi: K -> R/Z inside (1/6, 1/4) U (3/4, 5/6) and at the edge {1/4, 3/4}."""
    # Parameterize phi by its values (s1, s2, s3) in [0, 1)^3 on the Z-basis (v1, v2, v3) of H_1(K; Z)!
    # Since v1 + v2 + v3 + v4 = 0, s4 = -(s1 + s2 + s3) mod 1!
    # Check interior: s1, s2, s3, s4 in (1/6, 1/4) U (3/4, 5/6) (i.e. +- (1/6, 1/4) mod 1)
    # Count exact volume and sign-pattern distribution over all 2^4 = 16 sign choices!
    sign_patterns_interior = {}
    for signs in itertools.product([+1, -1], repeat=4):
        # Sum of s_i must be an integer! Each s_i in (1/6, 1/4) if +1 else (-1/4, -1/6).
        lo = sum(1.0 / 6.0 if s > 0 else -1.0 / 4.0 for s in signs)
        hi = sum(1.0 / 4.0 if s > 0 else -1.0 / 6.0 for s in signs)
        # Strict open interval (lo, hi) contains an integer?
        ints = [k for k in range(-2, 3) if lo < k < hi]
        if ints:
            sign_patterns_interior["".join("+" if s > 0 else "-" for s in signs)] = ints
    assert len(sign_patterns_interior) == 6
    assert all(k.count("+") == 2 and k.count("-") == 2 for k in sign_patterns_interior)

    # Check edge {1/4, 3/4}: s1, s2, s3, s4 in {1/4, 3/4} with s1+s2+s3+s4 in Z
    edge_sols = []
    for vals in itertools.product([0.25, 0.75], repeat=4):
        if abs(sum(vals) - round(sum(vals))) < 1e-9:
            edge_sols.append(vals)
    # Tick LP fixes v1 = (1,1,1) and cyclically permutes (v2, v3, v4)!
    edge_fixed = [v for v in edge_sols if v[1] == v[2] == v[3]]
    assert len(edge_sols) == 8 and len(edge_fixed) == 2  # (1/4,1/4,1/4,1/4) and (3/4,3/4,3/4,3/4)!
    return {
        "interior_nonempty_sign_components": sign_patterns_interior,
        "interior_num_components": len(sign_patterns_interior),
        "interior_fixed_by_LP": 0,
        "interior_min_copies": 3,
        "edge_total_solutions": len(edge_sols),
        "edge_fixed_by_LP": [list(v) for v in edge_fixed],
        "edge_min_copies": 1,
    }


def q6_longer_runs(H1, orbit_plus, N_max: int = 15):
    """Evaluate the 3-copy tick-invariant orbit across ALL 132 cube-unturned odd runs up to N = 15."""
    # Reuse M93's enumeration of cube-unturned odd cyclic runs!
    import sys
    sys.path.insert(0, str(REPO / "relays" / "m93_split_at_rest"))
    import m93_split_at_rest as M93
    runs, _ = M93.q1_cube_unturned_runs(N_max=N_max)
    assert len(runs) == 132

    cat_counts = Counter()
    examples = {}
    by_N_whole3 = Counter()
    by_N_tot = Counter()
    for r in runs:
        # Build move string L^{m_1} P ... L^{m_k} P
        mv = "".join("L" * m + "P" for m in r["word"])
        bcc = H1["word_to_bcc"](mv)
        # Check parity: odd run => all 3 coords odd!
        assert all(x % 2 != 0 for x in bcc), (r["word"], bcc)
        # Evaluate each of the 3 copies in orbit_plus:
        whole_hands = []
        n_split = 0
        n_wall = 0
        for p in orbit_plus:
            val = (p[0] * bcc[0] + p[1] * bcc[1] + p[2] * bcc[2]) % 5
            if val == 2:
                whole_hands.append(+1)
            elif val == 3:
                whole_hands.append(-1)
            elif val in (1, 4):
                n_split += 1
            else:
                n_wall += 1
        cat = (len(whole_hands), sum(whole_hands), n_split, n_wall)
        cat_counts[cat] += 1
        by_N_tot[r["N"]] += 1
        if len(whole_hands) == 3:
            by_N_whole3[r["N"]] += 1
        if str(cat) not in examples:
            examples[str(cat)] = {"N": r["N"], "word": r["word"], "bcc": list(bcc)}
    return {
        "total_runs": len(runs),
        "categories_whole_net_split_wall": {str(k): v for k, v in sorted(cat_counts.items())},
        "all_3_whole_by_N": {str(N): [by_N_whole3[N], by_N_tot[N]] for N in sorted(by_N_tot)},
        "examples": examples,
    }


def main():
    H1 = reidemeister_schreier_H1()
    print("=== Q1: EXACT REIDEMEISTER-SCHREIER H_1(K; Z) ===")
    print(f"  H_1(K; Z) = Z^{H1['free_rank']} (torsion-free), realized as BCC lattice (x = y = z mod 2)")
    print(f"  [(LP)^3] = {H1['bcc_lp3']} ; S_4-orbit = {len(H1['bcc_lp3_orbit'])} body diagonals (+-1, +-1, +-1)")
    print(f"  [L^4]    = {H1['bcc_l4']} ; S_4-orbit = {len(H1['bcc_l4_orbit'])} face axes (+-2,0,0), (0,+-2,0), (0,0,+-2)")
    print(f"  Tick M_LP =\n{H1['M_LP']}")

    q234 = q2_q3_q4_mu5(H1)
    print("\n=== Q2, Q3, Q4: psi: K -> mu_5 ===")
    print(f"  Good psi (all 4 shortest runs whole): {len(q234['good_psi'])} of {q234['total_psi']} -> {q234['good_psi']}")
    print(f"  Fixed by tick LP: {len(q234['fixed_by_LP'])}")
    for o in q234["orbits"]:
        print(f"  3-cycle orbit {o['orbit']} -> net on (v1=(LP)^3, v2, v3, v4) = {o['net_on_4_shortest_runs']}")

    q5 = q5_continuous_circle(H1)
    print("\n=== Q5: CONTINUOUS CIRCLE PHASE phi: K -> R/Z ===")
    print(f"  Interior (1/6, 1/4) U (3/4, 5/6): {q5['interior_num_components']} components {list(q5['interior_nonempty_sign_components'].keys())}, fixed by LP = {q5['interior_fixed_by_LP']}, min copies = {q5['interior_min_copies']}")
    print(f"  Edge {{1/4, 3/4}}: {q5['edge_total_solutions']} solutions, fixed by LP = {q5['edge_fixed_by_LP']}, min copies = {q5['edge_min_copies']}")

    q6 = q6_longer_runs(H1, q234["orbits"][0]["orbit"], N_max=15)
    print("\n=== Q6: LONGER CUBE-UNTURNED ODD RUNS UP TO N = 15 (132 RUNS) ===")
    print("  (n_whole, net_whole, n_split, n_wall) counts:")
    for k, v in q6["categories_whole_net_split_wall"].items():
        print(f"    {k:20s}: {v:3d} runs (e.g. {q6['examples'][k]})")
    print("  Runs with all 3 copies whole by size N:", q6["all_3_whole_by_N"])

    out_json = OUT_DIR / "m96_phase_over_kernel_k_run.json"
    out_json.write_text(
        json.dumps(
            {
                "q1_H1_K": {
                    "free_rank": H1["free_rank"],
                    "bcc_lp3": list(H1["bcc_lp3"]),
                    "bcc_l4": list(H1["bcc_l4"]),
                    "M_L": H1["M_L"].tolist(),
                    "M_P": H1["M_P"].tolist(),
                    "M_LP": H1["M_LP"].tolist(),
                },
                "q2_q3_q4_mu5": q234,
                "q5_continuous": q5,
                "q6_longer_runs": q6,
            },
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )

    src_meta = {
        "seat": "fam3-v1-high-02",
        "script": "relays/m96_phase_over_kernel_k/m96_phase_over_kernel_k.py",
        "report": "relays/m96_phase_over_kernel_k/FINDINGS_M96.md",
    }
    ns = [int(k) for k in sorted(q6["all_3_whole_by_N"], key=int)]
    p1 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Run size N (odd, cube-unturned runs in K)"},
        "y": {"label": "Fraction of runs where all 3 tick-orbit copies remain whole"},
        "series": [
            {"name": "All 3 copies whole (x, y, z in {+-1} mod 5)", "points": [[N, q6["all_3_whole_by_N"][str(N)][0] / q6["all_3_whole_by_N"][str(N)][1]] for N in ns]},
            {"name": "Asymptotic uniform mod-5 fraction (2/5)^3 = 8/125 = 0.064", "points": [[3, 8.0 / 125.0], [15, 8.0 / 125.0]]},
        ],
    }
    (OUT_DIR / "m96_longer_runs_whole_fraction.plate-data.json").write_text(json.dumps(p1, indent=1) + "\n", encoding="utf-8")

    # Plate 2: Net generation count of the 3-copy tick orbit on the 4 shortest odd runs (v1=(LP)^3, v2, v3, v4)
    nets = q234["orbits"][0]["net_on_4_shortest_runs"]
    p2 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Shortest odd run index (1 = (LP)^3, 2..4 = other 3 body diagonals)"},
        "y": {"label": "Net generations from minimal 3-copy tick-invariant orbit"},
        "series": [
            {"name": "Orbit O_+ = {(2,0,0), (0,2,0), (0,0,2)}", "points": [[i + 1, nets[i]] for i in range(4)]},
            {"name": "Orbit O_- = {(3,0,0), (0,3,0), (0,0,3)}", "points": [[i + 1, -nets[i]] for i in range(4)]},
        ],
    }
    (OUT_DIR / "m96_shortest_runs_net_gens.plate-data.json").write_text(json.dumps(p2, indent=1) + "\n", encoding="utf-8")
    print(f"\nWrote {out_json.relative_to(REPO)} and both plate-data/1 JSONs.")


if __name__ == "__main__":
    main()
