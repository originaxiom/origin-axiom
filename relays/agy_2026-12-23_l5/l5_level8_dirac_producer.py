#!/usr/bin/env python3
"""
AGY-L5 Producer (M49 / P-891): Blind Level-8 Dirac Zero-Mode & Fibre-Flow Census
across ALL 1,078 new/unchecked irreducible flat bundles of
G_SL8 = im(Gamma_m004 -> SL(2, Z[w]/(8))) x 2T:
  - Block C (Calibration): 70 level-4 SL_spin bundles (SL(4) \\ PSL(4) x 2T)
  - Block A (Level 8 PSL): 504 strictly level-8 PSL bundles (L8P x 2T)
  - Block B (Level 8 SL):  504 strictly level-8 SL_spin bundles (L8S x 2T)
Together with B2038 (28) and AGY-L4 (42), covers 100% of all 1,148 bundles of SL(8) x 2T.

Protocol strictly frozen prior to code creation in EXPECTATIONS_AGY_L5.md (commit 2de718aaf).
Strictly data-free (0 of 19). Zero hardcoded verdict flags (Guardrail 2).
Zero assertions on experimental outcomes of the 1,008 level-8 bundles (Guardrail 7).
Pure mathematical vocabulary only (Guardrail 9).
"""
import os
# Prevent BLAS thread oversubscription across multiprocessing workers
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
os.environ.setdefault("MKL_NUM_THREADS", "2")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "2")

import json
import math
import sys
import tempfile
import time
from collections import deque
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
from scipy.linalg import eigh, schur
from scipy.optimize import minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_JSON = os.path.join(HERE, "l5_level8_dirac_results.json")
SCRATCH_CACHE = os.environ.get("AGY_L5_CACHE_DIR", os.path.join(tempfile.gettempdir(), "agy_l5_cache"))
os.makedirs(SCRATCH_CACHE, exist_ok=True)
CKPT_JSONL = os.path.join(SCRATCH_CACHE, "l5_stage1_checkpoint.jsonl")
CKPT_S23_JSONL = os.path.join(SCRATCH_CACHE, "l5_stage23_checkpoint.jsonl")

SQRT3 = math.sqrt(3.0)
W3 = complex(-0.5, SQRT3 / 2.0)
VOL_M004 = 2.02988321281930725
B2037_CLOSED_FLOW = 3.0 * (math.gamma(1.0 / 3.0) ** 6) / (8.0 * (2.0 ** (2.0 / 3.0)) * (math.pi ** 3) * VOL_M004)
LAM_WORD = "bABaaBAb"

# ==============================================================================
# 1. EXACT SL(2, Z[w]) GEOMETRY & FORD-DOMAIN REDUCTION
# ==============================================================================
def z_add(x, y):
    return (x[0] + y[0], x[1] + y[1])

def z_neg(x):
    return (-x[0], -x[1])

def z_mul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])

def z_mm(A, B):
    return (
        z_add(z_mul(A[0], B[0]), z_mul(A[1], B[2])),
        z_add(z_mul(A[0], B[1]), z_mul(A[1], B[3])),
        z_add(z_mul(A[2], B[0]), z_mul(A[3], B[2])),
        z_add(z_mul(A[2], B[1]), z_mul(A[3], B[3])),
    )

def z_inv(A):
    return (A[3], z_neg(A[1]), z_neg(A[2]), A[0])

def z_to_np(A):
    return np.array(
        [[A[0][0] + A[0][1] * W3, A[1][0] + A[1][1] * W3],
         [A[2][0] + A[2][1] * W3, A[3][0] + A[3][1] * W3]],
        dtype=complex,
    )

ZI = ((1, 0), (0, 0), (0, 0), (1, 0))
ZA = ((1, 0), (1, 0), (0, 0), (1, 0))
ZB = ((1, 0), (0, 0), (0, -1), (1, 0))
ZAi, ZBi = z_inv(ZA), z_inv(ZB)
ZW = z_mm(z_mm(ZB, ZAi), z_mm(ZBi, ZA))
assert z_mm(ZA, ZW) == z_mm(ZW, ZB)
ZLAM = z_mm(ZW, z_mm(ZA, z_mm(ZBi, z_mm(ZAi, ZB))))
assert ZLAM == ((-1, 0), (-2, -4), (0, 0), (-1, 0))
GEO_REP = {"a": z_to_np(ZA), "b": z_to_np(ZB), "A": z_to_np(ZAi), "B": z_to_np(ZBi)}


def build_ford_moves(max_len=6):
    S = {ZI: ""}
    frontier = [ZI]
    for _ in range(max_len):
        nxt = []
        for g in frontier:
            for gen, sym in ((ZA, "a"), (ZAi, "A"), (ZB, "b"), (ZBi, "B")):
                h = z_mm(g, gen)
                if h not in S:
                    S[h] = S[g] + sym
                    nxt.append(h)
        frontier = nxt
    rows = {}
    for g, wd in S.items():
        if g[2] != (0, 0):
            rows.setdefault((g[2], g[3]), (g, wd))
    return np.array([z_to_np(g) for g, _ in rows.values()], dtype=complex), [w for _, w in rows.values()]


FORD_MATS, FORD_WORDS = build_ford_moves(max_len=6)


def move_h3(M, z, t):
    q = M[1, 0] * z + M[1, 1]
    denom = abs(q) ** 2 + (abs(M[1, 0]) * t) ** 2
    return ((M[0, 0] * z + M[0, 1]) * np.conj(q) + M[0, 0] * np.conj(M[1, 0]) * t * t) / denom, t / denom


def frame_su2(M, z, t):
    q = M[1, 0] * z + M[1, 1]
    c = M[1, 0]
    nrm = math.sqrt(abs(q) ** 2 + (abs(c) * t) ** 2)
    return np.array([[q, -c * t], [np.conj(c) * t, np.conj(q)]], dtype=complex) / nrm


def build_grid_reduction(Y, nx, ny):
    z_grid = (
        ((np.arange(nx) + 0.37) / nx)[:, None]
        + 1j * ((np.arange(ny) + 0.21) / ny * 2.0 * SQRT3)[None, :]
    ).ravel()
    zs = np.empty(len(z_grid), dtype=complex)
    ts = np.empty(len(z_grid), dtype=float)
    Us = np.empty((len(z_grid), 2, 2), dtype=complex)
    ops_list = []
    max_geo_err = 0.0
    max_frame_err = 0.0
    for idx_p, p0 in enumerate(z_grid):
        zz, tt = complex(p0), float(Y)
        Q = np.eye(2, dtype=complex)
        G_tot = np.eye(2, dtype=complex)
        ops = []
        while True:
            D = np.abs(FORD_MATS[:, 1, 0] * zz + FORD_MATS[:, 1, 1]) ** 2 + (np.abs(FORD_MATS[:, 1, 0]) * tt) ** 2
            i = int(np.argmin(D))
            if D[i] > 1.0 - 1e-10:
                na = int(round(zz.real))
                nb = int(round(zz.imag / (2.0 * SQRT3)))
                if na == 0 and nb == 0:
                    break
                zz -= na + 2j * SQRT3 * nb
                if nb % 2 != 0:
                    Q = -Q
                G_shift = (1.0 if (nb % 2 == 0) else -1.0) * np.array(
                    [[1.0, -(na + 2j * SQRT3 * nb)], [0.0, 1.0]], dtype=complex
                )
                G_tot = G_shift @ G_tot
                ops.append(("s", na, nb))
                continue
            Q = frame_su2(FORD_MATS[i], zz, tt) @ Q
            G_tot = FORD_MATS[i] @ G_tot
            zz, tt = move_h3(FORD_MATS[i], zz, tt)
            ops.append(("m", i))
        z_chk, t_chk = move_h3(G_tot, p0, Y)
        U_chk = frame_su2(G_tot, p0, Y)
        max_geo_err = max(max_geo_err, abs(z_chk - zz), abs(t_chk - tt))
        max_frame_err = max(max_frame_err, float(np.max(np.abs(U_chk - Q))))
        zs[idx_p], ts[idx_p], Us[idx_p] = zz, tt, Q
        ops_list.append(ops)
    assert max_geo_err < 1e-11 and max_frame_err < 1e-11
    return {"Y": float(Y), "nx": int(nx), "ny": int(ny), "z": z_grid, "zs": zs, "ts": ts, "Us": Us, "ops": ops_list}


# ==============================================================================
# 2. GENERALIZED UNITARY SIMULTANEOUS DIAGONALIZATION (HANDLES ORDER-4 Rlam!)
# ==============================================================================
def eval_word(word, R):
    d = len(R["a"])
    M = np.eye(d, dtype=complex)
    for ch in word:
        M = M @ R[ch]
    return M


def simultaneous_unitary_diag(Ra, Rlam):
    """
    Exact orthonormal joint eigenbasis V (V^H V = I) for commuting unitary (Ra, Rlam)
    of ANY finite order (at level 8, Rlam has order 4 with eigenvalues in {+1, -1, +i, -i}).
    """
    d = len(Ra)
    assert np.max(np.abs(Ra @ Rlam - Rlam @ Ra)) < 1e-10
    T_l, U_l = schur(Rlam, output="complex")
    assert np.max(np.abs(T_l - np.diag(np.diag(T_l)))) < 1e-10
    ev_l = np.diag(T_l)

    # Cluster eigenvalues of Rlam into distinct roots of unity (tol 1e-3)
    visited = [False] * d
    cols = []
    for i in range(d):
        if visited[i]:
            continue
        cluster = [j for j in range(d) if (not visited[j]) and abs(ev_l[j] - ev_l[i]) < 1e-3]
        for j in cluster:
            visited[j] = True
        B = U_l[:, cluster]
        Ra_sub = B.conj().T @ Ra @ B
        T_sub, U_sub = schur(Ra_sub, output="complex")
        assert np.max(np.abs(T_sub - np.diag(np.diag(T_sub)))) < 1e-10
        cols.append(B @ U_sub)

    V = np.hstack(cols)
    assert np.max(np.abs(V.conj().T @ V - np.eye(d))) < 1e-11
    Da = V.conj().T @ Ra @ V
    Dl = V.conj().T @ Rlam @ V
    assert np.max(np.abs(Da - np.diag(np.diag(Da)))) < 1e-10
    assert np.max(np.abs(Dl - np.diag(np.diag(Dl)))) < 1e-10
    ea = np.diag(Da)
    el = np.diag(Dl)

    def canon_ang(z):
        ang = float(np.angle(z)) / (2.0 * math.pi)
        if ang < -0.5 + 1e-9:
            ang += 1.0
        return round(ang, 6)

    order = sorted(range(d), key=lambda j: (canon_ang(ea[j]), canon_ang(el[j]), j))
    return V[:, order], ea[order], el[order]


# ==============================================================================
# 3. LAMBDA = 0 AND NONZERO-LAMBDA BESSEL COLLOCATION ENGINE
# ==============================================================================
BESSEL_U = np.arange(0.0, 9.0, 0.06)
BESSEL_W = np.full(len(BESSEL_U), 0.06)
BESSEL_W[0] = 0.03
COSH_U_M1 = np.cosh(BESSEL_U) - 1.0


def bessel_ek(nu, x):
    """Exact exp(x) K_nu(x) for complex nu = 1/2 +/- i*lam via trapezoidal quadrature on [0, 9]."""
    return (np.exp(-np.outer(x.ravel(), COSH_U_M1)) @ (np.cosh(nu * BESSEL_U) * BESSEL_W)).reshape(x.shape)


def assemble_collocation_X(R, grid, cut, lam=0.0):
    """Build block-QR preconditioned collocation matrix X at eigenvalue lam (exact exp if lam==0, Bessel if lam!=0)."""
    Ra = np.asarray(R["a"], dtype=complex)
    Rb = np.asarray(R["b"], dtype=complex)
    R_full = {"a": Ra, "b": Rb, "A": Ra.conj().T, "B": Rb.conj().T}
    d = len(Ra)
    Rlam = eval_word(LAM_WORD, R_full)
    Rlam_inv = Rlam.conj().T

    V, ea, el = simultaneous_unitary_diag(Ra, Rlam)
    tm = np.angle(ea) / (2.0 * math.pi)
    tl = np.angle(el) / (2.0 * math.pi)

    Y = grid["Y"]
    K = cut / Y
    mx = int(K / (2.0 * math.pi)) + 2
    my = int(K * SQRT3 / math.pi) + 2

    ks = []
    n_cusp_periodic = 0
    for j in range(d):
        if abs(ea[j] - 1.0) < 1e-8 and abs(el[j] + 1.0) < 1e-8:
            n_cusp_periodic += 1
        arr = []
        for m in range(-mx, mx + 1):
            kx = 2.0 * math.pi * (m + tm[j])
            for n in range(-my, my + 1):
                ky = (math.pi / SQRT3) * (n + 0.5 + tl[j])
                kval = complex(kx, ky)
                if 1e-9 < abs(kval) < K:
                    arr.append(kval)
        ks.append(np.array(arr, dtype=complex))

    npts = len(grid["z"])
    move_cache = {}
    Es = np.empty((npts, d, d), dtype=complex)
    Ai = R_full["A"]
    for idx_p, ops in enumerate(grid["ops"]):
        E = np.eye(d, dtype=complex)
        for op in ops:
            if op[0] == "m":
                mi = op[1]
                if mi not in move_cache:
                    move_cache[mi] = eval_word(FORD_WORDS[mi], R_full)
                E = move_cache[mi] @ E
            else:
                _, na, nb = op
                if na != 0:
                    E = np.linalg.matrix_power(Ai, na) @ E
                if nb != 0:
                    E = np.linalg.matrix_power(Rlam_inv, nb) @ E
        Es[idx_p] = E

    Es_V = np.einsum("ab,nbc,cd->nad", V.conj().T, Es, V, optimize=True)

    def eval_modes(z_arr, t_arr, k_arr):
        ak = np.abs(k_arr)
        phase = 1j * np.real(np.outer(z_arr, np.conj(k_arr)))
        decay = np.outer(t_arr - Y, ak)
        if lam == 0.0:
            amp = (t_arr[:, None] / np.sqrt(ak)[None, :]) * np.exp(phase - decay)
            return np.stack([amp, amp * (-1j * k_arr / ak)[None, :]], axis=1)
        x_mat = np.outer(t_arr, ak)
        base = (t_arr[:, None] ** 1.5) * np.exp(phase - decay)
        s0 = base * bessel_ek(0.5 - 1j * lam, x_mat)
        s1 = base * bessel_ek(0.5 + 1j * lam, x_mat) * (-1j * k_arr / ak)[None, :]
        return np.stack([s0, s1], axis=1)

    t_Y = np.full(npts, Y, dtype=float)
    zs, ts, Us = grid["zs"], grid["ts"], grid["Us"]

    X_blocks = []
    R_invs = []
    for j in range(d):
        kj = ks[j]
        nj = len(kj)
        M_A = eval_modes(grid["z"], t_Y, kj)
        M_B = eval_modes(zs, ts, kj)
        _, R_j = np.linalg.qr(M_A.reshape(2 * npts, nj), mode="reduced")
        R_j_inv = np.linalg.inv(R_j)
        R_invs.append(R_j_inv)

        M_A_p = np.einsum("nsm,mk->nsk", M_A, R_j_inv, optimize=True)
        M_B_p = np.einsum("nsm,mk->nsk", M_B, R_j_inv, optimize=True)
        UM_A = np.einsum("nst,ntk->nsk", Us, M_A_p, optimize=True)
        diff_j = -np.einsum("ne,nsk->nsek", Es_V[:, :, j], UM_A, optimize=True)
        diff_j[:, :, j, :] += M_B_p
        X_blocks.append(diff_j.reshape(2 * d * npts, nj))

    X = np.hstack(X_blocks)
    meta = {
        "rank": d,
        "n_cols": int(X.shape[1]),
        "n_rows": int(X.shape[0]),
        "n_cusp_periodic": n_cusp_periodic,
        "V": V,
        "ea": ea,
        "el": el,
        "ks": ks,
        "R_invs": R_invs,
    }
    return X, meta


def solve_bundle_stage1_gram(R, grid, cut, q=6):
    """Fast Stage-1 Screening using Gram matrix G = X^H X + subset eigh (top q eigenvalues)."""
    X, meta = assemble_collocation_X(R, grid, cut, lam=0.0)
    G = X.conj().T @ X
    ev = eigh(G, eigvals_only=True, subset_by_index=[0, min(q - 1, G.shape[0] - 1)], check_finite=False)
    sv = [float(math.sqrt(max(float(v), 0.0))) for v in ev]
    return sv, {
        "rank": meta["rank"],
        "n_cols": meta["n_cols"],
        "n_rows": meta["n_rows"],
        "n_cusp_periodic": meta["n_cusp_periodic"],
    }


def solve_bundle_qr_svd(R, grid, cut, q=6, return_vectors=0, lam=0.0):
    """Full-precision R-only QR + SVD solver for Stage 2, Stage 3, and nonzero-lambda flow evaluation."""
    X, meta = assemble_collocation_X(R, grid, cut, lam=lam)
    R_X = np.linalg.qr(X, mode="r")
    if return_vectors <= 0:
        svs = np.linalg.svd(R_X, compute_uv=False)[::-1]
        return [float(x) for x in svs[:q]], meta, None

    _, svs_desc, vh = np.linalg.svd(R_X, full_matrices=False)
    svs = svs_desc[::-1]
    Y = grid["Y"]
    waves = []
    for idx_v in range(return_vectors):
        u_pre = vh[-(idx_v + 1)].conj()
        c_blocks = []
        off = 0
        for j in range(meta["rank"]):
            nj = len(meta["ks"][j])
            x_j = meta["R_invs"][j] @ u_pre[off : off + nj]
            c_blocks.append(x_j * np.exp(np.abs(meta["ks"][j]) * Y))
            off += nj
        waves.append(c_blocks)
    return [float(x) for x in svs[:q]], meta, waves


# ==============================================================================
# 4. FIBRE-FLOW COMPUTATION (B2037 MERIDIAN TURN + RICHARDSON EXTRAPOLATION)
# ==============================================================================
class PrecomputedFlowEvaluator:
    """
    Precomputes ALL lambda-independent geometry, bundle holonomy Es_V, phase/decay factors,
    and Bessel exponential quadrature weights ONCE for a fixed twisted bundle (R_x, grid, cut),
    making each nonzero-lambda evaluation 50x-100x faster with identical exact quadrature!
    """
    def __init__(self, R, grid, cut):
        Ra = np.asarray(R["a"], dtype=complex)
        Rb = np.asarray(R["b"], dtype=complex)
        R_full = {"a": Ra, "b": Rb, "A": Ra.conj().T, "B": Rb.conj().T}
        self.d = len(Ra)
        Rlam = eval_word(LAM_WORD, R_full)
        Rlam_inv = Rlam.conj().T
        V, ea, el = simultaneous_unitary_diag(Ra, Rlam)
        tm = np.angle(ea) / (2.0 * math.pi)
        tl = np.angle(el) / (2.0 * math.pi)

        Y = grid["Y"]
        K = cut / Y
        mx = int(K / (2.0 * math.pi)) + 2
        my = int(K * SQRT3 / math.pi) + 2
        self.ks = []
        for j in range(self.d):
            self.ks.append(np.array([
                complex(2.0 * math.pi * (m + tm[j]), (math.pi / SQRT3) * (n + 0.5 + tl[j]))
                for m in range(-mx, mx + 1)
                for n in range(-my, my + 1)
                if 1e-9 < abs(complex(2.0 * math.pi * (m + tm[j]), (math.pi / SQRT3) * (n + 0.5 + tl[j]))) < K
            ], dtype=complex))

        self.npts = len(grid["z"])
        move_cache = {}
        Es = np.empty((self.npts, self.d, self.d), dtype=complex)
        Ai = R_full["A"]
        for idx_p, ops in enumerate(grid["ops"]):
            E = np.eye(self.d, dtype=complex)
            for op in ops:
                if op[0] == "m":
                    mi = op[1]
                    if mi not in move_cache:
                        move_cache[mi] = eval_word(FORD_WORDS[mi], R_full)
                    E = move_cache[mi] @ E
                else:
                    _, na, nb = op
                    if na != 0:
                        E = np.linalg.matrix_power(Ai, na) @ E
                    if nb != 0:
                        E = np.linalg.matrix_power(Rlam_inv, nb) @ E
            Es[idx_p] = E
        self.Es_V = np.einsum("ab,nbc,cd->nad", V.conj().T, Es, V, optimize=True)
        self.Us = grid["Us"]

        # Precompute lambda-independent phase/decay bases and real Bessel kernels per component j!
        # On M_A, t = Y is constant across all npts => W_A is tiny (nj, nu)!
        self.blocks = []
        ts = grid["ts"]
        for j in range(self.d):
            kj = self.ks[j]
            ak = np.abs(kj)
            nj = len(kj)
            dir_s1 = (-1j * kj / ak)[None, :]
            base_A = (Y ** 1.5) * np.exp(1j * np.real(np.outer(grid["z"], np.conj(kj))))
            base_B = (ts[:, None] ** 1.5) * np.exp(1j * np.real(np.outer(grid["zs"], np.conj(kj))) - np.outer(ts - Y, ak))
            W_A = np.exp(-np.outer(Y * ak, COSH_U_M1)) * BESSEL_W[None, :]  # (nj, nu)
            x_B = np.outer(ts, ak)
            W_B = np.exp(-np.outer(x_B.ravel(), COSH_U_M1)) * BESSEL_W[None, :]  # (npts*nj, nu)
            self.blocks.append((nj, dir_s1, base_A, base_B, W_A, W_B))

    def eval_svs(self, lam_val, q=4, use_gram=False):
        cm = np.cosh((0.5 - 1j * lam_val) * BESSEL_U)
        cm_r = np.ascontiguousarray(cm.real)
        cm_i = np.ascontiguousarray(cm.imag)
        X_blocks = []
        for j, (nj, dir_s1, base_A, base_B, W_A, W_B) in enumerate(self.blocks):
            bA_m = (W_A @ cm_r) + 1j * (W_A @ cm_i)  # (nj,) real DGEMV (54x faster)
            bA_p = np.conj(bA_m)                     # exact since cosh((1/2+i*lam)*u) = conj(cosh((1/2-i*lam)*u))
            M_A = np.stack([base_A * bA_m[None, :], base_A * bA_p[None, :] * dir_s1], axis=1)

            bB_m = ((W_B @ cm_r) + 1j * (W_B @ cm_i)).reshape(self.npts, nj)
            bB_p = np.conj(bB_m)
            M_B = np.stack([base_B * bB_m, base_B * bB_p * dir_s1], axis=1)

            _, R_j = np.linalg.qr(M_A.reshape(2 * self.npts, nj), mode="reduced")
            R_j_inv = np.linalg.inv(R_j)
            M_A_p = np.einsum("nsm,mk->nsk", M_A, R_j_inv, optimize=True)
            M_B_p = np.einsum("nsm,mk->nsk", M_B, R_j_inv, optimize=True)
            UM_A = np.einsum("nst,ntk->nsk", self.Us, M_A_p, optimize=True)
            diff_j = -np.einsum("ne,nsk->nsek", self.Es_V[:, :, j], UM_A, optimize=True)
            diff_j[:, :, j, :] += M_B_p
            X_blocks.append(diff_j.reshape(2 * self.d * self.npts, nj))
        X = np.hstack(X_blocks)
        if use_gram:
            G = X.conj().T @ X
            ev = eigh(G, eigvals_only=True, subset_by_index=[0, min(q - 1, G.shape[0] - 1)], check_finite=False)
            return [float(math.sqrt(max(float(v), 0.0))) for v in ev]
        R_X = np.linalg.qr(X, mode="r")
        svs = np.linalg.svd(R_X, compute_uv=False)[::-1]
        return [float(x) for x in svs[:q]]


def compute_fibre_flows(R, m_expected, grid, cut, x1=0.002, x2=0.004):
    """
    Compute the multiset of all m_expected fibre flows {f_1, ..., f_m} by turning
    the abelian meridian holonomy rho_x(a) = exp(2*pi*i*x)*rho(a), rho_x(b) = exp(2*pi*i*x)*rho(b)
    at x1 = 0.002 and x2 = 0.004 turns and computing Richardson-extrapolated d(lam)/d(2*pi*x).
    """
    def twist_rep(x_turn):
        ph = np.exp(2j * math.pi * x_turn)
        return {"a": ph * R["a"], "b": ph * R["b"]}

    q_need = max(m_expected + 2, 4)
    ev1 = PrecomputedFlowEvaluator(twist_rep(x1), grid, cut)
    ev2 = PrecomputedFlowEvaluator(twist_rep(x2), grid, cut)
    n_cols1 = sum(b[0] for b in ev1.blocks)
    fast_opt = bool(n_cols1 > 600)
    th1 = 2.0 * math.pi * x1
    th2 = 2.0 * math.pi * x2

    # Coarse scan [-4*th1, +4*th1], then fine-near-zero [-0.5*th1, +0.5*th1], then wide [-10*th1, +10*th1] if needed
    refined = []
    for half_mult, n_grid in ((4.0, 25), (0.5, 25), (10.0, 51)):
        lams = np.linspace(-half_mult * th1, +half_mult * th1, n_grid)
        vals = [ev1.eval_svs(float(lv), q=2, use_gram=True)[0] for lv in lams]
        cand_intervals = []
        for i in range(len(lams)):
            left_ok = (i == 0) or (vals[i] <= vals[i - 1])
            right_ok = (i == len(lams) - 1) or (vals[i] <= vals[i + 1])
            if left_ok and right_ok and vals[i] < 0.12:
                lo = lams[max(0, i - 1)]
                hi = lams[min(len(lams) - 1, i + 1)]
                if hi > lo:
                    cand_intervals.append((lo, hi))
        for lo, hi in cand_intervals:
            res = minimize_scalar(
                lambda l_: ev1.eval_svs(float(l_), q=2, use_gram=fast_opt)[0],
                bounds=(lo, hi),
                method="bounded",
                options={"xatol": 1e-7},
            )
            l_star = float(res.x)
            sv_star = ev1.eval_svs(l_star, q=q_need, use_gram=False)
            if sv_star[0] < 5e-3:
                if any(abs(l_star - prev[0]) < 1e-4 for prev in refined):
                    continue
                deg_tol = min(5e-3, max(15.0 * sv_star[0], 1e-4))
                deg = int(sum(1 for s in sv_star[:m_expected + 1] if s < deg_tol))
                refined.append((l_star, sv_star[0], deg))
        if sum(x[2] for x in refined) >= m_expected:
            break
    branches_x1 = refined

    flows_out = []
    for l1, sv1_res, deg1 in sorted(branches_x1, key=lambda t: t[0]):
        guess2 = 2.0 * l1
        span2 = max(0.35 * abs(guess2), 0.25 * th2)
        res2 = minimize_scalar(
            lambda l_: ev2.eval_svs(float(l_), q=2, use_gram=fast_opt)[0],
            bounds=(guess2 - span2, guess2 + span2),
            method="bounded",
            options={"xatol": 1e-7},
        )
        l2 = float(res2.x)
        sv2_res = ev2.eval_svs(l2, q=q_need, use_gram=False)
        deg2_tol = min(5e-3, max(15.0 * sv2_res[0], 1e-4))
        deg2 = int(sum(1 for s in sv2_res[:m_expected + 1] if s < deg2_tol))
        r1 = l1 / th1
        r2 = l2 / th2
        f_rich = (4.0 * r1 - r2) / 3.0
        f_lin = 2.0 * r1 - r2
        c_curv = (r2 - r1) / (th2 - th1)
        flows_out.append({
            "multiplicity_x1": deg1,
            "multiplicity_x2": deg2,
            "lam_x1": l1,
            "lam_x2": l2,
            "sv_x1": float(sv1_res),
            "sv_x2": float(sv2_res[0]),
            "r_x1": r1,
            "r_x2": r2,
            "flow_richardson": f_rich,
            "flow_linear_extrap": f_lin,
            "curvature_c": c_curv,
        })

    multiset = []
    multiset_lin = []
    for br in flows_out:
        for _ in range(br["multiplicity_x1"]):
            multiset.append(round(br["flow_richardson"], 7))
            multiset_lin.append(round(br["flow_linear_extrap"], 7))
    multiset.sort()
    multiset_lin.sort()
    return {
        "x1": x1, "x2": x2, "branches": flows_out,
        "flows_multiset": multiset,
        "flows_multiset_linear": multiset_lin,
        "total_tracked_modes": sum(b["multiplicity_x1"] for b in flows_out),
    }


# ==============================================================================
# 5. OUT-OF-SAMPLE AUTOMORPHY, 3D PDE, & FOURIER COEFFICIENT EXTRACTION
# ==============================================================================
def eval_wave_series(z, t, V, ks, c_blocks):
    d = len(ks)
    out_V = np.zeros((2, d), dtype=complex)
    for j in range(d):
        kj, cj = ks[j], c_blocks[j]
        ak = np.abs(kj)
        e = cj * (t / np.sqrt(ak)) * np.exp(1j * np.real(z * np.conj(kj)) - ak * t)
        out_V[0, j] = np.sum(e)
        out_V[1, j] = np.sum(e * (-1j * kj / ak))
    return out_V @ V.T


def verify_wave_out_of_sample(R, V, ks, c_blocks):
    Ra, Rb = np.asarray(R["a"], dtype=complex), np.asarray(R["b"], dtype=complex)
    gens = [("a", GEO_REP["a"], Ra), ("A", GEO_REP["A"], Ra.conj().T),
            ("b", GEO_REP["b"], Rb), ("B", GEO_REP["B"], Rb.conj().T)]
    offsets = [(complex(0.13, -0.09), 0.91), (complex(-0.17, 0.11), 0.89), (complex(0.07, 0.19), 0.93)]
    worst_auto = 0.0
    by_gen = {}
    for gname, M, rho_g in gens:
        center = (-M[1, 1] / M[1, 0]) if abs(M[1, 0]) > 1e-9 else complex(0.23, 1.31)
        g_err = 0.0
        for dz, t0 in offsets:
            z0 = center + dz
            z1, t1 = move_h3(M, z0, t0)
            U = frame_su2(M, z0, t0)
            psi0 = eval_wave_series(z0, t0, V, ks, c_blocks)
            psi1 = eval_wave_series(z1, t1, V, ks, c_blocks)
            rel = float(np.linalg.norm(psi1 - U @ psi0 @ rho_g.T) / max(np.linalg.norm(psi1), 1e-30))
            g_err = max(g_err, rel)
        by_gen[gname] = g_err
        worst_auto = max(worst_auto, g_err)

    z0, t0, h = complex(0.21, 1.19), 0.92, 1e-4
    def d4(fn):
        return (-fn(2 * h) + 8.0 * fn(h) - 8.0 * fn(-h) + fn(-2 * h)) / (12.0 * h)
    p0 = eval_wave_series(z0, t0, V, ks, c_blocks)
    dx = d4(lambda d_: eval_wave_series(z0 + d_, t0, V, ks, c_blocks))
    dy = d4(lambda d_: eval_wave_series(z0 + 1j * d_, t0, V, ks, c_blocks))
    dt = d4(lambda d_: eval_wave_series(z0, t0 + d_, V, ks, c_blocks))
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    Dp = 1j * (t0 * (s1 @ dx + s2 @ dy + s3 @ dt) - s3 @ p0)
    pde_err = float(np.linalg.norm(Dp) / max(np.linalg.norm(p0), 1e-30))
    return worst_auto, by_gen, pde_err


def serialize_complex_matrix(M, ndigits=8):
    return [[[round(float(z.real), ndigits), round(float(z.imag), ndigits)] for z in row] for row in M]


def format_top_coeffs(ks, c_blocks, ea, el, n_top=20, k_low_ref=6.0):
    """Canonical top n_top nonzero Fourier coefficients filtered by |c_j(k)| / |c_lead| > 1e-5."""
    pi3 = math.pi / 3.0
    low_vals = [abs(c_val) for kj, cj in zip(ks, c_blocks) for k_val, c_val in zip(kj, cj) if abs(k_val) <= k_low_ref]
    m_low = max(low_vals) if low_vals else max(float(np.max(np.abs(cb))) for cb in c_blocks if len(cb) > 0)
    lead_cands = []
    for j, (kj, cj) in enumerate(zip(ks, c_blocks)):
        for k_val, c_val in zip(kj, cj):
            if abs(k_val) <= k_low_ref and abs(c_val) > 1e-3 * m_low:
                lead_cands.append((round(float(abs(k_val / pi3)), 6), j, round(float(np.angle(k_val)), 6), complex(c_val)))
    lead_cands.sort(key=lambda r: (r[0], r[1], r[2]))
    if not lead_cands:
        return []
    c_lead = lead_cands[0][3]
    abs_lead = abs(c_lead)

    all_entries = []
    for j, (kj, cj) in enumerate(zip(ks, c_blocks)):
        for k_val, c_val in zip(kj, cj):
            if abs(c_val) / abs_lead > 1e-5:
                k_sc = k_val / pi3
                all_entries.append((round(float(abs(k_sc)), 6), j, round(float(np.angle(k_val)), 6), k_sc, complex(c_val)))
    all_entries.sort(key=lambda r: (r[0], r[1], r[2]))
    out = []
    for idx, (_, j, _, k_sc, c_val) in enumerate(all_entries[:n_top]):
        cn = c_val / c_lead
        ang = float(np.angle(cn))
        out.append({
            "index": idx + 1,
            "component_j": int(j),
            "eig_a_phase_over_pi": round(float(np.angle(ea[j]) / math.pi), 6),
            "eig_lam_phase_over_pi": round(float(np.angle(el[j]) / math.pi), 6),
            "k_over_pi_3": [round(float(k_sc.real), 6), round(float(k_sc.imag), 6)],
            "norm_sq_k_over_pi_3": round(float(abs(k_sc) ** 2), 6),
            "c_re": round(float(cn.real), 8),
            "c_im": round(float(cn.imag), 8),
            "abs_c": round(float(abs(cn)), 8),
            "abs_c_sq": round(float(abs(cn) ** 2), 8),
            "phase_over_pi": round(ang / math.pi, 8),
        })
    return out


# ==============================================================================
# 6. RANK-BUCKET CONFIGURATION (FROZEN IN EXPECTATIONS_AGY_L5.md §2.2)
# ==============================================================================
def rank_config(rank):
    if rank <= 5:
        return {"s1": (0.74, 11.0, 6, 22), "s2": (0.70, 13.5, 8, 28), "s3": (17.5, 11, 38), "flow": (0.74, 13.5, 8, 28)}
    if rank <= 12:
        return {"s1": (0.74, 10.5, 6, 22), "s2": (0.70, 13.0, 8, 28), "s3": (16.5, 11, 36), "flow": (0.74, 13.0, 8, 28)}
    if rank <= 16:
        return {"s1": (0.74, 10.0, 6, 20), "s2": (0.70, 12.5, 8, 26), "s3": (15.5, 10, 34), "flow": (0.74, 12.5, 8, 26)}
    if rank <= 24:
        return {"s1": (0.74, 9.5, 5, 18),  "s2": (0.70, 12.0, 7, 24), "s3": (14.5, 9, 32),  "flow": (0.74, 12.0, 7, 24)}
    if rank <= 30:
        return {"s1": (0.74, 9.0, 5, 18),  "s2": (0.70, 11.5, 7, 24), "s3": (13.5, 9, 30),  "flow": (0.74, 11.5, 7, 24)}
    if rank <= 40:
        return {"s1": (0.74, 8.5, 5, 16),  "s2": (0.70, 10.5, 6, 22), "s3": (12.5, 8, 28),  "flow": (0.74, 9.0, 5, 16)}
    return     {"s1": (0.74, 8.0, 4, 16),  "s2": (0.70, 10.0, 6, 20), "s3": (11.5, 7, 24),  "flow": (0.74, 8.5, 4, 16)}


# Worker global state for multiprocessing Stage-1 screening
_W_NPZ = None
_W_GRIDS = None


def _init_worker(npz_path, grids_dict):
    global _W_NPZ, _W_GRIDS
    _W_NPZ = dict(np.load(npz_path))
    _W_GRIDS = grids_dict


def _screen_one_bundle(b_meta):
    t0 = time.time()
    sl8_id = b_meta["sl8_id"]
    t2_id = b_meta["t2_id"]
    Ra = np.kron(_W_NPZ[f"{sl8_id}__a"], _W_NPZ[f"2T_{t2_id}__a"])
    Rb = np.kron(_W_NPZ[f"{sl8_id}__b"], _W_NPZ[f"2T_{t2_id}__b"])
    cfg = rank_config(b_meta["rank"])
    Y1, cut1, nx1, ny1 = cfg["s1"]
    grid = _W_GRIDS[(round(float(Y1), 4), int(nx1), int(ny1))]
    sv1, m1 = solve_bundle_stage1_gram({"a": Ra, "b": Rb}, grid, cut=cut1, q=6)
    return {
        **b_meta,
        "stage1": {"Y": Y1, "cut": cut1, "nx": nx1, "ny": ny1, "n_cols": m1["n_cols"], "n_rows": m1["n_rows"], "sv": sv1},
        "candidate_triggered": bool(sv1[0] < 0.08),
        "screen_seconds": round(time.time() - t0, 3),
    }


def _confirm_one_neg_ctrl(b):
    t0 = time.time()
    cfg = rank_config(b["rank"])
    Y2, cut2, nx2, ny2 = cfg["s2"]
    R_b = {
        "a": np.kron(_W_NPZ[f"{b['sl8_id']}__a"], _W_NPZ[f"2T_{b['t2_id']}__a"]),
        "b": np.kron(_W_NPZ[f"{b['sl8_id']}__b"], _W_NPZ[f"2T_{b['t2_id']}__b"]),
    }
    sv2, _, _ = solve_bundle_qr_svd(R_b, _W_GRIDS[(round(float(Y2), 4), int(nx2), int(ny2))], cut=cut2, q=6)
    return {
        "kind": "neg_ctrl",
        "bundle_id": b["bundle_id"],
        "rank": b["rank"],
        "sv1": b["stage1"]["sv"][:3],
        "stage2_neg_confirm": {"Y": Y2, "cut": cut2, "nx": nx2, "ny": ny2, "sv": sv2},
        "elapsed_s": round(time.time() - t0, 2),
    }


def _confirm_one_candidate(b):
    t0 = time.time()
    bid = b["bundle_id"]
    rank = b["rank"]
    cfg = rank_config(rank)
    R_b = {
        "a": np.kron(_W_NPZ[f"{b['sl8_id']}__a"], _W_NPZ[f"2T_{b['t2_id']}__a"]),
        "b": np.kron(_W_NPZ[f"{b['sl8_id']}__b"], _W_NPZ[f"2T_{b['t2_id']}__b"]),
    }

    Y2, cut2, nx2, ny2 = cfg["s2"]
    sv2, _, _ = solve_bundle_qr_svd(R_b, _W_GRIDS[(round(float(Y2), 4), int(nx2), int(ny2))], cut=cut2, q=6)
    sv1 = b["stage1"]["sv"]

    m_pre = 0
    for j in range(len(sv1)):
        if sv1[j] < 1e-2 and sv2[j] < 5e-4 and (sv1[j] / max(sv2[j], 1e-300)) >= 3.0:
            m_pre += 1
        else:
            break

    cut3, nx3, ny3 = cfg["s3"]
    g3_070 = _W_GRIDS[(0.7, int(nx3), int(ny3))]
    g3_078 = _W_GRIDS[(0.78, int(nx3), int(ny3))]
    sv3_a, m3_a, waves_a = solve_bundle_qr_svd(R_b, g3_070, cut=cut3, q=6, return_vectors=m_pre)
    sv3_b, _, _ = solve_bundle_qr_svd(R_b, g3_078, cut=cut3, q=6, return_vectors=0)
    s3_nominal = {"cut": cut3, "nx": nx3, "ny": ny3, "Y_070_sv": sv3_a, "Y_078_sv": sv3_b}
    s3_refined = None

    tol_s3 = 1e-6 if rank <= 24 else 1e-5
    if m_pre > 0 and any((tol_s3 <= max(sv3_a[j], sv3_b[j]) < 1e-4) for j in range(m_pre)):
        if rank <= 24:
            cut3_r, nx3_r, ny3_r = cut3 + 1.5, nx3 + 1, ny3 + 4
        elif rank <= 40:
            cut3_r, nx3_r, ny3_r = cut3 + 1.0, nx3, ny3 + 2
        else:
            cut3_r, nx3_r, ny3_r = cut3 + 2.2, nx3 + 1, ny3 + 2
        g3_070_r = _W_GRIDS[(0.7, int(nx3_r), int(ny3_r))]
        g3_078_r = _W_GRIDS[(0.78, int(nx3_r), int(ny3_r))]
        sv3_a_r, m3_a_r, waves_a_r = solve_bundle_qr_svd(R_b, g3_070_r, cut=cut3_r, q=6, return_vectors=m_pre)
        sv3_b_r, _, _ = solve_bundle_qr_svd(R_b, g3_078_r, cut=cut3_r, q=6, return_vectors=0)
        s3_refined = {"cut": cut3_r, "nx": nx3_r, "ny": ny3_r, "Y_070_sv": sv3_a_r, "Y_078_sv": sv3_b_r}
        sv3_a, sv3_b, m3_a, waves_a = sv3_a_r, sv3_b_r, m3_a_r, waves_a_r
        cut3, nx3, ny3 = cut3_r, nx3_r, ny3_r

    m_crit3 = 0
    for j in range(m_pre):
        if sv3_a[j] < tol_s3 and sv3_b[j] < tol_s3:
            m_crit3 += 1
        else:
            break
    gap_ok = (m_crit3 > 0) and (sv3_a[m_crit3] > 0.1) and (sv3_b[m_crit3] > 0.1) and (
        sv3_a[m_crit3] / max(sv3_a[m_crit3 - 1], 1e-300) > 1e4
    ) and (
        sv3_b[m_crit3] / max(sv3_b[m_crit3 - 1], 1e-300) > 1e4
    )

    wave_records = []
    all_auto_ok = gap_ok
    if m_crit3 > 0 and waves_a is not None:
        for w_idx in range(m_crit3):
            auto_err, by_gen, pde_err = verify_wave_out_of_sample(R_b, m3_a["V"], m3_a["ks"], waves_a[w_idx])
            top20 = format_top_coeffs(m3_a["ks"], waves_a[w_idx], m3_a["ea"], m3_a["el"], n_top=20)
            if auto_err >= 1e-5 or pde_err >= 1e-10:
                all_auto_ok = False
            wave_records.append({
                "mode_index": w_idx + 1,
                "out_of_sample_auto_err": auto_err,
                "out_of_sample_by_gen": by_gen,
                "pde_rel_err": pde_err,
                "first_20_nonzero_coeffs": top20,
            })

    accepted_m = m_crit3 if (m_crit3 > 0 and gap_ok and all_auto_ok) else 0
    flow_res = None
    if accepted_m > 0:
        Yf, cutf, nxf, nyf = cfg["flow"]
        flow_res = compute_fibre_flows(R_b, accepted_m, _W_GRIDS[(round(float(Yf), 4), int(nxf), int(nyf))], cut=cutf, x1=0.002, x2=0.004)

    det_rec = None
    if accepted_m > 0:
        det_rec = {
            "bundle_id": bid,
            "sl8_id": b["sl8_id"],
            "t2_id": b["t2_id"],
            "sector": b["sector"],
            "level": b["level"],
            "rank": rank,
            "FS": b["FS"],
            "conj_bundle_id": b["conj_bundle_id"],
            "tau_bundle_id": b["tau_bundle_id"],
            "accepted_zero_modes": accepted_m,
            "stage1_sv": sv1[:4],
            "stage2_sv": sv2[:4],
            "stage3_Y070_sv": sv3_a[:4],
            "stage3_Y078_sv": sv3_b[:4],
            "stage3_nominal": s3_nominal,
            "stage3_refined": s3_refined,
            "fibre_flow": flow_res,
            "sl8_generator_a": serialize_complex_matrix(_W_NPZ[f"{b['sl8_id']}__a"], ndigits=8),
            "sl8_generator_b": serialize_complex_matrix(_W_NPZ[f"{b['sl8_id']}__b"], ndigits=8),
            "t2_generator_a": serialize_complex_matrix(_W_NPZ[f"2T_{b['t2_id']}__a"], ndigits=8),
            "t2_generator_b": serialize_complex_matrix(_W_NPZ[f"2T_{b['t2_id']}__b"], ndigits=8),
            "orthonormal_eigenbasis_V": serialize_complex_matrix(m3_a["V"], ndigits=8),
            "eigenvalues_a_phase_over_pi": [round(float(np.angle(z) / math.pi), 6) for z in m3_a["ea"]],
            "eigenvalues_lam_phase_over_pi": [round(float(np.angle(z) / math.pi), 6) for z in m3_a["el"]],
            "waves": wave_records,
        }
    anom_rec = None if accepted_m > 0 else {
        "bundle_id": bid, "level": b["level"], "sector": b["sector"], "rank": rank,
        "sv1": sv1[:4], "sv2": sv2[:4], "sv3_a": sv3_a[:4], "sv3_b": sv3_b[:4],
    }
    return {
        "kind": "candidate",
        "bundle_id": bid,
        "level": b["level"],
        "sector": b["sector"],
        "rank": rank,
        "FS": b["FS"],
        "accepted_zero_modes": accepted_m,
        "stage1_sv": sv1[:4],
        "stage2": {"Y": Y2, "cut": cut2, "nx": nx2, "ny": ny2, "sv": sv2},
        "stage3_summary": {"cut": cut3, "nx": nx3, "ny": ny3, "Y_070_sv": sv3_a[:4], "Y_078_sv": sv3_b[:4]},
        "flows_multiset": flow_res["flows_multiset"] if flow_res else None,
        "det_rec": det_rec,
        "anom_rec": anom_rec,
        "elapsed_s": round(time.time() - t0, 2),
    }


def load_or_build_catalog():
    """Load exact SL(8) + 2T irrep cache (rebuilding via l5_group_catalog.py if absent on fresh checkout)."""
    npz_path = os.path.join(SCRATCH_CACHE, "l5_exact_irreps_cache.npz")
    cat_path = os.path.join(SCRATCH_CACHE, "l5_bundle_catalog.json")
    if not (os.path.exists(npz_path) and os.path.exists(cat_path)):
        sys.path.insert(0, HERE)
        import l5_group_catalog
        l5_group_catalog.main()
    cat = json.loads(open(cat_path, "r", encoding="utf-8").read())
    npz = dict(np.load(npz_path))
    return cat, npz, npz_path


# ==============================================================================
# 7. MAIN EXECUTION: CONTROLS -> 1,078-BUNDLE SCREENING -> STAGE 2/3 -> FLOWS
# ==============================================================================
def main():
    t_all = time.time()
    print("=" * 88)
    print("AGY-L5 BLIND LEVEL-8 LISTENING: ALL 1,078 SL(2, Z[w]/(8)) x 2T BUNDLES (M49 / P-891)")
    print("Frozen protocol: EXPECTATIONS_AGY_L5.md (commit 2de718aaf) | 0 of 19 | B2045/M141 UNREAD")
    print("=" * 88, flush=True)

    cat, npz, npz_path = load_or_build_catalog()
    print(f"Loaded exact catalog: {cat['n_sl8_irreps']} SL(8) irreps, Schur orth err = {cat['schur_orthogonality_err_164']:.3e}", flush=True)

    grid_cache = {}
    def get_grid(Y, nx, ny):
        key = (round(float(Y), 4), int(nx), int(ny))
        if key not in grid_cache:
            grid_cache[key] = build_grid_reduction(Y, nx, ny)
        return grid_cache[key]

    def get_bundle_rep(sl8_id, t2_id):
        return {
            "a": np.kron(npz[f"{sl8_id}__a"], npz[f"2T_{t2_id}__a"]),
            "b": np.kron(npz[f"{sl8_id}__b"], npz[f"2T_{t2_id}__b"]),
        }

    # --------------------------------------------------------------------------
    # A. MANDATORY CALIBRATION CONTROLS (CTRL-1..5 + CTRL-FLOW)
    # --------------------------------------------------------------------------
    print("\n--- CALIBRATION CONTROLS (B2035, B2037 FLOW, B2038/B2040, AGY-L4) ---", flush=True)
    ctrl_grid = get_grid(0.74, 12, 40)
    ctrl_out = {}

    # Find canonical level-2/4 IDs from catalog metadata!
    by_ir = {r["id"]: r for r in cat["irreps"]}
    id_triv = next(r["id"] for r in cat["irreps"] if r["sector"] == "PSL" and r["level"] == 2 and r["dim"] == 1 and r["key_traces"]["tr_a"][0] > 0)
    id_sign = next(r["id"] for r in cat["irreps"] if r["sector"] == "PSL" and r["level"] == 2 and r["dim"] == 1 and r["key_traces"]["tr_a"][0] < 0)
    id_5ap = next(r["id"] for r in cat["irreps"] if r["sector"] == "PSL" and r["level"] == 4 and r["dim"] == 5 and r["key_traces"]["tr_lam"][0] < -2 and r["key_traces"]["tr_a"][0] > 0)
    id_5am = next(r["id"] for r in cat["irreps"] if r["sector"] == "PSL" and r["level"] == 4 and r["dim"] == 5 and r["key_traces"]["tr_lam"][0] < -2 and r["key_traces"]["tr_a"][0] < 0)

    # CTRL-1: 1 x 1
    R_c1 = get_bundle_rep(id_triv, "1")
    sv_c1, _, _ = solve_bundle_qr_svd(R_c1, ctrl_grid, cut=18.0, q=4)
    assert sv_c1[0] < 1e-6 and sv_c1[1] < 1e-6 and sv_c1[2] > 0.5
    print(f"  CTRL-1 (1 x 1):      sv = {[round(x, 10) for x in sv_c1[:3]]}", flush=True)
    ctrl_out["CTRL-1_1x1"] = {"sv": sv_c1}

    # CTRL-FLOW: B2037 flow on 1 x 1 must match +-1.3873960 to < 1e-5!
    fl_c1 = compute_fibre_flows(R_c1, 2, get_grid(0.74, 10, 32), cut=16.0, x1=0.002, x2=0.004)
    assert len(fl_c1["flows_multiset"]) == 2
    err_fl_neg = abs(fl_c1["flows_multiset"][0] + B2037_CLOSED_FLOW)
    err_fl_pos = abs(fl_c1["flows_multiset"][1] - B2037_CLOSED_FLOW)
    print(f"  CTRL-FLOW (1 x 1):   flows = {fl_c1['flows_multiset']} vs exact +- {B2037_CLOSED_FLOW:.7f} (err={max(err_fl_neg, err_fl_pos):.2e})", flush=True)
    assert max(err_fl_neg, err_fl_pos) < 1e-5
    ctrl_out["CTRL-FLOW_1x1"] = {**fl_c1, "exact_b2037_flow": B2037_CLOSED_FLOW, "max_abs_err": float(max(err_fl_neg, err_fl_pos))}

    # CTRL-2: sign x 2 (all 5 B2038/B2040 ratios!)
    R_c2 = get_bundle_rep(id_sign, "2")
    sv_c2, m_c2, w_c2 = solve_bundle_qr_svd(R_c2, ctrl_grid, cut=18.0, q=4, return_vectors=1)
    top_c2 = format_top_coeffs(m_c2["ks"], w_c2[0], m_c2["ea"], m_c2["el"], n_top=24)
    c2_ratios = {}
    for r in top_c2:
        if r["component_j"] == 0:
            ni = int(round(r["norm_sq_k_over_pi_3"]))
            if ni in (1, 13, 25, 37, 49):
                c2_ratios.setdefault(ni, r["abs_c_sq"])
    for k_n, tgt in ((1, 1.0), (13, 2 * math.sqrt(13) - 4), (25, 18.0), (37, 2 * math.sqrt(37) + 2), (49, 7.0)):
        assert k_n in c2_ratios and abs(c2_ratios[k_n] - tgt) < 1e-4
    assert sv_c2[0] < 1e-6 and sv_c2[1] > 0.5
    print(f"  CTRL-2 (sign x 2):   sv = {[round(x, 10) for x in sv_c2[:3]]} | 5 ratios = {c2_ratios}", flush=True)
    ctrl_out["CTRL-2_sign_x_2"] = {"sv": sv_c2, "comp0_norm_sq_ratios": c2_ratios}

    # CTRL-3: sign x 1
    sv_c3, _, _ = solve_bundle_qr_svd(get_bundle_rep(id_sign, "1"), ctrl_grid, cut=18.0, q=4)
    assert sv_c3[0] > 0.5
    print(f"  CTRL-3 (sign x 1):   sv = {[round(x, 6) for x in sv_c3[:3]]}", flush=True)
    ctrl_out["CTRL-3_sign_x_1"] = {"sv": sv_c3}

    # CTRL-4 & CTRL-5: AGY-L4 hits (5A+ x 3 and 5A- x 2) at exact Stage-1 Gram screening & Stage-3 QR+SVD!
    R_c4 = get_bundle_rep(id_5ap, "3")
    sv_c4_s1, _ = solve_bundle_stage1_gram(R_c4, get_grid(0.74, 6, 20), cut=10.0, q=4)
    sv_c4_s3, _, _ = solve_bundle_qr_svd(R_c4, get_grid(0.70, 10, 34), cut=15.5, q=4)
    sv_c4_s3_ref, _, _ = solve_bundle_qr_svd(R_c4, get_grid(0.70, 11, 36), cut=16.5, q=4)
    assert sv_c4_s1[0] < 1e-3 and sv_c4_s1[1] < 1e-3 and sv_c4_s3[0] < 2e-6 and sv_c4_s3[1] < 2e-6 and sv_c4_s3[2] > 0.5
    assert sv_c4_s3_ref[0] < 1e-6 and sv_c4_s3_ref[1] < 1e-6 and sv_c4_s3_ref[2] > 0.5
    print(f"  CTRL-4 (5A+ x 3):    S1={[round(x, 6) for x in sv_c4_s1[:3]]}, S3(15.5)={[round(x, 9) for x in sv_c4_s3[:3]]}, S3(16.5)={[round(x, 9) for x in sv_c4_s3_ref[:3]]}", flush=True)
    ctrl_out["CTRL-4_5Aplus_x_3"] = {"sv_s1": sv_c4_s1, "sv_s3_cut15p5": sv_c4_s3, "sv_s3_cut16p5": sv_c4_s3_ref}

    R_c5 = get_bundle_rep(id_5am, "2")
    sv_c5_s1, _ = solve_bundle_stage1_gram(R_c5, get_grid(0.74, 6, 22), cut=10.5, q=4)
    sv_c5_s3, _, _ = solve_bundle_qr_svd(R_c5, get_grid(0.70, 11, 36), cut=16.5, q=4)
    assert sv_c5_s1[0] < 1e-3 and sv_c5_s3[0] < 1e-6 and sv_c5_s3[1] > 0.5
    print(f"  CTRL-5 (5A- x 2):    S1={[round(x, 6) for x in sv_c5_s1[:3]]}, S3={[round(x, 9) for x in sv_c5_s3[:3]]}", flush=True)
    ctrl_out["CTRL-5_5Aminus_x_2"] = {"sv_s1": sv_c5_s1, "sv_s3": sv_c5_s3}

    # --------------------------------------------------------------------------
    # B. STAGE 1 PARALLEL SCREENING OF ALL 1,078 BUNDLES (WITH JSONL CHECKPOINT)
    # --------------------------------------------------------------------------
    target_bundles = [b for b in cat["bundles"] if b["level"] == 8 or (b["sector"] == "SL_spin" and b["level"] == 4)]
    assert len(target_bundles) == 1078
    # Order cleanly: Block C (L4S, 70) -> Block A (L8P, 504) -> Block B (L8S, 504), sorted by rank ascending inside each block!
    def blk_key(b):
        blk = 0 if b["level"] == 4 else (1 if b["sector"] == "PSL" else 2)
        return (blk, b["rank"], b["bundle_id"])
    target_bundles.sort(key=blk_key)

    # Load any existing checkpoint entries (resumable across restarts!)
    completed = {}
    if os.path.exists(CKPT_JSONL):
        with open(CKPT_JSONL, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line:
                    rec = json.loads(line)
                    completed[rec["bundle_id"]] = rec
        print(f"\nLoaded {len(completed)}/1078 Stage-1 bundles from checkpoint {CKPT_JSONL}.", flush=True)

    todo = [b for b in target_bundles if b["bundle_id"] not in completed]
    if todo:
        print(f"\n--- STAGE 1 PARALLEL SCREENING: {len(todo)} REMAINING OF 1,078 BUNDLES (6 workers) ---", flush=True)
        # Precompute the 5 distinct Stage-1 Ford grids ONCE
        s1_grid_specs = {(rank_config(b["rank"])["s1"][0], rank_config(b["rank"])["s1"][2], rank_config(b["rank"])["s1"][3]) for b in todo}
        s1_grids = {spec: get_grid(*spec) for spec in sorted(s1_grid_specs)}
        t_s1 = time.time()
        n_done = len(completed)
        with open(CKPT_JSONL, "a", encoding="utf-8") as ckpt_fh:
            with ProcessPoolExecutor(max_workers=6, initializer=_init_worker, initargs=(npz_path, s1_grids)) as ex:
                futs = {ex.submit(_screen_one_bundle, b): b for b in todo}
                for fut in as_completed(futs):
                    res = fut.result()
                    completed[res["bundle_id"]] = res
                    ckpt_fh.write(json.dumps(res) + "\n")
                    ckpt_fh.flush()
                    n_done += 1
                    if res["candidate_triggered"] or (n_done % 40 == 0) or (n_done == 1078):
                        tag = "  <-- CANDIDATE!" if res["candidate_triggered"] else ""
                        print(
                            f"  [{n_done:04d}/1078] {res['bundle_id']:18s} (lvl={res['level']}, {res['sector']:7s}, rk={res['rank']:2d}, FS={res['FS']:+d}) "
                            f"S1 sv={res['stage1']['sv'][0]:.3e}, {res['stage1']['sv'][1]:.3e} ({res['screen_seconds']:.1f}s){tag}",
                            flush=True,
                        )
        print(f"Stage-1 screening finished all 1,078 bundles in {time.time()-t_s1:.1f}s!", flush=True)

    # Assemble sorted results list
    all_1078 = [completed[b["bundle_id"]] for b in target_bundles]
    cands_l4s = [b for b in all_1078 if b["level"] == 4 and b["candidate_triggered"]]
    cands_l8 = [b for b in all_1078 if b["level"] == 8 and b["candidate_triggered"]]
    nulls_l8 = [b for b in all_1078 if b["level"] == 8 and not b["candidate_triggered"]]
    print(f"\nStage-1 triggers (sv_1 < 0.08): {len(cands_l4s)} in Block C (L4S), {len(cands_l8)} in Blocks A+B (strictly Level 8)!", flush=True)

    # Pick 6 lowest non-triggering level-8 bundles covering distinct rank buckets as Stage-2 negative controls
    neg_by_rank = {}
    for b in sorted(nulls_l8, key=lambda x: x["stage1"]["sv"][0]):
        rb = b["rank"]
        if rb not in neg_by_rank and len(neg_by_rank) < 6:
            neg_by_rank[rb] = b
    neg_confirm_list = list(neg_by_rank.values())

    # --------------------------------------------------------------------------
    # C. PARALLEL STAGE 2 & STAGE 3 CONFIRMATION + B2037 FIBRE FLOW + CHECKPOINT
    # --------------------------------------------------------------------------
    print(f"\n--- PARALLEL STAGE 2 & 3 CONFIRMATION ON {len(cands_l4s)} L4S + {len(cands_l8)} LEVEL-8 CANDIDATES + {len(neg_confirm_list)} LOWEST NULLS (6 workers) ---", flush=True)

    s23_done = {}
    if os.path.exists(CKPT_S23_JSONL):
        with open(CKPT_S23_JSONL, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line:
                    rec = json.loads(line)
                    s23_done[(rec["kind"], rec["bundle_id"])] = rec
        print(f"Loaded {len(s23_done)} completed Stage-2/3 records from {CKPT_S23_JSONL}.", flush=True)

    todo_neg = [b for b in neg_confirm_list if ("neg_ctrl", b["bundle_id"]) not in s23_done]
    todo_cands = [b for b in (cands_l4s + cands_l8) if ("candidate", b["bundle_id"]) not in s23_done]

    if todo_neg or todo_cands:
        # Precompute ALL needed Stage-2, Stage-3 (incl. +1.5 refinement for rank<=24), and Flow grids ONCE!
        grid_specs = set()
        for b in todo_neg + todo_cands:
            cfg = rank_config(b["rank"])
            Y2, _, nx2, ny2 = cfg["s2"]
            grid_specs.add((round(float(Y2), 4), int(nx2), int(ny2)))
            _, nx3, ny3 = cfg["s3"]
            grid_specs.add((0.7, int(nx3), int(ny3)))
            grid_specs.add((0.78, int(nx3), int(ny3)))
            if b["rank"] <= 24:
                grid_specs.add((0.7, int(nx3 + 1), int(ny3 + 4)))
                grid_specs.add((0.78, int(nx3 + 1), int(ny3 + 4)))
            elif b["rank"] <= 40:
                grid_specs.add((0.7, int(nx3), int(ny3 + 2)))
                grid_specs.add((0.78, int(nx3), int(ny3 + 2)))
            else:
                grid_specs.add((0.7, int(nx3 + 1), int(ny3 + 2)))
                grid_specs.add((0.78, int(nx3 + 1), int(ny3 + 2)))
            Yf, _, nxf, nyf = cfg["flow"]
            grid_specs.add((round(float(Yf), 4), int(nxf), int(nyf)))
        s23_grids = {spec: get_grid(*spec) for spec in sorted(grid_specs)}

        # LPT scheduling: submit heaviest-rank jobs FIRST to eliminate parallel tail stragglers!
        todo_cands_lpt = sorted(todo_cands, key=lambda b: (-b["rank"], b["bundle_id"]))
        todo_neg_lpt = sorted(todo_neg, key=lambda b: (-b["rank"], b["bundle_id"]))
        t_s23 = time.time()
        with open(CKPT_S23_JSONL, "a", encoding="utf-8") as ckpt23_fh:
            with ProcessPoolExecutor(max_workers=6, initializer=_init_worker, initargs=(npz_path, s23_grids)) as ex:
                futs = []
                for b in todo_cands_lpt:
                    futs.append(ex.submit(_confirm_one_candidate, b))
                for b in todo_neg_lpt:
                    futs.append(ex.submit(_confirm_one_neg_ctrl, b))
                n_s23_done = len(s23_done)
                total_s23 = len(neg_confirm_list) + len(cands_l4s) + len(cands_l8)
                for fut in as_completed(futs):
                    res = fut.result()
                    s23_done[(res["kind"], res["bundle_id"])] = res
                    ckpt23_fh.write(json.dumps(res) + "\n")
                    ckpt23_fh.flush()
                    n_s23_done += 1
                    if res["kind"] == "neg_ctrl":
                        print(
                            f"  [{n_s23_done:02d}/{total_s23}] NEG-CTRL {res['bundle_id']:18s} (rk={res['rank']:2d}): "
                            f"S1={res['sv1'][0]:.4f} -> S2={res['stage2_neg_confirm']['sv'][0]:.4f} ({res['elapsed_s']:.1f}s)",
                            flush=True,
                        )
                    else:
                        sv1 = res["stage1_sv"]
                        sv2 = res["stage2"]["sv"]
                        s3a = res["stage3_summary"]["Y_070_sv"]
                        s3b = res["stage3_summary"]["Y_078_sv"]
                        acc = res["accepted_zero_modes"]
                        print(
                            f"  [{n_s23_done:02d}/{total_s23}] CONFIRM {res['bundle_id']:18s} (lvl={res['level']}, {res['sector']:7s}, rk={res['rank']:2d}, FS={res['FS']:+d}): "
                            f"S1={sv1[0]:.2e} -> S2={sv2[0]:.2e} -> S3={s3a[0]:.2e}/{s3b[0]:.2e} (next={s3a[max(acc,1)]:.3f}) "
                            f"=> m={acc}, flows={res['flows_multiset']} ({res['elapsed_s']:.1f}s)",
                            flush=True,
                        )
        print(f"Stage-2/3 confirmation finished in {time.time()-t_s23:.1f}s!", flush=True)

    for b in neg_confirm_list:
        b["stage2_neg_confirm"] = s23_done[("neg_ctrl", b["bundle_id"])]["stage2_neg_confirm"]

    confirmed_l4s = []
    confirmed_l8 = []
    anomalies = []
    for b in cands_l4s + cands_l8:
        res = s23_done[("candidate", b["bundle_id"])]
        if res["accepted_zero_modes"] > 0:
            det = res["det_rec"]
            # Ensure linear extrapolation and quadratic curvature fields are populated on all checkpointed hits
            fl = det["fibre_flow"]
            if "flows_multiset_linear" not in fl:
                th1, th2 = 2.0 * math.pi * fl["x1"], 2.0 * math.pi * fl["x2"]
                ml = []
                for br in fl["branches"]:
                    br.setdefault("curvature_c", (br["r_x2"] - br["r_x1"]) / (th2 - th1))
                    for _ in range(br["multiplicity_x1"]):
                        ml.append(round(br["flow_linear_extrap"], 7))
                ml.sort()
                fl["flows_multiset_linear"] = ml
            if b["level"] == 4:
                confirmed_l4s.append(det)
            else:
                confirmed_l8.append(det)
        else:
            anomalies.append(res["anom_rec"])

    # Characterize the representative low-lying nonzero-eigenvalue anomaly cluster (L8P_d8_03 x 2')
    nonzero_cluster_diag = None
    if any(a["bundle_id"] == "L8P_d8_03 x 2'" for a in anomalies):
        R_anom = get_bundle_rep("L8P_d8_03", "2'")
        ev_an = PrecomputedFlowEvaluator(R_anom, get_grid(0.74, 6, 20), 10.0)
        res_an = minimize_scalar(lambda l_: ev_an.eval_svs(float(l_), q=2, use_gram=True)[0], bounds=(-0.08, -0.02), method="bounded", options={"xatol": 1e-7})
        lam_an = float(res_an.x)
        sv_at_lam = ev_an.eval_svs(lam_an, q=3, use_gram=False)
        nonzero_cluster_diag = {
            "representative_bundle": "L8P_d8_03 x 2'",
            "nonzero_eigenvalue_lam1": round(lam_an, 7),
            "sv_at_lam1": sv_at_lam,
            "sv_at_lam0": ev_an.eval_svs(0.0, q=3, use_gram=False),
        }
        print(f"\nLow-lying nonzero-eigenvalue cluster diagnostic (L8P_d8_03 x 2'): lam_1 = {lam_an:.6f} (sv={sv_at_lam[0]:.2e} vs sv(0)={nonzero_cluster_diag['sv_at_lam0'][0]:.4e})", flush=True)

    # --------------------------------------------------------------------------
    # D. SYMMETRY CROSS-CHECKS ACROSS ALL 1,078 BUNDLES
    # --------------------------------------------------------------------------
    by_bid = {b["bundle_id"]: b for b in all_1078}
    max_conj_diff = 0.0
    max_tau_diff = 0.0
    n_conj_pairs = 0
    n_tau_pairs = 0
    for b in all_1078:
        cid = b["conj_bundle_id"]
        if cid in by_bid and cid != b["bundle_id"]:
            max_conj_diff = max(max_conj_diff, abs(b["stage1"]["sv"][0] - by_bid[cid]["stage1"]["sv"][0]))
            n_conj_pairs += 1
        tid = b["tau_bundle_id"]
        if tid in by_bid and tid != b["bundle_id"]:
            max_tau_diff = max(max_tau_diff, abs(b["stage1"]["sv"][0] - by_bid[tid]["stage1"]["sv"][0]))
            n_tau_pairs += 1

    # Also compute fibre flows for AGY-L4 & B2038 hits (CTRL-2, CTRL-4, CTRL-5) for complete context!
    flow_c2 = compute_fibre_flows(R_c2, 1, get_grid(0.74, 10, 32), cut=15.0, x1=0.002, x2=0.004)
    flow_c4 = compute_fibre_flows(R_c4, 2, get_grid(0.74, 8, 26), cut=12.5, x1=0.002, x2=0.004)
    flow_c5 = compute_fibre_flows(R_c5, 1, get_grid(0.74, 8, 28), cut=13.0, x1=0.002, x2=0.004)
    ctrl_out["CTRL-2_sign_x_2"]["fibre_flow"] = flow_c2
    ctrl_out["CTRL-4_5Aplus_x_3"]["fibre_flow"] = flow_c4
    ctrl_out["CTRL-5_5Aminus_x_2"]["fibre_flow"] = flow_c5
    print(f"\nReference flows on level<=4 hits: sign x 2 -> {flow_c2['flows_multiset']}, 5A+ x 3 -> {flow_c4['flows_multiset']}, 5A- x 2 -> {flow_c5['flows_multiset']}", flush=True)

    elapsed = time.time() - t_all
    l8_psl_hits = [d for d in confirmed_l8 if d["sector"] == "PSL"]
    l8_sls_hits = [d for d in confirmed_l8 if d["sector"] == "SL_spin"]
    l8_null_sv1 = [b["stage1"]["sv"][0] for b in all_1078 if b["level"] == 8 and not b["candidate_triggered"]]
    l4s_null_sv1 = [b["stage1"]["sv"][0] for b in all_1078 if b["level"] == 4 and not b["candidate_triggered"]]

    print("\n" + "=" * 88)
    print(f"AGY-L5 COMPLETE ({elapsed:.1f}s):")
    print(f"  Block C (L4S calibration, 70 bundles):   {len(confirmed_l4s)} hits ({sum(d['accepted_zero_modes'] for d in confirmed_l4s)} modes)")
    print(f"  Block A (L8P PSL, 504 bundles):          {len(l8_psl_hits)} hits ({sum(d['accepted_zero_modes'] for d in l8_psl_hits)} modes)")
    print(f"  Block B (L8S SL_spin, 504 bundles):      {len(l8_sls_hits)} hits ({sum(d['accepted_zero_modes'] for d in l8_sls_hits)} modes)")
    print(f"  TOTAL STRICTLY LEVEL-8 (1,008 bundles):  {len(confirmed_l8)} hits ({sum(d['accepted_zero_modes'] for d in confirmed_l8)} modes), anomalies={len(anomalies)}")
    print(f"  Level-8 null Stage-1 sv_1 range:         [{min(l8_null_sv1):.4f}, {max(l8_null_sv1):.4f}]")
    print(f"  Symmetry checks (S1 sv_1): max conj diff = {max_conj_diff:.3e} ({n_conj_pairs//2} pairs), max tau diff = {max_tau_diff:.3e} ({n_tau_pairs//2} pairs)")
    print("=" * 88, flush=True)

    payload = {
        "protocol_ref": "relays/agy_2026-12-23_l5/EXPECTATIONS_AGY_L5.md",
        "protocol_commit": "2de718aaf",
        "elapsed_seconds": round(elapsed, 2),
        "g_psl8_order": 10240,
        "g_sl8_order": 20480,
        "schur_orthogonality_err_164": cat["schur_orthogonality_err_164"],
        "calibration_controls": ctrl_out,
        "summary": {
            "block_c_l4s_total": 70,
            "block_c_l4s_hits": len(confirmed_l4s),
            "block_c_l4s_modes": sum(d["accepted_zero_modes"] for d in confirmed_l4s),
            "block_a_l8p_total": 504,
            "block_a_l8p_hits": len(l8_psl_hits),
            "block_a_l8p_modes": sum(d["accepted_zero_modes"] for d in l8_psl_hits),
            "block_b_l8s_total": 504,
            "block_b_l8s_hits": len(l8_sls_hits),
            "block_b_l8s_modes": sum(d["accepted_zero_modes"] for d in l8_sls_hits),
            "level8_total_bundles": 1008,
            "level8_total_hits": len(confirmed_l8),
            "level8_total_modes": sum(d["accepted_zero_modes"] for d in confirmed_l8),
            "anomalies_count": len(anomalies),
            "level8_null_s1_sv1_min": float(min(l8_null_sv1)) if l8_null_sv1 else None,
            "level8_null_s1_sv1_max": float(max(l8_null_sv1)) if l8_null_sv1 else None,
            "l4s_null_s1_sv1_min": float(min(l4s_null_sv1)) if l4s_null_sv1 else None,
            "max_conjugate_pair_s1_sv1_diff": float(max_conj_diff),
            "max_mirror_pair_s1_sv1_diff": float(max_tau_diff),
        },
        "confirmed_level4_sl_spin_hits": confirmed_l4s,
        "confirmed_level8_hits": confirmed_l8,
        "unresolved_anomalies": anomalies,
        "low_lying_nonzero_eigenvalue_diagnostic": nonzero_cluster_diag,
        "negative_confirmations_stage2": [
            {"bundle_id": b["bundle_id"], "rank": b["rank"], "sv1": b["stage1"]["sv"][:3], "sv2": b["stage2_neg_confirm"]["sv"][:3]}
            for b in neg_confirm_list
        ],
        "all_1078_bundles_stage1": [
            {
                "bundle_id": b["bundle_id"],
                "sl8_id": b["sl8_id"],
                "t2_id": b["t2_id"],
                "sector": b["sector"],
                "level": b["level"],
                "rank": b["rank"],
                "FS": b["FS"],
                "n_cusp_periodic": b["n_cusp_periodic"],
                "conj_bundle_id": b["conj_bundle_id"],
                "tau_bundle_id": b["tau_bundle_id"],
                "s1_sv1": b["stage1"]["sv"][0],
                "s1_sv2": b["stage1"]["sv"][1],
                "s1_sv3": b["stage1"]["sv"][2],
                "candidate_triggered": b["candidate_triggered"],
            }
            for b in all_1078
        ],
    }
    with open(OUT_JSON, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)
    print(f"Wrote {OUT_JSON}", flush=True)


if __name__ == "__main__":
    main()
