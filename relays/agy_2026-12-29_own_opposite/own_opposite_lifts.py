"""Exact finite-group, orbifold-holonomy, and Clifford-reality audit for M84 (P-982).

Computes all four involutions grouped under the phrase 'own opposite' on closed odd
histories Gamma_w and on the exterior/Clifford algebra Lambda*(C^N), with zero hardcoded
result flags and explicit Mezzadri Haar unitary basis-scrambling checks.

Data-free. 0 of 19.
"""
from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


OUT_PATH = Path(__file__).resolve().parent / "own_opposite_lifts.json"

A_GEN = (1,)
B_GEN = (2,)
ELL = (1, 2, -1, -2)


def word_inv(w: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(-x for x in reversed(w))


def word_red(w: list[int] | tuple[int, ...]) -> tuple[int, ...]:
    out: list[int] = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def word_sub(w: tuple[int, ...], im: tuple[tuple[int, ...], tuple[int, ...]]) -> tuple[int, ...]:
    buf: list[int] = []
    for x in w:
        buf.extend(im[x - 1] if x > 0 else word_inv(im[-x - 1]))
    return word_red(buf)


MOVE = {"L": (A_GEN, word_red(B_GEN + A_GEN)), "P": (B_GEN, A_GEN)}


def run_aut(word: str) -> tuple[tuple[int, ...], tuple[int, ...]]:
    im = (A_GEN, B_GEN)
    for ch in word:
        im = (word_sub(im[0], MOVE[ch]), word_sub(im[1], MOVE[ch]))
    return im


def abel_matrix(im: tuple[tuple[int, ...], tuple[int, ...]]) -> tuple[tuple[int, int], tuple[int, int]]:
    m00 = sum((1 if x > 0 else -1) for x in im[0] if abs(x) == 1)
    m01 = sum((1 if x > 0 else -1) for x in im[1] if abs(x) == 1)
    m10 = sum((1 if x > 0 else -1) for x in im[0] if abs(x) == 2)
    m11 = sum((1 if x > 0 else -1) for x in im[1] if abs(x) == 2)
    return ((m00, m01), (m10, m11))


def is_primitive_word(w: str) -> bool:
    """True iff w is aperiodic (not a proper power u^r with r >= 2)."""
    n = len(w)
    return all(w != w[i:] + w[:i] for i in range(1, n))


def odd_necklaces(max_len: int) -> list[str]:
    """All cyclic minimal odd-P necklaces without cyclic PP up to max_len (matches B2087)."""
    out: list[str] = []
    for length in range(1, max_len + 1):
        for tup in itertools.product("LP", repeat=length):
            w = "".join(tup)
            if w.count("P") % 2 == 0:
                continue
            if "PP" in (w + w[0]):
                continue
            if w != min(w[i:] + w[:i] for i in range(length)):
                continue
            out.append(w)
    return out


def snf_2x2(mat: tuple[tuple[int, int], tuple[int, int]]) -> tuple[int, int, int]:
    """Return (g, e, order) with g | e and coker(mat) = Z/gZ + Z/eZ."""
    a, b = mat[0]
    c, d = mat[1]
    det = abs(a * d - b * c)
    if det == 0:
        return (0, 0, 0)
    g = math.gcd(math.gcd(abs(a), abs(b)), math.gcd(abs(c), abs(d)))
    return (g, det // g, det)


def count_joint_signs(mat: tuple[tuple[int, int], tuple[int, int]]) -> int:
    """Count theta in {0, 1/2}^2 satisfying both (M^T - I)theta and (M^T + I)theta in Z^2."""
    # Multiply by 2: v in {0, 1}^2 with (M^T - I)v == 0 mod 2 and (M^T + I)v == 0 mod 2.
    (m00, m01), (m10, m11) = mat
    cnt = 0
    for v0, v1 in itertools.product((0, 1), repeat=2):
        r0_m = ((m00 - 1) * v0 + m10 * v1) % 2
        r1_m = (m01 * v0 + (m11 - 1) * v1) % 2
        r0_p = ((m00 + 1) * v0 + m10 * v1) % 2
        r1_p = (m01 * v0 + (m11 + 1) * v1) % 2
        if r0_m == 0 and r1_m == 0 and r0_p == 0 and r1_p == 0:
            cnt += 1
    return cnt


def part1_abelian_holonomies(max_len: int = 13) -> dict:
    words = odd_necklaces(max_len)
    total_nonzero_trace = 0
    primitive_nonzero_trace = 0
    non_primitive_words: list[str] = []
    order_minus_matches_trace = 0
    order_plus_matches_trace = 0
    ell_inverted_count = 0
    minus_has_order_gt2 = 0
    plus_has_order_gt2 = 0
    sq_has_order_gt2 = 0
    primitive_minus_has_order_gt2 = 0
    primitive_plus_has_order_gt2 = 0
    primitive_sq_has_order_gt2 = 0
    joint_matches_2torsion = 0
    joint_matches_parity_rule = 0
    joint_size_hist: dict[str, int] = {}
    swap_pair_order_matches_tr2 = 0
    examples: list[dict] = []

    for w in words:
        im = run_aut(w)
        assert word_sub(ELL, im) == word_inv(ELL)
        ell_inverted_count += 1
        M = abel_matrix(im)
        (m00, m01), (m10, m11) = M
        det_m = m00 * m11 - m01 * m10
        assert det_m == -1
        tr_m = m00 + m11
        if tr_m == 0:
            continue
        total_nonzero_trace += 1
        prim = is_primitive_word(w)
        if prim:
            primitive_nonzero_trace += 1
        else:
            non_primitive_words.append(w)

        d_minus = ((m00 - 1, m01), (m10, m11 - 1))
        d_plus = ((m00 + 1, m01), (m10, m11 + 1))
        m2_00 = m00 * m00 + m01 * m10 - 1
        m2_01 = m00 * m01 + m01 * m11
        m2_10 = m10 * m00 + m11 * m10
        m2_11 = m10 * m01 + m11 * m11 - 1
        d_sq = ((m2_00, m2_01), (m2_10, m2_11))

        g_m, e_m, ord_m = snf_2x2(d_minus)
        g_p, e_p, ord_p = snf_2x2(d_plus)
        g_sq, e_sq, ord_sq = snf_2x2(d_sq)

        if ord_m == abs(tr_m):
            order_minus_matches_trace += 1
        if ord_p == abs(tr_m):
            order_plus_matches_trace += 1
        if ord_sq == tr_m * tr_m:
            swap_pair_order_matches_tr2 += 1
        if e_m > 2:
            minus_has_order_gt2 += 1
            if prim:
                primitive_minus_has_order_gt2 += 1
        if e_p > 2:
            plus_has_order_gt2 += 1
            if prim:
                primitive_plus_has_order_gt2 += 1
        if e_sq > 2:
            sq_has_order_gt2 += 1
            if prim:
                primitive_sq_has_order_gt2 += 1

        joint_cnt = count_joint_signs(M)
        two_torsion_m = (2 if g_m % 2 == 0 else 1) * (2 if e_m % 2 == 0 else 1)
        if joint_cnt == two_torsion_m:
            joint_matches_2torsion += 1

        is_id_mod2 = (m00 % 2 == 1 and m11 % 2 == 1 and m01 % 2 == 0 and m10 % 2 == 0)
        parity_pred = 1 if (tr_m % 2 != 0) else (4 if is_id_mod2 else 2)
        if joint_cnt == parity_pred:
            joint_matches_parity_rule += 1

        joint_size_hist[str(joint_cnt)] = joint_size_hist.get(str(joint_cnt), 0) + 1

        if len(w) <= 6 or w in ("LPLPLP", "LLPLPLP", "LLLLLP"):
            examples.append({
                "word": w,
                "is_primitive": prim,
                "trace": tr_m,
                "snf_minus": [g_m, e_m],
                "snf_plus": [g_p, e_p],
                "snf_sq": [g_sq, e_sq],
                "joint_sign_count": joint_cnt,
            })

    return {
        "max_len": max_len,
        "total_necklaces_scanned": len(words),
        "ell_inverted_count": ell_inverted_count,
        "total_nonzero_trace": total_nonzero_trace,
        "primitive_nonzero_trace": primitive_nonzero_trace,
        "non_primitive_odd_powers": non_primitive_words,
        "order_minus_matches_trace": order_minus_matches_trace,
        "order_plus_matches_trace": order_plus_matches_trace,
        "swap_pair_order_matches_tr2": swap_pair_order_matches_tr2,
        "minus_has_order_gt2": minus_has_order_gt2,
        "plus_has_order_gt2": plus_has_order_gt2,
        "sq_has_order_gt2": sq_has_order_gt2,
        "primitive_minus_has_order_gt2": primitive_minus_has_order_gt2,
        "primitive_plus_has_order_gt2": primitive_plus_has_order_gt2,
        "primitive_sq_has_order_gt2": primitive_sq_has_order_gt2,
        "joint_matches_2torsion": joint_matches_2torsion,
        "joint_matches_parity_rule": joint_matches_parity_rule,
        "joint_size_hist": dict(sorted(joint_size_hist.items(), key=lambda kv: int(kv[0]))),
        "examples": examples,
    }


def make_finite_groups() -> dict[str, tuple[list[int], list[list[int]], list[int]]]:
    """Return multiplication table and inverse table for Q8, D4, S3, A4."""
    groups: dict[str, tuple[list[int], list[list[int]], list[int]]] = {}

    # Q8 via 2x2 complex matrices
    I2 = np.eye(2, dtype=complex)
    iX = 1j * np.array([[0, 1], [1, 0]], dtype=complex)
    iY = 1j * np.array([[0, -1j], [1j, 0]], dtype=complex)
    iZ = 1j * np.array([[1, 0], [0, -1]], dtype=complex)
    q8_mats = [I2, -I2, iX, -iX, iY, -iY, iZ, -iZ]

    # D4 via 2x2 real matrices
    r = np.array([[0, -1], [1, 0]], dtype=float)
    s = np.array([[1, 0], [0, -1]], dtype=float)
    d4_mats = [np.linalg.matrix_power(r, k) for k in range(4)] + [
        np.linalg.matrix_power(r, k) @ s for k in range(4)
    ]

    # S3 via 3x3 permutation matrices
    s3_mats = []
    for perm in itertools.permutations(range(3)):
        P = np.zeros((3, 3), dtype=float)
        for idx, val in enumerate(perm):
            P[val, idx] = 1.0
        s3_mats.append(P)

    # A4 via even 4x4 permutation matrices
    a4_mats = []
    for perm in itertools.permutations(range(4)):
        inv_cnt = sum(1 for i in range(4) for j in range(i + 1, 4) if perm[i] > perm[j])
        if inv_cnt % 2 == 0:
            P = np.zeros((4, 4), dtype=float)
            for idx, val in enumerate(perm):
                P[val, idx] = 1.0
            a4_mats.append(P)

    for name, mats in (("Q8", q8_mats), ("D4", d4_mats), ("S3", s3_mats), ("A4", a4_mats)):
        n = len(mats)
        mul = [[0] * n for _ in range(n)]
        inv = [0] * n
        for i in range(n):
            for j in range(n):
                prod = mats[i] @ mats[j]
                idx = next(k for k in range(n) if np.allclose(prod, mats[k], atol=1e-12))
                mul[i][j] = idx
                if idx == 0:
                    inv[i] = j
        groups[name] = (list(range(n)), mul, inv)
    return groups


def eval_word_in_group(
    w: tuple[int, ...], ga: int, gb: int, mul: list[list[int]], inv: list[int]
) -> int:
    cur = 0
    for x in w:
        elem = ga if abs(x) == 1 else gb
        if x < 0:
            elem = inv[elem]
        cur = mul[cur][elem]
    return cur


def part2_nonabelian_lifts() -> dict:
    # Scalar involution check in Z(SU(N)) and Z(U(N))
    scalar_obs: dict[str, dict] = {}
    for N in (2, 3, 4, 5, 6, 7):
        z_su_inv = [k for k in range(N) if (2 * k) % N == 0]
        # In U(N), scalar involutions are +I and -I; commutator l has det = 1, so -I is allowed iff (-1)^N == 1
        un_neg_det = (-1) ** N
        scalar_obs[str(N)] = {
            "z_su_involutions_count": len(z_su_inv),
            "z_su_involutions_k": z_su_inv,
            "det_minus_I": un_neg_det,
            "scalar_points_force_abelian_in_SU": len(z_su_inv) == 1,
            "scalar_points_force_abelian_in_U": un_neg_det == -1,
        }

    # Finite non-abelian group homomorphism census on Gamma_w for odd necklaces up to length 7
    groups = make_finite_groups()
    words = [w for w in odd_necklaces(7) if sum(abel_matrix(run_aut(w))[i][i] for i in (0, 1)) != 0]
    finite_census: dict[str, dict] = {}

    for gname, (elems, mul, inv) in groups.items():
        invols = [g for g in elems if mul[g][g] == 0]
        per_word: dict[str, dict] = {}
        for w in words:
            im = run_aut(w)
            total_homs = 0
            nonab_homs = 0
            nonab_with_trivial_ell = 0
            nonab_with_equal_point_lifts = 0
            for ga in elems:
                for gb in elems:
                    ha = eval_word_in_group(im[0], ga, gb, mul, inv)
                    hb = eval_word_in_group(im[1], ga, gb, mul, inv)
                    ell_val = eval_word_in_group(ELL, ga, gb, mul, inv)
                    is_nonab = (mul[ga][gb] != mul[gb][ga])
                    for gt in invols:
                        # T a T^-1 = H(a) <=> T a = H(a) T (since T^2 = 1)
                        if mul[gt][ga] == mul[ha][gt] and mul[gt][gb] == mul[hb][gt]:
                            total_homs += 1
                            if is_nonab:
                                nonab_homs += 1
                                if ell_val == 0:
                                    nonab_with_trivial_ell += 1
                                if mul[gt][ell_val] == gt:
                                    nonab_with_equal_point_lifts += 1
            per_word[w] = {
                "total_homs": total_homs,
                "nonabelian_homs": nonab_homs,
                "nonab_trivial_ell": nonab_with_trivial_ell,
                "nonab_equal_point_lifts": nonab_with_equal_point_lifts,
            }
        finite_census[gname] = per_word

    # Explicit Q8 embedding into SU(5) on three ticks LPLPLP:
    # a -> diag(1,1,1, i*sigma_1), b -> diag(1,1,1, i*sigma_2), T -> I_5
    # Check H_{LPLPLP} on a, b directly!
    im_3t = run_aut("LPLPLP")
    I5 = np.eye(5, dtype=complex)
    iX = 1j * np.array([[0, 1], [1, 0]], dtype=complex)
    iY = 1j * np.array([[0, -1j], [1j, 0]], dtype=complex)
    iZ = 1j * np.array([[1, 0], [0, -1]], dtype=complex)
    q8_su5_list = [np.block([[np.eye(3, dtype=complex), np.zeros((3, 2))], [np.zeros((2, 3)), m]])
                   for m in (np.eye(2), -np.eye(2), iX, -iX, iY, -iY, iZ, -iZ)]
    # Find a non-abelian witness on LPLPLP in Q8 subset of SU(5)
    elems, mul, inv = groups["Q8"]
    q8_witness = None
    for ga in elems:
        for gb in elems:
            if mul[ga][gb] == mul[gb][ga]:
                continue
            ha = eval_word_in_group(im_3t[0], ga, gb, mul, inv)
            hb = eval_word_in_group(im_3t[1], ga, gb, mul, inv)
            for gt in elems:
                if mul[gt][gt] == 0 and mul[gt][ga] == mul[ha][gt] and mul[gt][gb] == mul[hb][gt]:
                    Ma, Mb, Mt = q8_su5_list[ga], q8_su5_list[gb], q8_su5_list[gt]
                    Mell = Ma @ Mb @ Ma.conj().T @ Mb.conj().T
                    # Compute real dimension of su(5) centralizer of {Ma, Mb, Mt}
                    su5_basis = make_su_basis(5)
                    A_mat = []
                    for Gmat in (Ma, Mb, Mt):
                        cols = [(Gmat @ X - X @ Gmat).ravel() for X in su5_basis]
                        M_c = np.column_stack(cols)
                        A_mat.append(np.vstack([M_c.real, M_c.imag]))
                    A_full = np.vstack(A_mat)
                    cent_dim = int(len(su5_basis) - np.linalg.matrix_rank(A_full, tol=1e-9))
                    # Check if Mt and Mt @ Mell are scalar
                    t_scalar = bool(np.allclose(Mt, Mt[0, 0] * I5, atol=1e-12))
                    tl_scalar = bool(np.allclose(Mt @ Mell, (Mt @ Mell)[0, 0] * I5, atol=1e-12))
                    q8_witness = {
                        "word": "LPLPLP",
                        "ga_idx": ga,
                        "gb_idx": gb,
                        "gt_idx": gt,
                        "ell_diag_real": [round(float(Mell[i, i].real), 6) for i in range(5)],
                        "t_is_scalar": t_scalar,
                        "tl_is_scalar": tl_scalar,
                        "su5_centralizer_dim": cent_dim,
                    }
                    break
            if q8_witness is not None:
                break
        if q8_witness is not None:
            break

    return {
        "scalar_point_obstruction": scalar_obs,
        "finite_nonabelian_census_len_le_7": finite_census,
        "q8_su5_three_ticks_witness": q8_witness,
    }


def part3_pq_algebraic_pin(max_m: int = 60) -> dict:
    p_zero_moduli: list[int] = []
    p_zero_orders: set[int] = set()
    p_zero_bad = 0
    q_zero_moduli: list[int] = []
    q_zero_orders: set[int] = set()
    q_zero_bad = 0
    both_nonzero_orders: set[int] = set()
    total_distinct_solutions = 0

    for m in range(2, max_m + 1):
        has_p0 = False
        has_q0 = False
        for p in range(m):
            for q in range(m):
                if (3 * p + 2 * q) % m != 0 or p == q:
                    continue
                total_distinct_solutions += 1
                ord_p = m // math.gcd(p, m) if p != 0 else 1
                ord_q = m // math.gcd(q, m) if q != 0 else 1
                if p == 0:
                    has_p0 = True
                    p_zero_orders.add(ord_q)
                    if ord_q != 2:
                        p_zero_bad += 1
                elif q == 0:
                    has_q0 = True
                    q_zero_orders.add(ord_p)
                    if ord_p != 3:
                        q_zero_bad += 1
                else:
                    both_nonzero_orders.add(math.lcm(ord_p, ord_q))
        if has_p0:
            p_zero_moduli.append(m)
            if m % 2 != 0:
                p_zero_bad += 1
        else:
            if m % 2 == 0:
                p_zero_bad += 1
        if has_q0:
            q_zero_moduli.append(m)
            if m % 3 != 0:
                q_zero_bad += 1
        else:
            if m % 3 == 0:
                q_zero_bad += 1

    return {
        "max_m": max_m,
        "total_distinct_solutions": total_distinct_solutions,
        "p_zero_count_moduli": len(p_zero_moduli),
        "p_zero_exact_orders": sorted(p_zero_orders),
        "p_zero_exceptions": p_zero_bad,
        "q_zero_count_moduli": len(q_zero_moduli),
        "q_zero_exact_orders": sorted(q_zero_orders),
        "q_zero_exceptions": q_zero_bad,
        "both_nonzero_min_orders": sorted(both_nonzero_orders)[:12],
    }


def mezzadri_haar_unitary(n: int, rng: np.random.Generator) -> np.ndarray:
    """Haar-distributed unitary matrix via Mezzadri QR phase correction."""
    z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / math.sqrt(2.0)
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    ph = d / np.abs(d)
    return q * ph[np.newaxis, :]


def make_su_basis(n: int) -> list[np.ndarray]:
    """Real basis of skew-Hermitian traceless n x n matrices (dim n^2 - 1)."""
    basis: list[np.ndarray] = []
    for i in range(n):
        for j in range(i + 1, n):
            E_r = np.zeros((n, n), dtype=complex)
            E_r[i, j] = 1.0
            E_r[j, i] = -1.0
            basis.append(E_r)
            E_i = np.zeros((n, n), dtype=complex)
            E_i[i, j] = 1j
            E_i[j, i] = 1j
            basis.append(E_i)
    for i in range(n - 1):
        D = np.zeros((n, n), dtype=complex)
        D[i, i] = 1j
        D[i + 1, i + 1] = -1j
        basis.append(D)
    return basis


def exterior_clifford(
    N: int,
) -> tuple[list[np.ndarray], list[np.ndarray], list[np.ndarray], np.ndarray, np.ndarray]:
    """Construct c_j, c_j^*, real Clifford gamma_1..gamma_{2N}, and complement B_+ on C^(2^N)."""
    I2 = np.eye(2, dtype=complex)
    Z = np.array([[1, 0], [0, -1]], dtype=complex)
    sp = np.array([[0, 0], [1, 0]], dtype=complex)  # |1><0| creation
    sm = np.array([[0, 1], [0, 0]], dtype=complex)  # |0><1| annihilation

    c_list: list[np.ndarray] = []
    cd_list: list[np.ndarray] = []
    for j in range(N):
        op_c = np.eye(1, dtype=complex)
        op_cd = np.eye(1, dtype=complex)
        for k in range(N):
            op_c = np.kron(op_c, Z if k < j else (sm if k == j else I2))
            op_cd = np.kron(op_cd, Z if k < j else (sp if k == j else I2))
        c_list.append(op_c)
        cd_list.append(op_cd)

    gammas: list[np.ndarray] = []
    for j in range(N):
        gammas.append(c_list[j] + cd_list[j])          # real symmetric
        gammas.append(-1j * (c_list[j] - cd_list[j]))  # purely imaginary antisymmetric

    dim = 1 << N
    # Sanity CAR / Clifford laws
    for i in range(N):
        for j in range(N):
            assert np.allclose(c_list[i] @ cd_list[j] + cd_list[j] @ c_list[i], (1.0 if i == j else 0.0) * np.eye(dim))
            assert np.allclose(c_list[i] @ c_list[j] + c_list[j] @ c_list[i], 0.0)
    for a in range(2 * N):
        for b in range(2 * N):
            assert np.allclose(gammas[a] @ gammas[b] + gammas[b] @ gammas[a], (2.0 if a == b else 0.0) * np.eye(dim))

    # B_+ = product of all real symmetric gammas: B_+ gamma_a^* B_+^{-1} = (-1)^(N-1) gamma_a
    # B_- = product of all imaginary antisymmetric gammas: B_- gamma_a^* B_-^{-1} = (-1)^N gamma_a
    B_plus = np.eye(dim, dtype=complex)
    B_minus = np.eye(dim, dtype=complex)
    for j in range(N):
        B_plus = B_plus @ gammas[2 * j]
        B_minus = B_minus @ gammas[2 * j + 1]
    sign_p = (-1) ** (N - 1)
    sign_m = (-1) ** N
    for a in range(2 * N):
        assert np.allclose(B_plus @ gammas[a].conj() @ B_plus.conj().T, sign_p * gammas[a], atol=1e-12)
        assert np.allclose(B_minus @ gammas[a].conj() @ B_minus.conj().T, sign_m * gammas[a], atol=1e-12)
    return c_list, cd_list, gammas, B_plus, B_minus


def subspace_dim_from_constraints(basis: list[np.ndarray], constraints_fn) -> int:
    """Compute real dimension of {sum r_k B_k : constraints_fn(B_k) == 0}."""
    cols = []
    for X in basis:
        v = constraints_fn(X)
        cols.append(np.concatenate([v.real, v.imag]))
    M = np.column_stack(cols)
    rank = int(np.linalg.matrix_rank(M, tol=1e-9))
    return len(basis) - rank


def part4_reality_centralizer() -> dict:
    rng = np.random.default_rng(20261229)
    per_N: dict[str, dict] = {}

    for N in (2, 3, 4, 5):
        dim = 1 << N
        c_list, cd_list, gammas, B_plus, B_minus = exterior_clifford(N)
        I_dim = np.eye(dim, dtype=complex)

        # Quadratic Clifford skew-Hermitian basis (dim = N(2N-1))
        quad_basis: list[np.ndarray] = []
        for a in range(2 * N):
            for b in range(a + 1, 2 * N):
                quad_basis.append(0.25 * (gammas[a] @ gammas[b] - gammas[b] @ gammas[a]))
        quad_plus_id = quad_basis + [1j * I_dim]

        n_hat = sum((cd_list[j] @ c_list[j] for j in range(N)), np.zeros((dim, dim), dtype=complex))
        J_op = 2.0 * n_hat - float(N) * I_dim

        B_inv = B_plus.conj().T
        Bm_inv = B_minus.conj().T
        dim_comm_R = subspace_dim_from_constraints(
            quad_plus_id, lambda X: (B_plus @ X.conj() @ B_inv - X).ravel()
        )
        dim_comm_Rm = subspace_dim_from_constraints(
            quad_plus_id, lambda X: (B_minus @ X.conj() @ Bm_inv - X).ravel()
        )
        dim_comm_R_and_J = subspace_dim_from_constraints(
            quad_plus_id,
            lambda X: np.concatenate([
                (B_plus @ X.conj() @ B_inv - X).ravel(),
                (X @ J_op - J_op @ X).ravel(),
            ]),
        )
        dim_comm_Rm_and_J = subspace_dim_from_constraints(
            quad_plus_id,
            lambda X: np.concatenate([
                (B_minus @ X.conj() @ Bm_inv - X).ravel(),
                (X @ J_op - J_op @ X).ravel(),
            ]),
        )
        su_N_basis = make_su_basis(N)
        su_N_rep = [
            sum(A[j, k] * (cd_list[j] @ c_list[k]) for j in range(N) for k in range(N) if A[j, k] != 0)
            for A in su_N_basis
        ]
        max_su_R_err = float(max(np.linalg.norm(B_plus @ X.conj() @ B_inv - X) for X in su_N_rep))
        max_su_Rm_err = float(max(np.linalg.norm(B_minus @ X.conj() @ Bm_inv - X) for X in su_N_rep))

        # Test diagonal SU(N) phases of order 2, 3, 4, 5, 8 and generic irrational phase
        phase_tests: dict[str, float] = {}
        for order_name, angs in (
            ("order_2", [math.pi, math.pi] + [0.0] * (N - 2)),
            ("order_3", [2 * math.pi / 3, -2 * math.pi / 3] + [0.0] * (N - 2)),
            ("order_4", [math.pi / 2, -math.pi / 2] + [0.0] * (N - 2)),
            ("order_5", [2 * math.pi / 5, -2 * math.pi / 5] + [0.0] * (N - 2)),
            ("order_8", [math.pi / 4, -math.pi / 4] + [0.0] * (N - 2)),
            ("irrational", [math.sqrt(2.0), -math.sqrt(2.0)] + [0.0] * (N - 2)),
        ):
            gen = sum(1j * angs[j] * (cd_list[j] @ c_list[j]) for j in range(N))
            # Diagonal in Fock basis -> exact elementwise exp
            W = np.diag(np.exp(np.diag(gen)))
            phase_tests[order_name] = float(np.linalg.norm(B_plus @ W.conj() @ B_inv - W))

        # Also test a random non-diagonal Haar SU(N) element
        U_su = mezzadri_haar_unitary(N, rng)
        U_su = U_su / (np.linalg.det(U_su) ** (1.0 / N))
        # Build induced unitary on Lambda*(C^N) directly on subset basis
        subsets = [s for r in range(N + 1) for s in itertools.combinations(range(N), r)]
        # Map subset to Fock index: bit j (MSB=0 -> bit N-1-j)
        idx_map = {s: sum(1 << (N - 1 - j) for j in s) for s in subsets}
        W_haar = np.zeros((dim, dim), dtype=complex)
        for s_col in subsets:
            r = len(s_col)
            c_idx = idx_map[s_col]
            if r == 0:
                W_haar[idx_map[()], c_idx] = 1.0
                continue
            for s_row in itertools.combinations(range(N), r):
                sub_mat = U_su[np.ix_(s_row, s_col)]
                W_haar[idx_map[s_row], c_idx] = np.linalg.det(sub_mat)
        assert np.allclose(W_haar @ W_haar.conj().T, I_dim, atol=1e-12)
        phase_tests["random_haar_SU_N"] = float(np.linalg.norm(B_plus @ W_haar.conj() @ B_inv - W_haar))

        # Unshifted q_0 = i * n_hat vs symmetric q_sym = i * (n_hat - N/2 I)
        X_q0 = 1j * n_hat
        X_qsym = 1j * (n_hat - 0.5 * float(N) * I_dim)
        q0_R_err = float(np.linalg.norm(B_plus @ X_q0.conj() @ B_inv - X_q0))
        qsym_R_err = float(np.linalg.norm(B_plus @ X_qsym.conj() @ B_inv - X_qsym))

        # Mezzadri Haar unitary basis-scrambling check (Guardrail 3)
        U_scr = mezzadri_haar_unitary(dim, rng)
        B_scr = U_scr @ B_plus @ U_scr.T
        B_scr_inv = B_scr.conj().T
        quad_scr = [U_scr @ X @ U_scr.conj().T for X in quad_plus_id]
        J_scr = U_scr @ J_op @ U_scr.conj().T
        dim_comm_R_scr = subspace_dim_from_constraints(
            quad_scr, lambda X: (B_scr @ X.conj() @ B_scr_inv - X).ravel()
        )
        dim_comm_R_J_scr = subspace_dim_from_constraints(
            quad_scr,
            lambda X: np.concatenate([
                (B_scr @ X.conj() @ B_scr_inv - X).ravel(),
                (X @ J_scr - J_scr @ X).ravel(),
            ]),
        )
        W_haar_scr = U_scr @ W_haar @ U_scr.conj().T
        haar_comm_scr_err = float(np.linalg.norm(B_scr @ W_haar_scr.conj() @ B_scr_inv - W_haar_scr))
        q0_scr_err = float(np.linalg.norm(B_scr @ (U_scr @ X_q0 @ U_scr.conj().T).conj() @ B_scr_inv - (U_scr @ X_q0 @ U_scr.conj().T)))

        entry = {
            "N": N,
            "dim_exterior": dim,
            "B_plus_sq_sign": int(round((B_plus @ B_plus.conj())[0, 0].real)),
            "B_minus_sq_sign": int(round((B_minus @ B_minus.conj())[0, 0].real)),
            "dim_comm_R_quad": dim_comm_R,
            "dim_comm_Rm_quad": dim_comm_Rm,
            "dim_comm_R_and_J": dim_comm_R_and_J,
            "dim_comm_Rm_and_J": dim_comm_Rm_and_J,
            "max_su_N_R_comm_err": max_su_R_err,
            "max_su_N_Rm_comm_err": max_su_Rm_err,
            "phase_comm_R_errs": phase_tests,
            "q0_R_comm_err": q0_R_err,
            "qsym_R_comm_err": qsym_R_err,
            "haar_scrambled_dim_comm_R": dim_comm_R_scr,
            "haar_scrambled_dim_comm_R_and_J": dim_comm_R_J_scr,
            "haar_scrambled_W_err": haar_comm_scr_err,
            "haar_scrambled_q0_err_diff": abs(q0_scr_err - q0_R_err),
        }

        if N == 5:
            # M84 counter-objection and real-basis conjugation checks at N = 5
            # 1. Real letter-basis conjugation X = X^* on defining su(5) (dim 24 -> so(5) dim 10)
            su5_real_dim = subspace_dim_from_constraints(
                su_N_basis, lambda X: (X.conj() - X).ravel()
            )
            # 2. Sign on 2 of 5 complex letters (4 of 10 real Clifford generators: indices 6,7,8,9)
            # Operator S_32 = gamma_7 gamma_8 gamma_9 gamma_10 commutes with gamma_1..6 and anticommutes with gamma_7..10
            S_32 = gammas[6] @ gammas[7] @ gammas[8] @ gammas[9]
            S_32_inv = S_32.conj().T
            so10_32_dim = subspace_dim_from_constraints(
                quad_basis, lambda X: (S_32 @ X @ S_32_inv - X).ravel()
            )
            u5_basis_rep = su_N_rep + [X_qsym]
            u5_32_dim = subspace_dim_from_constraints(
                u5_basis_rep, lambda X: (S_32 @ X @ S_32_inv - X).ravel()
            )
            su5_32_dim = subspace_dim_from_constraints(
                su_N_rep, lambda X: (S_32 @ X @ S_32_inv - X).ravel()
            )
            # Also check in Haar-scrambled frame
            S_32_scr = U_scr @ S_32 @ U_scr.conj().T
            so10_32_dim_scr = subspace_dim_from_constraints(
                [U_scr @ X @ U_scr.conj().T for X in quad_basis],
                lambda X: (S_32_scr @ X @ S_32_scr.conj().T - X).ravel(),
            )
            # Check that the I1 + I3 compatibility in D = 4 (t_D = -1) forces k odd
            # For k = 0..5, T_k = prod_{j<k} (1 - 2 c_j^* c_j) gives (-1)^|S intersect K|
            k_compat = []
            for k in range(N + 1):
                Tk = np.eye(dim, dtype=complex)
                for j in range(k):
                    Tk = Tk @ (I_dim - 2.0 * (cd_list[j] @ c_list[j]))
                # Compare T_k^T P T_k vs P where P = B_+ (in D = 4 spinor bilinear brings t_D = -1)
                ratio = (Tk.T @ B_plus @ Tk) @ B_inv
                # Should be scalar (-1)^k * I
                c_val = ratio[0, 0].real
                is_scalar = bool(np.allclose(ratio, c_val * I_dim, atol=1e-12))
                # Compatible with D = 4 (t_D = -1) iff (-1) * c_val == +1
                k_compat.append({
                    "k": k,
                    "Tk_pairing_sign": int(round(c_val)),
                    "is_scalar": is_scalar,
                    "compatible_with_D4_turn": bool(is_scalar and int(round(-c_val)) == 1),
                })

            entry["n5_special_checks"] = {
                "su5_dim": len(su_N_basis),
                "su5_real_conjugation_dim": su5_real_dim,
                "so10_dim": len(quad_basis),
                "so10_sign_32_centralizer_dim": so10_32_dim,
                "so10_sign_32_centralizer_dim_scrambled": so10_32_dim_scr,
                "u5_sign_32_centralizer_dim": u5_32_dim,
                "su5_sign_32_centralizer_dim": su5_32_dim,
                "k_letter_flip_pairing_D4": k_compat,
            }

        per_N[str(N)] = entry

    return {"per_N": per_N}


def main() -> None:
    results = {
        "part1_abelian_holonomies": part1_abelian_holonomies(13),
        "part2_nonabelian_lifts": part2_nonabelian_lifts(),
        "part3_pq_algebraic_pin": part3_pq_algebraic_pin(60),
        "part4_reality_centralizer": part4_reality_centralizer(),
    }
    OUT_PATH.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
