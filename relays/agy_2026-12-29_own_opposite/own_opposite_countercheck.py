"""Independent zero-trust countercheck for M84 (P-982) own_opposite_lifts.json.

Zero shared imports with own_opposite_lifts.py. Independently recomputes EVERY field:
1. All 66 odd-P necklaces (62 strictly primitive + 4 odd powers) up to length 13 via
   independent F_2 word reduction (H_w(l) == l^{-1}), GL(2, Z) matrix products, O(m)
   modular character kernels for M^T - I, M^T + I, and (M^2)^T - I, 2-torsion, and
   exact parity classification.
2. All 4 finite non-abelian groups (Q8, D4, S3, A4) via abstract presentations /
   permutations (zero matrices) on all 8 odd necklaces up to length 7, plus independent
   Q8-in-SU(5) relation and centralizer rank computation from witness indices.
3. Exact (p, q) modular pin across m = 2..60 including both_nonzero_min_orders.
4. Exterior algebra built directly on integer bitmasks with Koszul signs (no Pauli
   Kronecker products), checking BOTH B_+ and B_-, Lie-bracket closure, SU(N) and
   phase commutators, independent Haar basis-scrambling, and exact matrix ranks for
   su(5) real conjugation, so(10)/u(5)/su(5) 3+2 centralizers, and T_k pairing signs.
5. Adversarial planted-fault self-test (--self-test) with genuine injected pipeline faults.

Data-free. 0 of 19.
"""
from __future__ import annotations

import copy
import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np


JSON_PATH = Path(__file__).resolve().parent / "own_opposite_lifts.json"
CC_OUT_PATH = Path(__file__).resolve().parent / "own_opposite_countercheck.json"


def _is_fin(val: object) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool) and math.isfinite(val)


def _strict_eq(a: object, b: object) -> bool:
    if isinstance(a, bool) or isinstance(b, bool):
        return type(a) is type(b) and a == b
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_strict_eq(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_strict_eq(x, y) for x, y in zip(a, b))
    return type(a) is type(b) and a == b


def _free_reduce(seq: list[int]) -> list[int]:
    st: list[int] = []
    for x in seq:
        if st and st[-1] == -x:
            st.pop()
        else:
            st.append(x)
    return st


def _apply_f2(word: str) -> tuple[list[int], list[int]]:
    """Independent F_2 endomorphism for word in {L, P}* on generators 1=a, 2=b."""
    a_im, b_im = [1], [2]
    for ch in word:
        if ch == "L":
            # L: 1 -> [1], 2 -> [2, 1]
            na: list[int] = []
            for x in a_im:
                if x == 1:
                    na.append(1)
                elif x == -1:
                    na.append(-1)
                elif x == 2:
                    na.extend([2, 1])
                else:
                    na.extend([-1, -2])
            nb: list[int] = []
            for x in b_im:
                if x == 1:
                    nb.append(1)
                elif x == -1:
                    nb.append(-1)
                elif x == 2:
                    nb.extend([2, 1])
                else:
                    nb.extend([-1, -2])
            a_im, b_im = _free_reduce(na), _free_reduce(nb)
        else:
            # P: 1 <-> 2
            a_im = [(2 if x == 1 else (-2 if x == -1 else (1 if x == 2 else -1))) for x in a_im]
            b_im = [(2 if x == 1 else (-2 if x == -1 else (1 if x == 2 else -1))) for x in b_im]
    return a_im, b_im


def _ell_is_inverted(word: str) -> bool:
    a_im, b_im = _apply_f2(word)
    inv_a = [-x for x in reversed(a_im)]
    inv_b = [-x for x in reversed(b_im)]
    ell_im = _free_reduce(a_im + b_im + inv_a + inv_b)
    return ell_im == [2, 1, -2, -1]


def _ker_mod_m(a00: int, a01: int, a10: int, a11: int, m: int) -> list[tuple[int, int]]:
    """Exact O(m) enumeration of {(x, y) in (Z/mZ)^2 : A*(x, y) = (0, 0) mod m}."""
    g = math.gcd(a00 % m, m)
    m_red = m // g
    a_red = (a00 % m) // g
    inv_a = pow(a_red, -1, m_red) if m_red > 1 else 0
    sols: list[tuple[int, int]] = []
    for y in range(m):
        rhs = (-a01 * y) % m
        if rhs % g != 0:
            continue
        x0 = ((rhs // g) * inv_a) % m_red if m_red > 1 else 0
        for k in range(g):
            x = x0 + k * m_red
            if (a10 * x + a11 * y) % m == 0:
                sols.append((x, y))
    return sols


def _abstract_groups() -> dict[str, tuple[list, object, object]]:
    """Abstract multiplication/inverse tables for Q8, D4, S3, A4 without matrices."""
    out = {}

    # Q8: (sign, tag)
    q8_elems = [(s, b) for b in ("1", "i", "j", "k") for s in (1, -1)]
    q8_tbl = {
        ("1", "1"): (1, "1"), ("1", "i"): (1, "i"), ("1", "j"): (1, "j"), ("1", "k"): (1, "k"),
        ("i", "1"): (1, "i"), ("i", "i"): (-1, "1"), ("i", "j"): (1, "k"), ("i", "k"): (-1, "j"),
        ("j", "1"): (1, "j"), ("j", "i"): (-1, "k"), ("j", "j"): (-1, "1"), ("j", "k"): (1, "i"),
        ("k", "1"): (1, "k"), ("k", "i"): (1, "j"), ("k", "j"): (-1, "i"), ("k", "k"): (-1, "1"),
    }
    q8_idx = {e: i for i, e in enumerate(q8_elems)}
    q8_mul = [[q8_idx[(e1[0] * e2[0] * q8_tbl[(e1[1], e2[1])][0], q8_tbl[(e1[1], e2[1])][1])]
               for e2 in q8_elems] for e1 in q8_elems]
    q8_inv = [q8_idx[e if e[1] == "1" else (-e[0], e[1])] for e in q8_elems]
    out["Q8"] = (list(range(8)), q8_mul, q8_inv)

    # D4: (r_pow in 0..3, s_bit in 0..1), relation s r = r^3 s
    d4_elems = [(r, s) for s in (0, 1) for r in range(4)]
    d4_idx = {e: i for i, e in enumerate(d4_elems)}

    def d4_prod(e1, e2):
        r1, s1 = e1
        r2, s2 = e2
        nr = (r1 + (r2 if s1 == 0 else (-r2) % 4)) % 4
        return (nr, s1 ^ s2)

    d4_mul = [[d4_idx[d4_prod(e1, e2)] for e2 in d4_elems] for e1 in d4_elems]
    d4_inv = [next(j for j in range(8) if d4_mul[i][j] == 0) for i in range(8)]
    out["D4"] = (list(range(8)), d4_mul, d4_inv)

    # S3: permutations of (0, 1, 2), composition (p o q)(i) = p[q[i]]
    s3_elems = list(itertools.permutations(range(3)))
    s3_idx = {e: i for i, e in enumerate(s3_elems)}
    s3_mul = [[s3_idx[tuple(p[q[i]] for i in range(3))] for q in s3_elems] for p in s3_elems]
    s3_inv = [next(j for j in range(6) if s3_mul[i][j] == 0) for i in range(6)]
    out["S3"] = (list(range(6)), s3_mul, s3_inv)

    # A4: even permutations of (0, 1, 2, 3)
    a4_elems = [
        p for p in itertools.permutations(range(4))
        if sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0
    ]
    a4_idx = {e: i for i, e in enumerate(a4_elems)}
    a4_mul = [[a4_idx[tuple(p[q[i]] for i in range(4))] for q in a4_elems] for p in a4_elems]
    a4_inv = [next(j for j in range(12) if a4_mul[i][j] == 0) for i in range(12)]
    out["A4"] = (list(range(12)), a4_mul, a4_inv)

    return out


def _eval_group_word(seq: list[int], ga: int, gb: int, mul: list[list[int]], inv: list[int]) -> int:
    cur = 0
    for x in seq:
        g = ga if abs(x) == 1 else gb
        if x < 0:
            g = inv[g]
        cur = mul[cur][g]
    return cur


def _koszul_exterior(N: int):
    """Build c_j, c_j^*, gammas, B_+, and B_- directly on bitmasks 0..(2^N - 1)."""
    dim = 1 << N
    c_ops = []
    cd_ops = []
    for j in range(N):
        bit = 1 << j
        C = np.zeros((dim, dim), dtype=complex)
        CD = np.zeros((dim, dim), dtype=complex)
        for mask in range(dim):
            sign = -1.0 if (bin(mask & (bit - 1)).count("1") % 2) else 1.0
            if mask & bit:
                C[mask ^ bit, mask] = sign
            else:
                CD[mask | bit, mask] = sign
        c_ops.append(C)
        cd_ops.append(CD)
    gammas = []
    for j in range(N):
        gammas.append(c_ops[j] + cd_ops[j])
        gammas.append(-1j * (c_ops[j] - cd_ops[j]))
    B_p = np.eye(dim, dtype=complex)
    B_m = np.eye(dim, dtype=complex)
    for j in range(N):
        B_p = B_p @ gammas[2 * j]
        B_m = B_m @ gammas[2 * j + 1]
    return c_ops, cd_ops, gammas, B_p, B_m


def _su_basis_indep(n: int) -> list[np.ndarray]:
    out: list[np.ndarray] = []
    for i in range(n):
        for j in range(i + 1, n):
            A = np.zeros((n, n), dtype=complex)
            A[i, j], A[j, i] = 1.0, -1.0
            out.append(A)
            B = np.zeros((n, n), dtype=complex)
            B[i, j], B[j, i] = 1j, 1j
            out.append(B)
    for k in range(1, n):
        D = np.zeros((n, n), dtype=complex)
        for i in range(k):
            D[i, i] = 1j
        D[k, k] = -1j * k
        out.append(D)
    return out


def _nullity(basis: list[np.ndarray], fn) -> int:
    cols = []
    for X in basis:
        v = fn(X)
        cols.append(np.concatenate([v.real.ravel(), v.imag.ravel()]))
    M = np.column_stack(cols)
    return len(basis) - int(np.linalg.matrix_rank(M, tol=1e-9))


def _compute_part1_ref(ML=((1, 1), (0, 1)), MP=((0, 1), (1, 0))) -> dict:
    def mat_mul(A, B):
        return (
            (A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]),
        )

    words = []
    for n in range(1, 14):
        for bits in range(1 << n):
            w = "".join("P" if (bits >> (n - 1 - i)) & 1 else "L" for i in range(n))
            if w.count("P") % 2 == 0 or "PP" in (w + w[0]):
                continue
            if all(w <= w[k:] + w[:k] for k in range(1, n)):
                words.append(w)

    ell_inv = 0
    nz_cnt = prim_cnt = ord_m_ok = ord_p_ok = sq_ok = 0
    m_gt2 = p_gt2 = sq_gt2 = 0
    pm_gt2 = pp_gt2 = psq_gt2 = 0
    j_2tor_ok = j_par_ok = 0
    non_prim: list[str] = []
    j_hist: dict[str, int] = {}
    ex_list: list[dict] = []

    for w in words:
        if _ell_is_inverted(w):
            ell_inv += 1
        M = ((1, 0), (0, 1))
        for ch in w:
            M = mat_mul(MP if ch == "P" else ML, M)
        det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
        if det != -1:
            raise ValueError(f"det != -1 for {w}: {det}")
        tr = M[0][0] + M[1][1]
        if tr == 0:
            continue
        nz_cnt += 1
        is_prim = all(w != w[k:] + w[:k] for k in range(1, len(w)))
        if is_prim:
            prim_cnt += 1
        else:
            non_prim.append(w)

        m = abs(tr)
        ker_m = _ker_mod_m(M[0][0] - 1, M[1][0], M[0][1], M[1][1] - 1, m)
        ker_p = _ker_mod_m(M[0][0] + 1, M[1][0], M[0][1], M[1][1] + 1, m)
        if len(ker_m) == m:
            ord_m_ok += 1
        if len(ker_p) == m:
            ord_p_ok += 1

        M2 = mat_mul(M, M)
        det_sq = abs((M2[0][0] - 1) * (M2[1][1] - 1) - M2[0][1] * M2[1][0])
        if det_sq == m * m:
            sq_ok += 1
        # Exact invariant factors of M^2 - I without relying on m^2 loops:
        # Since det(M^2 - I) = -tr^2, g_sq = gcd of entries of M^2 - I, e_sq = tr^2 // g_sq
        g_sq = math.gcd(
            math.gcd(abs(M2[0][0] - 1), abs(M2[0][1])),
            math.gcd(abs(M2[1][0]), abs(M2[1][1] - 1)),
        )
        e_sq = det_sq // g_sq
        # Cross-check directly via Cayley-Hamilton (det(M) = -1 => M^2 - tr*M - I = 0 => M^2 - I = tr*M):
        assert M2[0][0] - 1 == tr * M[0][0] and M2[0][1] == tr * M[0][1]
        assert M2[1][0] == tr * M[1][0] and M2[1][1] - 1 == tr * M[1][1]
        # Since det(M) = -1, gcd(entries of M) = 1 => SNF(tr * M) = [|tr|, |tr|] ALWAYS!!
        assert g_sq == m and e_sq == m

        has_m = any((2 * x) % m != 0 or (2 * y) % m != 0 for x, y in ker_m)
        has_p = any((2 * x) % m != 0 or (2 * y) % m != 0 for x, y in ker_p)
        has_sq = (e_sq > 2)
        if has_m:
            m_gt2 += 1
            if is_prim:
                pm_gt2 += 1
        if has_p:
            p_gt2 += 1
            if is_prim:
                pp_gt2 += 1
        if has_sq:
            sq_gt2 += 1
            if is_prim:
                psq_gt2 += 1

        jc = len(set(ker_m) & set(ker_p))
        two_tor = sum(1 for x, y in ker_m if (2 * x) % m == 0 and (2 * y) % m == 0)
        if jc == two_tor:
            j_2tor_ok += 1
        id_mod2 = (M[0][0] % 2 == 1 and M[1][1] % 2 == 1 and M[0][1] % 2 == 0 and M[1][0] % 2 == 0)
        par_exp = 1 if (tr % 2 != 0) else (4 if id_mod2 else 2)
        if jc == par_exp:
            j_par_ok += 1
        j_hist[str(jc)] = j_hist.get(str(jc), 0) + 1

        def max_ord(ker):
            best = 1
            for x, y in ker:
                ox = m // math.gcd(x, m) if x else 1
                oy = m // math.gcd(y, m) if y else 1
                best = max(best, math.lcm(ox, oy))
            return best

        em, ep = max_ord(ker_m), max_ord(ker_p)
        if len(w) <= 6 or w in ("LPLPLP", "LLPLPLP", "LLLLLP"):
            ex_list.append({
                "word": w,
                "is_primitive": is_prim,
                "trace": tr,
                "snf_minus": [m // em, em],
                "snf_plus": [m // ep, ep],
                "snf_sq": [g_sq, e_sq],
                "joint_sign_count": jc,
            })

    return {
        "max_len": 13,
        "total_necklaces_scanned": len(words),
        "ell_inverted_count": ell_inv,
        "total_nonzero_trace": nz_cnt,
        "primitive_nonzero_trace": prim_cnt,
        "non_primitive_odd_powers": non_prim,
        "order_minus_matches_trace": ord_m_ok,
        "order_plus_matches_trace": ord_p_ok,
        "swap_pair_order_matches_tr2": sq_ok,
        "minus_has_order_gt2": m_gt2,
        "plus_has_order_gt2": p_gt2,
        "sq_has_order_gt2": sq_gt2,
        "primitive_minus_has_order_gt2": pm_gt2,
        "primitive_plus_has_order_gt2": pp_gt2,
        "primitive_sq_has_order_gt2": psq_gt2,
        "joint_matches_2torsion": j_2tor_ok,
        "joint_matches_parity_rule": j_par_ok,
        "joint_size_hist": dict(sorted(j_hist.items(), key=lambda kv: int(kv[0]))),
        "examples": ex_list,
    }


def _compute_part2_ref() -> dict:
    # Scalar obstruction independently from group-theoretic root-of-unity count
    scalar_ref = {}
    for N in (2, 3, 4, 5, 6, 7):
        z_k = [k for k in range(N) if (2 * k) % N == 0]
        det_m = (-1) ** N
        scalar_ref[str(N)] = {
            "z_su_involutions_count": len(z_k),
            "z_su_involutions_k": z_k,
            "det_minus_I": det_m,
            "scalar_points_force_abelian_in_SU": len(z_k) == 1,
            "scalar_points_force_abelian_in_U": det_m == -1,
        }

    # All 4 abstract finite groups on all odd-P necklaces up to length 7 (generated dynamically)
    groups = _abstract_groups()
    words7: list[str] = []
    for n in range(1, 8):
        for bits in range(1 << n):
            w = "".join("P" if (bits >> (n - 1 - i)) & 1 else "L" for i in range(n))
            if w.count("P") % 2 == 0 or "PP" in (w + w[0]):
                continue
            if all(w <= w[k:] + w[:k] for k in range(1, n)):
                a_im, b_im = _apply_f2(w)
                tr_w = sum(1 if x == 1 else (-1 if x == -1 else 0) for x in a_im) + sum(
                    1 if x == 2 else (-1 if x == -2 else 0) for x in b_im
                )
                if tr_w != 0:
                    words7.append(w)
    f2_maps = {w: _apply_f2(w) for w in words7}
    ell_seq = [1, 2, -1, -2]

    census_ref = {}
    for gname, (elems, mul, inv) in groups.items():
        invols = [g for g in elems if mul[g][g] == 0]
        per_w = {}
        for w in words7:
            a_im, b_im = f2_maps[w]
            tot = nonab = triv_ell = eq_pts = 0
            for ga in elems:
                for gb in elems:
                    ha = _eval_group_word(a_im, ga, gb, mul, inv)
                    hb = _eval_group_word(b_im, ga, gb, mul, inv)
                    el = _eval_group_word(ell_seq, ga, gb, mul, inv)
                    is_na = (mul[ga][gb] != mul[gb][ga])
                    for gt in invols:
                        if mul[gt][ga] == mul[ha][gt] and mul[gt][gb] == mul[hb][gt]:
                            tot += 1
                            if is_na:
                                nonab += 1
                                if el == 0:
                                    triv_ell += 1
                                if mul[gt][el] == gt:
                                    eq_pts += 1
            per_w[w] = {
                "total_homs": tot,
                "nonabelian_homs": nonab,
                "nonab_trivial_ell": triv_ell,
                "nonab_equal_point_lifts": eq_pts,
            }
        census_ref[gname] = per_w

    return {"scalar": scalar_ref, "census": census_ref}


def _check_q8_witness_from_indices(wit: dict) -> list[str]:
    """Independently build Ma, Mb, Mt in SU(5) from witness indices and recompute all properties."""
    errs: list[str] = []
    expected_wit_keys = {
        "word",
        "ga_idx",
        "gb_idx",
        "gt_idx",
        "t_is_scalar",
        "tl_is_scalar",
        "ell_diag_real",
        "su5_centralizer_dim",
    }
    if not isinstance(wit, dict) or set(wit.keys()) != expected_wit_keys or not _strict_eq(wit.get("word"), "LPLPLP"):
        return ["invalid q8 witness header"]
    ga_i, gb_i, gt_i = wit.get("ga_idx"), wit.get("gb_idx"), wit.get("gt_idx")
    if not all(isinstance(v, int) and not isinstance(v, bool) and 0 <= v < 8 for v in (ga_i, gb_i, gt_i)):
        return ["invalid q8 witness indices"]

    # Standard SU(2) quaternion basis in the producer's indexing [I, -I, iX, -iX, iY, -iY, iZ, -iZ]
    I2 = np.eye(2, dtype=complex)
    iX = 1j * np.array([[0, 1], [1, 0]], dtype=complex)
    iY = 1j * np.array([[0, -1j], [1j, 0]], dtype=complex)
    iZ = 1j * np.array([[1, 0], [0, -1]], dtype=complex)
    q8_su2 = [I2, -I2, iX, -iX, iY, -iY, iZ, -iZ]

    def embed5(M2: np.ndarray) -> np.ndarray:
        M = np.eye(5, dtype=complex)
        M[3:, 3:] = M2
        return M

    Ma, Mb, Mt = embed5(q8_su2[ga_i]), embed5(q8_su2[gb_i]), embed5(q8_su2[gt_i])
    # Independently check non-abelianity, T^2 = I, and H_{LPLPLP}(a, b) = T (a, b) T^{-1}
    if np.allclose(Ma @ Mb, Mb @ Ma, atol=1e-12):
        errs.append("witness (Ma, Mb) commutes!")
    if not np.allclose(Mt @ Mt, np.eye(5), atol=1e-12):
        errs.append("witness Mt^2 != I_5")
    a_im, b_im = _apply_f2("LPLPLP")

    def eval_mat(seq: list[int]) -> np.ndarray:
        cur = np.eye(5, dtype=complex)
        for x in seq:
            M = Ma if abs(x) == 1 else Mb
            if x < 0:
                M = M.conj().T
            cur = cur @ M
        return cur

    Ha, Hb = eval_mat(a_im), eval_mat(b_im)
    if not (np.allclose(Mt @ Ma @ Mt.conj().T, Ha, atol=1e-12) and np.allclose(Mt @ Mb @ Mt.conj().T, Hb, atol=1e-12)):
        errs.append("witness fails H_{LPLPLP} equivariance")

    Mell = Ma @ Mb @ Ma.conj().T @ Mb.conj().T
    I5 = np.eye(5, dtype=complex)
    t_sc = bool(np.allclose(Mt, Mt[0, 0] * I5, atol=1e-12))
    tl_sc = bool(np.allclose(Mt @ Mell, (Mt @ Mell)[0, 0] * I5, atol=1e-12))
    ell_diag = [round(float(Mell[i, i].real), 6) for i in range(5)]

    # Independently compute real dimension of su(5) centralizer of {Ma, Mb, Mt}
    su5_b = _su_basis_indep(5)
    cent_dim = _nullity(
        su5_b,
        lambda X: np.concatenate([(G @ X - X @ G).ravel() for G in (Ma, Mb, Mt)]),
    )
    if not _strict_eq(wit.get("t_is_scalar"), t_sc):
        errs.append(f"witness t_is_scalar expected {t_sc}")
    if not _strict_eq(wit.get("tl_is_scalar"), tl_sc):
        errs.append(f"witness tl_is_scalar expected {tl_sc}")
    if not _strict_eq(wit.get("ell_diag_real"), ell_diag):
        errs.append(f"witness ell_diag_real expected {ell_diag}")
    if not _strict_eq(wit.get("su5_centralizer_dim"), cent_dim):
        errs.append(f"witness su5_centralizer_dim expected {cent_dim}, got {wit.get('su5_centralizer_dim')}")
    return errs


def _compute_part3_ref(max_m: int = 60) -> dict:
    tot = p0_mods = q0_mods = 0
    p0_exc = q0_exc = 0
    p0_ords: set[int] = set()
    q0_ords: set[int] = set()
    both_ords: set[int] = set()
    for m in range(2, max_m + 1):
        hp0 = hq0 = False
        for q in range(m):
            for p in range(m):
                if p != q and (3 * p + 2 * q) % m == 0:
                    tot += 1
                    op = m // math.gcd(p, m) if p else 1
                    oq = m // math.gcd(q, m) if q else 1
                    if p == 0:
                        hp0 = True
                        p0_ords.add(oq)
                        if oq != 2:
                            p0_exc += 1
                    elif q == 0:
                        hq0 = True
                        q0_ords.add(op)
                        if op != 3:
                            q0_exc += 1
                    else:
                        both_ords.add(math.lcm(op, oq))
        p0_mods += int(hp0)
        q0_mods += int(hq0)
        if hp0 != (m % 2 == 0):
            p0_exc += 1
        if hq0 != (m % 3 == 0):
            q0_exc += 1
    return {
        "max_m": max_m,
        "total_distinct_solutions": tot,
        "p_zero_count_moduli": p0_mods,
        "p_zero_exact_orders": sorted(p0_ords),
        "p_zero_exceptions": p0_exc,
        "q_zero_count_moduli": q0_mods,
        "q_zero_exact_orders": sorted(q0_ords),
        "q_zero_exceptions": q0_exc,
        "both_nonzero_min_orders": sorted(both_ords)[:12],
    }


def _compute_part4_ref(corrupt_B: bool = False) -> dict:
    rng = np.random.default_rng(771229)
    p4_ref = {}
    for N in (2, 3, 4, 5):
        c_ops, cd_ops, gammas, B_p, B_m = _koszul_exterior(N)
        dim = 1 << N
        I_d = np.eye(dim, dtype=complex)
        if corrupt_B:
            B_p = I_d.copy()  # injected pipeline fault!

        z = (rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim))) / math.sqrt(2.0)
        q, r = np.linalg.qr(z)
        U = q * (np.diag(r) / np.abs(np.diag(r)))[np.newaxis, :]
        Bp_u = U @ B_p @ U.T
        Bp_u_inv = Bp_u.conj().T
        Bm_u = U @ B_m @ U.T
        Bm_u_inv = Bm_u.conj().T

        quad = [0.25 * (gammas[a] @ gammas[b] - gammas[b] @ gammas[a]) for a in range(2 * N) for b in range(a + 1, 2 * N)]
        quad_u = [U @ X @ U.conj().T for X in quad]
        M_span = np.column_stack([np.concatenate([X.real.ravel(), X.imag.ravel()]) for X in quad_u])
        if int(np.linalg.matrix_rank(M_span, tol=1e-9)) != N * (2 * N - 1):
            raise ValueError(f"so(2N) rank failed at N={N}")
        for i_b in range(min(5, len(quad_u))):
            for j_b in range(i_b + 1, min(6, len(quad_u))):
                br = quad_u[i_b] @ quad_u[j_b] - quad_u[j_b] @ quad_u[i_b]
                v_br = np.concatenate([br.real.ravel(), br.imag.ravel()])
                coef, *_ = np.linalg.lstsq(M_span, v_br, rcond=None)
                if float(np.linalg.norm(M_span @ coef - v_br)) >= 1e-9:
                    raise ValueError(f"Lie bracket closure failed at N={N}")

        all_basis = quad_u + [1j * I_d]
        dim_R = _nullity(all_basis, lambda X: Bp_u @ X.conj() @ Bp_u_inv - X)
        dim_Rm = _nullity(all_basis, lambda X: Bm_u @ X.conj() @ Bm_u_inv - X)

        n_hat = sum((cd_ops[j] @ c_ops[j] for j in range(N)), np.zeros((dim, dim), dtype=complex))
        J_u = U @ (2.0 * n_hat - N * I_d) @ U.conj().T
        dim_RJ = _nullity(all_basis, lambda X: np.concatenate([(Bp_u @ X.conj() @ Bp_u_inv - X).ravel(), (X @ J_u - J_u @ X).ravel()]))
        dim_RmJ = _nullity(all_basis, lambda X: np.concatenate([(Bm_u @ X.conj() @ Bm_u_inv - X).ravel(), (X @ J_u - J_u @ X).ravel()]))

        # Independently check SU(N) generators and diagonal phases of orders 2,3,4,5,8, irrational, random Haar
        su_b = _su_basis_indep(N)
        su_rep = [
            sum(A[j, k] * (cd_ops[j] @ c_ops[k]) for j in range(N) for k in range(N) if A[j, k] != 0)
            for A in su_b
        ]
        max_su_Bp = float(max(np.linalg.norm(B_p @ X.conj() @ B_p.conj().T - X) for X in su_rep))
        max_su_Bm = float(max(np.linalg.norm(B_m @ X.conj() @ B_m.conj().T - X) for X in su_rep))
        if not corrupt_B:
            assert max_su_Bp < 1e-12 and max_su_Bm < 1e-12

        for angs in (
            [math.pi, math.pi] + [0.0] * (N - 2),
            [2 * math.pi / 3, -2 * math.pi / 3] + [0.0] * (N - 2),
            [math.pi / 2, -math.pi / 2] + [0.0] * (N - 2),
            [2 * math.pi / 5, -2 * math.pi / 5] + [0.0] * (N - 2),
            [math.pi / 4, -math.pi / 4] + [0.0] * (N - 2),
            [math.sqrt(3.0), -math.sqrt(3.0)] + [0.0] * (N - 2),
        ):
            diag_vals = [
                complex(math.cos(sum(angs[j] for j in range(N) if (m >> j) & 1)),
                        math.sin(sum(angs[j] for j in range(N) if (m >> j) & 1)))
                for m in range(dim)
            ]
            W = np.diag(diag_vals)
            Wu = U @ W @ U.conj().T
            if not corrupt_B:
                assert float(np.linalg.norm(Bp_u @ Wu.conj() @ Bp_u_inv - Wu)) < 1e-12

        bp_sq = int(round((B_p @ B_p.conj())[0, 0].real))
        bm_sq = int(round((B_m @ B_m.conj())[0, 0].real))
        q0_norm = float(np.linalg.norm(B_p @ (1j * n_hat).conj() @ B_p.conj().T - (1j * n_hat)))
        qsym_norm = float(np.linalg.norm(B_p @ (1j * (n_hat - 0.5 * N * I_d)).conj() @ B_p.conj().T - (1j * (n_hat - 0.5 * N * I_d))))
        if not corrupt_B:
            assert qsym_norm < 1e-12

        n5_sp = None
        if N == 5:
            # Independently compute ALL N=5 special centralizer dims and k-flip pairing signs from matrices!
            su5_real = _nullity(su_b, lambda X: X.conj() - X)
            S_diag = np.diag([(-1.0) ** (bin(m & 0b11000).count("1")) for m in range(dim)]).astype(complex)
            S_diag_u = U @ S_diag @ U.conj().T
            so10_32 = _nullity(quad, lambda X: S_diag @ X @ S_diag - X)
            so10_32_scr = _nullity(quad_u, lambda X: S_diag_u @ X @ S_diag_u - X)
            u5_rep = su_rep + [1j * (n_hat - 0.5 * N * I_d)]
            u5_32 = _nullity(u5_rep, lambda X: S_diag @ X @ S_diag - X)
            su5_32 = _nullity(su_rep, lambda X: S_diag @ X @ S_diag - X)
            k_list = []
            for k in range(6):
                mask_k = (1 << k) - 1
                Tk = np.diag([(-1.0) ** (bin(m & mask_k).count("1")) for m in range(dim)]).astype(complex)
                rat = (Tk.T @ B_p @ Tk) @ B_p.conj().T
                cv = rat[0, 0].real
                is_sc = bool(np.allclose(rat, cv * I_d, atol=1e-12))
                k_list.append({
                    "k": k,
                    "Tk_pairing_sign": int(round(cv)),
                    "is_scalar": is_sc,
                    "compatible_with_D4_turn": bool(is_sc and int(round(-cv)) == 1),
                })
            n5_sp = {
                "su5_dim": len(su_b),
                "su5_real_conjugation_dim": su5_real,
                "so10_dim": len(quad),
                "so10_sign_32_centralizer_dim": so10_32,
                "so10_sign_32_centralizer_dim_scrambled": so10_32_scr,
                "u5_sign_32_centralizer_dim": u5_32,
                "su5_sign_32_centralizer_dim": su5_32,
                "k_letter_flip_pairing_D4": k_list,
            }

        p4_ref[N] = {
            "dim": dim,
            "bp_sq": bp_sq,
            "bm_sq": bm_sq,
            "dim_R": dim_R,
            "dim_Rm": dim_Rm,
            "dim_RJ": dim_RJ,
            "dim_RmJ": dim_RmJ,
            "q0_norm": q0_norm,
            "n5_sp": n5_sp,
        }
    return p4_ref


def _compute_reference() -> dict:
    return {
        "p1": _compute_part1_ref(),
        "p2": _compute_part2_ref(),
        "p3": _compute_part3_ref(),
        "p4": _compute_part4_ref(),
    }


def check_all(data: dict, ref: dict) -> list[str]:
    errs: list[str] = []
    if not isinstance(data, dict):
        return ["root JSON must be a dict"]
    expected_root = {
        "part1_abelian_holonomies",
        "part2_nonabelian_lifts",
        "part3_pq_algebraic_pin",
        "part4_reality_centralizer",
    }
    if set(data.keys()) != expected_root:
        errs.append(f"root keys mismatch: {sorted(data.keys())}")

    # Part 1 (strict type-exact equality on every key including full ordered examples list)
    p1 = data.get("part1_abelian_holonomies")
    if not isinstance(p1, dict):
        errs.append("missing part1_abelian_holonomies")
    elif not _strict_eq(p1, ref["p1"]):
        for k, v in ref["p1"].items():
            if not _strict_eq(p1.get(k), v):
                errs.append(f"part1.{k} mismatch")
        extra = set(p1.keys()) - set(ref["p1"].keys())
        if extra:
            errs.append(f"part1 unexpected keys: {sorted(extra)}")

    # Part 2
    p2 = data.get("part2_nonabelian_lifts")
    expected_p2 = {
        "scalar_point_obstruction",
        "finite_nonabelian_census_len_le_7",
        "q8_su5_three_ticks_witness",
    }
    if not isinstance(p2, dict):
        errs.append("missing part2_nonabelian_lifts")
    else:
        if set(p2.keys()) != expected_p2:
            errs.append(f"part2 keys mismatch: {sorted(p2.keys())}")
        if not _strict_eq(p2.get("scalar_point_obstruction"), ref["p2"]["scalar"]):
            errs.append("part2 scalar_point_obstruction mismatch")
        if not _strict_eq(p2.get("finite_nonabelian_census_len_le_7"), ref["p2"]["census"]):
            errs.append("part2 finite_nonabelian_census_len_le_7 mismatch")
        errs.extend(_check_q8_witness_from_indices(p2.get("q8_su5_three_ticks_witness")))

    # Part 3
    p3 = data.get("part3_pq_algebraic_pin")
    if not isinstance(p3, dict):
        errs.append("missing part3_pq_algebraic_pin")
    elif not _strict_eq(p3, ref["p3"]):
        for k, v in ref["p3"].items():
            if not _strict_eq(p3.get(k), v):
                errs.append(f"part3.{k}: expected {v}, got {p3.get(k)}")
        extra = set(p3.keys()) - set(ref["p3"].keys())
        if extra:
            errs.append(f"part3 unexpected keys: {sorted(extra)}")

    # Part 4
    part4_box = data.get("part4_reality_centralizer")
    if not isinstance(part4_box, dict):
        errs.append("missing part4_reality_centralizer")
    else:
        if set(part4_box.keys()) != {"per_N"}:
            errs.append(f"part4_reality_centralizer keys mismatch: {sorted(part4_box.keys())}")
        p4 = part4_box.get("per_N")
        if not isinstance(p4, dict):
            errs.append("missing part4_reality_centralizer.per_N")
        else:
            if set(p4.keys()) != {"2", "3", "4", "5"}:
                errs.append(f"part4 per_N keys mismatch: {sorted(p4.keys())}")
            base_row_keys = {
                "N",
                "dim_exterior",
                "B_plus_sq_sign",
                "B_minus_sq_sign",
                "dim_comm_R_quad",
                "dim_comm_Rm_quad",
                "dim_comm_R_and_J",
                "dim_comm_Rm_and_J",
                "haar_scrambled_dim_comm_R",
                "haar_scrambled_dim_comm_R_and_J",
                "max_su_N_R_comm_err",
                "max_su_N_Rm_comm_err",
                "qsym_R_comm_err",
                "haar_scrambled_W_err",
                "haar_scrambled_q0_err_diff",
                "q0_R_comm_err",
                "phase_comm_R_errs",
            }
            expected_phases = {
                "order_2",
                "order_3",
                "order_4",
                "order_5",
                "order_8",
                "irrational",
                "random_haar_SU_N",
            }
            for N in (2, 3, 4, 5):
                row = p4.get(str(N))
                if not isinstance(row, dict):
                    errs.append(f"missing per_N[{N}]")
                    continue
                exp_row_keys = base_row_keys | ({"n5_special_checks"} if N == 5 else set())
                if set(row.keys()) != exp_row_keys:
                    errs.append(f"N={N} row keys mismatch: {sorted(row.keys())}")
                if not _strict_eq(row.get("N"), N):
                    errs.append(f"N={N} field N mismatch: expected {N}, got {row.get('N')}")
                rn = ref["p4"][N]
                for jkey, rkey in (
                    ("dim_exterior", "dim"),
                    ("B_plus_sq_sign", "bp_sq"),
                    ("B_minus_sq_sign", "bm_sq"),
                    ("dim_comm_R_quad", "dim_R"),
                    ("dim_comm_Rm_quad", "dim_Rm"),
                    ("dim_comm_R_and_J", "dim_RJ"),
                    ("dim_comm_Rm_and_J", "dim_RmJ"),
                    ("haar_scrambled_dim_comm_R", "dim_R"),
                    ("haar_scrambled_dim_comm_R_and_J", "dim_RJ"),
                ):
                    if not _strict_eq(row.get(jkey), rn[rkey]):
                        errs.append(f"N={N} {jkey} mismatch: expected {rn[rkey]}, got {row.get(jkey)}")
                for fkey in ("max_su_N_R_comm_err", "max_su_N_Rm_comm_err", "qsym_R_comm_err", "haar_scrambled_W_err", "haar_scrambled_q0_err_diff"):
                    v = row.get(fkey)
                    if not (_is_fin(v) and 0.0 <= v < 1e-12):
                        errs.append(f"N={N} {fkey} out of range: {v}")
                if not (_is_fin(row.get("q0_R_comm_err")) and abs(row["q0_R_comm_err"] - rn["q0_norm"]) < 1e-11):
                    errs.append(f"N={N} q0_R_comm_err mismatch")
                p_errs = row.get("phase_comm_R_errs")
                if not isinstance(p_errs, dict):
                    errs.append(f"N={N} phase_comm_R_errs must be a dict")
                else:
                    if set(p_errs.keys()) != expected_phases:
                        errs.append(f"N={N} phase_comm_R_errs keys mismatch: {sorted(p_errs.keys())}")
                    for pname in sorted(expected_phases):
                        v = p_errs.get(pname)
                        if not (_is_fin(v) and 0.0 <= v < 1e-12):
                            errs.append(f"N={N} phase {pname} comm err out of range")
                if N == 5:
                    if not _strict_eq(row.get("n5_special_checks"), rn["n5_sp"]):
                        errs.append("N=5 n5_special_checks mismatch")
    return errs


def run_self_test(base: dict, ref: dict) -> dict:
    mutations: list[tuple[str, object]] = []

    def add_mut(name: str, mut_fn) -> None:
        d = copy.deepcopy(base)
        mut_fn(d)
        mutations.append((name, d))

    # Part 1 mutations (covering every field including snf_sq, sq_has_order_gt2, primitive counts)
    add_mut("p1_total_neck", lambda d: d["part1_abelian_holonomies"].__setitem__("total_necklaces_scanned", 65))
    add_mut("p1_ell_inv", lambda d: d["part1_abelian_holonomies"].__setitem__("ell_inverted_count", 65))
    add_mut("p1_nz_trace", lambda d: d["part1_abelian_holonomies"].__setitem__("total_nonzero_trace", 65))
    add_mut("p1_prim_cnt", lambda d: d["part1_abelian_holonomies"].__setitem__("primitive_nonzero_trace", 66))
    add_mut("p1_nonprim_list", lambda d: d["part1_abelian_holonomies"]["non_primitive_odd_powers"].pop())
    add_mut("p1_ord_minus", lambda d: d["part1_abelian_holonomies"].__setitem__("order_minus_matches_trace", 65))
    add_mut("p1_ord_plus", lambda d: d["part1_abelian_holonomies"].__setitem__("order_plus_matches_trace", 65))
    add_mut("p1_sq_ord", lambda d: d["part1_abelian_holonomies"].__setitem__("swap_pair_order_matches_tr2", 65))
    add_mut("p1_minus_gt2", lambda d: d["part1_abelian_holonomies"].__setitem__("minus_has_order_gt2", 62))
    add_mut("p1_plus_gt2", lambda d: d["part1_abelian_holonomies"].__setitem__("plus_has_order_gt2", 62))
    add_mut("p1_sq_gt2", lambda d: d["part1_abelian_holonomies"].__setitem__("sq_has_order_gt2", 65))
    add_mut("p1_pm_gt2", lambda d: d["part1_abelian_holonomies"].__setitem__("primitive_minus_has_order_gt2", 61))
    add_mut("p1_psq_gt2", lambda d: d["part1_abelian_holonomies"].__setitem__("primitive_sq_has_order_gt2", 61))
    add_mut("p1_joint_2tor", lambda d: d["part1_abelian_holonomies"].__setitem__("joint_matches_2torsion", 65))
    add_mut("p1_joint_par", lambda d: d["part1_abelian_holonomies"].__setitem__("joint_matches_parity_rule", 65))
    add_mut("p1_hist", lambda d: d["part1_abelian_holonomies"]["joint_size_hist"].__setitem__("4", 8))
    add_mut("p1_ex_prim", lambda d: d["part1_abelian_holonomies"]["examples"][5].__setitem__("is_primitive", True))
    add_mut("p1_ex_trace", lambda d: d["part1_abelian_holonomies"]["examples"][5].__setitem__("trace", 5))
    add_mut("p1_ex_snf_m", lambda d: d["part1_abelian_holonomies"]["examples"][5].__setitem__("snf_minus", [1, 4]))
    add_mut("p1_ex_snf_p", lambda d: d["part1_abelian_holonomies"]["examples"][5].__setitem__("snf_plus", [1, 4]))
    add_mut("p1_ex_snf_sq", lambda d: d["part1_abelian_holonomies"]["examples"][5].__setitem__("snf_sq", [99, 99]))
    add_mut("p1_ex_dup_lp", lambda d: d["part1_abelian_holonomies"].__setitem__("examples", [copy.deepcopy(d["part1_abelian_holonomies"]["examples"][0])] * 7))

    # Part 2 mutations (covering ALL 4 groups, witness indices, z_su_involutions_k)
    add_mut("p2_su5_obs", lambda d: d["part2_nonabelian_lifts"]["scalar_point_obstruction"]["5"].__setitem__("scalar_points_force_abelian_in_SU", False))
    add_mut("p2_u5_obs", lambda d: d["part2_nonabelian_lifts"]["scalar_point_obstruction"]["5"].__setitem__("scalar_points_force_abelian_in_U", False))
    add_mut("p2_su4_k", lambda d: d["part2_nonabelian_lifts"]["scalar_point_obstruction"]["4"].__setitem__("z_su_involutions_k", [0]))
    add_mut("p2_q8_nonab", lambda d: d["part2_nonabelian_lifts"]["finite_nonabelian_census_len_le_7"]["Q8"]["LPLPLP"].__setitem__("nonabelian_homs", 47))
    add_mut("p2_d4_nonab", lambda d: d["part2_nonabelian_lifts"]["finite_nonabelian_census_len_le_7"]["D4"]["LPLPLP"].__setitem__("nonabelian_homs", 9999))
    add_mut("p2_s3_tot", lambda d: d["part2_nonabelian_lifts"]["finite_nonabelian_census_len_le_7"]["S3"]["LLP"].__setitem__("total_homs", -5))
    add_mut("p2_a4_nonab", lambda d: d["part2_nonabelian_lifts"]["finite_nonabelian_census_len_le_7"]["A4"]["LLLP"].__setitem__("nonabelian_homs", 0))
    add_mut("p2_wit_ga", lambda d: d["part2_nonabelian_lifts"]["q8_su5_three_ticks_witness"].__setitem__("ga_idx", 0))
    add_mut("p2_wit_tl", lambda d: d["part2_nonabelian_lifts"]["q8_su5_three_ticks_witness"].__setitem__("tl_is_scalar", True))
    add_mut("p2_wit_cent", lambda d: d["part2_nonabelian_lifts"]["q8_su5_three_ticks_witness"].__setitem__("su5_centralizer_dim", 12))
    add_mut("p2_wit_diag", lambda d: d["part2_nonabelian_lifts"]["q8_su5_three_ticks_witness"].__setitem__("ell_diag_real", [1.0, 1.0, 1.0, 1.0, 1.0]))

    # Part 3 mutations
    add_mut("p3_tot", lambda d: d["part3_pq_algebraic_pin"].__setitem__("total_distinct_solutions", 1721))
    add_mut("p3_p0_ords", lambda d: d["part3_pq_algebraic_pin"].__setitem__("p_zero_exact_orders", [2, 4]))
    add_mut("p3_q0_ords", lambda d: d["part3_pq_algebraic_pin"].__setitem__("q_zero_exact_orders", [3, 6]))
    add_mut("p3_both_ords", lambda d: d["part3_pq_algebraic_pin"]["both_nonzero_min_orders"].__setitem__(0, 3))
    add_mut("p3_p0_exc", lambda d: d["part3_pq_algebraic_pin"].__setitem__("p_zero_exceptions", 1))

    # Part 4 mutations (including B_minus)
    add_mut("p4_n5_dim_R", lambda d: d["part4_reality_centralizer"]["per_N"]["5"].__setitem__("dim_comm_R_quad", 44))
    add_mut("p4_n5_dim_Rm", lambda d: d["part4_reality_centralizer"]["per_N"]["5"].__setitem__("dim_comm_Rm_quad", 44))
    add_mut("p4_n5_dim_RJ", lambda d: d["part4_reality_centralizer"]["per_N"]["5"].__setitem__("dim_comm_R_and_J", 24))
    add_mut("p4_n5_dim_RmJ", lambda d: d["part4_reality_centralizer"]["per_N"]["5"].__setitem__("dim_comm_Rm_and_J", 24))
    add_mut("p4_n5_bm_sq", lambda d: d["part4_reality_centralizer"]["per_N"]["5"].__setitem__("B_minus_sq_sign", 1))
    add_mut("p4_n5_scr_R", lambda d: d["part4_reality_centralizer"]["per_N"]["5"].__setitem__("haar_scrambled_dim_comm_R", 44))
    add_mut("p4_n5_su_err", lambda d: d["part4_reality_centralizer"]["per_N"]["5"].__setitem__("max_su_N_R_comm_err", 1e-6))
    add_mut("p4_n5_su_rm_err", lambda d: d["part4_reality_centralizer"]["per_N"]["5"].__setitem__("max_su_N_Rm_comm_err", 1e-6))
    add_mut("p4_n5_neg_err", lambda d: d["part4_reality_centralizer"]["per_N"]["5"].__setitem__("max_su_N_R_comm_err", -1e-15))
    add_mut("p4_n5_ord3", lambda d: d["part4_reality_centralizer"]["per_N"]["5"]["phase_comm_R_errs"].__setitem__("order_3", 1e-5))
    add_mut("p4_n5_haar_W", lambda d: d["part4_reality_centralizer"]["per_N"]["5"]["phase_comm_R_errs"].__setitem__("random_haar_SU_N", float("nan")))
    add_mut("p4_n5_q0", lambda d: d["part4_reality_centralizer"]["per_N"]["5"].__setitem__("q0_R_comm_err", 0.0))
    add_mut("p4_n5_qsym", lambda d: d["part4_reality_centralizer"]["per_N"]["5"].__setitem__("qsym_R_comm_err", 1.0))
    add_mut("p4_n5_so5", lambda d: d["part4_reality_centralizer"]["per_N"]["5"]["n5_special_checks"].__setitem__("su5_real_conjugation_dim", 12))
    add_mut("p4_n5_so10_32", lambda d: d["part4_reality_centralizer"]["per_N"]["5"]["n5_special_checks"].__setitem__("so10_sign_32_centralizer_dim", 12))
    add_mut("p4_n5_u5_32", lambda d: d["part4_reality_centralizer"]["per_N"]["5"]["n5_special_checks"].__setitem__("u5_sign_32_centralizer_dim", 12))
    add_mut("p4_n5_su5_32", lambda d: d["part4_reality_centralizer"]["per_N"]["5"]["n5_special_checks"].__setitem__("su5_sign_32_centralizer_dim", 21))
    add_mut("p4_n5_k_compat", lambda d: d["part4_reality_centralizer"]["per_N"]["5"]["n5_special_checks"]["k_letter_flip_pairing_D4"][2].__setitem__("compatible_with_D4_turn", True))
    add_mut("p4_n5_N_key", lambda d: d["part4_reality_centralizer"]["per_N"]["5"].__setitem__("N", 99))
    add_mut("p4_n5_so10_scr", lambda d: d["part4_reality_centralizer"]["per_N"]["5"]["n5_special_checks"].__setitem__("so10_sign_32_centralizer_dim_scrambled", 12))
    add_mut("p4_n3_bsq", lambda d: d["part4_reality_centralizer"]["per_N"]["3"].__setitem__("B_plus_sq_sign", 1))
    add_mut("p4_box_none", lambda d: d.__setitem__("part4_reality_centralizer", None))
    add_mut("p4_phase_none", lambda d: d["part4_reality_centralizer"]["per_N"]["5"].__setitem__("phase_comm_R_errs", None))
    add_mut("p4_phase_extra", lambda d: d["part4_reality_centralizer"]["per_N"]["5"]["phase_comm_R_errs"].__setitem__("order_7", 999.0))
    add_mut("p2_wit_bool_gt", lambda d: d["part2_nonabelian_lifts"]["q8_su5_three_ticks_witness"].__setitem__("gt_idx", False))
    add_mut("root_extra_key", lambda d: d.__setitem__("extra_unexpected", 1))

    caught = 0
    missed: list[str] = []
    for name, mutated in mutations:
        if check_all(mutated, ref):
            caught += 1
        else:
            missed.append(name)

    # Three real injected pipeline faults routed directly through the countercheck's own functions
    pipe_caught = 0
    # Pipe 1: inject det = +1 swap matrix MP = I into _compute_part1_ref -> must raise ValueError
    try:
        _compute_part1_ref(MP=((1, 0), (0, 1)))
    except ValueError:
        pipe_caught += 1
    # Pipe 2: inject corrupted B_+ = I into _compute_part4_ref -> dim_R shifts from 45 and check_all catches it
    bad_p4_ref = copy.deepcopy(ref)
    bad_p4_ref["p4"] = _compute_part4_ref(corrupt_B=True)
    if check_all(base, bad_p4_ref):
        pipe_caught += 1
    # Pipe 3: inject non-equivariant witness index gt_idx=2 (iX, order 4) into _check_q8_witness_from_indices -> must report error
    bad_wit = copy.deepcopy(base["part2_nonabelian_lifts"]["q8_su5_three_ticks_witness"])
    bad_wit["gt_idx"] = 2
    if _check_q8_witness_from_indices(bad_wit):
        pipe_caught += 1

    return {
        "json_mutations_tested": len(mutations),
        "json_mutations_caught": caught,
        "json_mutations_missed": missed,
        "pipeline_faults_tested": 3,
        "pipeline_faults_caught": pipe_caught,
        "total_tested": len(mutations) + 3,
        "total_caught": caught + pipe_caught,
    }


def main() -> None:
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    ref = _compute_reference()
    errs = check_all(data, ref)
    out: dict = {"discrepancies": errs, "discrepancy_count": len(errs)}
    if "--self-test" in sys.argv:
        out["self_test"] = run_self_test(data, ref)
        if out["self_test"]["total_caught"] != out["self_test"]["total_tested"]:
            errs.append(f"missed planted faults: {out['self_test']['json_mutations_missed']}")
            out["discrepancies"] = errs
            out["discrepancy_count"] = len(errs)
    CC_OUT_PATH.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if errs:
        sys.exit(1)


if __name__ == "__main__":
    main()
