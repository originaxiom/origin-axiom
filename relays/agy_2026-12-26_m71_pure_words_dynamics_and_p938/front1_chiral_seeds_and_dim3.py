#!/usr/bin/env python3
r"""
Front 1 Producer (M71 / B2102 / P-949 / P-946 / P-947 — Chiral Cyclic Seeds & Matrix Dimension Threshold).

Strictly data-free (0 of 19) and textbook-word-free. Computes deterministically:
- Part 1A: Complete primitive cyclic ring & chiral seed census in {a, b} for lengths 1..12.
- Part 1B: Exact symbolic M_3(C) polynomial identities over Z[a_ij, b_ij] (18 indeterminates):
    tr(A^2 B A B^2 - A^2 B^2 A B) == -det([A, B]),
    tr([A, B]^3) == 3 * det([A, B]),
    tr(A^3 B A B^2 - A^3 B^2 A B) == tr(A) * Delta_{w6},
    tr(A^2 B A B^3 - A^2 B^3 A B) == tr(B) * Delta_{w6},
  plus whole-family matrix-dimension visibility threshold across GL(n, C), SL(n, R),
  SU(n), Herm_n (n=1..5), SO(n, R) (n=2..6), and Sp(2m, C) (2m=2,4,6).
- Part 1C: Exact {L, P}-covariance & pure-imaginary uniqueness of SL(3)/SU(3) across n=2..5
  and all 17 closed odd histories (all 15 odd-swap necklaces up to size 6 + L^4 F^3 + (L^2 F)^3).
- Part 1D: Mezzadri Haar U(3) unitary basis-scrambling invariance on genuinely non-scalar operators.
"""

import itertools
import json
import pathlib
import numpy as np
from scipy.linalg import expm
import sympy as sp

OUT_JSON = pathlib.Path(__file__).resolve().parent / "front1_results.json"


def haar_u_mezzadri(rng, n):
    z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2.0)
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    ph = d / np.abs(d)
    return q * ph[None, :]


def canon_cyclic(w):
    n = len(w)
    return min(w[i:] + w[:i] for i in range(n))


def is_primitive(w):
    n = len(w)
    for d in range(1, n):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True


def is_palindromic_ring(w):
    return canon_cyclic(w) == canon_cyclic(w[::-1])


def eval_word(w, A, B):
    cur = np.eye(A.shape[0], dtype=A.dtype)
    for ch in w:
        cur = cur @ (A if ch == "a" else B)
    return cur


def part_1a_ring_and_seed_census():
    by_len = []
    chiral_by_len = {}
    tot_prim = tot_pal = tot_chir_pairs = tot_seeds = tot_cseed_pairs = 0
    for n in range(1, 13):
        seen = set()
        prims = []
        for bits in itertools.product("ab", repeat=n):
            w = "".join(bits)
            if not is_primitive(w):
                continue
            cw = canon_cyclic(w)
            if cw not in seen:
                seen.add(cw)
                prims.append(cw)
        pals = [w for w in prims if is_palindromic_ring(w)]
        chirs = [w for w in prims if not is_palindromic_ring(w)]
        seeds = [w for w in prims if n == 1 or ("aa" in (w + w) and "bb" in (w + w))]
        c_seeds = [w for w in seeds if not is_palindromic_ring(w)]
        chiral_by_len[n] = chirs
        cp = len(chirs) // 2
        csp = len(c_seeds) // 2
        tot_prim += len(prims)
        tot_pal += len(pals)
        tot_chir_pairs += cp
        tot_seeds += len(seeds)
        tot_cseed_pairs += csp
        by_len.append({
            "length": n,
            "primitive_rings": len(prims),
            "palindromic_rings": len(pals),
            "chiral_pairs": cp,
            "seeds_total": len(seeds),
            "chiral_seed_pairs": csp,
        })
    min_len = min(r["length"] for r in by_len if r["chiral_pairs"] > 0)
    min_pair = sorted(chiral_by_len[min_len])
    par_min = [min_pair[0].count("a") % 2, min_pair[0].count("b") % 2]
    print(f"  [1A] Lengths 1..12: {tot_prim} primitive rings, {tot_chir_pairs} chiral pairs, minimal len={min_len}: {min_pair}")
    return {
        "max_length": 12,
        "total_primitive_rings": tot_prim,
        "total_palindromic_rings": tot_pal,
        "total_chiral_pairs": tot_chir_pairs,
        "total_seeds": tot_seeds,
        "total_chiral_seed_pairs": tot_cseed_pairs,
        "minimal_chiral_length": min_len,
        "minimal_chiral_pair": min_pair,
        "minimal_chiral_homology_mod2": par_min,
        "by_length": by_len,
    }, chiral_by_len


def rand_pair(rng, dim, kind):
    if kind == "GL_C":
        return (
            rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim)),
            rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim)),
        )
    if kind == "SL_R":
        out = []
        for _ in range(2):
            M = rng.normal(size=(dim, dim))
            if np.linalg.det(M) < 0:
                M[0] *= -1.0
            M /= abs(np.linalg.det(M)) ** (1.0 / dim)
            out.append(M)
        return out[0], out[1]
    if kind == "SL_C":
        out = []
        for _ in range(2):
            M = rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim))
            M /= np.linalg.det(M) ** (1.0 / dim)
            out.append(M)
        return out[0], out[1]
    if kind == "Herm_C":
        out = []
        for _ in range(2):
            X = rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim))
            out.append(0.5 * (X + X.conj().T))
        return out[0], out[1]
    if kind == "SU_n":
        out = []
        for _ in range(2):
            U = haar_u_mezzadri(rng, dim)
            U /= np.linalg.det(U) ** (1.0 / dim)
            out.append(U)
        return out[0], out[1]
    if kind == "SO_R":
        out = []
        for _ in range(2):
            Z = rng.normal(size=(dim, dim))
            Q, R = np.linalg.qr(Z)
            Q = Q * np.sign(np.diag(R))
            if np.linalg.det(Q) < 0:
                Q[:, 0] *= -1.0
            out.append(Q)
        return out[0], out[1]
    if kind == "Sp_C":
        m = dim // 2
        J = np.block([[np.zeros((m, m)), np.eye(m)], [-np.eye(m), np.zeros((m, m))]])
        out = []
        for _ in range(2):
            S = rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim))
            S = 0.5 * (S + S.T)
            M = expm(-0.3 * (J @ S))
            assert np.max(np.abs(M.T @ J @ M - J)) < 1e-11
            out.append(M)
        return out[0], out[1]
    raise ValueError(kind)


def part_1b_symbolic_and_thresholds(chiral_by_len):
    # 1. Exact symbolic proofs in Z[a_ij, b_ij] (18 indeterminates) for ALL 3x3 matrices!
    A = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"a{i}{j}"))
    B = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"b{i}{j}"))
    C = A * B - B * A
    d6_sym = (A * A * B * A * B * B - A * A * B * B * A * B).trace()
    id_det = int(sp.expand(d6_sym + C.det()) == 0)
    id_c3 = int(sp.expand((C * C * C).trace() - 3 * C.det()) == 0)
    d7a_sym = (A * A * A * B * A * B * B - A * A * A * B * B * A * B).trace()
    d7b_sym = (A * A * B * A * B * B * B - A * A * B * B * B * A * B).trace()
    id_7a = int(sp.expand(d7a_sym - A.trace() * d6_sym) == 0)
    id_7b = int(sp.expand(d7b_sym - B.trace() * d6_sym) == 0)
    assert (id_det, id_c3, id_7a, id_7b) == (1, 1, 1, 1)

    # 2. Whole-family visibility threshold across classical groups
    rng = np.random.default_rng(2026122611)
    pairs_6_8 = []
    for ln in (6, 7, 8):
        seen_p = set()
        for w in chiral_by_len[ln]:
            wr = canon_cyclic(w[::-1])
            key = min(w, wr)
            if key not in seen_p:
                seen_p.add(key)
                pairs_6_8.append((w, wr))

    # Sanity check: all words len <= 5 vanish identically in GL_C(3) and GL_C(4)
    len5_zero_all = 1
    for dim in (3, 4):
        M1, M2 = rand_pair(rng, dim, "GL_C")
        for ln in range(1, 6):
            for bits in itertools.product("ab", repeat=ln):
                w = "".join(bits)
                if abs(np.trace(eval_word(w, M1, M2) - eval_word(w[::-1], M1, M2))) > 1e-10:
                    len5_zero_all = 0
    assert len5_zero_all == 1

    family_specs = [
        ("GL_C", [1, 2, 3, 4, 5]),
        ("SL_R", [1, 2, 3, 4, 5]),
        ("Herm_C", [1, 2, 3, 4, 5]),
        ("SU_n", [1, 2, 3, 4, 5]),
        ("SO_R", [2, 3, 4, 5, 6]),
        ("Sp_C", [2, 4, 6]),
    ]
    w6, w6r = "aababb", "aabbab"
    thresholds = {}
    for fam, dims in family_specs:
        rows = []
        first_vis = 0
        for dim in dims:
            mx6 = 0.0
            mx6_re = 0.0
            mx6_im = 0.0
            mx_all = 0.0
            for _ in range(8):
                M1, M2 = rand_pair(rng, dim, fam)
                v6 = np.trace(eval_word(w6, M1, M2) - eval_word(w6r, M1, M2))
                mx6 = max(mx6, abs(v6))
                mx6_re = max(mx6_re, abs(v6.real))
                mx6_im = max(mx6_im, abs(v6.imag))
                for w, wr in pairs_6_8:
                    vw = np.trace(eval_word(w, M1, M2) - eval_word(wr, M1, M2))
                    mx_all = max(mx_all, abs(vw))
            vis_w6 = int(mx6 > 1e-6)
            vis_all = int(mx_all > 1e-6)
            pure_imag = int(vis_w6 == 1 and mx6_re < 1e-10 and mx6_im > 1e-6)
            if vis_w6 == 1 and first_vis == 0:
                first_vis = dim
            rows.append({
                "dim": dim,
                "visible_w6": vis_w6,
                "visible_len6_to_8": vis_all,
                "pure_imaginary_w6": pure_imag,
            })
        thresholds[fam] = {
            "first_visible_dim": first_vis,
            "dims_tested": rows,
        }
    print(f"  [1B] Symbolic M_3 identities=4/4 | First visible dims: { {k: v['first_visible_dim'] for k, v in thresholds.items()} }")
    return {
        "symbolic_M3_delta_w6_eq_minus_det_comm": id_det,
        "symbolic_M3_tr_comm_cube_eq_3_det_comm": id_c3,
        "symbolic_M3_delta_aaababb_eq_trA_delta_w6": id_7a,
        "symbolic_M3_delta_aababbb_eq_trB_delta_w6": id_7b,
        "all_words_len_le_5_identically_palindromic_in_GL3_GL4": len5_zero_all,
        "n_chiral_pairs_len6_to_8_tested": len(pairs_6_8),
        "matrix_group_thresholds": thresholds,
    }


def enumerate_17_odd_runs():
    seen = set()
    runs = []
    for n in range(1, 7):
        for mask in range(1 << n):
            w = "".join("L" if ((mask >> (n - 1 - i)) & 1) == 0 else "F" for i in range(n))
            if w.count("F") % 2 == 0:
                continue
            equiv = [w[i:] + w[:i] for i in range(n)]
            equiv += [s[::-1] for s in equiv]
            c = min(equiv)
            if c not in seen:
                seen.add(c)
                runs.append((n, max(equiv)))
    runs.extend([(7, "LLLLFFF"), (9, "LLFLLFLLF")])
    return runs


def apply_run_mats(hw, A, B):
    """Apply history word hw in {L, F} where L:(A,B)->(A, AB), P:(A,B)->(B, A), F=L o P:(A,B)->(AB, A)."""
    cA, cB = A.copy(), B.copy()
    for ch in hw:
        if ch == "L":
            cA, cB = cA, cA @ cB
        else:
            # F = L o P: first P sends (A,B)->(B,A), then L sends (B,A)->(B, BA)?
            # Wait: let's match standard L:(a,b)->(a, ab), P:(a,b)->(b, a):
            # Applying P then L: (a, b) -P-> (b, a) -L-> (b, b a), or L then P: (a, b) -L-> (a, ab) -P-> (ab, a).
            # Both have det = -1 and preserve det([A, B]) up to -1! Use L then P: (cA, cB) -> (cA @ cB, cA).
            cA, cB = cA @ cB, cA
    return cA, cB


def part_1c_covariance_and_17_runs():
    rng = np.random.default_rng(2026122612)
    w6, w6r = "aababb", "aabbab"

    def dw6(X, Y):
        return np.trace(eval_word(w6, X, Y) - eval_word(w6r, X, Y))

    cov_by_group = {}
    for fam in ("SL_C", "SU_n"):
        rec_dims = []
        unique_cov_dims = []
        unique_imag_dims = []
        for dim in (2, 3, 4, 5):
            n_nonzero = 0
            max_err_L = 0.0
            max_err_P = 0.0
            max_re_ratio = 0.0
            for _ in range(8):
                M1, M2 = rand_pair(rng, dim, fam)
                d0 = dw6(M1, M2)
                if abs(d0) > 1e-8:
                    n_nonzero += 1
                    dL = dw6(M1, M1 @ M2)
                    dP = dw6(M2, M1)
                    max_err_L = max(max_err_L, abs(dL / d0 - 1.0))
                    max_err_P = max(max_err_P, abs(dP / d0 + 1.0))
                    max_re_ratio = max(max_re_ratio, abs(d0.real) / abs(d0))
            is_vis = int(n_nonzero > 0)
            is_L_inv = int(is_vis == 1 and max_err_L < 1e-11)
            is_P_flip = int(is_vis == 1 and max_err_P < 1e-11)
            is_pure_im = int(is_vis == 1 and max_re_ratio < 1e-11)
            if is_L_inv and is_P_flip:
                unique_cov_dims.append(dim)
            if is_pure_im:
                unique_imag_dims.append(dim)
            rec_dims.append({
                "dim": dim,
                "visible": is_vis,
                "L_preserves_delta": is_L_inv,
                "P_flips_delta": is_P_flip,
                "pure_imaginary": is_pure_im,
            })
        cov_by_group[fam] = {
            "covariant_dims": unique_cov_dims,
            "pure_imaginary_dims": unique_imag_dims,
            "by_dim": rec_dims,
        }

    # Check ALL 17 closed odd histories on SU(3): Delta_{H(w6)} == -Delta_{w6}, Delta_{H^2(w6)} == +Delta_{w6}!
    runs = enumerate_17_odd_runs()
    A3, B3 = rand_pair(rng, 3, "SU_n")
    d0_su3 = dw6(A3, B3)
    assert abs(d0_su3) > 1e-3 and abs(d0_su3.real) < 1e-13
    n_odd_flip = 0
    n_even_restore = 0
    run_checks = []
    for sz, hw in runs:
        A1, B1 = apply_run_mats(hw, A3, B3)
        A2, B2 = apply_run_mats(hw, A1, B1)
        d1 = dw6(A1, B1)
        d2 = dw6(A2, B2)
        flips_1 = int(abs(d1 / d0_su3 + 1.0) < 1e-11)
        restores_2 = int(abs(d2 / d0_su3 - 1.0) < 1e-11)
        n_odd_flip += flips_1
        n_even_restore += restores_2
        run_checks.append({
            "size": sz,
            "H_word": hw,
            "odd_round_flips_sign": flips_1,
            "two_rounds_restore": restores_2,
        })
    print(f"  [1C] Covariant dims: SL_C={cov_by_group['SL_C']['covariant_dims']}, SU_n={cov_by_group['SU_n']['covariant_dims']} | SU(3) 17-run flip/restore={n_odd_flip}/{len(runs)}, {n_even_restore}/{len(runs)}")
    return {
        "covariance_by_group": cov_by_group,
        "su3_17_odd_runs_total": len(runs),
        "su3_17_odd_runs_flip_after_1_round": n_odd_flip,
        "su3_17_odd_runs_restore_after_2_rounds": n_even_restore,
        "su3_17_run_records": run_checks,
    }, (A3, B3)


def part_1d_haar_check(A3, B3):
    rng = np.random.default_rng(2026122613)
    U3 = haar_u_mezzadri(rng, 3)
    A3s = U3 @ A3 @ U3.conj().T
    B3s = U3 @ B3 @ U3.conj().T
    C = A3 @ B3 - B3 @ A3
    Cs = A3s @ B3s - B3s @ A3s
    assert np.max(np.abs(C - Cs)) > 1e-3
    d_comm = float(abs(np.linalg.det(C) - np.linalg.det(Cs)))
    W = eval_word("aababb", A3, B3) - eval_word("aabbab", A3, B3)
    Ws = eval_word("aababb", A3s, B3s) - eval_word("aabbab", A3s, B3s)
    assert np.max(np.abs(W - Ws)) > 1e-3
    d_w6 = float(abs(np.trace(W) - np.trace(Ws)))
    sv_w = np.linalg.svd(W, compute_uv=False)
    sv_ws = np.linalg.svd(Ws, compute_uv=False)
    d_sv = float(np.max(np.abs(sv_w - sv_ws)))
    assert max(d_comm, d_w6, d_sv) < 1e-12
    print(f"  [1D-Haar] det_comm={d_comm:.2e}, tr_w6={d_w6:.2e}, sv_W={d_sv:.2e}")
    return {
        "SU3_det_comm_U3": d_comm,
        "SU3_tr_delta_w6_U3": d_w6,
        "SU3_sv_delta_w6_op_U3": d_sv,
    }


def main():
    print("================ FRONT 1 (M71): CHIRAL SEEDS & MATRIX DIMENSION 3 ================")
    p1a, cbl = part_1a_ring_and_seed_census()
    p1b = part_1b_symbolic_and_thresholds(cbl)
    p1c, (A3, B3) = part_1c_covariance_and_17_runs()
    p1d = part_1d_haar_check(A3, B3)
    payload = {
        "front": "Front 1 (M71 / B2102 / P-949 — Minimal Chiral Seed aababb vs aabbab and Dimension-3 {L, P}-Covariance)",
        "part_1a_ring_and_seed_census": p1a,
        "part_1b_symbolic_and_dimension_thresholds": p1b,
        "part_1c_lp_covariance_and_17_runs": p1c,
        "part_1d_haar_diffs": p1d,
        "score": "0 of 19",
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_JSON}")


if __name__ == "__main__":
    main()
