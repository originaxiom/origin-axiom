#!/usr/bin/env python3
"""
AGY-L4 Disjoint Cold-Room Countercheck (l4_countercheck.py).

Zero imports from l4_g160_2t_dirac_producer.py (Guardrail 6).
Disjoint methods:
  1. Constructs G_160 and 2T irreps purely via group class-algebra simultaneous
     diagonalization + central-idempotent projection on the regular representation
     (no Mackey induction, no Hurwitz quaternions).
  2. Applies explicit random Haar unitary basis scrambling U rho U^H (Guardrail 3)
     and asserts singular-value invariance < 1e-11 and basis-independent Fourier
     coefficient + phase invariance < 1e-9 on unrounded complex arrays.
  3. Uses disjoint collocation heights (Y = 0.72 and Y = 0.76), disjoint irrational
     grid offsets (0.61, 0.73), and direct full-matrix SVD via scipy.linalg.svd.
  4. Certifies both detected zero-mode bundles (5A+ x 3, 5A- x 2), all 3 calibration
     controls, and 6 representative null bundles across ranks 5, 10, 15.
  5. Extracts and dual-height-certifies the exact basis-independent (Haar-invariant)
     interior nonzero Fourier coefficients, phases included, on every unique 1D
     peripheral eigencomponent of both detected bundles.

Strictly data-free (0 of 19). Zero hardcoded verdict flags (Guardrail 2).
Pure mathematical vocabulary only (Guardrail 9).
"""
import json
import math
import os
import sys
import time
from collections import deque
import numpy as np
from scipy.linalg import schur, svd as sp_svd

HERE = os.path.dirname(os.path.abspath(__file__))
PROD_JSON = os.path.join(HERE, "l4_g160_2t_dirac_results.json")
OUT_JSON = os.path.join(HERE, "l4_countercheck_results.json")

SQRT3 = math.sqrt(3.0)
W3 = complex(-0.5, SQRT3 / 2.0)


# ==============================================================================
# 1. DISJOINT GROUP + IRREP ENGINE: CLASS ALGEBRA + CENTRAL IDEMPOTENTS
# ==============================================================================
def build_finite_group_from_gens(mul_fn, inv_fn, ident, gens_dict):
    """BFS Cayley graph for an abstract finite group given generators {'a': ..., 'b': ...}."""
    idx_of = {ident: 0}
    elems = [ident]
    words = {ident: ""}
    step_gens = [
        ("a", gens_dict["a"]),
        ("b", gens_dict["b"]),
        ("A", inv_fn(gens_dict["a"])),
        ("B", inv_fn(gens_dict["b"])),
    ]
    q = deque([ident])
    while q:
        g = q.popleft()
        for sym, gen in step_gens:
            h = mul_fn(g, gen)
            if h not in idx_of:
                idx_of[h] = len(elems)
                elems.append(h)
                words[h] = words[g] + sym
                q.append(h)
    n = len(elems)
    mul_tbl = np.empty((n, n), dtype=int)
    inv_tbl = np.empty(n, dtype=int)
    for i, gi in enumerate(elems):
        inv_tbl[i] = idx_of[inv_fn(gi)]
        for j, gj in enumerate(elems):
            mul_tbl[i, j] = idx_of[mul_fn(gi, gj)]
    return elems, idx_of, words, mul_tbl, inv_tbl


def extract_irreps_by_class_algebra(elems, idx_of, words, mul_tbl, inv_tbl, a_idx, b_idx, seed=2026):
    """
    Completely disjoint irrep builder:
      1. Compute conjugacy classes and exact integer class-multiplication matrices N_c.
      2. Jointly diagonalize {N_c} to obtain the exact character table without Mackey induction.
      3. Project the left regular representation by each central idempotent P_chi = (d/|G|) sum conj(chi(g)) L_g
         onto a random vector, and take its cyclic G-span via QR to obtain an explicit unitary irrep!
    """
    n = len(elems)

    def elem_order(i):
        x = i
        k = 1
        while x != 0:
            x = int(mul_tbl[x, i])
            k += 1
        return k

    # Conjugacy classes ordered canonically by (order, size, len(word), word)
    unseen = set(range(n))
    classes = []
    while unseen:
        rep = min(unseen, key=lambda i: (len(words[elems[i]]), words[elems[i]]))
        cc = sorted({int(mul_tbl[mul_tbl[g, rep], inv_tbl[g]]) for g in range(n)})
        classes.append({
            "order": elem_order(rep),
            "size": len(cc),
            "word": words[elems[rep]] or "1",
            "rep": rep,
            "members": cc,
        })
        unseen -= set(cc)
    classes.sort(key=lambda c: (c["order"], c["size"], len(c["word"]), c["word"]))
    nc = len(classes)
    cc_of = np.empty(n, dtype=int)
    for ci, c in enumerate(classes):
        for g in c["members"]:
            cc_of[g] = ci

    # Class multiplication matrices M_a[k, b] = coeff of C_k in C_a * C_b
    Ms = []
    for ca in range(nc):
        M = np.zeros((nc, nc), dtype=complex)
        for cb in range(nc):
            # Count pairs (x in C_a, y in C_b) with x*y == rep(C_k)
            counts = np.zeros(nc, dtype=int)
            for x in classes[ca]["members"]:
                for y in classes[cb]["members"]:
                    counts[cc_of[mul_tbl[x, y]]] += 1
            for ck in range(nc):
                assert counts[ck] % classes[ck]["size"] == 0
                M[ck, cb] = counts[ck] // classes[ck]["size"]
        Ms.append(M)

    # Diagonalize a generic complex linear combination of commuting matrices {M_a}
    rng = np.random.default_rng(seed)
    weights = rng.normal(size=nc) + 1j * rng.normal(size=nc)
    combo = sum(w * M for w, M in zip(weights, Ms))
    _, evecs = np.linalg.eig(combo)

    # Recover exact characters chi_r(C_a) from eigenvalues omega_r(C_a) = |C_a| * chi_r(C_a) / d_r
    # and Burnside normalization sum_a |C_a| |chi_r(C_a)|^2 = |G|
    char_rows = []
    dims = []
    for col in range(nc):
        v = evecs[:, col]
        # Verify v is a joint eigenvector of every M_a!
        omegas = []
        for ca in range(nc):
            Mv = Ms[ca] @ v
            idx_max = int(np.argmax(np.abs(v)))
            lam = Mv[idx_max] / v[idx_max]
            assert np.linalg.norm(Mv - lam * v) < 1e-8 * np.linalg.norm(v)
            omegas.append(lam)
        # sum_a (|omega_a|^2 / |C_a|) = |G| / d_r^2
        denom = sum((abs(omegas[ca]) ** 2) / classes[ca]["size"] for ca in range(nc))
        d_float = math.sqrt(n / denom)
        d_int = int(round(d_float))
        assert abs(d_float - d_int) < 1e-6
        chi = [omegas[ca] * d_int / classes[ca]["size"] for ca in range(nc)]
        # Verify first entry chi(1) == d_int
        assert abs(chi[0] - d_int) < 1e-6
        dims.append(d_int)
        char_rows.append(chi)

    assert sum(d * d for d in dims) == n, f"Burnside check failed: sum d^2 != {n}"
    # Verify exact row orthogonality of character table
    for r1 in range(nc):
        for r2 in range(nc):
            ip = sum(classes[ca]["size"] * np.conj(char_rows[r1][ca]) * char_rows[r2][ca] for ca in range(nc)) / n
            assert abs(ip - (1.0 if r1 == r2 else 0.0)) < 1e-8

    # Project left regular representation via central idempotent P_chi for each irrep
    irreps = []
    for r in range(nc):
        d = dims[r]
        chi_g = np.array([char_rows[r][cc_of[g]] for g in range(n)], dtype=complex)
        # Frobenius-Schur indicator
        fs_val = sum(chi_g[mul_tbl[g, g]] for g in range(n)) / n
        fs_int = int(round(fs_val.real))
        assert abs(fs_val - fs_int) < 1e-7

        # Build the d^2-dimensional isotypic subspace P_chi C[G] directly!
        P_mat = np.zeros((n, n), dtype=complex)
        for g in range(n):
            gi = inv_tbl[g]
            # (L_g)[h, k] = 1 iff g^{-1}*h == k  <=>  P_mat[h, gi*h] += conj(chi(g))
            P_mat[np.arange(n), mul_tbl[gi, :]] += np.conj(chi_g[g])
        P_mat *= (d / n)
        # Verify P_mat is an orthogonal Hermitian projector of exact rank d^2!
        assert np.max(np.abs(P_mat - P_mat.conj().T)) < 1e-10
        assert np.max(np.abs(P_mat @ P_mat - P_mat)) < 1e-10
        ev_p, U_p = np.linalg.eigh(P_mat)
        iso_idx = np.where(ev_p > 0.5)[0]
        assert len(iso_idx) == d * d, f"Expected isotypic dim {d*d}, got {len(iso_idx)}"
        Q_iso = U_p[:, iso_idx]  # n x d^2 orthonormal basis of V_chi (x) W_chi

        if d == 1:
            Q = Q_iso
        else:
            # Generic Hermitian element in the RIGHT regular algebra (commutes with all L_g!)
            # splits V_chi (x) W_chi into d simple eigenspaces, each of multiplicity d = V_chi (x) w_k!
            H_R = np.zeros((n, n), dtype=complex)
            coeffs_r = rng.normal(size=n) + 1j * rng.normal(size=n)
            for h in range(n):
                # (R_h v)[g] = v[g * h]
                H_R[np.arange(n), mul_tbl[:, h]] += coeffs_r[h]
            H_R = 0.5 * (H_R + H_R.conj().T)
            H_sub = Q_iso.conj().T @ H_R @ Q_iso  # d^2 x d^2 Hermitian
            ev_r, U_r = np.linalg.eigh(H_sub)
            # Lowest eigenvalue has exact multiplicity d (separated cleanly from ev_r[d])!
            assert abs(ev_r[d - 1] - ev_r[0]) < 1e-8 and abs(ev_r[d] - ev_r[0]) > 1e-4
            Q = Q_iso @ U_r[:, :d]  # n x d orthonormal basis of a single irreducible copy V_chi!

        # Compute exact d x d unitary matrices for a and b: rho(g) = Q^H L_g Q
        def rep_mat(g_idx):
            gi = inv_tbl[g_idx]
            LQ = Q[mul_tbl[gi, :], :]
            return Q.conj().T @ LQ

        Ra = rep_mat(a_idx)
        Rb = rep_mat(b_idx)
        assert np.max(np.abs(Ra @ Ra.conj().T - np.eye(d))) < 1e-11
        assert np.max(np.abs(Rb @ Rb.conj().T - np.eye(d))) < 1e-11
        # Verify traces match char_rows[r] on every conjugacy class!
        for ca, c in enumerate(classes):
            M_c = rep_mat(c["rep"])
            assert abs(np.trace(M_c) - char_rows[r][ca]) < 1e-8
        irreps.append({"dim": d, "FS": fs_int, "char_row": char_rows[r], "a": Ra, "b": Rb})

    return classes, irreps


def build_disjoint_g160_and_2t():
    """Build G_160 in PSL(2, Z[w]/(4)) and 2T in SL(2, F_3) disjointly via class algebra."""
    # G_160 in PSL(2, Z[w]/(4))
    def z4_mul(x, y):
        return ((x[0] * y[0] - x[1] * y[1]) % 4, (x[0] * y[1] + x[1] * y[0] - x[1] * y[1]) % 4)
    def z4_add(x, y):
        return ((x[0] + y[0]) % 4, (x[1] + y[1]) % 4)
    def p4_canon(A):
        negA = tuple(((-x[0]) % 4, (-x[1]) % 4) for x in A)
        return A if A <= negA else negA
    def p4_mul(A, B):
        return p4_canon((
            z4_add(z4_mul(A[0], B[0]), z4_mul(A[1], B[2])),
            z4_add(z4_mul(A[0], B[1]), z4_mul(A[1], B[3])),
            z4_add(z4_mul(A[2], B[0]), z4_mul(A[3], B[2])),
            z4_add(z4_mul(A[2], B[1]), z4_mul(A[3], B[3])),
        ))
    def p4_inv(A):
        return p4_canon((A[3], ((-A[1][0]) % 4, (-A[1][1]) % 4), ((-A[2][0]) % 4, (-A[2][1]) % 4), A[0]))

    I4 = p4_canon(((1, 0), (0, 0), (0, 0), (1, 0)))
    a4 = p4_canon(((1, 0), (1, 0), (0, 0), (1, 0)))
    b4 = p4_canon(((1, 0), (0, 0), (0, 3), (1, 0)))
    e160, i160, w160, m160, inv160 = build_finite_group_from_gens(p4_mul, p4_inv, I4, {"a": a4, "b": b4})
    assert len(e160) == 160
    cc160, ir160 = extract_irreps_by_class_algebra(e160, i160, w160, m160, inv160, i160[a4], i160[b4], seed=701)

    # Identify all 6 5D irreps strictly by their exact integer character rows
    expected_rows = {
        "5A+": [5, -3, 1, 1, 1, 1, -1, -1, 0, 0],
        "5A-": [5, -3, 1, 1, -1, -1, 1, 1, 0, 0],
        "5B+": [5, 1, -3, 1, -1, 1, -1, 1, 0, 0],
        "5B-": [5, 1, -3, 1, 1, -1, 1, -1, 0, 0],
        "5C+": [5, 1, 1, -3, -1, 1, 1, -1, 0, 0],
        "5C-": [5, 1, 1, -3, 1, -1, -1, 1, 0, 0],
    }
    irreps_5 = {}
    for name, erow in expected_rows.items():
        hits = [r for r in ir160 if r["dim"] == 5 and all(abs(r["char_row"][k] - erow[k]) < 1e-6 for k in range(10))]
        assert len(hits) == 1, f"Disjoint G_160 irrep {name} not uniquely matched!"
        irreps_5[name] = hits[0]

    # 2T = SL(2, F_3) directly over F_3! (Notice w = 1 mod sqrt(-3), so -w = -1 = 2 mod 3!)
    # Check figure-eight relation in SL(2, F_3): a = [[1,1],[0,1]], b = [[1,0],[2,1]]!
    # Wait: verify w = b A B a satisfies a*w == w*b in SL(2, F_3)!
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
    b3 = (1, 0, 2, 1)  # -w = -1 = 2 in Z[w]/(sqrt(-3)) = F_3!
    w3_rel = f3_mul(f3_mul(b3, f3_inv(a3)), f3_mul(f3_inv(b3), a3))
    assert f3_mul(a3, w3_rel) == f3_mul(w3_rel, b3), "SL(2, F_3) figure-eight relation failed!"

    e24, i24, w24, m24, inv24 = build_finite_group_from_gens(f3_mul, f3_inv, I3, {"a": a3, "b": b3})
    assert len(e24) == 24
    cc24, ir24 = extract_irreps_by_class_algebra(e24, i24, w24, m24, inv24, i24[a3], i24[b3], seed=909)

    # Identify all 7 irreps of 2T strictly by (dim, tr(a))!
    targets_2t = {
        "1":   (1, 1.0 + 0j),
        "1'":  (1, W3),
        "1''": (1, W3 ** 2),
        "2":   (2, -1.0 + 0j),
        "2'":  (2, -W3),
        "2''": (2, -(W3 ** 2)),
        "3":   (3, 0.0 + 0j),
    }
    fam_2t = {}
    for name, (dim_t, tra_t) in targets_2t.items():
        hits = [r for r in ir24 if r["dim"] == dim_t and abs(np.trace(r["a"]) - tra_t) < 1e-6]
        assert len(hits) == 1, f"Disjoint 2T irrep {name} not uniquely matched!"
        fam_2t[name] = hits[0]

    return irreps_5, fam_2t


def random_haar_unitary(d, seed):
    """Mezzadri QR algorithm for exact Haar-distributed U(d) matrix."""
    rng = np.random.default_rng(seed)
    Z = (rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))) / math.sqrt(2.0)
    Q, R = np.linalg.qr(Z)
    diag = np.diag(R)
    ph = diag / np.abs(diag)
    U = Q * ph[None, :]
    assert np.max(np.abs(U @ U.conj().T - np.eye(d))) < 1e-13
    return U


def scramble_rep(R, seed):
    d = len(R["a"])
    U = random_haar_unitary(d, seed)
    Uh = U.conj().T
    return {"a": U @ R["a"] @ Uh, "b": U @ R["b"] @ Uh}


# ==============================================================================
# 2. DISJOINT COLLOCATION ENGINE (THIN-QR + SVD, DIFFERENT GRID & HEIGHTS)
# ==============================================================================
def z_mul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])

def z_mm(A, B):
    return (
        (z_mul(A[0], B[0])[0] + z_mul(A[1], B[2])[0], z_mul(A[0], B[0])[1] + z_mul(A[1], B[2])[1]),
        (z_mul(A[0], B[1])[0] + z_mul(A[1], B[3])[0], z_mul(A[0], B[1])[1] + z_mul(A[1], B[3])[1]),
        (z_mul(A[2], B[0])[0] + z_mul(A[3], B[2])[0], z_mul(A[2], B[0])[1] + z_mul(A[3], B[2])[1]),
        (z_mul(A[2], B[1])[0] + z_mul(A[3], B[3])[0], z_mul(A[2], B[1])[1] + z_mul(A[3], B[3])[1]),
    )

def z_inv(A):
    return (A[3], (-A[1][0], -A[1][1]), (-A[2][0], -A[2][1]), A[0])

def z_np(A):
    return np.array(
        [[A[0][0] + A[0][1] * W3, A[1][0] + A[1][1] * W3],
         [A[2][0] + A[2][1] * W3, A[3][0] + A[3][1] * W3]],
        dtype=complex,
    )

ZI = ((1, 0), (0, 0), (0, 0), (1, 0))
ZA = ((1, 0), (1, 0), (0, 0), (1, 0))
ZB = ((1, 0), (0, 0), (0, -1), (1, 0))
ZAi, ZBi = z_inv(ZA), z_inv(ZB)
LAM_WORD = "bABaaBAb"
GEO = {"a": z_np(ZA), "b": z_np(ZB), "A": z_np(ZAi), "B": z_np(ZBi)}


def build_moves(L=6):
    S = {ZI: ""}
    fr = [ZI]
    for _ in range(L):
        nxt = []
        for g in fr:
            for gen, s in ((ZA, "a"), (ZAi, "A"), (ZB, "b"), (ZBi, "B")):
                h = z_mm(g, gen)
                if h not in S:
                    S[h] = S[g] + s
                    nxt.append(h)
        fr = nxt
    rows = {}
    for g, wd in S.items():
        if g[2] != (0, 0):
            rows.setdefault((g[2], g[3]), (g, wd))
    return np.array([z_np(g) for g, _ in rows.values()], dtype=complex), [w for _, w in rows.values()]


MOVES_M, MOVES_W = build_moves(6)


def h3_act(M, z, t):
    q = M[1, 0] * z + M[1, 1]
    den = abs(q) ** 2 + (abs(M[1, 0]) * t) ** 2
    return ((M[0, 0] * z + M[0, 1]) * np.conj(q) + M[0, 0] * np.conj(M[1, 0]) * t * t) / den, t / den


def su2_frame(M, z, t):
    q = M[1, 0] * z + M[1, 1]
    c = M[1, 0]
    nrm = math.sqrt(abs(q) ** 2 + (abs(c) * t) ** 2)
    return np.array([[q, -c * t], [np.conj(c) * t, np.conj(q)]], dtype=complex) / nrm


def build_disjoint_grid(Y, nx, ny):
    # Disjoint irrational offsets (0.61, 0.73) vs producer's (0.37, 0.21)
    z = (
        ((np.arange(nx) + 0.61) / nx)[:, None]
        + 1j * ((np.arange(ny) + 0.73) / ny * 2.0 * SQRT3)[None, :]
    ).ravel()
    zs = np.empty(len(z), dtype=complex)
    ts = np.empty(len(z), dtype=float)
    Us = np.empty((len(z), 2, 2), dtype=complex)
    ops_all = []
    for p, p0 in enumerate(z):
        zz, tt = complex(p0), float(Y)
        Q = np.eye(2, dtype=complex)
        ops = []
        while True:
            D = np.abs(MOVES_M[:, 1, 0] * zz + MOVES_M[:, 1, 1]) ** 2 + (np.abs(MOVES_M[:, 1, 0]) * tt) ** 2
            i = int(np.argmin(D))
            if D[i] > 1.0 - 1e-10:
                na, nb = int(round(zz.real)), int(round(zz.imag / (2.0 * SQRT3)))
                if na == 0 and nb == 0:
                    break
                zz -= na + 2j * SQRT3 * nb
                if nb % 2 != 0:
                    Q = -Q
                ops.append(("s", na, nb))
                continue
            Q = su2_frame(MOVES_M[i], zz, tt) @ Q
            zz, tt = h3_act(MOVES_M[i], zz, tt)
            ops.append(("m", i))
        zs[p], ts[p], Us[p] = zz, tt, Q
        ops_all.append(ops)
    return {"Y": float(Y), "z": z, "zs": zs, "ts": ts, "Us": Us, "ops": ops_all}


def eval_word_mat(wd, R):
    M = np.eye(len(R["a"]), dtype=complex)
    for ch in wd:
        M = M @ R[ch]
    return M


def joint_unitary_diag(Ra, Rlam):
    d = len(Ra)
    H = 0.5 * (Rlam + Rlam.conj().T)
    ev, U = np.linalg.eigh(H)
    blocks = []
    for tgt in (-1.0, 1.0):
        idx = np.where(np.abs(ev - tgt) < 0.5)[0]
        if len(idx) == 0:
            continue
        B = U[:, idx]
        T, Us = schur(B.conj().T @ Ra @ B, output="complex")
        assert np.max(np.abs(T - np.diag(np.diag(T)))) < 1e-11
        blocks.append(B @ Us)
    V = np.hstack(blocks)
    ea = np.diag(V.conj().T @ Ra @ V)
    el = np.diag(V.conj().T @ Rlam @ V)
    def key_ang(z):
        a = float(np.angle(z)) / (2.0 * math.pi)
        return round(a + (1.0 if a < -0.5 + 1e-9 else 0.0), 6)
    ord_j = sorted(range(d), key=lambda j: (key_ang(ea[j]), key_ang(el[j]), j))
    return V[:, ord_j], ea[ord_j], el[ord_j]


def solve_dirac_disjoint(R_in, grid, cut, n_vec=0):
    """Disjoint thin-QR + SVD collocation solver."""
    R = {"a": R_in["a"], "b": R_in["b"], "A": R_in["a"].conj().T, "B": R_in["b"].conj().T}
    d = len(R["a"])
    Rlam = eval_word_mat(LAM_WORD, R)
    Rlam_i = Rlam.conj().T
    V, ea, el = joint_unitary_diag(R["a"], Rlam)
    tm = np.angle(ea) / (2.0 * math.pi)
    tl = np.angle(el) / (2.0 * math.pi)

    Y = grid["Y"]
    K = cut / Y
    mx, my = int(K / (2.0 * math.pi)) + 2, int(K * SQRT3 / math.pi) + 2
    ks = []
    for j in range(d):
        ks.append(np.array([
            complex(2.0 * math.pi * (m + tm[j]), (math.pi / SQRT3) * (n + 0.5 + tl[j]))
            for m in range(-mx, mx + 1)
            for n in range(-my, my + 1)
            if 1e-9 < abs(complex(2.0 * math.pi * (m + tm[j]), (math.pi / SQRT3) * (n + 0.5 + tl[j]))) < K
        ], dtype=complex))

    npts = len(grid["z"])
    cache = {}
    Es = np.empty((npts, d, d), dtype=complex)
    for p, ops in enumerate(grid["ops"]):
        E = np.eye(d, dtype=complex)
        for op in ops:
            if op[0] == "m":
                if op[1] not in cache:
                    cache[op[1]] = eval_word_mat(MOVES_W[op[1]], R)
                E = cache[op[1]] @ E
            else:
                _, na, nb = op
                if na:
                    E = np.linalg.matrix_power(R["A"], na) @ E
                if nb:
                    E = np.linalg.matrix_power(Rlam_i, nb) @ E
        Es[p] = E
    Es_V = np.einsum("ab,nbc,cd->nad", V.conj().T, Es, V, optimize=True)

    def modes(z_arr, t_arr, kj):
        ak = np.abs(kj)
        amp = (t_arr[:, None] / np.sqrt(ak)[None, :]) * np.exp(
            1j * np.real(np.outer(z_arr, np.conj(kj))) - np.outer(t_arr - Y, ak)
        )
        return np.stack([amp, amp * (-1j * kj / ak)[None, :]], axis=1)

    t_Y = np.full(npts, Y)
    X_cols = []
    R_invs = []
    for j in range(d):
        kj = ks[j]
        nj = len(kj)
        MA = modes(grid["z"], t_Y, kj)
        MB = modes(grid["zs"], grid["ts"], kj)
        _, Rj = np.linalg.qr(MA.reshape(2 * npts, nj), mode="reduced")
        Rji = np.linalg.inv(Rj)
        R_invs.append(Rji)
        MAp = np.einsum("nsm,mk->nsk", MA, Rji, optimize=True)
        MBp = np.einsum("nsm,mk->nsk", MB, Rji, optimize=True)
        UMA = np.einsum("nst,ntk->nsk", grid["Us"], MAp, optimize=True)
        diff = -np.einsum("ne,nsk->nsek", Es_V[:, :, j], UMA, optimize=True)
        diff[:, :, j, :] += MBp
        X_cols.append(diff.reshape(2 * d * npts, nj))
    X = np.hstack(X_cols)
    # Disjoint solver step: direct full-matrix scipy.linalg.svd (vs producer's R-only QR + numpy SVD)
    if n_vec <= 0:
        sv = sp_svd(X, compute_uv=False)[::-1]
        return [float(x) for x in sv[:6]], {"V": V, "ea": ea, "el": el, "ks": ks}, None

    _, sv_desc, vh = sp_svd(X, full_matrices=False)
    sv = sv_desc[::-1]
    waves = []
    for iv in range(n_vec):
        u = vh[-(iv + 1)].conj()
        cb = []
        off = 0
        for j in range(d):
            nj = len(ks[j])
            cb.append((R_invs[j] @ u[off : off + nj]) * np.exp(np.abs(ks[j]) * Y))
            off += nj
        waves.append(cb)
    return [float(x) for x in sv[:6]], {"V": V, "ea": ea, "el": el, "ks": ks}, waves


def eval_series(z, t, V, ks, cb):
    d = len(ks)
    out = np.zeros((2, d), dtype=complex)
    for j in range(d):
        kj, cj = ks[j], cb[j]
        ak = np.abs(kj)
        e = cj * (t / np.sqrt(ak)) * np.exp(1j * np.real(z * np.conj(kj)) - ak * t)
        out[0, j] = np.sum(e)
        out[1, j] = np.sum(e * (-1j * kj / ak))
    return out @ V.T


def check_automorphy_disjoint(R, V, ks, cb):
    """Independent out-of-sample automorphy & 3D PDE test at disjoint points."""
    gens = [("a", GEO["a"], R["a"]), ("A", GEO["A"], R["a"].conj().T),
            ("b", GEO["b"], R["b"]), ("B", GEO["B"], R["b"].conj().T)]
    # Disjoint offsets from producer
    offsets = [(complex(-0.14, 0.08), 0.94), (complex(0.16, 0.12), 0.88), (complex(-0.06, -0.18), 0.92)]
    worst = 0.0
    for _, M, rg in gens:
        ctr = (-M[1, 1] / M[1, 0]) if abs(M[1, 0]) > 1e-9 else complex(-0.31, 0.77)
        for dz, t0 in offsets:
            z0 = ctr + dz
            z1, t1 = h3_act(M, z0, t0)
            U = su2_frame(M, z0, t0)
            p0 = eval_series(z0, t0, V, ks, cb)
            p1 = eval_series(z1, t1, V, ks, cb)
            err = float(np.linalg.norm(p1 - U @ p0 @ rg.T) / max(np.linalg.norm(p1), 1e-30))
            worst = max(worst, err)

    z0, t0, h = complex(-0.29, 1.47), 0.95, 1e-4
    def d4(fn):
        return (-fn(2 * h) + 8.0 * fn(h) - 8.0 * fn(-h) + fn(-2 * h)) / (12.0 * h)
    p0 = eval_series(z0, t0, V, ks, cb)
    dx = d4(lambda d_: eval_series(z0 + d_, t0, V, ks, cb))
    dy = d4(lambda d_: eval_series(z0 + 1j * d_, t0, V, ks, cb))
    dt = d4(lambda d_: eval_series(z0, t0 + d_, V, ks, cb))
    s1 = np.array([[0, 1], [1, 0]], complex)
    s2 = np.array([[0, -1j], [1j, 0]], complex)
    s3 = np.array([[1, 0], [0, -1]], complex)
    Dp = 1j * (t0 * (s1 @ dx + s2 @ dy + s3 @ dt) - s3 @ p0)
    pde = float(np.linalg.norm(Dp) / max(np.linalg.norm(p0), 1e-30))
    return worst, pde


def extract_basis_independent_coeffs(meta, waves, k_int_max, split_quaternionic_pair=False):
    """
    Extract exact 100% basis-independent (Haar-invariant) nonzero Fourier coefficients
    (phases included, up to 20 per component) inside the clean interior disk |k| <= k_int_max
    on EVERY unique (non-degenerate, multiplicity-1) (eig_a, eig_lam) eigencomponent.
    Returns (canonical_waves, formatted_tables, unrounded_complex_tables).
    """
    def canon_pi(z):
        x = round(float(np.angle(z) / math.pi), 5)
        if abs(x + 1.0) < 1e-4:
            x = 1.0
        if abs(x) < 1e-4:
            x = 0.0
        return x

    ea, el, ks = meta["ea"], meta["el"], meta["ks"]
    tags = [(canon_pi(a), canon_pi(l)) for a, l in zip(ea, el)]
    counts = {t: tags.count(t) for t in tags}
    unique_js = [j for j, t in enumerate(tags) if counts[t] == 1]
    pi3 = math.pi / 3.0

    # For m = 2 on a quaternionic spinor bundle (5A+ x 3), canonically split the 2D kernel on the unique
    # (0, 0) component into the two opposite-sign k_y cusp modes: Mode 1 kills k+ = (0, +sqrt(3)/2),
    # Mode 2 kills k- = (0, -sqrt(3)/2).
    use_waves = waves
    if split_quaternionic_pair and len(waves) == 2:
        j0 = next(j for j in unique_js if tags[j] == (0.0, 0.0))
        kj = ks[j0] / pi3
        i_m = int(np.argmin(np.abs(kj - complex(0.0, -SQRT3 / 2.0))))
        i_p = int(np.argmin(np.abs(kj - complex(0.0, +SQRT3 / 2.0))))
        M2 = np.array([[waves[0][j0][i_m], waves[1][j0][i_m]],
                       [waves[0][j0][i_p], waves[1][j0][i_p]]], dtype=complex)
        u1 = np.array([M2[1, 1], -M2[1, 0]], dtype=complex)
        u1 /= np.linalg.norm(u1)
        u2 = np.array([-M2[0, 1], M2[0, 0]], dtype=complex)
        u2 /= np.linalg.norm(u2)
        assert abs(np.vdot(u1, u2)) < 1e-6, "Canonical conjugate cusp modes must be orthogonal!"
        use_waves = [
            [u1[0] * waves[0][j] + u1[1] * waves[1][j] for j in range(len(ks))],
            [u2[0] * waves[0][j] + u2[1] * waves[1][j] for j in range(len(ks))],
        ]

    modes_out = []
    raw_out = []
    for w_idx, cb in enumerate(use_waves):
        comps = {}
        comps_raw = {}
        for j in unique_js:
            tag_key = f"eig_a=exp({tags[j][0]:+.4f}i*pi),eig_lam=exp({tags[j][1]:+.4f}i*pi)"
            k_raw = ks[j]
            mask_int = np.abs(k_raw) <= k_int_max
            k_int = k_raw[mask_int] / pi3
            c_int = cb[j][mask_int]
            # Reference amplitude from strictly low-|k| modes (immune to boundary amplification)
            low_mask = np.abs(k_raw[mask_int]) <= 5.5
            m_ref = float(np.max(np.abs(c_int[low_mask]))) if np.any(low_mask) else float(np.max(np.abs(c_int)))
            nz = [
                (round(float(abs(k) ** 2), 6), round(float(np.angle(k)), 6), k, complex(c))
                for k, c in zip(k_int, c_int)
                if abs(c) > 2e-2 * m_ref
            ]
            nz.sort(key=lambda r: (r[0], r[1]))
            c0 = nz[0][3]
            entries = []
            raw_entries = []
            for idx, (n2, _, k, c) in enumerate(nz[:20]):
                cn = c / c0
                ang = float(np.angle(cn))
                raw_entries.append((complex(k), complex(cn)))
                entries.append({
                    "index": idx + 1,
                    "k_over_pi_3": [round(float(k.real), 6), round(float(k.imag), 6)],
                    "norm_sq": round(float(n2), 6),
                    "c_re": round(float(cn.real), 8),
                    "c_im": round(float(cn.imag), 8),
                    "abs_c": round(float(abs(cn)), 8),
                    "abs_c_sq": round(float(abs(cn) ** 2), 8),
                    "phase_over_pi": round(ang / math.pi, 8),
                })
            comps[tag_key] = entries
            comps_raw[tag_key] = raw_entries
        modes_out.append({"mode_index": w_idx + 1, "unique_components": comps})
        raw_out.append({"mode_index": w_idx + 1, "unique_components": comps_raw})
    return use_waves, modes_out, raw_out


def compare_basis_independent_raw(raw1, raw2):
    """Compute max UNROUNDED complex coefficient difference across all unique components and modes."""
    max_diff = 0.0
    total_compared = 0
    for m1, m2 in zip(raw1, raw2):
        assert set(m1["unique_components"].keys()) == set(m2["unique_components"].keys())
        for ck in m1["unique_components"]:
            e1 = m1["unique_components"][ck]
            e2 = m2["unique_components"][ck]
            assert len(e1) == len(e2) and len(e1) >= 4, f"Unexpected count {len(e1)} vs {len(e2)} on {ck}"
            for (k1, c1), (k2, c2) in zip(e1, e2):
                assert abs(k1 - k2) < 1e-5
                max_diff = max(max_diff, abs(c1 - c2))
                total_compared += 1
    assert total_compared >= 20
    return float(max_diff)


# ==============================================================================
# 3. MAIN DISJOINT COUNTERCHECK
# ==============================================================================
def main():
    t0 = time.time()
    print("=" * 84)
    print("AGY-L4 DISJOINT COLD-ROOM COUNTERCHECK (Class Algebra + Haar Scrambling + Disjoint Grid)")
    print("=" * 84, flush=True)

    prod = json.loads(open(PROD_JSON, "r", encoding="utf-8").read())
    assert len(prod["bundles"]) == 42
    assert prod["detected_bundles_count"] == 2 and prod["detected_total_modes"] == 3

    irreps_5, fam_2t = build_disjoint_g160_and_2t()
    print("Disjoint G_160 (PSL(2,Z[w]/4), order 160) & 2T (SL(2,F_3), order 24) irreps built via class algebra!", flush=True)

    def kron_rep(g5, t2):
        return {"a": np.kron(g5["a"], t2["a"]), "b": np.kron(g5["b"], t2["b"])}

    # Precompute disjoint grids at Y = 0.72 and Y = 0.76
    g_ctrl = build_disjoint_grid(0.72, 12, 40)
    g_15_a = build_disjoint_grid(0.72, 9, 32)
    g_15_b = build_disjoint_grid(0.76, 9, 32)
    g_15_null = build_disjoint_grid(0.72, 7, 26)
    g_10_a = build_disjoint_grid(0.72, 11, 36)
    g_10_b = build_disjoint_grid(0.76, 11, 36)
    g_10_null = build_disjoint_grid(0.72, 8, 28)
    g_05_a = build_disjoint_grid(0.72, 9, 30)

    # 1. Calibration controls on disjoint solver (CTRL-1, CTRL-2 + Haar, CTRL-3)
    I1 = np.eye(1, dtype=complex)
    sv_c1, _, _ = solve_dirac_disjoint({"a": I1, "b": I1}, g_ctrl, cut=18.0)
    R_c2 = {"a": -fam_2t["2"]["a"], "b": -fam_2t["2"]["b"]}
    R_c2_scr = scramble_rep(R_c2, seed=4201)
    sv_c2, _, _ = solve_dirac_disjoint(R_c2, g_ctrl, cut=18.0)
    sv_c2_s, _, _ = solve_dirac_disjoint(R_c2_scr, g_ctrl, cut=18.0)
    sv_c3, _, _ = solve_dirac_disjoint({"a": -I1, "b": -I1}, g_ctrl, cut=18.0)
    c2_haar_diff = float(max(abs(a - b) for a, b in zip(sv_c2[:4], sv_c2_s[:4])))
    assert sv_c1[0] < 1e-7 and sv_c1[1] < 1e-7 and sv_c1[2] > 0.5
    assert sv_c2[0] < 1e-7 and sv_c2[1] > 0.5 and c2_haar_diff < 1e-12
    assert sv_c3[0] > 0.5
    print(f"Controls verified: 1x1 sv={sv_c1[:3]}, sign x 2 sv={sv_c2[:2]} (Haar={c2_haar_diff:.2e}), sign x 1 sv={sv_c3[:2]}", flush=True)

    # 2. Detected Bundle #1: 5A+ x 3 (rank 15, m = 2) — Original, Haar-scrambled, and Two Disjoint Heights!
    print("\n--- Countercheck Detected Bundle 1: 5A+ x 3 (rank 15, m = 2) ---", flush=True)
    R_5a3 = kron_rep(irreps_5["5A+"], fam_2t["3"])
    R_5a3_scr = scramble_rep(R_5a3, seed=5301)

    sv_a3_72, m_a3_72, w_a3_72 = solve_dirac_disjoint(R_5a3, g_15_a, cut=16.0, n_vec=2)
    sv_a3_72s, m_a3_72s, w_a3_72s = solve_dirac_disjoint(R_5a3_scr, g_15_a, cut=16.0, n_vec=2)
    sv_a3_76, m_a3_76, w_a3_76 = solve_dirac_disjoint(R_5a3, g_15_b, cut=16.0, n_vec=2)

    haar_sv_diff_5a3 = float(max(abs(a - b) for a, b in zip(sv_a3_72[:4], sv_a3_72s[:4])))
    w_a3_72_can, tab_a3_72, raw_a3_72 = extract_basis_independent_coeffs(m_a3_72, w_a3_72, k_int_max=11.5, split_quaternionic_pair=True)
    _, tab_a3_72s, raw_a3_72s = extract_basis_independent_coeffs(m_a3_72s, w_a3_72s, k_int_max=11.5, split_quaternionic_pair=True)
    _, tab_a3_76, raw_a3_76 = extract_basis_independent_coeffs(m_a3_76, w_a3_76, k_int_max=11.5, split_quaternionic_pair=True)

    haar_coeff_diff_5a3 = compare_basis_independent_raw(raw_a3_72, raw_a3_72s)
    dual_y_coeff_diff_5a3 = compare_basis_independent_raw(raw_a3_72, raw_a3_76)
    auto_a3_1, pde_a3_1 = check_automorphy_disjoint(R_5a3, m_a3_72["V"], m_a3_72["ks"], w_a3_72_can[0])
    auto_a3_2, pde_a3_2 = check_automorphy_disjoint(R_5a3, m_a3_72["V"], m_a3_72["ks"], w_a3_72_can[1])

    m_5a3_computed = int(sum(1 for a, b in zip(sv_a3_72, sv_a3_76) if a < 1e-6 and b < 1e-6))
    assert m_5a3_computed == 2 and sv_a3_72[m_5a3_computed] > 0.5 and sv_a3_76[m_5a3_computed] > 0.5
    assert haar_sv_diff_5a3 < 1e-11 and haar_coeff_diff_5a3 < 1e-9 and dual_y_coeff_diff_5a3 < 1e-3
    assert auto_a3_1 < 1e-7 and auto_a3_2 < 1e-7 and pde_a3_1 < 1e-11 and pde_a3_2 < 1e-11
    print(f"  5A+ x 3 Y=0.72 sv={sv_a3_72[:3]}, Y=0.76 sv={sv_a3_76[:3]} (computed m={m_5a3_computed})", flush=True)
    print(f"  Haar sv diff={haar_sv_diff_5a3:.2e}, unrounded Haar coeff+phase diff={haar_coeff_diff_5a3:.2e}, dual-Y coeff+phase diff={dual_y_coeff_diff_5a3:.2e}", flush=True)
    print(f"  Out-of-sample auto=({auto_a3_1:.2e}, {auto_a3_2:.2e}), pde=({pde_a3_1:.2e}, {pde_a3_2:.2e})", flush=True)

    # Print Mode 1 & Mode 2 across ALL unique 1D components
    for mode_rec in tab_a3_72:
        for ck, entries in mode_rec["unique_components"].items():
            print(f"  5A+ x 3 Mode {mode_rec['mode_index']} [{ck}] ({len(entries)} basis-independent interior nz coeffs):", flush=True)
            for r in entries:
                print(
                    f"    #{r['index']:02d} k/(pi/3)=({r['k_over_pi_3'][0]:+8.4f},{r['k_over_pi_3'][1]:+8.4f}) "
                    f"|k|^2={r['norm_sq']:6.2f} | c=({r['c_re']:+10.6f},{r['c_im']:+10.6f}i) "
                    f"|c|^2={r['abs_c_sq']:9.6f} ph/pi={r['phase_over_pi']:+9.6f}",
                    flush=True,
                )

    # 3. Detected Bundle #2: 5A- x 2 (rank 10) — Original, Haar-scrambled, and Two Disjoint Heights!
    print("\n--- Countercheck Detected Bundle 2: 5A- x 2 (rank 10) ---", flush=True)
    R_5a2 = kron_rep(irreps_5["5A-"], fam_2t["2"])
    R_5a2_scr = scramble_rep(R_5a2, seed=5201)

    sv_a2_72, m_a2_72, w_a2_72 = solve_dirac_disjoint(R_5a2, g_10_a, cut=17.5, n_vec=1)
    sv_a2_72s, m_a2_72s, w_a2_72s = solve_dirac_disjoint(R_5a2_scr, g_10_a, cut=17.5, n_vec=1)
    sv_a2_76, m_a2_76, w_a2_76 = solve_dirac_disjoint(R_5a2, g_10_b, cut=17.5, n_vec=1)

    haar_sv_diff_5a2 = float(max(abs(a - b) for a, b in zip(sv_a2_72[:4], sv_a2_72s[:4])))
    w_a2_72_can, tab_a2_72, raw_a2_72 = extract_basis_independent_coeffs(m_a2_72, w_a2_72, k_int_max=14.5, split_quaternionic_pair=False)
    _, tab_a2_72s, raw_a2_72s = extract_basis_independent_coeffs(m_a2_72s, w_a2_72s, k_int_max=14.5, split_quaternionic_pair=False)
    _, tab_a2_76, raw_a2_76 = extract_basis_independent_coeffs(m_a2_76, w_a2_76, k_int_max=14.5, split_quaternionic_pair=False)

    haar_coeff_diff_5a2 = compare_basis_independent_raw(raw_a2_72, raw_a2_72s)
    dual_y_coeff_diff_5a2 = compare_basis_independent_raw(raw_a2_72, raw_a2_76)
    auto_a2, pde_a2 = check_automorphy_disjoint(R_5a2, m_a2_72["V"], m_a2_72["ks"], w_a2_72_can[0])

    m_5a2_computed = int(sum(1 for a, b in zip(sv_a2_72, sv_a2_76) if a < 1e-6 and b < 1e-6))
    assert m_5a2_computed == 1 and sv_a2_72[m_5a2_computed] > 0.5 and sv_a2_76[m_5a2_computed] > 0.5
    assert haar_sv_diff_5a2 < 1e-11 and haar_coeff_diff_5a2 < 1e-9 and dual_y_coeff_diff_5a2 < 1e-3
    assert auto_a2 < 1e-7 and pde_a2 < 1e-11
    print(f"  5A- x 2 Y=0.72 sv={sv_a2_72[:3]}, Y=0.76 sv={sv_a2_76[:3]} (computed m={m_5a2_computed})", flush=True)
    print(f"  Haar sv diff={haar_sv_diff_5a2:.2e}, unrounded Haar coeff+phase diff={haar_coeff_diff_5a2:.2e}, dual-Y coeff+phase diff={dual_y_coeff_diff_5a2:.2e}", flush=True)
    print(f"  Out-of-sample auto={auto_a2:.2e}, pde={pde_a2:.2e}", flush=True)

    for ck, entries in tab_a2_72[0]["unique_components"].items():
        print(f"  5A- x 2 Mode 1 [{ck}] ({len(entries)} basis-independent interior coeffs):", flush=True)
        for r in entries:
            print(
                f"    #{r['index']:02d} k/(pi/3)=({r['k_over_pi_3'][0]:+8.4f},{r['k_over_pi_3'][1]:+8.4f}) "
                f"|k|^2={r['norm_sq']:6.2f} | c=({r['c_re']:+10.6f},{r['c_im']:+10.6f}i) "
                f"|c|^2={r['abs_c_sq']:9.6f} ph/pi={r['phase_over_pi']:+9.6f}",
                flush=True,
            )

    # 4. Disjoint Null-Bundle Spot Checks across ALL ranks (5, 10, 15) + Haar scrambling!
    print("\n--- Countercheck 6 Representative Null Bundles Across Ranks 5, 10, 15 (with Haar Scrambling) ---", flush=True)
    null_specs = [
        ("5B- x 1'", "5B-", "1'", g_05_a,    13.0, 6001),
        ("5C- x 1'", "5C-", "1'", g_05_a,    13.0, 6002),
        ("5A+ x 2",  "5A+", "2",  g_10_null, 12.0, 6003),
        ("5B+ x 2'", "5B+", "2'", g_10_null, 12.0, 6004),
        ("5A- x 3",  "5A-", "3",  g_15_null, 11.0, 6005),
        ("5B- x 3",  "5B-", "3",  g_15_null, 11.0, 6006),
    ]
    prod_by_id = {b["bundle_id"]: b for b in prod["bundles"]}
    null_out = []
    for bid, gn, tn, gr, cut_n, sd in null_specs:
        Rn = kron_rep(irreps_5[gn], fam_2t[tn])
        Rn_s = scramble_rep(Rn, seed=sd)
        sv_n, _, _ = solve_dirac_disjoint(Rn, gr, cut=cut_n)
        sv_ns, _, _ = solve_dirac_disjoint(Rn_s, gr, cut=cut_n)
        hdiff = float(max(abs(a - b) for a, b in zip(sv_n[:4], sv_ns[:4])))
        prod_sv1_s1 = prod_by_id[bid]["stage1"]["sv"][0]
        prod_sv1_s2 = prod_by_id[bid]["stage2"]["sv"][0]
        # Disjoint height Y=0.72 must sit cleanly near Stage 1 (Y=0.74) / Stage 2 (Y=0.70) null band!
        assert sv_n[0] > 0.35 and hdiff < 1e-11
        assert abs(sv_n[0] - 0.5 * (prod_sv1_s1 + prod_sv1_s2)) < 0.03
        print(f"  NULL {bid:10s} (rk={len(Rn['a']):2d}): sv={sv_n[:3]} (prod S1/S2={prod_sv1_s1:.4f}/{prod_sv1_s2:.4f}) | Haar diff={hdiff:.2e}", flush=True)
        null_out.append({
            "bundle_id": bid,
            "rank": len(Rn["a"]),
            "sv": sv_n[:4],
            "prod_sv1_s1": prod_sv1_s1,
            "prod_sv1_s2": prod_sv1_s2,
            "haar_sv_diff": hdiff,
        })

    # 5. Direct Numerical Cross-Check of Producer JSON Unique-Component Coefficients vs Countercheck!
    # Check 5A- x 2 unique component j=2 (eig_a = exp(-i*pi/3), eig_lam = -1): modes #01, #11, #12 in producer JSON!
    prod_dw = {x["bundle_id"]: x for x in prod["detected_waves"]}
    prod_5a2_j2 = [r for r in prod_dw["5A- x 2"]["waves"][0]["first_20_nonzero_coeffs"] if r["component_j"] == 2]
    cc_5a2_m = next(v for k, v in tab_a2_72[0]["unique_components"].items() if "eig_a=exp(-0.3333i*pi)" in k)
    p_c0 = complex(prod_5a2_j2[0]["c_re"], prod_5a2_j2[0]["c_im"])
    prod_vs_cc_5a2_diff = 0.0
    for r_p in prod_5a2_j2:
        cp = complex(r_p["c_re"], r_p["c_im"]) / p_c0
        match = [rc for rc in cc_5a2_m if abs(rc["k_over_pi_3"][0] - r_p["k_over_pi_3"][0]) < 1e-4 and abs(rc["k_over_pi_3"][1] - r_p["k_over_pi_3"][1]) < 1e-4]
        assert len(match) == 1
        prod_vs_cc_5a2_diff = max(prod_vs_cc_5a2_diff, abs(cp - complex(match[0]["c_re"], match[0]["c_im"])))
    assert prod_vs_cc_5a2_diff < 1e-5

    # Check 5A+ x 3 unique component j=7 (eig_a = +1, eig_lam = +1): #03 and #16 ratio == +i in producer JSON!
    prod_vs_cc_5a3_diff = 0.0
    for wi in (0, 1):
        p_j7 = [r for r in prod_dw["5A+ x 3"]["waves"][wi]["first_20_nonzero_coeffs"] if r["component_j"] == 7]
        assert len(p_j7) == 2
        ratio_p = complex(p_j7[1]["c_re"], p_j7[1]["c_im"]) / complex(p_j7[0]["c_re"], p_j7[0]["c_im"])
        cc_j0 = next(v for k, v in tab_a3_72[wi]["unique_components"].items() if "eig_a=exp(+0.0000i*pi)" in k)
        ratio_cc = complex(cc_j0[1]["c_re"], cc_j0[1]["c_im"]) / complex(cc_j0[0]["c_re"], cc_j0[0]["c_im"])
        prod_vs_cc_5a3_diff = max(prod_vs_cc_5a3_diff, abs(ratio_p - ratio_cc))
    assert prod_vs_cc_5a3_diff < 1e-5
    print(f"\nDirect producer-JSON vs disjoint-countercheck coefficient+phase cross-check: 5A+x3 diff={prod_vs_cc_5a3_diff:.2e}, 5A-x2 diff={prod_vs_cc_5a2_diff:.2e}", flush=True)

    elapsed = time.time() - t0
    print("\n" + "=" * 84)
    print(f"COUNTERCHECK COMPLETE ({elapsed:.1f}s): ALL DISJOINT & HAAR-SCRAMBLED CHECKS VERIFIED!")
    print("=" * 84, flush=True)

    payload = {
        "elapsed_seconds": round(elapsed, 2),
        "disjoint_methods": [
            "G_160 irreps from PSL(2, Z[w]/(4)) class-algebra diagonalization + central-idempotent projection",
            "2T irreps from SL(2, F_3) class-algebra diagonalization + central-idempotent projection",
            "Disjoint collocation heights (Y=0.72, Y=0.76), disjoint grid offsets (0.61, 0.73), direct full-matrix scipy.linalg.svd",
            "Explicit Mezzadri Haar unitary basis scrambling U rho U^H on all controls, hits, and null samples",
        ],
        "controls": {
            "1x1_sv": sv_c1[:4],
            "sign_x_2_sv": sv_c2[:4],
            "sign_x_2_haar_sv_diff": c2_haar_diff,
            "sign_x_1_sv": sv_c3[:4],
        },
        "producer_json_cross_check": {
            "5Aplus_x_3_unique_comp_phase_ratio_diff": prod_vs_cc_5a3_diff,
            "5Aminus_x_2_unique_comp_coeff_phase_diff": prod_vs_cc_5a2_diff,
        },
        "detected_5Aplus_x_3": {
            "rank": len(R_5a3["a"]),
            "zero_modes": m_5a3_computed,
            "cut": 16.0,
            "Y_072_sv": sv_a3_72[:4],
            "Y_076_sv": sv_a3_76[:4],
            "haar_sv_diff": haar_sv_diff_5a3,
            "haar_coeff_phase_diff_unrounded": haar_coeff_diff_5a3,
            "dual_Y_coeff_phase_diff_unrounded": dual_y_coeff_diff_5a3,
            "out_of_sample_auto_err": [auto_a3_1, auto_a3_2],
            "pde_rel_err": [pde_a3_1, pde_a3_2],
            "basis_independent_interior_coeffs_Y072": tab_a3_72,
        },
        "detected_5Aminus_x_2": {
            "rank": len(R_5a2["a"]),
            "zero_modes": m_5a2_computed,
            "cut": 17.5,
            "Y_072_sv": sv_a2_72[:4],
            "Y_076_sv": sv_a2_76[:4],
            "haar_sv_diff": haar_sv_diff_5a2,
            "haar_coeff_phase_diff_unrounded": haar_coeff_diff_5a2,
            "dual_Y_coeff_phase_diff_unrounded": dual_y_coeff_diff_5a2,
            "out_of_sample_auto_err": auto_a2,
            "pde_rel_err": pde_a2,
            "basis_independent_interior_coeffs_Y072": tab_a2_72,
        },
        "null_bundle_spot_checks": null_out,
    }
    with open(OUT_JSON, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)
    print(f"Wrote {OUT_JSON}", flush=True)


if __name__ == "__main__":
    main()
