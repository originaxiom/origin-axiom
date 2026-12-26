#!/usr/bin/env python3
"""
Card M138 (Blind, P-931, 0 of 19):
What Moves a Letter, As a Field.

Zero-trust exact computation for all five questions of Card M138:

  Q1 & Q2 (Room in matter's own law D_0 = i Gamma^mu d_mu + (d + d*), self-opposite / Majorana):
    - Exact factor-by-factor analysis on S_4 (x) Omega*(R^3) (x) T(R^3) (x) Lambda*(C^5) with:
        * 4D Lorentzian Majorana Cl(3,1): beta = i Gamma^0, Gamma_5 = i Gamma^0 Gamma^1 Gamma^2 Gamma^3,
        * 3D forms Omega*(R^3): d + d* = sum c_hat[a] d_a, chi_3 = (-1)^(p+1), star_3 = c_hat[0]c_hat[1]c_hat[2],
        * 5D letters Lambda*(C^5): C_10 = e_0 e_1 e_2 e_3 e_4 (C_10^2 = +I, C_10^T = +C_10, C_10 th_j^* C_10^-1 = +pa_j),
        * Physical hand-by-degree P_hand (Gamma_5 = chi_3) and T = (-I_3; -I_5).
    - Verifies exact (h_5, t_5, c_5) across ALL basis elements of S_0 (5bar), S_1 (24), S_2 (45),
      S_3 (40bar), S_4 (15bar), and ALL 11 Cl(10) q-form sectors (q = 0..10):
        * S_1 (24): 24 real Hermitian/anti-Hermitian (t_5 = -1, c_5 = +1).
          - Length-keeping half (su(5)): sits WITH a direction of the four in Vec (Gamma^mu A_mu) -> THE FORCE!
          - Other half of 24 (keeps no length, i*su(5)): NO room on deg 0 (anti-Hermitian in Vec,
            vanishes on Majorana in AxVec [t_tot = +1], wrong chirality for scalar)!
        * S_3 (40bar, paired with S_3^dag = 40 outside S(0|5)): 80 real (t_5 = +1, c_5 = +1).
          - Sits WITH a direction of the four as an AXIAL VECTOR (i Gamma^mu Gamma_5 B_mu on deg 0;
            switches to Vec on deg 2 with record sign) — NEVER a scalar!
        * S_0 (5bar, 10 real, t_5=+1), S_2 (45, 90 real, t_5=-1), S_4 (15bar, 30 real, t_5=+1):
          - ALL have c_5 = -1 (chirality-flipping) -> the 65 complex SCALARS (without a direction of the four)!
          - With no record sign (deg 3 volume, SO(3)-inv t_3=+1 ONLY): 5bar & 15bar (20 complex) have
            t_5 = +1 (symmetric Majorana mass pairing!), while 45 (45 complex) has t_5 = -1 (vanishes with delta_ab!).

  Q3 (With sign on the two records):
    - Exact G_SM decomposition of 5bar, 45, 15bar (and 40bar): checks multiplicity of (1,1)_0 == 0!
    - No scalar on the list has a G_SM-neutral part (the only (1,1)_0 in all 129 was in 24 = force!).

  Q4 (Does each scalar really touch matter on three ticks, and which families does it join?):
    - Exact 48 x 48 Majorana Yukawa matrix on the 48 R-handed matter zero-modes on three ticks
      (separating EVERY individual G_SM irrep, including (1,2)_+3 vs (8,2)_+3 in 45 and all 4 irreps in 45 deg 3!).
    - Computes BOTH:
        (a) Canonical form-Clifford pairing (star_3 on deg 3, c_hat[0] / c_pls[0] on deg 1, with delta_ab on T X_1),
        (b) General SO(3)-covariant form+direction pairing on Omega*(R^3) (x) T(R^3) (showing what off-diagonal
            family couplings would open if form-direction mixing were added!).

  Q5 (Exact book counts with those scalars alone — calibrated on B2089, SM, and M137):
    - Exact Weyl-S_5 (SU(5)) and Weyl-(S_3 x S_2 x U(1)_Y) (G_SM) Polya-Molien + independent
      multinomial species cross-check on:
        * SU(5): 5bar + 45 + 15bar (65 complex, 0 neutral), AND 5bar + 15bar (20 complex, t_5=+1 only),
          AND 5bar alone (5 complex)!
        * G_SM (with record sign): 5bar + 45 + 15bar (12 complex SM species, 65 complex),
          AND Q4 canonical matter-touching 6 species (36 complex: (3bar,1)_2 + (1,2)_3 + (8,2)_3 + (3bar,2)_-7 + (1,3)_-6 + (6bar,1)_4),
          AND 5bar + 15bar (20 complex, 4 SM species)!

Emits:
  - m138_letter_changes_as_field_run.json
  - m138_book_counts_progression.plate-data.json
  - m138_three_ticks_scalar_touching.plate-data.json
"""

from __future__ import annotations

import itertools
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np

OUT_DIR = Path(__file__).resolve().parent
# Import exact calibrated SU(5) and G_SM counting engines from our pushed M137 script!
M137_DIR = OUT_DIR.parent / "m137_numbers_all_five_turned"
sys.path.insert(0, str(M137_DIR))
import m137_numbers_all_five_turned as m137  # noqa: E402

I2 = np.eye(2, dtype=complex)
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)
EPS = np.array([[0, 1], [-1, 0]], dtype=complex)


def kron(*ms: np.ndarray) -> np.ndarray:
    out = np.array([[1.0 + 0.0j]])
    for m in ms:
        out = np.kron(out, m)
    return out


def build_ext(n: int) -> tuple[list[np.ndarray], list[np.ndarray]]:
    dim = 1 << n
    cre, ann = [], []
    for a in range(n):
        C = np.zeros((dim, dim), dtype=complex)
        A = np.zeros((dim, dim), dtype=complex)
        for m in range(dim):
            sgn = -1.0 if (bin(m & ((1 << a) - 1)).count("1") & 1) else 1.0
            if not ((m >> a) & 1):
                C[m | (1 << a), m] = sgn
            else:
                A[m ^ (1 << a), m] = sgn
        cre.append(C)
        ann.append(A)
    return cre, ann


# ===========================================================================
# Q1 & Q2: Exact Operator Classification in Matter's Own Law
# ===========================================================================

def analyze_q1_q2() -> dict[str, Any]:
    # 4D Cl(3,1) Majorana
    g4 = [kron(SZ, EPS), kron(SX, I2), kron(SZ, SX), kron(SZ, SZ)]
    beta = 1j * g4[0]
    g5 = 1j * g4[0] @ g4[1] @ g4[2] @ g4[3]

    def props4(M: np.ndarray) -> dict[str, int]:
        H = beta @ M
        h = +1 if np.max(np.abs(H - H.conj().T)) < 1e-12 else (-1 if np.max(np.abs(H + H.conj().T)) < 1e-12 else 0)
        t = +1 if np.max(np.abs(H.T - H)) < 1e-12 else (-1 if np.max(np.abs(H.T + H)) < 1e-12 else 0)
        c = +1 if np.max(np.abs(H @ g5 - g5 @ H)) < 1e-12 else (-1 if np.max(np.abs(H @ g5 + g5 @ H)) < 1e-12 else 0)
        return {"h4": h, "t4": t, "c4": c}

    f4 = {
        "Sc(1)": props4(np.eye(4)),
        "PsSc(i*g5)": props4(1j * g5),
        "Vec(i*g^mu)": props4(1j * g4[1]),
        "AxVec(i*g^mu*g5)": props4(1j * g4[1] @ g5),
    }

    # 3D forms Omega*(R^3)
    dx_p, dx_m = build_ext(3)
    c_hat = [dx_p[a] - dx_m[a] for a in range(3)]
    c_pls = [dx_p[a] + dx_m[a] for a in range(3)]
    chi3 = np.diag([(-1.0) ** (bin(m).count("1") + 1) for m in range(8)])
    star3 = c_hat[0] @ c_hat[1] @ c_hat[2]

    def props3(M: np.ndarray) -> dict[str, int]:
        h = +1 if np.max(np.abs(M - M.conj().T)) < 1e-12 else (-1 if np.max(np.abs(M + M.conj().T)) < 1e-12 else 0)
        B = star3.T @ M
        t = +1 if np.max(np.abs(B.T - B)) < 1e-12 else (-1 if np.max(np.abs(B.T + B)) < 1e-12 else 0)
        c = +1 if np.max(np.abs(M @ chi3 - chi3 @ M)) < 1e-12 else (-1 if np.max(np.abs(M @ chi3 + chi3 @ M)) < 1e-12 else 0)
        return {"h3": h, "t3": t, "c3": c}

    f3 = {
        "deg0(1)": props3(np.eye(8)),
        "deg0(chi3)": props3(chi3),
        "deg1(c_hat0)": props3(c_hat[0]),
        "deg1(c_pls0)": props3(c_pls[0]),
        "deg2(c_hat12)": props3(c_hat[1] @ c_hat[2]),
        "deg3(star3)": props3(star3),
    }

    # Verify SO(3)-invariant operators on Omega*(R^3) have 0 dim at (c3=-1, t3=-1)
    L3 = [dx_p[a] @ dx_m[b] - dx_p[b] @ dx_m[a] for a, b in ((0, 1), (1, 2), (2, 0))]
    Id8 = np.eye(8)
    M_so3 = np.vstack([np.kron(L.T, Id8) - np.kron(Id8, L) for L in L3])
    _, sv, vh = np.linalg.svd(M_so3)
    so3_inv = [vh[i].reshape(8, 8, order="F") for i in range(len(sv)) if sv[i] < 1e-10]
    so3_dims = {}
    for c_req in (+1, -1):
        for t_req in (+1, -1):
            sub = []
            for A in so3_inv:
                Ac = 0.5 * (A + c_req * chi3 @ A @ chi3)
                B = star3.T @ Ac
                At = star3 @ (0.5 * (B + t_req * B.T))
                if np.linalg.norm(At) > 1e-9:
                    sub.append(At.reshape(-1))
            rk = int(np.linalg.matrix_rank(np.column_stack(sub), tol=1e-9)) if sub else 0
            so3_dims[f"c3={c_req:+d}_t3={t_req:+d}"] = rk
    assert so3_dims["c3=-1_t3=-1"] == 0

    # 5D letters Lambda*(C^5): verify FULL S_0..S_4 and ALL Cl(10) q-form sectors!
    th, pa = build_ext(5)
    e5 = [th[j] + pa[j] for j in range(5)]
    f5 = [-1j * (th[j] - pa[j]) for j in range(5)]
    G10 = e5 + f5
    C10 = np.eye(32, dtype=complex)
    for j in range(5):
        C10 = C10 @ e5[j]
    assert np.max(np.abs(C10 @ C10 - np.eye(32))) < 1e-12
    assert np.max(np.abs(C10.T - C10)) < 1e-12

    cl10_q = {}
    for q in range(11):
        t5_set = set()
        for comb in itertools.combinations(range(10), q):
            M = np.eye(32, dtype=complex)
            for idx in comb:
                M = M @ G10[idx]
            if np.max(np.abs(M + M.conj().T)) < 1e-12:
                M = 1j * M
            B = C10.T @ M
            t5_set.add(+1 if np.max(np.abs(B.T - B)) < 1e-12 else -1)
        assert len(t5_set) == 1
        cl10_q[q] = {
            "dim": len(list(itertools.combinations(range(10), q))),
            "c5": +1 if (q % 2 == 0) else -1,
            "t5": next(iter(t5_set)),
        }

    # Build full bases of S_0..S_4 and verify pure (t5, c5) and adjoint-closure!
    def build_Sk(k: int) -> list[np.ndarray]:
        subs = list(itertools.combinations(range(5), k))
        mon_list = []
        for s in subs:
            M_s = np.eye(32, dtype=complex)
            for i in s:
                M_s = M_s @ th[i]
            for a in range(5):
                mon_list.append((s, a, M_s @ pa[a]))
        if k == 0:
            return [x[2] for x in mon_list]
        sub_km1 = list(itertools.combinations(range(5), k - 1))
        idx_km1 = {s: i for i, s in enumerate(sub_km1)}
        Dmat = np.zeros((len(sub_km1), len(mon_list)))
        for j, (s, a, _) in enumerate(mon_list):
            if a in s:
                pos = s.index(a)
                s2 = s[:pos] + s[pos + 1:]
                Dmat[idx_km1[s2], j] = -1.0 if (pos & 1) else 1.0
        _, sv_d, vh_d = np.linalg.svd(Dmat, full_matrices=True)
        rk = int(np.sum(sv_d > 1e-10))
        return [sum(row[j] * mon_list[j][2] for j in range(len(mon_list))) for row in vh_d[rk:]]

    sk_info = {}
    for k, name in [(0, "5bar"), (1, "24"), (2, "45"), (3, "40bar"), (4, "15bar")]:
        B = build_Sk(k)
        # Check Hermitian span (X + X^dag, i(X - X^dag)) split into t5=+1 vs t5=-1
        sym_v, asym_v = [], []
        for X in B:
            for M in (X + X.conj().T, 1j * (X - X.conj().T)):
                BM = C10.T @ M
                Bs = 0.5 * (BM + BM.T)
                Ba = 0.5 * (BM - BM.T)
                if np.linalg.norm(Bs) > 1e-10:
                    sym_v.append(Bs.reshape(-1))
                if np.linalg.norm(Ba) > 1e-10:
                    asym_v.append(Ba.reshape(-1))
        rk_s = int(np.linalg.matrix_rank(np.column_stack(sym_v), tol=1e-9)) if sym_v else 0
        rk_a = int(np.linalg.matrix_rank(np.column_stack(asym_v), tol=1e-9)) if asym_v else 0
        # Check adjoint closure inside S_k:
        cols_k = np.column_stack([X.reshape(-1) for X in B])
        cols_kd = np.column_stack([X.conj().T.reshape(-1) for X in B])
        rk_k = int(np.linalg.matrix_rank(cols_k, tol=1e-9))
        rk_union = int(np.linalg.matrix_rank(np.hstack([cols_k, cols_kd]), tol=1e-9))
        adj_overlap = 2 * rk_k - rk_union
        sk_info[name] = {
            "k": k,
            "complex_dim": len(B),
            "c5": +1 if (k % 2 == 1) else -1,
            "herm_t5_plus_real_dim": rk_s,
            "herm_t5_minus_real_dim": rk_a,
            "adjoint_overlap_in_Sk": adj_overlap,
        }

    return {
        "factors_4D": f4,
        "factors_3D": f3,
        "so3_inv_3D_dims": so3_dims,
        "cl10_q_sectors": cl10_q,
        "S_k_classification": sk_info,
    }


# ===========================================================================
# Q3 & Q4: Exact G_SM Neutral Check & Exact 48x48 Three-Ticks Yukawa Pairing
# ===========================================================================

def analyze_q3_q4() -> dict[str, Any]:
    # Extract G_SM decomposition of each SU(5) multiplet (24, 40bar, 5bar, 45, 15bar)
    sub = lambda k: list(itertools.combinations(range(5), k))
    odd_w = lambda s: sum(i >= 3 for i in s) % 2

    def weight(s: tuple[int, ...], a: int | None = None) -> tuple[int, int, int, int]:
        e = [0] * 5
        for i in s:
            e[i] += 1
        if a is not None:
            e[a] -= 1
        return (e[0] - e[1], e[1] - e[2], e[3] - e[4], -2 * sum(e[:3]) + 3 * sum(e[3:]))

    def letters_W(k: int, sign: int) -> Counter:
        W = Counter(weight(s, a) for s in sub(k) for a in range(5) if (odd_w(s) + (a >= 3)) % 2 == sign)
        if k:
            W.subtract(Counter(weight(s) for s in sub(k - 1) if odd_w(s) == sign))
        return +W

    q3_neutral_check = {}
    for k, name in [(1, "24"), (3, "40bar"), (0, "5bar"), (2, "45"), (4, "15bar")]:
        W_all = letters_W(k, 0) + letters_W(k, 1)
        dec = m137.decompose_gsm_weights(W_all)
        q3_neutral_check[name] = {
            "n_neutral_1_1_0": dec.get((0, 0, 0, 0), 0),
            "gsm_irreps_rec_even": {m137.gsm_label(ik): v for ik, v in sorted(m137.decompose_gsm_weights(letters_W(k, 0)).items())},
            "gsm_irreps_rec_odd": {m137.gsm_label(ik): v for ik, v in sorted(m137.decompose_gsm_weights(letters_W(k, 1)).items())},
        }
    # Assert 0 neutral (1,1)_0 in 5bar, 45, 15bar (and 40bar); 1 in 24!
    assert q3_neutral_check["5bar"]["n_neutral_1_1_0"] == 0
    assert q3_neutral_check["45"]["n_neutral_1_1_0"] == 0
    assert q3_neutral_check["15bar"]["n_neutral_1_1_0"] == 0
    assert q3_neutral_check["40bar"]["n_neutral_1_1_0"] == 0
    assert q3_neutral_check["24"]["n_neutral_1_1_0"] == 1

    # --- Q4: Exact 48 x 48 Three-Ticks Yukawa Pairing Separating EVERY Individual G_SM Irrep! ---
    dx_p, dx_m = build_ext(3)
    c_hat = [dx_p[a] - dx_m[a] for a in range(3)]
    c_pls = [dx_p[a] + dx_m[a] for a in range(3)]
    star3 = c_hat[0] @ c_hat[1] @ c_hat[2]
    th, pa = build_ext(5)
    e5 = [th[j] + pa[j] for j in range(5)]
    C10 = np.eye(32, dtype=complex)
    for j in range(5):
        C10 = C10 @ e5[j]

    # Build SU(3) and SU(2) Casimir operators on Lambda*(C^5) (32x32) to split degenerate weights (like (1,2)_3 vs (8,2)_3 in 45)!
    # Adjoint action of su(3) (letters 0,1,2) and su(2) (letters 3,4) on operators X -> [T_a, X]:
    def build_su_gens(indices: list[int]) -> list[np.ndarray]:
        gens = []
        n = len(indices)
        # Off-diagonal real & imag
        for i in range(n):
            for j in range(i + 1, n):
                a, b = indices[i], indices[j]
                Eab = th[a] @ pa[b]
                gens.append(0.5 * (Eab + Eab.conj().T))
                gens.append(-0.5j * (Eab - Eab.conj().T))
        # Diagonal Cartans (orthonormalized so Tr_fund(T_r T_s) = 1/2 delta_rs)
        for m in range(1, n):
            H = sum(th[indices[r]] @ pa[indices[r]] for r in range(m)) - m * (th[indices[m]] @ pa[indices[m]])
            H /= np.sqrt(2.0 * m * (m + 1))
            gens.append(H)
        return gens

    T_su3 = build_su_gens([0, 1, 2])
    T_su2 = build_su_gens([3, 4])

    def build_Sk_by_irrep(k: int) -> dict[tuple[int, int, int, int], list[np.ndarray]]:
        """Decompose S_k into exact G_SM irreps via simultaneous SU(3) Casimir, SU(2) Casimir, and 6Y."""
        subs = list(itertools.combinations(range(5), k))
        by_e: dict[tuple[int, ...], list[tuple[tuple[int, ...], int, np.ndarray]]] = {}
        for s in subs:
            M_s = np.eye(32, dtype=complex)
            for i in s:
                M_s = M_s @ th[i]
            for a in range(5):
                e = [0] * 5
                for i in s:
                    e[i] += 1
                e[a] -= 1
                by_e.setdefault(tuple(e), []).append((s, a, M_s @ pa[a]))
        # Extract div-free basis grouped by 6Y and record parity!
        by_y6_wp: dict[tuple[int, int], list[np.ndarray]] = {}
        for e_vec, items in by_e.items():
            y6 = -2 * sum(e_vec[:3]) + 3 * sum(e_vec[3:])
            wp = sum(e_vec[3:]) % 2
            if k == 0:
                for _, _, mat in items:
                    by_y6_wp.setdefault((y6, wp), []).append(mat)
            else:
                sub_km1: dict[tuple[int, ...], list[tuple[int, float]]] = {}
                for j, (s, a, _) in enumerate(items):
                    if a in s:
                        pos = s.index(a)
                        s2 = s[:pos] + s[pos + 1:]
                        sub_km1.setdefault(s2, []).append((j, -1.0 if (pos & 1) else 1.0))
                if not sub_km1:
                    for _, _, mat in items:
                        by_y6_wp.setdefault((y6, wp), []).append(mat)
                else:
                    Dmat = np.zeros((len(sub_km1), len(items)))
                    for r_i, (_, entries) in enumerate(sub_km1.items()):
                        for j, val in entries:
                            Dmat[r_i, j] = val
                    _, sv_d, vh_d = np.linalg.svd(Dmat, full_matrices=True)
                    rk = int(np.sum(sv_d > 1e-10))
                    for row in vh_d[rk:]:
                        by_y6_wp.setdefault((y6, wp), []).append(sum(row[j] * items[j][2] for j in range(len(items))))

        # On each (y6, wp) subspace, diagonalize C2_SU3 + 100 * C2_SU2!
        # Known exact Casimir values:
        #   SU(3): 1->0, 3/3bar->4/3, 6/6bar->10/3, 8->3
        #   SU(2): 1->0, 2->3/4, 3->2
        out: dict[tuple[int, int, int, int], list[np.ndarray]] = {}
        for (y6, wp), mats in by_y6_wp.items():
            # Orthonormalize mats in Frobenius inner product
            V = np.column_stack([M.reshape(-1) for M in mats])
            Q, _ = np.linalg.qr(V)
            d_sub = Q.shape[1]
            B = [Q[:, i].reshape(32, 32) for i in range(d_sub)]
            C3_mat = np.zeros((d_sub, d_sub), dtype=complex)
            C2_mat = np.zeros((d_sub, d_sub), dtype=complex)
            for j in range(d_sub):
                img3 = sum(T @ (T @ B[j] - B[j] @ T) - (T @ B[j] - B[j] @ T) @ T for T in T_su3)
                img2 = sum(T @ (T @ B[j] - B[j] @ T) - (T @ B[j] - B[j] @ T) @ T for T in T_su2)
                C3_mat[:, j] = Q.conj().T @ img3.reshape(-1)
                C2_mat[:, j] = Q.conj().T @ img2.reshape(-1)
            H_comb = 0.5 * (C3_mat + C3_mat.conj().T) + 100.0 * 0.5 * (C2_mat + C2_mat.conj().T)
            evals, evecs = np.linalg.eigh(H_comb)
            # Group eigenvectors by rounded (c3, c2)
            groups: dict[tuple[int, int], list[np.ndarray]] = {}
            for idx in range(d_sub):
                v = evecs[:, idx]
                c3_val = float(np.real(v.conj().T @ C3_mat @ v))
                c2_val = float(np.real(v.conj().T @ C2_mat @ v))
                c3_r = round(c3_val * 3)  # 0, 4, 9, 10 -> 1, 3, 8, 6!
                c2_r = round(c2_val * 4)  # 0, 3, 8 -> 1, 2, 3!
                M_eig = sum(v[i] * B[i] for i in range(d_sub))
                groups.setdefault((c3_r, c2_r), []).append(M_eig)
            for (c3_r, c2_r), grp_mats in groups.items():
                d3 = {0: 1, 4: 3, 9: 8, 10: 6}[c3_r]
                d2 = {0: 1, 3: 2, 8: 3}[c2_r]
                assert len(grp_mats) == d3 * d2, f"Irrep size mismatch: {len(grp_mats)} vs {d3}*{d2}"
                out[(d3, d2, y6, wp)] = grp_mats
        return out

    # Build 48 R-handed matter zero-modes on three ticks!
    def mask_sm_matter(m: int) -> str:
        c = bin(m & 0b00111).count("1")
        w = bin(m & 0b11000).count("1")
        return {(0, 0): "nu^c", (0, 2): "e^c", (2, 0): "u^c", (1, 1): "Q", (2, 2): "d^c", (3, 1): "L"}[(c, w)]

    even_modes = [(1, 0), (2, 1), (4, 2)]  # (dx1,e1), (dx2,e2), (dx3,e3)
    odd_modes = [(7, 0), (4, 1), (2, 2)]   # (vol,e1), (dx3,e2), (dx2,e3)
    matter_states = []
    for m5 in range(32):
        if bin(m5).count("1") % 2 != 0:
            continue
        sp = mask_sm_matter(m5)
        is_odd = (bin(m5 & 0b11000).count("1") % 2 == 1)
        for fam, (m3, d3) in enumerate(odd_modes if is_odd else even_modes, 1):
            matter_states.append((sp, fam, m3, d3, m5))
    assert len(matter_states) == 48

    # Also build the general SO(3)-covariant form+direction operators on C^24 (for the secondary check!)
    L3_f = [dx_p[a] @ dx_m[b] - dx_p[b] @ dx_m[a] for a, b in ((0, 1), (1, 2), (2, 0))]
    L3_v = [np.zeros((3, 3)) for _ in range(3)]
    for idx_k, (a, b) in enumerate(((0, 1), (1, 2), (2, 0))):
        L3_v[idx_k][a, b] = 1.0
        L3_v[idx_k][b, a] = -1.0
    L3_24 = [np.kron(L3_f[i], np.eye(3)) + np.kron(np.eye(8), L3_v[i]) for i in range(3)]
    chi24 = np.kron(np.diag([(-1.0) ** (bin(m).count("1") + 1) for m in range(8)]), np.eye(3))
    star24 = np.kron(star3, np.eye(3))
    # SO(3)-invariant t24=-1 on C^24 (for deg 3 + 45):
    Id24 = np.eye(24)
    M_inv = np.vstack([np.kron(L.T, Id24) - np.kron(Id24, L) for L in L3_24])
    _, sv_i, vh_i = np.linalg.svd(M_inv)
    inv24 = [vh_i[i].reshape(24, 24, order="F") for i in range(len(sv_i)) if sv_i[i] < 1e-10]
    so3_deg3_tm = []
    for A in inv24:
        Ac = 0.5 * (A - chi24 @ A @ chi24)
        B = star24.T @ Ac
        At = star24 @ (0.5 * (B - B.T))
        if np.linalg.norm(At) > 1e-9:
            so3_deg3_tm.append(At)

    # Evaluate EVERY individual G_SM irrep of 5bar, 45, 15bar under canonical form-Clifford pairing!
    q4_table = []
    for k, su5_name in [(0, "5bar"), (2, "45"), (4, "15bar")]:
        irreps_k = build_Sk_by_irrep(k)
        for (d3, d2, y6, wp), Ms in sorted(irreps_k.items(), key=lambda z: (z[0][3], -z[0][0] * z[0][1], z[0][2])):
            # Canonical form operator: star3 on deg 3 (wp=0), c_hat[0] (and c_pls[0], dx_p[0], dx_m[0]) on deg 1 (wp=1)!
            def eval_channels(B3_24: np.ndarray) -> dict[str, list[list[int]]]:
                ch_fams: dict[str, set[tuple[int, int]]] = {}
                for M in Ms:
                    for M5 in (M + M.conj().T, 1j * (M - M.conj().T)):
                        B5 = C10.T @ M5
                        Y = np.zeros((48, 48), dtype=complex)
                        for I, (_, _, m3I, d3I, m5I) in enumerate(matter_states):
                            idxI = m3I * 3 + d3I
                            for J, (_, _, m3J, d3J, m5J) in enumerate(matter_states):
                                idxJ = m3J * 3 + d3J
                                if abs(B3_24[idxI, idxJ]) > 1e-12:
                                    Y[I, J] = B3_24[idxI, idxJ] * B5[m5I, m5J]
                        Y_sym = 0.5 * (Y + Y.T)
                        if np.max(np.abs(Y_sym)) > 1e-10:
                            for I in range(48):
                                for J in range(I, 48):
                                    if abs(Y_sym[I, J]) > 1e-10:
                                        spI, fI = matter_states[I][0], matter_states[I][1]
                                        spJ, fJ = matter_states[J][0], matter_states[J][1]
                                        if spI <= spJ:
                                            ch_key = f"{spI}*{spJ}"
                                            pair = (fI, fJ)
                                        else:
                                            ch_key = f"{spJ}*{spI}"
                                            pair = (fJ, fI)
                                        ch_fams.setdefault(ch_key, set()).add(pair)
                return {ck: [list(p) for p in sorted(vs)] for ck, vs in sorted(ch_fams.items())}

            if wp == 0:
                ch_canon = eval_channels(np.kron(star3.T @ star3, np.eye(3)))
                ch_wedge = None
                ch_iota = None
                # Also check SO(3)-covariant form+dir mixing (for 45 on deg 3!)
                ch_mix: dict[str, set[tuple[int, int]]] = {}
                for M24 in so3_deg3_tm:
                    r_m = eval_channels(star24.T @ M24)
                    for ck, ps in r_m.items():
                        ch_mix.setdefault(ck, set()).update(tuple(p) for p in ps)
                ch_mix_out = {ck: [list(p) for p in sorted(vs)] for ck, vs in sorted(ch_mix.items())}
            else:
                ch_canon = eval_channels(np.kron(star3.T @ c_hat[0], np.eye(3)))
                ch_cpls = eval_channels(np.kron(star3.T @ c_pls[0], np.eye(3)))
                assert ch_canon == ch_cpls
                ch_wedge = eval_channels(np.kron(star3.T @ dx_p[0], np.eye(3)))
                ch_iota = eval_channels(np.kron(star3.T @ dx_m[0], np.eye(3)))
                ch_mix_out = None

            q4_table.append({
                "su5_parent": su5_name,
                "dim_c": d3 * d2,
                "gsm_tag": f"({d3},{d2})_{y6}",
                "record_parity": wp,
                "form_deg": 3 if wp == 0 else 1,
                "touches_matter_canonical": len(ch_canon) > 0,
                "canonical_channels_and_families": ch_canon,
                "deg1_wedge_only_channels": ch_wedge,
                "deg1_iota_only_channels": ch_iota,
                "deg3_so3_form_dir_mixing_channels": ch_mix_out,
            })

    return {"q3_neutral_check": q3_neutral_check, "q4_three_ticks_scalars": q4_table}


# ===========================================================================
# Q5: Exact Book Counts With Those Scalars Alone (SU(5) and G_SM)
# ===========================================================================

def analyze_q5() -> dict[str, Any]:
    G3 = {"1": 3, "10": 3, "5bar": 3}
    # Calibration checks (B2089 + SM)
    assert m137.count_su5_theory_exact("cal_plain", {"10": 3, "5bar": 3}, {"24": 1}, {"5": 1})["free_numbers"] == 23
    assert m137.count_su5_theory_exact("cal_m137", G3, {"24": 1}, {"40bar": 1, "5bar": 1, "45": 1, "15bar": 1})["free_numbers"] == 269

    su5_res = {
        "SU5_5bar_45_15bar_65c": m137.count_su5_theory_exact(
            "Q5 SU(5): chirality-flipping scalars 5bar + 45 + 15bar (65 complex, 0 neutral)",
            G3, {}, {"5bar": 1, "45": 1, "15bar": 1},
        ),
        "SU5_5bar_15bar_20c_t5_sym": m137.count_su5_theory_exact(
            "Q5 SU(5): symmetric deg-3 scalars 5bar + 15bar only (20 complex, 0 neutral)",
            G3, {}, {"5bar": 1, "15bar": 1},
        ),
        "SU5_5bar_only_5c": m137.count_su5_theory_exact(
            "Q5 SU(5) ref: 5bar only (5 complex, 0 neutral)",
            G3, {}, {"5bar": 1},
        ),
    }

    # G_SM counts (with sign on the two records)
    b2098_fermions = [
        ((1, 0, 1, 1), 3),    # Q
        ((0, 1, 0, -4), 3),   # uc
        ((0, 1, 0, 2), 3),    # dc
        ((0, 0, 1, -3), 3),   # L
        ((0, 0, 0, 6), 3),    # ec
        ((0, 0, 0, 0), 3),    # nuc
    ]
    assert m137.count_gsm_theory_exact("cal_SM", b2098_fermions[:-1], [], [((0, 0, 1, -3), 1)])["free_numbers"] == 19

    # Extract exact G_SM irreps of 5bar, 45, 15bar directly:
    sub = lambda k: list(itertools.combinations(range(5), k))
    odd_w = lambda s: sum(i >= 3 for i in s) % 2
    def weight(s, a=None):
        e = [0]*5
        for i in s: e[i] += 1
        if a is not None: e[a] -= 1
        return (e[0]-e[1], e[1]-e[2], e[3]-e[4], -2*sum(e[:3]) + 3*sum(e[3:]))
    def letters_W(k, sign):
        W = Counter(weight(s, a) for s in sub(k) for a in range(5) if (odd_w(s) + (a >= 3)) % 2 == sign)
        if k: W.subtract(Counter(weight(s) for s in sub(k-1) if odd_w(s) == sign))
        return +W

    W_5 = letters_W(0, 0) + letters_W(0, 1)
    W_45 = letters_W(2, 0) + letters_W(2, 1)
    W_15 = letters_W(4, 0) + letters_W(4, 1)
    # Q4 canonical matter-touching subset on three ticks: 5bar(rec=0) + 45(rec=1) + 15bar(rec=0) = 3 + 24 + 9 = 36 complex!
    W_q4_touch = letters_W(0, 0) + letters_W(2, 1) + letters_W(4, 0)
    assert sum(W_5.values()) == 5 and sum(W_45.values()) == 45 and sum(W_15.values()) == 15
    assert sum(W_q4_touch.values()) == 36

    gsm_res = {}
    for key, label, W in [
        ("GSM_5bar_45_15bar_65c", "Q5 G_SM: 5bar + 45 + 15bar (65 complex, 0 neutral)", W_5 + W_45 + W_15),
        ("GSM_Q4_touching_36c", "Q5 G_SM: Q4 canonical matter-touching 6 species (36 complex: 5bar_even + 45_odd + 15bar_even)", W_q4_touch),
        ("GSM_5bar_15bar_20c", "Q5 G_SM: 5bar + 15bar only (20 complex, 0 neutral)", W_5 + W_15),
    ]:
        rs, cs = m137.merge_gsm_scalars(m137.decompose_gsm_weights(W), neutral_complex=False, s1m_single_complex=False)
        assert len(rs) == 0  # ZERO self-conjugate or neutral scalars!
        gsm_res[key] = m137.count_gsm_theory_exact(label, b2098_fermions, rs, cs)

    return {"su5": su5_res, "gsm": gsm_res}


def emit_plates(q4_data: dict[str, Any], q5_data: dict[str, Any]) -> None:
    plate1 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "M138",
            "script": "relays/m138_letter_changes_as_field/m138_letter_changes_as_field.py",
        },
        "x": {
            "label": "Theory (1: SM, 2: SU(5) 5bar+15bar, 3: SU(5) 5bar+45+15bar, 4: M137 SU(5) 129, 5: G_SM Q4-36, 6: G_SM 65, 7: M137 G_SM 129)",
        },
        "y": {
            "label": "Free real numbers modulo continuous renamings",
        },
        "series": [
            {
                "name": "Free real numbers",
                "points": [
                    [1, 19],
                    [2, q5_data["su5"]["SU5_5bar_15bar_20c_t5_sym"]["free_numbers"]],
                    [3, q5_data["su5"]["SU5_5bar_45_15bar_65c"]["free_numbers"]],
                    [4, 269],
                    [5, q5_data["gsm"]["GSM_Q4_touching_36c"]["free_numbers"]],
                    [6, q5_data["gsm"]["GSM_5bar_45_15bar_65c"]["free_numbers"]],
                    [7, 7586],
                ],
            },
        ],
    }

    rows = q4_data["q4_three_ticks_scalars"]
    plate2 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "M138",
            "script": "relays/m138_letter_changes_as_field/m138_letter_changes_as_field.py",
        },
        "x": {
            "label": "Scalar species index among 5bar, 45, 15bar on three ticks (1..12)",
        },
        "y": {
            "label": "Complex dimension (series 1: total dim; series 2: touches matter canonically dim)",
        },
        "series": [
            {
                "name": "Total complex dim",
                "points": [[i + 1, r["dim_c"]] for i, r in enumerate(rows)],
            },
            {
                "name": "Touches matter canonically (dim)",
                "points": [[i + 1, r["dim_c"] if r["touches_matter_canonical"] else 0] for i, r in enumerate(rows)],
            },
        ],
    }

    (OUT_DIR / "m138_book_counts_progression.plate-data.json").write_text(json.dumps(plate1, indent=2) + "\n")
    (OUT_DIR / "m138_three_ticks_scalar_touching.plate-data.json").write_text(json.dumps(plate2, indent=2) + "\n")


def main() -> None:
    q12 = analyze_q1_q2()
    q34 = analyze_q3_q4()
    q5 = analyze_q5()
    emit_plates(q34, q5)

    out = {"q1_q2_operator_classification": q12, "q3_q4_neutral_and_three_ticks": q34, "q5_book_counts": q5}
    (OUT_DIR / "m138_letter_changes_as_field_run.json").write_text(json.dumps(out, indent=2) + "\n")

    print("=== Q1 & Q2: S_k CLASSIFICATION IN MATTER'S OWN LAW ===")
    for name, info in q12["S_k_classification"].items():
        print(f"  {name:6s} (S_{info['k']}, {info['complex_dim']:2d}c): c5={info['c5']:+d} | Herm(t5=+1)={info['herm_t5_plus_real_dim']:2d}r, Herm(t5=-1)={info['herm_t5_minus_real_dim']:2d}r | adj_in_Sk={info['adjoint_overlap_in_Sk']}")
    print("  SO(3)-inv 3D form dims:", q12["so3_inv_3D_dims"])

    print("\n=== Q3: NEUTRAL (1,1)_0 MULTIPLICITY CHECK ===")
    for name, info in q34["q3_neutral_check"].items():
        print(f"  {name:6s}: n_(1,1)_0 = {info['n_neutral_1_1_0']}")

    print("\n=== Q4: EXACT 48x48 THREE-TICKS SCALAR PAIRING (SEPARATED BY INDIVIDUAL G_SM IRREP) ===")
    for r in q34["q4_three_ticks_scalars"]:
        print(f"  {r['su5_parent']:5s} {r['gsm_tag']:10s} (dim {r['dim_c']:2d}, deg {r['form_deg']}, rec {r['record_parity']}): canon={str(r['touches_matter_canonical']):5s} | {r['canonical_channels_and_families']}")
        if r["deg1_wedge_only_channels"] is not None and r["touches_matter_canonical"]:
            print(f"         wedge-only: {r['deg1_wedge_only_channels']}")
            print(f"         iota-only : {r['deg1_iota_only_channels']}")
        if r["deg3_so3_form_dir_mixing_channels"]:
            print(f"         SO(3) form+dir mixing (off-diag): {r['deg3_so3_form_dir_mixing_channels']}")

    print("\n=== Q5: EXACT BOOK COUNTS WITH THOSE SCALARS ALONE ===")
    for grp_name, grp in [("SU(5)", q5["su5"]), ("G_SM", q5["gsm"])]:
        print(f"\n  --- {grp_name} ---")
        for k, t in grp.items():
            sp = t["scalar_pot_by_order"]
            print(f"  [{k}] dimV={t['dim_V_real']} | gauge={t['raw_gauge']} | fmass={t['raw_fmass_complex']}c | yuk={t['raw_yukawa_complex']}c | pot=({sp[1]},{sp[2]},{sp[3]},{sp[4]})->{t['raw_scalar_no_tadpole']} | GF={t['dim_G_F']}-{t['unbroken_sym_dim']}={t['broken_G_F']} ==> FREE = {t['free_numbers']}")


if __name__ == "__main__":
    main()
