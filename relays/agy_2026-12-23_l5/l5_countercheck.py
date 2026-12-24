#!/usr/bin/env python3
"""
AGY-L5 Disjoint Cold-Room Countercheck (l5_countercheck.py).

Zero imports from l5_level8_dirac_producer.py or l5_group_catalog.py (Guardrail 6).
Disjoint methods:
  1. Constructs the full order-20,480 group G_SL8 = im(Gamma_m004 -> SL(2, Z[w]/(8)))
     and 2T = SL(2, F_3) directly from matrix generators (no PSL quotient, no Mackey
     induction, no chi_i-twist, no Hurwitz quaternions).
  2. Extracts the exact 164 x 164 character table of G_SL8 purely from Burnside's
     class-multiplication algebra N_{a,b}^k, and builds explicit unitary irreps via
     sparse left-Krylov central-idempotent projection + right-regular splitting on C[G_SL8].
  3. Uses disjoint collocation heights (Y = 0.72 and Y = 0.76), disjoint irrational
     grid offsets (0.61, 0.73), and direct full-matrix SVD via scipy.linalg.svd.
  4. Applies explicit random Mezzadri Haar unitary basis scrambling U rho U^H (Guardrail 3)
     and verifies singular-value invariance (< 1e-11), unrounded complex128 Fourier
     coefficient + phase invariance (< 1e-9), and Haar-scrambled fibre-flow invariance
     at disjoint height Y = 0.72 using disjoint meridian turns x in {0.0015, 0.003}
     (on CTRL-FLOW 1 x 1) and two-sided symmetric turns x = +-0.0015 (on all rank <= 15
     hits plus every distinct strictly level-8 (conj, tau) orbit representative).
  5. Certifies calibration controls (including B2037 CTRL-FLOW and all 5 B2038/B2040 ratios),
     all confirmed L4S hits, all confirmed strictly level-8 hits, and representative null
     level-8 bundles spanning every rank bucket up to rank 60.

Strictly data-free (0 of 19). Zero hardcoded verdict flags (Guardrail 2).
Pure mathematical vocabulary only (Guardrail 9).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
os.environ.setdefault("MKL_NUM_THREADS", "2")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "2")

import json
import math
import tempfile
import time
from collections import deque
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
from scipy.linalg import eigh, schur, svd as sp_svd
from scipy.optimize import minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
PROD_JSON = os.path.join(HERE, "l5_level8_dirac_results.json")
OUT_JSON = os.path.join(HERE, "l5_countercheck_results.json")
_CC_CACHE_DIR = os.environ.get("AGY_L5_CACHE_DIR", os.path.join(tempfile.gettempdir(), "agy_l5_cache"))
os.makedirs(_CC_CACHE_DIR, exist_ok=True)
CC_CKPT = os.path.join(_CC_CACHE_DIR, "l5_cc_checkpoint.jsonl")

SQRT3 = math.sqrt(3.0)
W3 = complex(-0.5, SQRT3 / 2.0)
VOL_M004 = 2.02988321281930725
B2037_CLOSED_FLOW = 3.0 * (math.gamma(1.0 / 3.0) ** 6) / (8.0 * (2.0 ** (2.0 / 3.0)) * (math.pi ** 3) * VOL_M004)
LAM_WORD = "bABaaBAb"


# ==============================================================================
# 1. DISJOINT GROUP + BURNSIDE CLASS-ALGEBRA CHARACTER & SPARSE KRYLOV IRREP ENGINE
# ==============================================================================
def _z8_mul(x, y):
    return ((x[0] * y[0] - x[1] * y[1]) & 7, (x[0] * y[1] + x[1] * y[0] - x[1] * y[1]) & 7)


def _z8_add(x, y):
    return ((x[0] + y[0]) & 7, (x[1] + y[1]) & 7)


def _sl8_mul(A, B):
    return (
        _z8_add(_z8_mul(A[0], B[0]), _z8_mul(A[1], B[2])),
        _z8_add(_z8_mul(A[0], B[1]), _z8_mul(A[1], B[3])),
        _z8_add(_z8_mul(A[2], B[0]), _z8_mul(A[3], B[2])),
        _z8_add(_z8_mul(A[2], B[1]), _z8_mul(A[3], B[3])),
    )


def _sl8_inv(A):
    return (A[3], ((-A[1][0]) & 7, (-A[1][1]) & 7), ((-A[2][0]) & 7, (-A[2][1]) & 7), A[0])


def build_group_and_class_algebra(mul_fn, inv_fn, ident, gen_a, gen_b, seed=2026):
    """
    Build finite group G directly from generators (a, b) via BFS, compute exact
    conjugacy classes and Burnside class-multiplication matrices N_{a,b}^k in O(|G| * #classes),
    and jointly diagonalize {N_c} to recover the exact character table and FS indicators.
    """
    idx_of = {ident: 0}
    elems = [ident]
    words = [""]
    gen_ai, gen_bi = inv_fn(gen_a), inv_fn(gen_b)
    step_gens = [("a", gen_a), ("b", gen_b), ("A", gen_ai), ("B", gen_bi)]
    q = deque([0])
    while q:
        gi = q.popleft()
        g = elems[gi]
        w = words[gi]
        for sym, gen in step_gens:
            h = mul_fn(g, gen)
            if h not in idx_of:
                idx_of[h] = len(elems)
                elems.append(h)
                words.append(w + sym)
                q.append(idx_of[h])
    n = len(elems)
    a_idx, b_idx = idx_of[gen_a], idx_of[gen_b]
    ai_idx, bi_idx = idx_of[gen_ai], idx_of[gen_bi]

    # Left and right multiplication arrays for generators a, b, A, B (sparse group action!)
    left_a = np.empty(n, dtype=np.int32)
    left_b = np.empty(n, dtype=np.int32)
    left_ai = np.empty(n, dtype=np.int32)
    left_bi = np.empty(n, dtype=np.int32)
    right_a = np.empty(n, dtype=np.int32)
    right_b = np.empty(n, dtype=np.int32)
    right_ai = np.empty(n, dtype=np.int32)
    right_bi = np.empty(n, dtype=np.int32)
    inv_arr = np.empty(n, dtype=np.int32)
    sq_arr = np.empty(n, dtype=np.int32)
    for i, g in enumerate(elems):
        inv_arr[i] = idx_of[inv_fn(g)]
        sq_arr[i] = idx_of[mul_fn(g, g)]
        left_a[i] = idx_of[mul_fn(gen_a, g)]
        left_b[i] = idx_of[mul_fn(gen_b, g)]
        left_ai[i] = idx_of[mul_fn(gen_ai, g)]
        left_bi[i] = idx_of[mul_fn(gen_bi, g)]
        right_a[i] = idx_of[mul_fn(g, gen_a)]
        right_b[i] = idx_of[mul_fn(g, gen_b)]
        right_ai[i] = idx_of[mul_fn(g, gen_ai)]
        right_bi[i] = idx_of[mul_fn(g, gen_bi)]

    # Exact conjugacy classes via BFS conjugation by generators a, b, A, B!
    cc_of = np.full(n, -1, dtype=np.int32)
    classes = []
    for start in range(n):
        if cc_of[start] != -1:
            continue
        ci = len(classes)
        members = [start]
        cc_of[start] = ci
        cq = deque([start])
        while cq:
            x = cq.popleft()
            for y in (
                int(right_ai[left_a[x]]),
                int(right_a[left_ai[x]]),
                int(right_bi[left_b[x]]),
                int(right_b[left_bi[x]]),
            ):
                if cc_of[y] == -1:
                    cc_of[y] = ci
                    members.append(y)
                    cq.append(y)
        rep = min(members, key=lambda idx: (len(words[idx]), words[idx]))
        # Compute element order
        cur, ord_g = elems[rep], 1
        while cur != ident:
            cur = mul_fn(cur, elems[rep])
            ord_g += 1
        classes.append({
            "order": ord_g,
            "size": len(members),
            "word": words[rep] or "1",
            "rep": rep,
            "members": np.array(sorted(members), dtype=np.int32),
        })

    # Canonical class ordering by (order, size, len(word), word)
    classes.sort(key=lambda c: (c["order"], c["size"], len(c["word"]), c["word"]))
    nc = len(classes)
    for ci, c in enumerate(classes):
        cc_of[c["members"]] = ci

    # Inverse class map: inv_cc[ca] = class index of C_ca^{-1}
    sizes = np.array([c["size"] for c in classes], dtype=np.float64)
    sqrt_sizes = np.sqrt(sizes)
    inv_cc = np.array([int(cc_of[inv_arr[c["rep"]]]) for c in classes], dtype=np.int32)

    # Exact symmetrized Burnside class-multiplication operators:
    # tilde_N_a[k, b] = sqrt(|C_k|/|C_b|) * N_a[k, b] = sqrt(|C_b|/|C_k|) * #{x in C_a : x * y_b in C_k}.
    # Satisfies tilde_N_a^T == tilde_N_{a^{-1}}, so H_a = tilde_N_a + tilde_N_{a^{-1}} is real symmetric,
    # K_a = i(tilde_N_a - tilde_N_{a^{-1}}) is Hermitian, and their exact common orthonormal eigenvectors are
    # u_r[k] = sqrt(|C_k| / |G|) * chi_r(C_k) (phase-fixed by u_r[0] = d_r / sqrt(|G|) > 0)!
    def build_tilde_N(ca):
        # Compute in O(|C_a| * nc) using only members x in C_a and one rep y_b per class C_b!
        M = np.zeros((nc, nc), dtype=np.float64)
        x_elems = [elems[int(xi)] for xi in classes[ca]["members"]]
        for cb in range(nc):
            y_rep = elems[classes[cb]["rep"]]
            cnt = {}
            for x in x_elems:
                ck = int(cc_of[idx_of[mul_fn(x, y_rep)]])
                cnt[ck] = cnt.get(ck, 0) + 1
            sb = sqrt_sizes[cb]
            for ck, cval in cnt.items():
                M[ck, cb] = (cval * sb) / sqrt_sizes[ck]
        return M

    # Build a generic Hermitian combination of commuting tilde_N_a matrices, adding classes
    # in increasing size order until the spectrum of H is strictly simple (guaranteed since
    # the full class algebra Z(C[G]) has strictly 1D joint eigenspaces!).
    rng = np.random.default_rng(seed)
    cand_classes = sorted(range(1, nc), key=lambda ca: (classes[ca]["size"], ca))
    tilde_Ns = {}
    H = np.zeros((nc, nc), dtype=complex)
    ptr = 0
    evals, evecs = None, None
    while True:
        # Add next batch of class pairs (smallest first; first batch = 32, subsequent = 16)
        batch_target = 32 if not tilde_Ns else 16
        added = 0
        while ptr < len(cand_classes) and added < batch_target:
            ca = cand_classes[ptr]
            ptr += 1
            if ca in tilde_Ns:
                continue
            ica = int(inv_cc[ca])
            tilde_Ns[ca] = build_tilde_N(ca)
            added += 1
            scale = 1.0 / sizes[ca]
            if ica == ca:
                assert np.max(np.abs(tilde_Ns[ca].T - tilde_Ns[ca])) < 1e-11
                H += float(rng.normal()) * scale * tilde_Ns[ca]
            else:
                tilde_Ns[ica] = build_tilde_N(ica)
                added += 1
                assert np.max(np.abs(tilde_Ns[ca].T - tilde_Ns[ica])) < 1e-11
                H += float(rng.normal()) * scale * (tilde_Ns[ca] + tilde_Ns[ica])
                H += float(rng.normal()) * scale * 1j * (tilde_Ns[ca] - tilde_Ns[ica])
        H_sym = 0.5 * (H + H.conj().T)
        evals, evecs = np.linalg.eigh(H_sym)
        min_gap = float(np.min(np.diff(evals))) if nc > 1 else 1.0
        if min_gap > 1e-7:
            break
        assert ptr < len(cand_classes), f"Full class algebra still had near-degenerate gap={min_gap}"

    char_table = np.zeros((nc, nc), dtype=complex)
    dims = np.zeros(nc, dtype=int)
    fs_vals = np.zeros(nc, dtype=int)

    for col in range(nc):
        u = evecs[:, col]
        # Verify u is a joint eigenvector of EVERY chosen tilde_N_a!
        for ca, Ma in tilde_Ns.items():
            Mu = Ma @ u
            lam = np.vdot(u, Mu)
            assert np.linalg.norm(Mu - lam * u) < 1e-9
        # Fix column phase so u[0] > 0: u[0] = d_r / sqrt(|G|)
        assert abs(u[0]) > 1e-6
        u = u * (np.conj(u[0]) / abs(u[0]))
        d_float = float(u[0].real) * math.sqrt(n)
        d_int = int(round(d_float))
        assert abs(d_float - d_int) < 1e-7
        chi = u * math.sqrt(n) / sqrt_sizes
        assert abs(chi[0] - d_int) < 1e-7
        # Verify central-character eigenvalue matches omega_r(S_{a^{-1}}) = (|C_a|/d) * conj(chi(C_a))
        for ca, Ma in tilde_Ns.items():
            lam = np.vdot(u, Ma @ u)
            expected_lam = (sizes[ca] / d_int) * np.conj(chi[ca])
            assert abs(lam - expected_lam) < 1e-7
        dims[col] = d_int
        char_table[col] = chi
        # Compute exact FS indicator directly from character on g^2 (Guardrail 2!)
        chi_g = chi[cc_of]
        fs_c = np.sum(chi_g[sq_arr]) / n
        fs_i = int(round(float(fs_c.real)))
        assert abs(fs_c - fs_i) < 1e-7
        fs_vals[col] = fs_i

    assert int(np.sum(dims * dims)) == n, f"Burnside sum d^2 != {n}"
    # Exact character row orthogonality matrix
    G_orth = (char_table * sizes[None, :]) @ char_table.conj().T / n
    orth_err = float(np.max(np.abs(G_orth - np.eye(nc))))
    assert orth_err < 1e-10, f"Character orthogonality failed: {orth_err}"

    return {
        "n": n,
        "elems": elems,
        "idx_of": idx_of,
        "words": words,
        "mul_fn": mul_fn,
        "inv_fn": inv_fn,
        "a_idx": a_idx,
        "b_idx": b_idx,
        "left_a": left_a,
        "left_b": left_b,
        "left_ai": left_ai,
        "left_bi": left_bi,
        "right_a": right_a,
        "right_b": right_b,
        "right_ai": right_ai,
        "right_bi": right_bi,
        "inv_arr": inv_arr,
        "cc_of": cc_of,
        "classes": classes,
        "dims": dims,
        "fs_vals": fs_vals,
        "char_table": char_table,
        "orth_err": orth_err,
    }


def extract_unitary_irrep_sparse_krylov(G, r_idx, seed=1337):
    """
    Construct an exact d x d unitary matrix representation for character row r_idx
    purely via sparse left-Krylov central-idempotent projection + right-regular splitting
    on C[G] (never constructs an |G| x |G| dense matrix!).
    """
    n = G["n"]
    d = int(G["dims"][r_idx])
    chi = G["char_table"][r_idx]
    cc_of = G["cc_of"]
    chi_g = chi[cc_of]
    inv_arr = G["inv_arr"]
    mul_fn = G["mul_fn"]
    idx_of = G["idx_of"]
    elems = G["elems"]

    # Left regular action L_g on vector v: (L_g v)[h] = v[g^{-1} h]
    # Note: left_ai[h] = a^{-1} * h, so (L_a v) = v[left_ai] !
    la_perm = G["left_ai"]
    lb_perm = G["left_bi"]
    lai_perm = G["left_a"]
    lbi_perm = G["left_b"]

    rng = np.random.default_rng(seed + 1009 * r_idx)

    # Seed vector w0 = P_chi(v_sparse) where v_sparse has 5 random entries:
    # (P_chi e_s)[h] = (d/n) * conj(chi(h * s^{-1}))
    # Build orthonormal basis Q_iso of the d^2-dimensional isotypic subspace P_chi C[G]
    # using BLAS-3 block Krylov + QR (15x faster than vector-by-vector MGS for d=20, iso_dim=400!)
    iso_dim = d * d
    Q_iso = np.empty((n, iso_dim), dtype=complex)
    n_bas = 0

    def add_block(V_cand):
        nonlocal n_bas
        if V_cand.shape[1] == 0 or n_bas >= iso_dim:
            return 0
        V = V_cand.copy()
        if n_bas > 0:
            Qb = Q_iso[:, :n_bas]
            V -= Qb @ (Qb.conj().T @ V)
            V -= Qb @ (Qb.conj().T @ V)
        # Drop near-zero columns before reduced QR
        norms = np.linalg.norm(V, axis=0)
        keep = norms > 1e-7
        if not np.any(keep):
            return 0
        V = V[:, keep]
        # SVD column-space extraction: strictly avoids roundoff amplification on rank-deficient blocks!
        U_b, s_b, _ = np.linalg.svd(V, full_matrices=False)
        keep_s = s_b > max(1e-5, 1e-6 * float(s_b[0]))
        Q_new = U_b[:, keep_s]
        take = min(Q_new.shape[1], iso_dim - n_bas)
        if take <= 0:
            return 0
        Q_take = Q_new[:, :take]
        if n_bas > 0:
            Qb = Q_iso[:, :n_bas]
            Q_take -= Qb @ (Qb.conj().T @ Q_take)
            U_t, s_t, _ = np.linalg.svd(Q_take, full_matrices=False)
            Q_take = U_t[:, s_t > 0.5]
            take = Q_take.shape[1]
            if take == 0:
                return 0
        Q_iso[:, n_bas : n_bas + take] = Q_take
        n_bas += take
        return take

    attempt = 0
    while n_bas < iso_dim:
        attempt += 1
        assert attempt <= 40, f"Failed to span isotypic subspace dim={iso_dim} (got {n_bas})"
        # Seed a small batch of projected vectors P_chi(e_s) at once
        batch_s = min(4, iso_dim - n_bas)
        seeds = []
        for _ in range(batch_s):
            s_idx = int(rng.integers(0, n))
            s_inv = elems[int(inv_arr[s_idx])]
            hs_inv_cc = np.fromiter((cc_of[idx_of[mul_fn(h, s_inv)]] for h in elems), dtype=np.int32, count=n)
            seeds.append(np.conj(chi[hs_inv_cc]))
        start_ptr = n_bas
        added = add_block(np.column_stack(seeds))
        if added == 0:
            continue
        # Block-Krylov expansion under finite-group generators (L_a, L_b)
        cur_lo, cur_hi = start_ptr, n_bas
        while cur_lo < cur_hi and n_bas < iso_dim:
            chunk = Q_iso[:, cur_lo : min(cur_hi, cur_lo + 32)]
            cur_lo += chunk.shape[1]
            cands = np.hstack([chunk[la_perm, :], chunk[lb_perm, :]])
            add_block(cands)
            cur_hi = n_bas

    assert np.max(np.abs(Q_iso.conj().T @ Q_iso - np.eye(iso_dim))) < 1e-10

    if d == 1:
        Q = Q_iso
    else:
        # Split V_chi (x) W_chi into d irreducible copies using a generic Hermitian element
        # in the RIGHT regular algebra (commutes with all left translations L_g!).
        # (R_s v)[h] = v[h * s]
        H_sub = np.zeros((iso_dim, iso_dim), dtype=complex)
        for _ in range(8):
            s_idx = int(rng.integers(1, n))
            s_el = elems[s_idx]
            rs_perm = np.fromiter((idx_of[mul_fn(h, s_el)] for h in elems), dtype=np.int32, count=n)
            coeff = complex(rng.normal(), rng.normal())
            R_mat = Q_iso.conj().T @ Q_iso[rs_perm, :]
            H_sub += coeff * R_mat + np.conj(coeff) * R_mat.conj().T
        H_sub = 0.5 * (H_sub + H_sub.conj().T)
        ev_r, U_r = np.linalg.eigh(H_sub)
        assert abs(ev_r[d - 1] - ev_r[0]) < 1e-7 and abs(ev_r[d] - ev_r[0]) > 1e-4, (
            f"Right-regular splitting degeneracy mismatch for d={d}: ev[:d+1]={ev_r[:d+1]}"
        )
        Q = Q_iso @ U_r[:, :d]  # (n, d)

    Ra = Q.conj().T @ Q[la_perm, :]
    Rb = Q.conj().T @ Q[lb_perm, :]
    assert np.max(np.abs(Ra @ Ra.conj().T - np.eye(d))) < 1e-11
    assert np.max(np.abs(Rb @ Rb.conj().T - np.eye(d))) < 1e-11
    # Verify figure-eight relation a*w == w*b
    Ra_i, Rb_i = Ra.conj().T, Rb.conj().T
    Rw = Rb @ Ra_i @ Rb_i @ Ra
    assert np.max(np.abs(Ra @ Rw - Rw @ Rb)) < 1e-10

    # Verify trace matches chi on EVERY SINGLE conjugacy class!
    R_map = {"a": Ra, "b": Rb, "A": Ra_i, "B": Rb_i}
    max_tr_err = 0.0
    for ci, c in enumerate(G["classes"]):
        M = np.eye(d, dtype=complex)
        if c["word"] != "1":
            for ch in c["word"]:
                M = M @ R_map[ch]
        max_tr_err = max(max_tr_err, abs(np.trace(M) - chi[ci]))
    assert max_tr_err < 1e-7, f"Trace mismatch across classes: {max_tr_err}"
    return {"dim": d, "FS": int(G["fs_vals"][r_idx]), "a": Ra, "b": Rb, "char_row": chi, "max_tr_err": max_tr_err}


def build_disjoint_sl8_and_2t():
    """Construct full G_SL8 (order 20,480) and 2T = SL(2, F_3) (order 24) via Burnside class algebra."""
    I8 = ((1, 0), (0, 0), (0, 0), (1, 0))
    a8 = ((1, 0), (1, 0), (0, 0), (1, 0))
    b8 = ((1, 0), (0, 0), (0, 7), (1, 0))
    G_sl8 = build_group_and_class_algebra(_sl8_mul, _sl8_inv, I8, a8, b8, seed=20261223)
    assert G_sl8["n"] == 20480 and len(G_sl8["classes"]) == 164

    def f3_mul(A, B):
        return (
            (A[0] * B[0] + A[1] * B[2]) % 3,
            (A[0] * B[1] + A[1] * B[3]) % 3,
            (A[2] * B[0] + A[3] * B[2]) % 3,
            (A[2] * B[1] + A[3] * B[3]) % 3,
        )
    def f3_inv(A):
        return (A[3] % 3, (-A[1]) % 3, (-A[2]) % 3, A[0] % 3)

    I3 = (1, 0, 0, 1)
    a3 = (1, 1, 0, 1)
    b3 = (1, 0, 2, 1)
    G_2t = build_group_and_class_algebra(f3_mul, f3_inv, I3, a3, b3, seed=909)
    assert G_2t["n"] == 24 and len(G_2t["classes"]) == 7

    # Extract all 7 2T irreps and label uniquely by (dim, tr(a))
    a3_cc = int(G_2t["cc_of"][G_2t["a_idx"]])
    targets_2t = {
        "1":   (1, 1.0 + 0j),
        "1'":  (1, W3),
        "1''": (1, W3 ** 2),
        "2":   (2, -1.0 + 0j),
        "2'":  (2, -W3),
        "2''": (2, -(W3 ** 2)),
        "3":   (3, 0.0 + 0j),
    }
    irreps_2t = {}
    for name, (td, ttr) in targets_2t.items():
        hits = [r for r in range(7) if int(G_2t["dims"][r]) == td and abs(G_2t["char_table"][r, a3_cc] - ttr) < 1e-6]
        assert len(hits) == 1
        irreps_2t[name] = extract_unitary_irrep_sparse_krylov(G_2t, hits[0], seed=500 + hits[0])
    return G_sl8, G_2t, irreps_2t


def deserialize_complex_matrix(M_list):
    return np.array([[complex(z[0], z[1]) for z in row] for row in M_list], dtype=complex)


def match_producer_irrep_in_disjoint_sl8(G_sl8, Ra_prod, Rb_prod):
    """
    Match a producer SL(8) irrep (Ra_prod, Rb_prod) uniquely to ONE row of our
    disjoint Burnside class-algebra character table across ALL 164 conjugacy classes!
    """
    d = len(Ra_prod)
    R_map = {"a": Ra_prod, "b": Rb_prod, "A": Ra_prod.conj().T, "B": Rb_prod.conj().T}
    prod_char = np.empty(len(G_sl8["classes"]), dtype=complex)
    for ci, c in enumerate(G_sl8["classes"]):
        M = np.eye(d, dtype=complex)
        if c["word"] != "1":
            for ch in c["word"]:
                M = M @ R_map[ch]
        prod_char[ci] = np.trace(M)
    diffs = np.max(np.abs(G_sl8["char_table"] - prod_char[None, :]), axis=1)
    matches = [int(i) for i in range(len(diffs)) if diffs[i] < 1e-5]
    assert len(matches) == 1, f"Expected unique character match in G_SL8, got {matches} (min diff={np.min(diffs)})"
    return matches[0], float(diffs[matches[0]])


def random_haar_unitary(d, rng):
    """Exact Mezzadri (2007) Haar-distributed unitary matrix in U(d)."""
    Z = (rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))) / math.sqrt(2.0)
    Q, R = np.linalg.qr(Z)
    diag = np.diag(R)
    phases = diag / np.abs(diag)
    U = Q * phases[None, :]
    assert np.max(np.abs(U @ U.conj().T - np.eye(d))) < 1e-12
    return U


# ==============================================================================
# 2. DISJOINT H^3 GEOMETRY, FORD REDUCTION, & DIRECT FULL-MATRIX SVD SOLVER
# ==============================================================================
def _z_add(x, y): return (x[0] + y[0], x[1] + y[1])
def _z_neg(x): return (-x[0], -x[1])
def _z_mul(x, y): return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])
def _z_mm(A, B):
    return (
        _z_add(_z_mul(A[0], B[0]), _z_mul(A[1], B[2])),
        _z_add(_z_mul(A[0], B[1]), _z_mul(A[1], B[3])),
        _z_add(_z_mul(A[2], B[0]), _z_mul(A[3], B[2])),
        _z_add(_z_mul(A[2], B[1]), _z_mul(A[3], B[3])),
    )
def _z_inv(A): return (A[3], _z_neg(A[1]), _z_neg(A[2]), A[0])
def _z_np(A):
    return np.array(
        [[A[0][0] + A[0][1] * W3, A[1][0] + A[1][1] * W3],
         [A[2][0] + A[2][1] * W3, A[3][0] + A[3][1] * W3]],
        dtype=complex,
    )

_ZI = ((1, 0), (0, 0), (0, 0), (1, 0))
_ZA = ((1, 0), (1, 0), (0, 0), (1, 0))
_ZB = ((1, 0), (0, 0), (0, -1), (1, 0))
_ZAi, _ZBi = _z_inv(_ZA), _z_inv(_ZB)
GEO_GENS = {"a": _z_np(_ZA), "b": _z_np(_ZB), "A": _z_np(_ZAi), "B": _z_np(_ZBi)}


def _build_ford_sphere_moves(max_len=6):
    S = {_ZI: ""}
    frontier = [_ZI]
    for _ in range(max_len):
        nxt = []
        for g in frontier:
            for gen, sym in ((_ZA, "a"), (_ZAi, "A"), (_ZB, "b"), (_ZBi, "B")):
                h = _z_mm(g, gen)
                if h not in S:
                    S[h] = S[g] + sym
                    nxt.append(h)
        frontier = nxt
    rows = {}
    for g, wd in S.items():
        if g[2] != (0, 0):
            rows.setdefault((g[2], g[3]), (g, wd))
    return np.array([_z_np(g) for g, _ in rows.values()], dtype=complex), [w for _, w in rows.values()]


FORD_M, FORD_W = _build_ford_sphere_moves(max_len=6)


def act_h3(M, z, t):
    q = M[1, 0] * z + M[1, 1]
    den = abs(q) ** 2 + (abs(M[1, 0]) * t) ** 2
    return ((M[0, 0] * z + M[0, 1]) * np.conj(q) + M[0, 0] * np.conj(M[1, 0]) * t * t) / den, t / den


def su2_frame(M, z, t):
    q = M[1, 0] * z + M[1, 1]
    c = M[1, 0]
    nrm = math.sqrt(abs(q) ** 2 + (abs(c) * t) ** 2)
    return np.array([[q, -c * t], [np.conj(c) * t, np.conj(q)]], dtype=complex) / nrm


def build_disjoint_grid(Y, nx, ny, off_x=0.61, off_y=0.73):
    """Disjoint collocation grid using offsets (0.61, 0.73) and heights Y in {0.72, 0.76}."""
    z_grid = (
        ((np.arange(nx) + off_x) / nx)[:, None]
        + 1j * ((np.arange(ny) + off_y) / ny * 2.0 * SQRT3)[None, :]
    ).ravel()
    zs = np.empty(len(z_grid), dtype=complex)
    ts = np.empty(len(z_grid), dtype=float)
    Us = np.empty((len(z_grid), 2, 2), dtype=complex)
    ops_list = []
    for idx_p, p0 in enumerate(z_grid):
        zz, tt = complex(p0), float(Y)
        Q = np.eye(2, dtype=complex)
        ops = []
        while True:
            D = np.abs(FORD_M[:, 1, 0] * zz + FORD_M[:, 1, 1]) ** 2 + (np.abs(FORD_M[:, 1, 0]) * tt) ** 2
            i = int(np.argmin(D))
            if D[i] > 1.0 - 1e-10:
                na = int(round(zz.real))
                nb = int(round(zz.imag / (2.0 * SQRT3)))
                if na == 0 and nb == 0:
                    break
                zz -= na + 2j * SQRT3 * nb
                if nb % 2 != 0:
                    Q = -Q
                ops.append(("s", na, nb))
                continue
            Q = su2_frame(FORD_M[i], zz, tt) @ Q
            zz, tt = act_h3(FORD_M[i], zz, tt)
            ops.append(("m", i))
        zs[idx_p], ts[idx_p], Us[idx_p] = zz, tt, Q
        ops_list.append(ops)
    return {"Y": float(Y), "nx": int(nx), "ny": int(ny), "z": z_grid, "zs": zs, "ts": ts, "Us": Us, "ops": ops_list}


def word_mat(word, R):
    d = len(R["a"])
    M = np.eye(d, dtype=complex)
    for ch in word:
        M = M @ R[ch]
    return M


def joint_unitary_diag(Ra, Rlam):
    d = len(Ra)
    assert np.max(np.abs(Ra @ Rlam - Rlam @ Ra)) < 1e-10
    T_l, U_l = schur(Rlam, output="complex")
    ev_l = np.diag(T_l)
    visited = [False] * d
    cols = []
    for i in range(d):
        if visited[i]:
            continue
        cl = [j for j in range(d) if (not visited[j]) and abs(ev_l[j] - ev_l[i]) < 1e-3]
        for j in cl:
            visited[j] = True
        B = U_l[:, cl]
        _, U_s = schur(B.conj().T @ Ra @ B, output="complex")
        cols.append(B @ U_s)
    V = np.hstack(cols)
    assert np.max(np.abs(V.conj().T @ V - np.eye(d))) < 1e-11
    ea = np.diag(V.conj().T @ Ra @ V)
    el = np.diag(V.conj().T @ Rlam @ V)

    def c_ang(z):
        a = float(np.angle(z)) / (2.0 * math.pi)
        return round(a + (1.0 if a < -0.5 + 1e-9 else 0.0), 6)

    order = sorted(range(d), key=lambda j: (c_ang(ea[j]), c_ang(el[j]), j))
    return V[:, order], ea[order], el[order]


def solve_direct_svd(Ra, Rb, grid, cut, q=6, return_vectors=0):
    """Disjoint direct full-matrix SVD solver via scipy.linalg.svd(X) (no Gram, no R-only QR)."""
    R_full = {"a": Ra, "b": Rb, "A": Ra.conj().T, "B": Rb.conj().T}
    d = len(Ra)
    Rlam = word_mat(LAM_WORD, R_full)
    Rlam_inv = Rlam.conj().T
    V, ea, el = joint_unitary_diag(Ra, Rlam)
    tm = np.angle(ea) / (2.0 * math.pi)
    tl = np.angle(el) / (2.0 * math.pi)

    Y = grid["Y"]
    K = cut / Y
    mx = int(K / (2.0 * math.pi)) + 2
    my = int(K * SQRT3 / math.pi) + 2
    ks = []
    for j in range(d):
        arr = [
            complex(2.0 * math.pi * (m + tm[j]), (math.pi / SQRT3) * (n + 0.5 + tl[j]))
            for m in range(-mx, mx + 1)
            for n in range(-my, my + 1)
            if 1e-9 < abs(complex(2.0 * math.pi * (m + tm[j]), (math.pi / SQRT3) * (n + 0.5 + tl[j]))) < K
        ]
        ks.append(np.array(arr, dtype=complex))

    npts = len(grid["z"])
    m_cache = {}
    Es = np.empty((npts, d, d), dtype=complex)
    Ai = R_full["A"]
    for idx_p, ops in enumerate(grid["ops"]):
        E = np.eye(d, dtype=complex)
        for op in ops:
            if op[0] == "m":
                mi = op[1]
                if mi not in m_cache:
                    m_cache[mi] = word_mat(FORD_W[mi], R_full)
                E = m_cache[mi] @ E
            else:
                _, na, nb = op
                if na != 0:
                    E = np.linalg.matrix_power(Ai, na) @ E
                if nb != 0:
                    E = np.linalg.matrix_power(Rlam_inv, nb) @ E
        Es[idx_p] = E
    Es_V = np.einsum("ab,nbc,cd->nad", V.conj().T, Es, V, optimize=True)

    t_Y = np.full(npts, Y, dtype=float)
    zs, ts, Us = grid["zs"], grid["ts"], grid["Us"]

    X_blocks = []
    R_invs = []
    for j in range(d):
        kj = ks[j]
        nj = len(kj)
        ak = np.abs(kj)
        dir1 = (-1j * kj / ak)[None, :]
        ampA = (t_Y[:, None] / np.sqrt(ak)[None, :]) * np.exp(1j * np.real(np.outer(grid["z"], np.conj(kj))))
        M_A = np.stack([ampA, ampA * dir1], axis=1)
        ampB = (ts[:, None] / np.sqrt(ak)[None, :]) * np.exp(1j * np.real(np.outer(zs, np.conj(kj))) - np.outer(ts - Y, ak))
        M_B = np.stack([ampB, ampB * dir1], axis=1)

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
    if return_vectors <= 0:
        svs = sp_svd(X, compute_uv=False)[::-1]
        return [float(x) for x in svs[:q]], {"V": V, "ea": ea, "el": el, "ks": ks, "R_invs": R_invs, "shape": list(X.shape)}, None

    _, svs_desc, vh = sp_svd(X, full_matrices=False)
    svs = svs_desc[::-1]
    waves = []
    for w_i in range(return_vectors):
        u_pre = vh[-(w_i + 1)].conj()
        c_blocks = []
        off = 0
        for j in range(d):
            nj = len(ks[j])
            x_j = R_invs[j] @ u_pre[off : off + nj]
            c_blocks.append(x_j * np.exp(np.abs(ks[j]) * Y))
            off += nj
        waves.append(c_blocks)
    return [float(x) for x in svs[:q]], {"V": V, "ea": ea, "el": el, "ks": ks, "R_invs": R_invs, "shape": list(X.shape)}, waves


# ==============================================================================
# 3. DISJOINT FIBRE-FLOW ENGINE (DIFFERENT QUADRATURE STEP + DISJOINT ANGLES x)
# ==============================================================================
# Disjoint Bessel quadrature grid: [0, 9.5] with step h = 0.05 (vs producer's [0, 9.0], h = 0.06)
BES_U = np.arange(0.0, 9.5, 0.05)
BES_W = np.full(len(BES_U), 0.05)
BES_W[0] = 0.025
BES_CM1 = np.cosh(BES_U) - 1.0


class DisjointFlowEval:
    def __init__(self, Ra, Rb, grid, cut):
        R_full = {"a": Ra, "b": Rb, "A": Ra.conj().T, "B": Rb.conj().T}
        self.d = len(Ra)
        Rlam = word_mat(LAM_WORD, R_full)
        Rlam_inv = Rlam.conj().T
        V, ea, el = joint_unitary_diag(Ra, Rlam)
        tm = np.angle(ea) / (2.0 * math.pi)
        tl = np.angle(el) / (2.0 * math.pi)
        Y = grid["Y"]
        K = cut / Y
        mx, my = int(K / (2.0 * math.pi)) + 2, int(K * SQRT3 / math.pi) + 2
        self.ks = [
            np.array([
                complex(2.0 * math.pi * (m + tm[j]), (math.pi / SQRT3) * (n + 0.5 + tl[j]))
                for m in range(-mx, mx + 1)
                for n in range(-my, my + 1)
                if 1e-9 < abs(complex(2.0 * math.pi * (m + tm[j]), (math.pi / SQRT3) * (n + 0.5 + tl[j]))) < K
            ], dtype=complex)
            for j in range(self.d)
        ]
        self.npts = len(grid["z"])
        m_cache = {}
        Es = np.empty((self.npts, self.d, self.d), dtype=complex)
        Ai = R_full["A"]
        for idx_p, ops in enumerate(grid["ops"]):
            E = np.eye(self.d, dtype=complex)
            for op in ops:
                if op[0] == "m":
                    mi = op[1]
                    if mi not in m_cache:
                        m_cache[mi] = word_mat(FORD_W[mi], R_full)
                    E = m_cache[mi] @ E
                else:
                    _, na, nb = op
                    if na != 0:
                        E = np.linalg.matrix_power(Ai, na) @ E
                    if nb != 0:
                        E = np.linalg.matrix_power(Rlam_inv, nb) @ E
            Es[idx_p] = E
        self.Es_V = np.einsum("ab,nbc,cd->nad", V.conj().T, Es, V, optimize=True)
        self.Us = grid["Us"]
        ts = grid["ts"]
        self.blocks = []
        for j in range(self.d):
            kj = self.ks[j]
            ak = np.abs(kj)
            nj = len(kj)
            dir1 = (-1j * kj / ak)[None, :]
            bA = (Y ** 1.5) * np.exp(1j * np.real(np.outer(grid["z"], np.conj(kj))))
            bB = (ts[:, None] ** 1.5) * np.exp(1j * np.real(np.outer(grid["zs"], np.conj(kj))) - np.outer(ts - Y, ak))
            WA = np.exp(-np.outer(Y * ak, BES_CM1)) * BES_W[None, :]
            WB = np.exp(-np.outer(np.outer(ts, ak).ravel(), BES_CM1)) * BES_W[None, :]
            self.blocks.append((nj, dir1, bA, bB, WA, WB))

    def svs(self, lam_val, q=4, fast_gram=False):
        cm = np.cosh((0.5 - 1j * lam_val) * BES_U)
        cr, ci = np.ascontiguousarray(cm.real), np.ascontiguousarray(cm.imag)
        X_blocks = []
        for j, (nj, dir1, bA, bB, WA, WB) in enumerate(self.blocks):
            bmA = (WA @ cr) + 1j * (WA @ ci)
            bpA = np.conj(bmA)
            M_A = np.stack([bA * bmA[None, :], bA * bpA[None, :] * dir1], axis=1)
            bmB = ((WB @ cr) + 1j * (WB @ ci)).reshape(self.npts, nj)
            bpB = np.conj(bmB)
            M_B = np.stack([bB * bmB, bB * bpB * dir1], axis=1)
            _, R_j = np.linalg.qr(M_A.reshape(2 * self.npts, nj), mode="reduced")
            R_j_inv = np.linalg.inv(R_j)
            M_A_p = np.einsum("nsm,mk->nsk", M_A, R_j_inv, optimize=True)
            M_B_p = np.einsum("nsm,mk->nsk", M_B, R_j_inv, optimize=True)
            UM_A = np.einsum("nst,ntk->nsk", self.Us, M_A_p, optimize=True)
            diff_j = -np.einsum("ne,nsk->nsek", self.Es_V[:, :, j], UM_A, optimize=True)
            diff_j[:, :, j, :] += M_B_p
            X_blocks.append(diff_j.reshape(2 * self.d * self.npts, nj))
        X = np.hstack(X_blocks)
        if fast_gram:
            G = X.conj().T @ X
            ev = eigh(G, eigvals_only=True, subset_by_index=[0, min(q - 1, G.shape[0] - 1)], check_finite=False)
            return [float(math.sqrt(max(float(v), 0.0))) for v in ev]
        svs = sp_svd(X, compute_uv=False)[::-1]
        return [float(x) for x in svs[:q]]


def compute_disjoint_flows(Ra, Rb, m_expected, grid, cut, x1=0.0015, x2=0.003):
    """Disjoint Richardson flow at x1=0.0015, x2=0.003 turns using direct full-matrix scipy.linalg.svd (for odd-symmetric m=2 control)."""
    ph1, ph2 = np.exp(2j * math.pi * x1), np.exp(2j * math.pi * x2)
    ev1 = DisjointFlowEval(ph1 * Ra, ph1 * Rb, grid, cut)
    ev2 = DisjointFlowEval(ph2 * Ra, ph2 * Rb, grid, cut)
    th1, th2 = 2.0 * math.pi * x1, 2.0 * math.pi * x2
    q_need = max(m_expected + 2, 4)

    refined = []
    for half_mult, n_grid in ((4.0, 25), (0.5, 25), (10.0, 51)):
        lams = np.linspace(-half_mult * th1, +half_mult * th1, n_grid)
        vals = [ev1.svs(float(lv), q=2, fast_gram=True)[0] for lv in lams]
        cands = []
        for i in range(len(lams)):
            l_ok = (i == 0) or (vals[i] <= vals[i - 1])
            r_ok = (i == len(lams) - 1) or (vals[i] <= vals[i + 1])
            if l_ok and r_ok and vals[i] < 0.12:
                lo, hi = lams[max(0, i - 1)], lams[min(len(lams) - 1, i + 1)]
                if hi > lo:
                    cands.append((lo, hi))
        for lo, hi in cands:
            res = minimize_scalar(lambda l_: ev1.svs(float(l_), q=2, fast_gram=False)[0], bounds=(lo, hi), method="bounded", options={"xatol": 1e-8})
            l_star = float(res.x)
            sv_s = ev1.svs(l_star, q=q_need, fast_gram=False)
            if sv_s[0] < 5e-3:
                if any(abs(l_star - prev[0]) < 1e-4 for prev in refined):
                    continue
                deg_tol = min(5e-3, max(15.0 * sv_s[0], 1e-4))
                deg = int(sum(1 for s in sv_s[:m_expected + 1] if s < deg_tol))
                refined.append((l_star, sv_s[0], deg))
        if sum(x[2] for x in refined) >= m_expected:
            break

    flows = []
    for l1, sv1, deg1 in sorted(refined, key=lambda t: t[0]):
        g2 = 2.0 * l1
        sp2 = max(0.35 * abs(g2), 0.25 * th2)
        res2 = minimize_scalar(lambda l_: ev2.svs(float(l_), q=2, fast_gram=False)[0], bounds=(g2 - sp2, g2 + sp2), method="bounded", options={"xatol": 1e-8})
        l2 = float(res2.x)
        r1, r2 = l1 / th1, l2 / th2
        f_rich = (4.0 * r1 - r2) / 3.0
        for _ in range(deg1):
            flows.append(float(f_rich))
    flows.sort()
    return flows


def _find_single_root_blind(ev, th0, use_fast_opt):
    """Blindly locate the unique near-zero eigenvalue lambda(x) on [-1.5*th0, +1.5*th0] (widening to +-4, +-10 if needed), certified by direct sp_svd."""
    for half_mult, n_grid in ((1.5, 9), (4.0, 21), (0.5, 21), (10.0, 41)):
        lams = np.linspace(-half_mult * th0, +half_mult * th0, n_grid)
        vals = [ev.svs(float(lv), q=2, fast_gram=True)[0] for lv in lams]
        best_i = int(np.argmin(vals))
        if vals[best_i] < 0.12:
            lo = lams[max(0, best_i - 1)]
            hi = lams[min(len(lams) - 1, best_i + 1)]
            res = minimize_scalar(
                lambda l_: ev.svs(float(l_), q=2, fast_gram=use_fast_opt)[0],
                bounds=(lo, hi),
                method="bounded",
                options={"xatol": 1e-7},
            )
            l_star = float(res.x)
            sv_cert = ev.svs(l_star, q=2, fast_gram=False)
            if sv_cert[0] < 5e-3:
                return l_star, sv_cert[0]
    raise RuntimeError("Failed to locate near-zero eigenvalue branch blindly!")


def compute_disjoint_symmetric_flow(Ra, Rb, grid, cut, x0=0.0015):
    """
    Disjoint two-sided symmetric meridian-turn derivative at +-x0 (x0 = 0.0015 turns):
      f_sym = (lam(+x0) - lam(-x0)) / (4*pi*x0)     (cancels quadratic c*(2*pi*x)^2 identically!)
      c_sym = (lam(+x0) + lam(-x0)) / (2*(2*pi*x0)^2)
    """
    th0 = 2.0 * math.pi * x0
    ph_p, ph_m = np.exp(+1j * th0), np.exp(-1j * th0)
    ev_p = DisjointFlowEval(ph_p * Ra, ph_p * Rb, grid, cut)
    ev_m = DisjointFlowEval(ph_m * Ra, ph_m * Rb, grid, cut)
    n_cols = sum(b[0] for b in ev_p.blocks)
    use_fast_opt = bool(n_cols > 500)
    lp, svp = _find_single_root_blind(ev_p, th0, use_fast_opt)
    lm, svm = _find_single_root_blind(ev_m, th0, use_fast_opt)
    f_sym = (lp - lm) / (2.0 * th0)
    c_sym = (lp + lm) / (2.0 * th0 * th0)
    return float(f_sym), float(c_sym), float(max(svp, svm))


# ==============================================================================
# 4. UNROUNDED COMPLEX128 HAAR-INVARIANT FOURIER COMPARISON & AUTOMORPHY/PDE
# ==============================================================================
def extract_unrounded_unique_coeffs(ks, c_blocks, ea, el, k_low_ref=6.0):
    """
    Extract UNROUNDED complex128 Haar-invariant Fourier ratios on every unique 1D
    (ea_j, el_j) eigencomponent!
    Each distinct 1D eigenspace j is canonically defined up to its own phase e^{i*theta_j};
    therefore:
      - WITHIN each component j, c_j(k) / c_j(k_lead_j) (complex, phase included!) is strictly Haar-invariant!
      - ACROSS components j, the magnitude ratio |c_j(k_lead_j)| / |c_lead_global| is strictly Haar-invariant!
    """
    pi3 = math.pi / 3.0
    d = len(ea)
    unique_js = []
    for j in range(d):
        mult = sum(1 for m in range(d) if abs(ea[m] - ea[j]) < 1e-4 and abs(el[m] - el[j]) < 1e-4)
        if mult == 1:
            unique_js.append(j)

    low_vals = [abs(cv) for kj, cj in zip(ks, c_blocks) for kv, cv in zip(kj, cj) if abs(kv) <= k_low_ref]
    m_low = max(low_vals) if low_vals else max(float(np.max(np.abs(cb))) for cb in c_blocks if len(cb) > 0)

    def canon_pi(z):
        a = float(np.angle(z)) / math.pi
        if a < -1.0 + 1e-5:
            a += 2.0
        return round(a, 5)

    out = {}
    lead_mags = {}
    for j in unique_js:
        ea_k = canon_pi(ea[j])
        el_k = canon_pi(el[j])
        max_j = max((abs(cv) for kv, cv in zip(ks[j], c_blocks[j]) if abs(kv) <= k_low_ref), default=0.0)
        if max_j <= 1e-3 * m_low:
            continue
        # Sort by Cartesian (|k|, Re k, Im k) — immune to +-pi branch-cut wraps!
        cands_j = []
        for kv, cv in zip(ks[j], c_blocks[j]):
            if abs(kv) <= k_low_ref and abs(cv) > 0.2 * max_j:
                ksc = kv / pi3
                cands_j.append((round(float(abs(ksc)), 5), round(float(ksc.real), 5), round(float(ksc.imag), 5), complex(cv)))
        cands_j.sort(key=lambda r: (r[0], r[1], r[2]))
        if not cands_j:
            continue
        c_lead_j = cands_j[0][3]
        abs_lead_j = abs(c_lead_j)
        lead_mags[(ea_k, el_k)] = abs_lead_j
        for kv, cv in zip(ks[j], c_blocks[j]):
            if abs(cv) / abs_lead_j > 1e-4 and abs(kv / pi3) < 12.0:
                ksc = kv / pi3
                key = ("phase", ea_k, el_k, round(float(ksc.real), 4), round(float(ksc.imag), 4))
                out[key] = complex(cv / c_lead_j)

    if lead_mags:
        first_k = sorted(lead_mags.keys())[0]
        ref_mag = lead_mags[first_k]
        for comp_k, mag in lead_mags.items():
            out[("mag_ratio", comp_k[0], comp_k[1], 0.0, 0.0)] = complex(mag / ref_mag, 0.0)
    return out


def eval_wave_disjoint(z, t, V, ks, c_blocks):
    d = len(ks)
    out_V = np.zeros((2, d), dtype=complex)
    for j in range(d):
        kj, cj = ks[j], c_blocks[j]
        ak = np.abs(kj)
        e = cj * (t / np.sqrt(ak)) * np.exp(1j * np.real(z * np.conj(kj)) - ak * t)
        out_V[0, j] = np.sum(e)
        out_V[1, j] = np.sum(e * (-1j * kj / ak))
    return out_V @ V.T


def check_auto_pde_disjoint(Ra, Rb, V, ks, c_blocks):
    gens = [("a", GEO_GENS["a"], Ra), ("A", GEO_GENS["A"], Ra.conj().T),
            ("b", GEO_GENS["b"], Rb), ("B", GEO_GENS["B"], Rb.conj().T)]
    pts = [(complex(0.11, -0.14), 0.90), (complex(-0.12, 0.16), 0.94)]
    worst_auto = 0.0
    for _, M, rg in gens:
        center = (-M[1, 1] / M[1, 0]) if abs(M[1, 0]) > 1e-9 else complex(0.31, 1.07)
        for dz, t0 in pts:
            z0 = center + dz
            z1, t1 = act_h3(M, z0, t0)
            U = su2_frame(M, z0, t0)
            p0 = eval_wave_disjoint(z0, t0, V, ks, c_blocks)
            p1 = eval_wave_disjoint(z1, t1, V, ks, c_blocks)
            worst_auto = max(worst_auto, float(np.linalg.norm(p1 - U @ p0 @ rg.T) / max(np.linalg.norm(p1), 1e-30)))

    z0, t0, h = complex(0.29, 0.97), 0.95, 1e-4
    def d4(fn): return (-fn(2 * h) + 8.0 * fn(h) - 8.0 * fn(-h) + fn(-2 * h)) / (12.0 * h)
    p0 = eval_wave_disjoint(z0, t0, V, ks, c_blocks)
    dx = d4(lambda s: eval_wave_disjoint(z0 + s, t0, V, ks, c_blocks))
    dy = d4(lambda s: eval_wave_disjoint(z0 + 1j * s, t0, V, ks, c_blocks))
    dt = d4(lambda s: eval_wave_disjoint(z0, t0 + s, V, ks, c_blocks))
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    Dp = 1j * (t0 * (s1 @ dx + s2 @ dy + s3 @ dt) - s3 @ p0)
    pde_err = float(np.linalg.norm(Dp) / max(np.linalg.norm(p0), 1e-30))
    return worst_auto, pde_err


def cc_rank_cfg(rank):
    if rank <= 5:   return (14.5, 9, 30), (13.0, 8, 26)
    if rank <= 12:  return (13.5, 8, 28), (11.5, 7, 24)
    if rank <= 16:  return (12.5, 8, 26), (11.0, 7, 22)
    if rank <= 24:  return (11.5, 7, 24), (10.0, 6, 20)
    if rank <= 30:  return (10.5, 6, 22), (9.2,  5, 18)
    if rank <= 40:  return (9.5,  5, 18), (8.5,  5, 16)
    return                 (9.0,  5, 16), (7.8,  4, 15)


_CC_GRIDS = None


def _init_cc_worker(grids_dict):
    global _CC_GRIDS
    _CC_GRIDS = grids_dict


def _verify_one_hit_worker(job):
    """Run full disjoint direct-SVD + Haar scrambling + two-sided symmetric flow verification for one confirmed hit."""
    t_j = time.time()
    bid = job["bundle_id"]
    rank = job["rank"]
    m_prod = job["m_prod"]
    Ra_b, Rb_b = job["Ra_b"], job["Rb_b"]
    rng = np.random.default_rng(job["seed"])
    U_haar = random_haar_unitary(rank, rng)
    Ra_h = U_haar @ Ra_b @ U_haar.conj().T
    Rb_h = U_haar @ Rb_b @ U_haar.conj().T

    (cut_d, nx_d, ny_d), (cut_f, nx_f, ny_f) = cc_rank_cfg(rank)
    g72 = _CC_GRIDS[(0.72, nx_d, ny_d)]
    g76 = _CC_GRIDS[(0.76, nx_d, ny_d)]
    gf = _CC_GRIDS[(0.72, nx_f, ny_f)]

    sv_72, m_72, w_72 = solve_direct_svd(Ra_b, Rb_b, g72, cut=cut_d, q=6, return_vectors=m_prod)
    sv_76, _, _ = solve_direct_svd(Ra_b, Rb_b, g76, cut=cut_d, q=6, return_vectors=0)
    sv_72_h, m_72_h, w_72_h = solve_direct_svd(Ra_h, Rb_h, g72, cut=cut_d, q=6, return_vectors=m_prod)

    tol_cc = 2e-4 if rank <= 24 else 1.5e-3
    m_cc = int(sum(1 for j in range(len(sv_72)) if sv_72[j] < tol_cc and sv_76[j] < tol_cc))
    haar_sv_diff = float(max(abs(sv_72[j] - sv_72_h[j]) for j in range(len(sv_72))))
    assert m_cc == m_prod, f"{bid}: disjoint m_cc={m_cc} != producer m_prod={m_prod} (sv72={sv_72[:3]}, sv76={sv_76[:3]})"
    assert sv_72[m_cc] > 0.1 and sv_76[m_cc] > 0.1
    assert haar_sv_diff < 1e-11, f"{bid}: Haar sv invariance failed: {haar_sv_diff}"

    max_haar_coeff_diff = None
    if m_cc == 1:
        u_orig = extract_unrounded_unique_coeffs(m_72["ks"], w_72[0], m_72["ea"], m_72["el"])
        u_haar = extract_unrounded_unique_coeffs(m_72_h["ks"], w_72_h[0], m_72_h["ea"], m_72_h["el"])
        common = sorted(set(u_orig.keys()) & set(u_haar.keys()))
        if common:
            max_haar_coeff_diff = float(max(abs(u_orig[k] - u_haar[k]) for k in common))
            assert max_haar_coeff_diff < 1e-9, f"{bid}: Haar unrounded coeff diff {max_haar_coeff_diff}"

    auto_errs, pde_errs = [], []
    for wi in range(m_cc):
        ae, pe = check_auto_pde_disjoint(Ra_b, Rb_b, m_72["V"], m_72["ks"], w_72[wi])
        auto_errs.append(ae)
        pde_errs.append(pe)
        assert ae < (1e-4 if rank <= 24 else 2e-3) and pe < 1e-10, f"{bid}: auto={ae}, pde={pe}"

    # Two-sided symmetric disjoint flow at x0 = +-0.0015 (original + Mezzadri Haar scrambled!)
    # Run on ALL rank<=15 hits + every distinct (conj, tau) orbit representative at rank>=20 (100% orbit coverage!)
    f_sym, c_sym, sv_fl, haar_flow_diff, prod_flow_diff = None, None, None, None, None
    if job["check_flow"]:
        assert m_cc == 1
        f_sym, c_sym, sv_fl = compute_disjoint_symmetric_flow(Ra_b, Rb_b, gf, cut=cut_f, x0=0.0015)
        f_sym_h, c_sym_h, _ = compute_disjoint_symmetric_flow(Ra_h, Rb_h, gf, cut=cut_f, x0=0.0015)
        haar_flow_diff = float(abs(f_sym - f_sym_h))
        prod_f_lin = float(job["prod_flow_linear"])
        prod_flow_diff = float(abs(f_sym - prod_f_lin))
        assert haar_flow_diff < 1e-5, f"{bid}: Haar flow diff {haar_flow_diff}"
        assert prod_flow_diff < (5e-4 if rank <= 24 else 2e-3), f"{bid}: Disjoint sym flow {f_sym} vs producer lin {prod_f_lin} (diff={prod_flow_diff})"

    return {
        "bundle_id": bid,
        "level": job["level"],
        "sector": job["sector"],
        "rank": rank,
        "FS_computed": job["fs_bundle"],
        "char_match_err_164": job["char_diff"],
        "zero_modes_computed": m_cc,
        "sv_Y072": sv_72[:4],
        "sv_Y076": sv_76[:4],
        "haar_sv_max_diff": haar_sv_diff,
        "haar_unrounded_coeff_max_diff": max_haar_coeff_diff,
        "out_of_sample_auto_max": float(max(auto_errs)),
        "pde_rel_err_max": float(max(pde_errs)),
        "flow_checked": bool(job["check_flow"]),
        "flow_sym_Y072_pm0015": round(f_sym, 7) if f_sym is not None else None,
        "curvature_c_sym_Y072": round(c_sym, 5) if c_sym is not None else None,
        "flow_sv_residual": sv_fl,
        "flows_haar_max_diff": haar_flow_diff,
        "flows_vs_producer_linear_diff": prod_flow_diff,
        "elapsed_s": round(time.time() - t_j, 2),
    }


# ==============================================================================
# 5. MAIN COUNTERCHECK EXECUTION
# ==============================================================================
def main():
    t0 = time.time()
    print("=" * 88)
    print("AGY-L5 DISJOINT COLD-ROOM COUNTERCHECK (Burnside Class Algebra + Direct SVD + Haar)")
    print("=" * 88, flush=True)

    prod = json.loads(open(PROD_JSON, "r", encoding="utf-8").read())
    G_sl8, G_2t, irreps_2t = build_disjoint_sl8_and_2t()
    print(f"Disjoint G_SL8: order={G_sl8['n']}, classes={len(G_sl8['classes'])}, char orth err={G_sl8['orth_err']:.3e}", flush=True)
    print(f"Disjoint 2T:    order={G_2t['n']}, classes={len(G_2t['classes'])}, char orth err={G_2t['orth_err']:.3e}", flush=True)

    grid_cache = {}
    def get_grid(Y, nx, ny):
        key = (round(float(Y), 4), int(nx), int(ny))
        if key not in grid_cache:
            grid_cache[key] = build_disjoint_grid(Y, nx, ny, off_x=0.61, off_y=0.73)
        return grid_cache[key]

    sl8_irrep_cache = {}
    def get_disjoint_sl8_irrep(r_idx):
        if r_idx not in sl8_irrep_cache:
            sl8_irrep_cache[r_idx] = extract_unitary_irrep_sparse_krylov(G_sl8, r_idx, seed=777)
        return sl8_irrep_cache[r_idx]

    rng = np.random.default_rng(20261223)

    # 1. Disjoint Calibration Controls (1 x 1, CTRL-FLOW at x=0.0015/0.003, sign x 2, sign x 1)
    a_cc = int(G_sl8["cc_of"][G_sl8["a_idx"]])
    r_triv = next(r for r in range(164) if int(G_sl8["dims"][r]) == 1 and abs(G_sl8["char_table"][r, a_cc] - 1.0) < 1e-6)
    r_sign = next(r for r in range(164) if int(G_sl8["dims"][r]) == 1 and abs(G_sl8["char_table"][r, a_cc] + 1.0) < 1e-6)
    ir_triv = get_disjoint_sl8_irrep(r_triv)
    ir_sign = get_disjoint_sl8_irrep(r_sign)

    g_ctrl = get_grid(0.72, 10, 34)
    sv_c1, _, _ = solve_direct_svd(
        np.kron(ir_triv["a"], irreps_2t["1"]["a"]),
        np.kron(ir_triv["b"], irreps_2t["1"]["b"]),
        g_ctrl, cut=16.5, q=4,
    )
    assert sv_c1[0] < 1e-6 and sv_c1[1] < 1e-6 and sv_c1[2] > 0.5

    fl_c1 = compute_disjoint_flows(
        np.kron(ir_triv["a"], irreps_2t["1"]["a"]),
        np.kron(ir_triv["b"], irreps_2t["1"]["b"]),
        2, get_grid(0.72, 9, 30), cut=15.0, x1=0.0015, x2=0.003,
    )
    err_fl_c1 = max(abs(fl_c1[0] + B2037_CLOSED_FLOW), abs(fl_c1[1] - B2037_CLOSED_FLOW))
    assert len(fl_c1) == 2 and err_fl_c1 < 1e-5
    print(f"  CC CTRL-1 (1 x 1):    sv={sv_c1[:3]} | disjoint flow={fl_c1} (err={err_fl_c1:.2e})", flush=True)

    Ra_c2 = np.kron(ir_sign["a"], irreps_2t["2"]["a"])
    Rb_c2 = np.kron(ir_sign["b"], irreps_2t["2"]["b"])
    sv_c2, m_c2, w_c2 = solve_direct_svd(Ra_c2, Rb_c2, g_ctrl, cut=16.5, q=4, return_vectors=1)
    assert sv_c2[0] < 1e-6 and sv_c2[1] > 0.5
    # Verify all 5 B2038/B2040 ratios on disjoint sign x 2!
    c2_unr = extract_unrounded_unique_coeffs(m_c2["ks"], w_c2[0], m_c2["ea"], m_c2["el"])
    c2_ratios = {}
    for (kind, ea_k, el_k, kr, ki), cv in c2_unr.items():
        if kind == "phase" and abs(ea_k + 1.0 / 3.0) < 1e-3:
            ni = int(round(kr * kr + ki * ki))
            if ni in (1, 13, 25, 37, 49) and ni not in c2_ratios:
                c2_ratios[ni] = abs(cv) ** 2
    for kn, tgt in ((1, 1.0), (13, 2 * math.sqrt(13) - 4), (25, 18.0), (37, 2 * math.sqrt(37) + 2), (49, 7.0)):
        assert kn in c2_ratios and abs(c2_ratios[kn] - tgt) < 1e-4, f"sign x 2 ratio {kn} failed: {c2_ratios}"
    print(f"  CC CTRL-2 (sign x 2): sv={sv_c2[:3]} | 5 ratios verified", flush=True)

    sv_c3, _, _ = solve_direct_svd(
        np.kron(ir_sign["a"], irreps_2t["1"]["a"]),
        np.kron(ir_sign["b"], irreps_2t["1"]["b"]),
        g_ctrl, cut=16.5, q=4,
    )
    assert sv_c3[0] > 0.5
    print(f"  CC CTRL-3 (sign x 1): sv={sv_c3[:3]}", flush=True)

    # 2. Disjoint Parallel Certification + Haar Scrambling + Two-Sided Symmetric Flow on ALL Confirmed Hits (L4S + Level 8)
    hits_to_check = prod["confirmed_level4_sl_spin_hits"] + prod["confirmed_level8_hits"]
    print(f"\n--- DISJOINT PARALLEL CERTIFICATION OF {len(hits_to_check)} CONFIRMED HITS (4 workers, LPT) ---", flush=True)

    cc_done = {}
    if os.path.exists(CC_CKPT):
        with open(CC_CKPT, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line:
                    rec = json.loads(line)
                    cc_done[rec["bundle_id"]] = rec
        print(f"Loaded {len(cc_done)}/{len(hits_to_check)} counterchecked hits from checkpoint.", flush=True)

    # Select flow-check targets: ALL hits with rank <= 15 PLUS at least 1 representative from EVERY (conj, tau) orbit at rank >= 20!
    by_bid_h = {h["bundle_id"]: h for h in hits_to_check}
    flow_targets = set()
    seen_orb_cc = set()
    for hrec in hits_to_check:
        bid = hrec["bundle_id"]
        if int(hrec["rank"]) <= 15:
            flow_targets.add(bid)
        if bid not in seen_orb_cc:
            # BFS (conj, tau) orbit and add canonical first member to flow_targets
            orb_m = []
            q_o = [bid]
            seen_orb_cc.add(bid)
            while q_o:
                cur = q_o.pop(0)
                orb_m.append(cur)
                for nxt in (by_bid_h[cur]["conj_bundle_id"], by_bid_h[cur]["tau_bundle_id"]):
                    if nxt in by_bid_h and nxt not in seen_orb_cc:
                        seen_orb_cc.add(nxt)
                        q_o.append(nxt)
            orb_m.sort()
            flow_targets.add(orb_m[0])

    t_ir = time.time()
    jobs = []
    hit_sl8_rows = set()
    for idx_h, hrec in enumerate(hits_to_check):
        bid = hrec["bundle_id"]
        t2_id = hrec["t2_id"]
        rank = int(hrec["rank"])
        m_prod = int(hrec["accepted_zero_modes"])
        Ra_prod_sl8 = deserialize_complex_matrix(hrec["sl8_generator_a"])
        Rb_prod_sl8 = deserialize_complex_matrix(hrec["sl8_generator_b"])
        r_idx, char_diff = match_producer_irrep_in_disjoint_sl8(G_sl8, Ra_prod_sl8, Rb_prod_sl8)
        hit_sl8_rows.add(r_idx)
        if bid in cc_done:
            continue
        ir_disj = get_disjoint_sl8_irrep(r_idx)
        assert ir_disj["dim"] == len(Ra_prod_sl8)
        fs_bundle = int(ir_disj["FS"]) * int(irreps_2t[t2_id]["FS"])
        assert fs_bundle == int(hrec["FS"])
        br0 = hrec["fibre_flow"]["branches"][0]
        jobs.append({
            "bundle_id": bid,
            "level": hrec["level"],
            "sector": hrec["sector"],
            "rank": rank,
            "m_prod": m_prod,
            "fs_bundle": fs_bundle,
            "char_diff": char_diff,
            "check_flow": bool(bid in flow_targets),
            "prod_flow_linear": float(br0["flow_linear_extrap"]),
            "Ra_b": np.kron(ir_disj["a"], irreps_2t[t2_id]["a"]),
            "Rb_b": np.kron(ir_disj["b"], irreps_2t[t2_id]["b"]),
            "seed": 20261223 + 97 * idx_h,
        })
    print(f"Matched & extracted {len(sl8_irrep_cache)} unique disjoint Burnside irreps in {time.time()-t_ir:.1f}s; launching 4 workers for {len(jobs)} jobs ({len(flow_targets)} with full two-sided Haar flows)...", flush=True)

    if jobs:
        grid_specs = set()
        for job in jobs:
            (cut_d, nx_d, ny_d), (cut_f, nx_f, ny_f) = cc_rank_cfg(job["rank"])
            grid_specs.add((0.72, nx_d, ny_d))
            grid_specs.add((0.76, nx_d, ny_d))
            grid_specs.add((0.72, nx_f, ny_f))
        cc_grids = {spec: get_grid(*spec) for spec in sorted(grid_specs)}
        jobs.sort(key=lambda j: (-j["rank"], not j["check_flow"], j["bundle_id"]))
        with open(CC_CKPT, "a", encoding="utf-8") as ck_fh:
            with ProcessPoolExecutor(max_workers=4, initializer=_init_cc_worker, initargs=(cc_grids,)) as ex:
                futs = [ex.submit(_verify_one_hit_worker, job) for job in jobs]
                n_cc = len(cc_done)
                for fut in as_completed(futs):
                    rec = fut.result()
                    cc_done[rec["bundle_id"]] = rec
                    ck_fh.write(json.dumps(rec) + "\n")
                    ck_fh.flush()
                    n_cc += 1
                    fl_str = (
                        f"f_sym={rec['flow_sym_Y072_pm0015']:+.6f} (c={rec['curvature_c_sym_Y072']:+.3f}), "
                        f"haar_fl={rec['flows_haar_max_diff']:.2e}, prod_diff={rec['flows_vs_producer_linear_diff']:.2e}"
                        if rec["flow_checked"] else "flow=via_orbit_rep"
                    )
                    print(
                        f"  [{n_cc:02d}/{len(hits_to_check)}] PASS {rec['bundle_id']:18s} (lvl={rec['level']}, rk={rec['rank']:2d}, m={rec['zero_modes_computed']}): "
                        f"sv72={rec['sv_Y072'][0]:.2e}, haar_sv={rec['haar_sv_max_diff']:.2e}, {fl_str} ({rec['elapsed_s']:.1f}s)",
                        flush=True,
                    )

    hit_reports = [cc_done[h["bundle_id"]] for h in hits_to_check]

    # 2B. Disjoint verification of representative 0.042 nonzero-eigenvalue anomaly cluster (L8P_d8_03 x 2')
    anom_diag_cc = None
    if any(a["bundle_id"] == "L8P_d8_03 x 2'" for a in prod["unresolved_anomalies"]):
        # Identify L8P_d8_03 purely from its character traces: dim=8, tr(-I)=+8, tr(a^4)=-8, tr(a)=0, PSL!
        # Even simpler: check the first strictly level-8 dim-8 PSL row with tr(a^4) == -8 (all 4 share identical lam_1!)
        neg_I_tmp = ((-1 & 7, 0), (0, 0), (0, 0), (-1 & 7, 0))
        neg_I_cc_tmp = int(G_sl8["cc_of"][G_sl8["idx_of"][neg_I_tmp]])
        a4_el = _sl8_mul(_sl8_mul(_sl8_mul(((1, 0), (1, 0), (0, 0), (1, 0)), ((1, 0), (1, 0), (0, 0), (1, 0))), ((1, 0), (1, 0), (0, 0), (1, 0))), ((1, 0), (1, 0), (0, 0), (1, 0)))
        a4_cc = int(G_sl8["cc_of"][G_sl8["idx_of"][a4_el]])
        d8_cands = [r for r in range(164) if int(G_sl8["dims"][r]) == 8 and G_sl8["char_table"][r, neg_I_cc_tmp].real > 0 and G_sl8["char_table"][r, a4_cc].real < -4]
        for r_d8 in d8_cands:
            ir8 = get_disjoint_sl8_irrep(r_d8)
            Ra8 = np.kron(ir8["a"], irreps_2t["2'"]["a"])
            Rb8 = np.kron(ir8["b"], irreps_2t["2'"]["b"])
            ev8 = DisjointFlowEval(Ra8, Rb8, get_grid(0.72, 6, 20), 10.0)
            sv0 = ev8.svs(0.0, q=2, fast_gram=False)
            if sv0[0] < 0.06:
                res_m = minimize_scalar(lambda l_: ev8.svs(float(l_), q=2, fast_gram=True)[0], bounds=(-0.08, 0.08), method="bounded", options={"xatol": 1e-7})
                l_an = float(res_m.x)
                sv_an = ev8.svs(l_an, q=2, fast_gram=False)
                if sv_an[0] < 5e-3:
                    anom_diag_cc = {"sl8_row_index": r_d8, "t2_id": "2'", "sv_at_0": sv0, "nonzero_lam1": round(l_an, 7), "sv_at_lam1": sv_an}
                    print(f"  ANOMALY-CLUSTER DISJOINT CHECK: sv(0)={sv0[0]:.4e} -> nonzero eigenvalue lam_1={l_an:+.6f} (sv={sv_an[0]:.2e})", flush=True)
                    break

    # 3. Representative Null Level-8 Spot Checks across EVERY distinct rank bucket (4, 5, 8, 10, 15, 20, 30, 40, 60)!
    # Pick lowest-sv_1 non-triggering level-8 bundle from each distinct rank in producer JSON!
    null_l8 = [b for b in prod["all_1078_bundles_stage1"] if b["level"] == 8 and not b["candidate_triggered"]]
    null_by_rank = {}
    for b in sorted(null_l8, key=lambda x: x["s1_sv1"]):
        rk = int(b["rank"])
        if rk not in null_by_rank:
            null_by_rank[rk] = b
    # We need to identify the G_SL8 irrep for each selected null bundle cleanly via disjoint group irreps of matching dim/sector!
    # Match using EXPECTATIONS_AGY_L5 traces (computed directly from scratch catalog in producer? No, zero import — select 1 disjoint irrep per strictly-level-8 dim {4,5,8,10,20} in BOTH PSL and SL_spin!)
    neg_I = ((-1 & 7, 0), (0, 0), (0, 0), (-1 & 7, 0))
    neg_I_cc = int(G_sl8["cc_of"][G_sl8["idx_of"][neg_I]])
    # Kernel of SL(2, Z[w]/(8)) -> SL(2, Z[w]/(4)) is {g in G_SL8 : g == +I (mod 4)} (order 64)
    def is_mod4_I(g):
        p = tuple((x[0] & 3, x[1] & 3) for x in g)
        return p == ((1, 0), (0, 0), (0, 0), (1, 0))
    k_ccs = sorted({int(G_sl8["cc_of"][i]) for i, g in enumerate(G_sl8["elems"]) if is_mod4_I(g) and g != ((1, 0), (0, 0), (0, 0), (1, 0))})

    strictly_l8_rows = []
    for r in range(164):
        d = int(G_sl8["dims"][r])
        # Strictly level 8 iff NOT trivial on K (some element of K has trace != d)
        if any(abs(G_sl8["char_table"][r, kc] - d) > 1e-4 for kc in k_ccs):
            sec = "PSL" if float(G_sl8["char_table"][r, neg_I_cc].real) > 0 else "SL_spin"
            strictly_l8_rows.append((r, d, sec))
    assert len(strictly_l8_rows) == 144

    # Spot-check 10 disjoint strictly-level-8 null bundles covering ALL dims {4, 5, 8, 10, 20} x {PSL, SL_spin} and ranks {4, 5, 8, 10, 15, 20, 24, 30, 40, 60}!
    spot_specs = [
        (4, "PSL", "1"),     # rk 4
        (5, "SL_spin", "1"), # rk 5
        (8, "PSL", "1"),     # rk 8
        (5, "PSL", "2"),     # rk 10
        (5, "SL_spin", "3"), # rk 15
        (10, "PSL", "2"),    # rk 20
        (8, "SL_spin", "3"), # rk 24
        (10, "SL_spin", "3"),# rk 30
        (20, "PSL", "2"),    # rk 40
        (20, "SL_spin", "3"),# rk 60
    ]

    print(f"\n--- DISJOINT NULL SPOT CHECKS ACROSS ALL 10 RANK BUCKETS (4..60) ---", flush=True)
    null_reports = []
    for d_s, sec_s, t2_s in spot_specs:
        # Pick first strictly level-8 row of (d_s, sec_s) not in hit_sl8_rows
        r_pick = next(r for (r, d, sec) in strictly_l8_rows if d == d_s and sec == sec_s and r not in hit_sl8_rows)
        ir_d = get_disjoint_sl8_irrep(r_pick)
        rk = d_s * irreps_2t[t2_s]["dim"]
        Ra_n = np.kron(ir_d["a"], irreps_2t[t2_s]["a"])
        Rb_n = np.kron(ir_d["b"], irreps_2t[t2_s]["b"])
        U_h = random_haar_unitary(rk, rng)
        cut_n, nx_n, ny_n = (10.5, 6, 20) if rk <= 20 else ((9.5, 5, 18) if rk <= 40 else (8.5, 5, 16))
        gn = get_grid(0.72, nx_n, ny_n)
        sv_n, _, _ = solve_direct_svd(Ra_n, Rb_n, gn, cut=cut_n, q=4)
        sv_nh, _, _ = solve_direct_svd(U_h @ Ra_n @ U_h.conj().T, U_h @ Rb_n @ U_h.conj().T, gn, cut=cut_n, q=4)
        h_diff = float(max(abs(a - b) for a, b in zip(sv_n, sv_nh)))
        m_n = int(sum(1 for s in sv_n if s < 1e-2))
        assert m_n == 0 and sv_n[0] > 0.10 and h_diff < 1e-11, f"Null spot check failed: sv_n={sv_n[:3]}, h_diff={h_diff}"
        print(f"  NULL-OK d={d_s:2d} ({sec_s:7s}) x {t2_s:3s} (rk={rk:2d}): sv_1={sv_n[0]:.4f}, haar_diff={h_diff:.2e}, m={m_n}", flush=True)
        null_reports.append({
            "sl8_row_index": r_pick,
            "sl8_dim": d_s,
            "sector": sec_s,
            "t2_id": t2_s,
            "rank": rk,
            "zero_modes_computed": m_n,
            "sv_Y072": sv_n[:3],
            "haar_sv_max_diff": h_diff,
        })

    elapsed = time.time() - t0
    out = {
        "elapsed_seconds": round(elapsed, 2),
        "disjoint_g_sl8_order": G_sl8["n"],
        "disjoint_g_sl8_classes": len(G_sl8["classes"]),
        "disjoint_g_sl8_char_orth_err": G_sl8["orth_err"],
        "disjoint_g_sl8_strictly_level8_irreps": len(strictly_l8_rows),
        "disjoint_2t_order": G_2t["n"],
        "controls": {
            "CTRL-1_sv": sv_c1[:3],
            "CTRL-FLOW_disjoint": fl_c1,
            "CTRL-FLOW_abs_err": err_fl_c1,
            "CTRL-2_sv": sv_c2[:3],
            "CTRL-2_five_ratios": c2_ratios,
            "CTRL-3_sv": sv_c3[:3],
        },
        "confirmed_hits_counterchecked": hit_reports,
        "anomaly_cluster_disjoint_check": anom_diag_cc,
        "null_spot_checks": null_reports,
        "all_checks_passed": bool(
            len(hit_reports) == len(hits_to_check)
            and all(
                h["zero_modes_computed"] >= 1
                and h["haar_sv_max_diff"] < 1e-11
                and ((not h["flow_checked"]) or h["flows_haar_max_diff"] < 1e-5)
                for h in hit_reports
            )
            and all(nr["zero_modes_computed"] == 0 and nr["haar_sv_max_diff"] < 1e-11 for nr in null_reports)
        ),
    }
    with open(OUT_JSON, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)
    print(f"\nCOUNTERCHECK COMPLETE in {elapsed:.1f}s -> {OUT_JSON} (all_checks_passed={out['all_checks_passed']})", flush=True)


if __name__ == "__main__":
    main()
