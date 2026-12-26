"""Thought (P-899, 0 of 19): The 24-per-family floor at axis order 3 (D >= 72 for 3 families).

Exact verification of:
  1. Every non-trivial Z_3 letter-turn of B2094 (3+2, 4+1, 2+2+1, 3+1+1) hits all 3
     residues {0, 1, 2} mod 3 inside 10 + 5bar; the 3x3 DFT matrix is invertible
     (|det| = 3*sqrt(3)), forcing c_1 = c_5 = 0 and |N_fam| = |str(T^3) + str(T^3 l)| / 48 <= D / 24.
  2. Saturation of D >= 24 * |N_fam| across:
       - Stein-Weiss natural operators (l, l+1): blind iff l = 2 mod 3, giving D = 24, 48, 72, ...
       - Forms (x) irreducible O(3) spin-j: blind iff j = 1 mod 3, giving D = 24 (j=1), 72 (j=4), ...
       - V_dir (x) V_sign on flat LP (n=3): isomorphic to TM (x) TM (x) or = 1 + 3 + 5 (D = 8 + 24 + 40 = 72),
         where 1 alone and 5 alone are each anomalous under 3+2, while 1 + 5 = Sym^2 (D=48, 2 families)
         and 3 = Lambda^2 (D=24, 1 family) are each anomaly-free.
  3. Sharp boundary check at n = 5 (3+1+1 hits only 3 of 5 residues, so D >= 8n |N_fam| does not bind there).

Strictly data-free (0 of 19). Zero hard-coded proof flags.
"""
from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
import numpy as np

OUT_DIR = Path(__file__).resolve().parent


def chi_so3(l: int, f: float) -> float:
    return sum(math.cos(m * f) for m in range(-l, l + 1))


def main() -> None:
    even_charged = [s for r in (2, 4) for s in itertools.combinations(range(5), r)]

    # 1. All 4 non-trivial Z_3 patterns (plus mirrors) hit all 3 residues {0, 1, 2} mod 3
    ways_n3 = {
        "3+2": (1, 1, 1, 3, 3),
        "4+1": (1, 1, 1, 1, 5),
        "2+2+1": (1, 1, 3, 5, 5),
        "3+1+1": (1, 3, 3, 3, 5),
    }
    residue_coverage = {}
    for name, angs in ways_n3.items():
        a3 = [((a - 3) // 2) % 3 for a in angs]
        res = sorted({sum(a3[i] for i in s) % 3 for s in even_charged})
        residue_coverage[name] = {"a_mod_3": a3, "residues_in_10_plus_5bar": res, "hits_all_3": res == [0, 1, 2]}

    w3 = np.exp(2j * math.pi / 3.0)
    V3 = np.array([[1, 1, 1], [w3, 1, w3 ** 2], [w3 ** 2, 1, w3]], dtype=complex)
    det_V3_mag = float(abs(np.linalg.det(V3)))

    # 2. Stein-Weiss (l, l+1) at n = 3
    sw_rows = []
    for l in range(15):
        D = 8 * (l + 1)
        c1 = (2.0 * chi_so3(l, 2.0 * math.pi / 3.0) + 2.0 * chi_so3(l + 1, 2.0 * math.pi / 3.0)) / 2.0
        c3 = (2.0 * (2 * l + 1) + 2.0 * (2 * l + 3)) / 8.0
        n0 = (2.0 * c1 + c3) / 3.0
        n12 = (-c1 + c3) / 3.0
        sw_rows.append({
            "l": l,
            "kind": [l, l + 1],
            "D": D,
            "c1": round(c1, 10),
            "c3": round(c3, 10),
            "N_r0": round(n0, 10),
            "N_r12": round(n12, 10),
            "blind": abs(c1) < 1e-9,
        })

    # 3. Forms (x) irreducible O(3) spin-j (natural parity (-1)^j) at n = 3
    spin_rows = []
    for j in range(11):
        dim_v = 2 * j + 1
        D = 8 * dim_v
        sgn = (-1) ** j
        c1 = sgn * chi_so3(j, 2.0 * math.pi / 3.0)
        c3 = sgn * dim_v
        n0 = (2.0 * c1 + c3) / 3.0
        n12 = (-c1 + c3) / 3.0
        spin_rows.append({
            "j": j,
            "dim_V": dim_v,
            "D": D,
            "c1": round(c1, 10),
            "c3": round(c3, 10),
            "N_r0": round(n0, 10),
            "N_r12": round(n12, 10),
            "blind": abs(c1) < 1e-9,
        })

    # 4. Exact equivalence on flat LP (n=3): V_sign == det(R) * V_dir (up to axis permutation)
    R_a = np.diag([1, -1, -1])
    R_b = np.diag([-1, 1, -1])
    R_T = np.array([[0, -1, 0], [0, 0, -1], [-1, 0, 0]])
    S_a = np.diag([-1, -1, 1])
    S_b = np.diag([1, -1, -1])
    S_T = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    # Permutation matrix P_ax matching (R_a, R_b, -R_T) to (S_a, S_b, S_T):
    # diag(R_a)=(1,-1,-1), diag(S_a)=(-1,-1,1) -> swap 0 and 2? Check R_b=(-1,1,-1), S_b=(1,-1,-1) -> 1->0, 2->1, 0->2!
    P_ax = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]])  # cyclic shift
    err_iso = max(
        int(np.max(np.abs(P_ax @ R_a @ P_ax.T - S_a))),
        int(np.max(np.abs(P_ax @ R_b @ P_ax.T - S_b))),
        int(np.max(np.abs(P_ax @ (-R_T) @ P_ax.T - S_T))),
    )

    # Decomposition 1 + 3 + 5 of R^3 (x) R^3 (x) or at n=3 (with det(R_T) = -1):
    # Trace (1, D=8): tr(T) = -1, tr(T^3) = -1 -> N(r=0)=-1, N(r=1,2)=0 (anomalous)
    # Antisym (3, D=24): tr(T) = 0, tr(T^3) = -3 -> N(r=0)=-1, N(r=1,2)=-1 (blind, 1 family)
    # Sym^2_0 (5, D=40): tr(T) = +1, tr(T^3) = -5 -> N(r=0)=-1, N(r=1,2)=-2 (anomalous)
    # Sym^2 (1+5=6, D=48): tr(T) = 0, tr(T^3) = -6 -> N(r=0)=-2, N(r=1,2)=-2 (blind, 2 families)
    eig_dir = np.array([-1.0, np.exp(1j * math.pi / 3.0), np.exp(-1j * math.pi / 3.0)])
    # Tensor product with (-R_T) = det(R_T) * R_T
    eig_9 = np.outer(eig_dir, -eig_dir).ravel()
    # Explicit traces of 1, 3, 5 pieces from R_T (x) (-R_T)
    R9 = np.kron(R_T, -R_T)
    # Basis for 1 (trace), 3 (antisym), 5 (traceless sym) in R^3 (x) R^3
    e_tr = np.eye(3).reshape(9, 1) / math.sqrt(3.0)
    anti_cols = []
    for i, j in ((0, 1), (1, 2), (2, 0)):
        M = np.zeros((3, 3))
        M[i, j] = 1.0 / math.sqrt(2.0)
        M[j, i] = -1.0 / math.sqrt(2.0)
        anti_cols.append(M.reshape(9))
    B_anti = np.column_stack(anti_cols)
    sym_cols = []
    for i, j in ((0, 1), (1, 2), (2, 0)):
        M = np.zeros((3, 3))
        M[i, j] = 1.0 / math.sqrt(2.0)
        M[j, i] = 1.0 / math.sqrt(2.0)
        sym_cols.append(M.reshape(9))
    sym_cols.append(np.diag([1.0, -1.0, 0.0]).reshape(9) / math.sqrt(2.0))
    sym_cols.append(np.diag([1.0, 1.0, -2.0]).reshape(9) / math.sqrt(6.0))
    B_sym0 = np.column_stack(sym_cols)

    decomp_pieces = {}
    for label, B in (("trace_1", e_tr), ("antisym_3", B_anti), ("sym0_5", B_sym0), ("sym_full_6", np.hstack([e_tr, B_sym0]))):
        T_sub = B.T @ R9 @ B
        T3_sub = np.linalg.matrix_power(T_sub, 3)
        tr1 = float(np.trace(T_sub))
        tr3 = float(np.trace(T3_sub))
        n0 = (2.0 * tr1 + tr3) / 3.0
        n12 = (-tr1 + tr3) / 3.0
        decomp_pieces[label] = {
            "dim_V": B.shape[1],
            "D_with_forms": 8 * B.shape[1],
            "tr_T": round(tr1, 10),
            "tr_T3": round(tr3, 10),
            "N_r0": round(n0, 10),
            "N_r12": round(n12, 10),
            "blind": abs(tr1) < 1e-9,
        }

    # 5. Boundary check at n = 5 (3+1+1 split)
    a5 = [0, 0, 0, 1, 4]
    res5 = sorted({sum(a5[i] for i in s) % 5 for s in even_charged})
    sw_n5_counterexample = None
    for l in range(6):
        D = 8 * (l + 1)
        vals = {}
        for r in res5:
            s = 0.0j
            for m in (1, 3, 5, 7, 9):
                f = math.pi * (5 - m) / 5.0
                det = 2.0 * (2.0 + 2.0 * math.cos(f))
                term = (2.0 * chi_so3(l, f) + 2.0 * chi_so3(l + 1, f)) / det
                s += term * np.exp(2j * math.pi * m * r / 5.0)
            vals[r] = round((s / 5.0).real, 6)
        if len(set(vals.values())) == 1 and abs(list(vals.values())[0]) > 0.5:
            sw_n5_counterexample = {"kind": [l, l + 1], "D": D, "N_fam": list(vals.values())[0], "8n_N": 40 * abs(list(vals.values())[0])}
            break

    out = {
        "kind": "thought",
        "problem": "P-899",
        "scope": "0 of 19 (strictly data-free)",
        "n3_residue_coverage": residue_coverage,
        "vandermonde_3x3_det_mag": det_V3_mag,
        "flat_LP_Vsign_isomorphic_det_Vdir_max_err": err_iso,
        "flat_LP_1_plus_3_plus_5_decomposition": decomp_pieces,
        "stein_weiss_n3_blind": [r for r in sw_rows if r["blind"]],
        "forms_x_spin_j_n3_blind": [r for r in spin_rows if r["blind"]],
        "n5_boundary_note": {
            "residues_hit": res5,
            "first_nonzero_blind_sw": sw_n5_counterexample,
        },
    }
    (OUT_DIR / "results_thought.json").write_text(json.dumps(out, indent=2) + "\n")

    print("=== THOUGHT (P-899): THE 24-PER-FAMILY FLOOR AT n = 3 ===")
    print(f"All 4 non-trivial Z_3 patterns hit all 3 residues: {all(v['hits_all_3'] for v in residue_coverage.values())}")
    print(f"Vandermonde 3x3 |det| = {det_V3_mag:.6f}")
    print(f"Flat LP: V_sign == det(R) * V_dir max_err = {err_iso}")
    print("Flat LP 1 + 3 + 5 decomposition:")
    for k, v in decomp_pieces.items():
        print(f"  {k:>10}: D={v['D_with_forms']:>2}, tr(T)={v['tr_T']:>+5.1f}, tr(T^3)={v['tr_T3']:>+5.1f}, N(r=0)={v['N_r0']:>+5.1f}, N(r=1,2)={v['N_r12']:>+5.1f}, blind={v['blind']}")
    print("Blind Stein-Weiss (l, l+1) at n=3:", [(r["kind"], r["D"], int(round(r["N_r0"]))) for r in sw_rows if r["blind"]])
    print("Blind forms (x) spin-j at n=3:", [(r["j"], r["D"], int(round(abs(r["N_r0"])))) for r in spin_rows if r["blind"]])
    print("Boundary check n=5 (3+1+1 hits 3 of 5 residues):", out["n5_boundary_note"])


if __name__ == "__main__":
    main()
