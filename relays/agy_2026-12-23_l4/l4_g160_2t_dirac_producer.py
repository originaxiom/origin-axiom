#!/usr/bin/env python3
"""
AGY-L4 Producer (M48 / P-889): Blind Pure Listening for Zero-Energy Dirac Waves
on the 42 New Flat Bundles (G_160 5D irreps x 2T irreps) of the Figure-Eight
Knot Complement (m004).

Protocol strictly frozen prior to execution in EXPECTATIONS_AGY_L4.md (commit e5b9361e8).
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
from scipy.linalg import schur

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_JSON = os.path.join(HERE, "l4_g160_2t_dirac_results.json")

SQRT3 = math.sqrt(3.0)
W3 = complex(-0.5, SQRT3 / 2.0)  # exp(2*pi*i/3), w^2 + w + 1 = 0

# ==============================================================================
# 1. EXACT Z[w] AND Z[w]/(4) ARITHMETIC FOR Gamma_{m004} AND G_160 = 2^4 : D_5
# ==============================================================================
def z_add(x, y):
    return (x[0] + y[0], x[1] + y[1])

def z_neg(x):
    return (-x[0], -x[1])

def z_mul(x, y):
    a, b = x
    c, d = y
    return (a * c - b * d, a * d + b * c - b * d)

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
        [
            [A[0][0] + A[0][1] * W3, A[1][0] + A[1][1] * W3],
            [A[2][0] + A[2][1] * W3, A[3][0] + A[3][1] * W3],
        ],
        dtype=complex,
    )

ZI = ((1, 0), (0, 0), (0, 0), (1, 0))
ZA = ((1, 0), (1, 0), (0, 0), (1, 0))
ZB = ((1, 0), (0, 0), (0, -1), (1, 0))
ZAi = z_inv(ZA)
ZBi = z_inv(ZB)

# Verify exact figure-eight knot relation a * w = w * b where w = b A B a
ZW = z_mm(z_mm(ZB, ZAi), z_mm(ZBi, ZA))
assert z_mm(ZA, ZW) == z_mm(ZW, ZB), "Exact SL(2, Z[w]) figure-eight relation failed!"

# Exact geometric longitude: lam = w * a * B * A * b = b A B a a B A b = -[[1, 2*i*sqrt(3)], [0, 1]]
LAM_WORD = "bABaaBAb"
ZLAM = z_mm(ZW, z_mm(ZA, z_mm(ZBi, z_mm(ZAi, ZB))))
assert ZLAM == ((-1, 0), (-2, -4), (0, 0), (-1, 0)), f"Unexpected longitude {ZLAM}"
assert z_mm(ZA, ZLAM) == z_mm(ZLAM, ZA), "Longitude must commute with meridian!"


def psl4_canon(A):
    m = tuple((x[0] % 4, x[1] % 4) for x in A)
    n = tuple(((-x[0]) % 4, (-x[1]) % 4) for x in A)
    return min(m, n)

def p4_mul(X, Y):
    return psl4_canon(z_mm(X, Y))

def p4_inv(X):
    return psl4_canon(z_inv(X))


def build_g160_and_5d_irreps():
    """Construct G_160 = im(Gamma_m004 -> PSL(2, Z[w]/(4))) and its 6 exact 5D irreps."""
    I_p = psl4_canon(ZI)
    a_p = psl4_canon(ZA)
    b_p = psl4_canon(ZB)
    A_p = psl4_canon(ZAi)
    B_p = psl4_canon(ZBi)

    G = {I_p: 0}
    elems = [I_p]
    words = {I_p: ""}
    q = deque([I_p])
    while q:
        g = q.popleft()
        for sym, gen in (("a", a_p), ("b", b_p), ("A", A_p), ("B", B_p)):
            h = p4_mul(g, gen)
            if h not in G:
                G[h] = len(elems)
                elems.append(h)
                words[h] = words[g] + sym
                q.append(h)
    assert len(elems) == 160, f"Expected |G_160| = 160, got {len(elems)}"

    def elem_order(g):
        x = g
        k = 1
        while x != I_p:
            x = p4_mul(x, g)
            k += 1
        return k

    # Canonical conjugacy classes ordered by (order, size, len(word), word)
    unseen = set(elems)
    cclasses = []
    while unseen:
        rep = min(unseen, key=lambda x: (len(words[x]), words[x]))
        cc = {p4_mul(p4_mul(g, rep), p4_inv(g)) for g in elems}
        cclasses.append((elem_order(rep), len(cc), words[rep] or "1", rep, cc))
        unseen -= cc
    cclasses.sort(key=lambda x: (x[0], x[1], len(x[2]), x[2]))
    assert len(cclasses) == 10

    # Kernel N = ker(mod 2) = (Z/2)^4
    N = [g for g in elems if tuple((x[0] % 2, x[1] % 2) for x in g) == ((1, 0), (0, 0), (0, 0), (1, 0))]
    assert len(N) == 16
    assert all(p4_mul(x, x) == I_p for x in N)
    assert all(p4_mul(x, y) == p4_mul(y, x) for x in N for y in N)

    basis = []
    span = {I_p}
    for x in N:
        if x not in span:
            basis.append(x)
            span = span | {p4_mul(s, x) for s in span}
    assert len(basis) == 4 and len(span) == 16

    n_to_vec = {}
    for bits in range(16):
        g = I_p
        for i in range(4):
            if (bits >> i) & 1:
                g = p4_mul(g, basis[i])
        n_to_vec[g] = bits

    def act_char(g, u):
        gi = p4_inv(g)
        up = 0
        for i in range(4):
            img = n_to_vec[p4_mul(p4_mul(gi, basis[i]), g)]
            if bin(u & img).count("1") % 2:
                up |= (1 << i)
        return up

    unseen_u = set(range(1, 16))
    orbits = []
    while unseen_u:
        u0 = min(unseen_u)
        orb = sorted({act_char(g, u0) for g in elems})
        orbits.append(orb)
        unseen_u -= set(orb)
    assert [len(o) for o in orbits] == [5, 5, 5]

    raw_irreps = []
    for orb in orbits:
        u0 = orb[0]
        stab = [g for g in elems if act_char(g, u0) == u0]
        assert len(stab) == 32
        t = next(g for g in stab if g not in N)
        t2 = p4_mul(t, t)
        assert bin(u0 & n_to_vec[t2]).count("1") % 2 == 0, "Expected split extension chi(t^2)=+1"

        cosets = []
        covered = set()
        for g in elems:
            if g not in covered:
                cosets.append(g)
                for h in stab:
                    covered.add(p4_mul(g, h))
        assert len(cosets) == 5

        for sign in (+1, -1):
            chi_ext = {}
            for n in N:
                c = -1.0 if (bin(u0 & n_to_vec[n]).count("1") % 2) else 1.0
                chi_ext[n] = c
                chi_ext[p4_mul(n, t)] = c * sign

            def make_mat(g, ce=chi_ext, cs=cosets):
                M = np.zeros((5, 5), dtype=complex)
                for j, rj in enumerate(cs):
                    grj = p4_mul(g, rj)
                    for i, ri in enumerate(cs):
                        h = p4_mul(p4_inv(ri), grj)
                        if h in ce:
                            M[i, j] = ce[h]
                            break
                return M

            Ra = make_mat(a_p)
            Rb = make_mat(b_p)
            # Verify unitarity and exact figure-eight relator
            assert np.max(np.abs(Ra @ Ra.conj().T - np.eye(5))) < 1e-13
            assert np.max(np.abs(Rb @ Rb.conj().T - np.eye(5))) < 1e-13
            RA = Ra.conj().T
            RB = Rb.conj().T
            Rw = Rb @ RA @ RB @ Ra
            assert np.max(np.abs(Ra @ Rw - Rw @ Rb)) < 1e-13

            chars_all = [complex(np.trace(make_mat(g))) for g in elems]
            row = [int(round(np.trace(make_mat(cc[3])).real)) for cc in cclasses]
            fs = sum(np.trace(make_mat(p4_mul(g, g))).real for g in elems) / len(elems)
            fs_int = int(round(fs))
            assert abs(fs - fs_int) < 1e-12
            raw_irreps.append({"row": row, "Ra": Ra, "Rb": Rb, "chars": chars_all, "FS": fs_int})

    # Verify exact Schur pairwise orthogonality across all 6 5D irreps
    for i in range(6):
        for j in range(6):
            ip = sum(np.conj(raw_irreps[i]["chars"][k]) * raw_irreps[j]["chars"][k] for k in range(160)) / 160.0
            assert abs(ip - (1.0 if i == j else 0.0)) < 1e-12

    # Canonical naming matching EXPECTATIONS_AGY_L4.md character rows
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
        matches = [r for r in raw_irreps if r["row"] == erow]
        assert len(matches) == 1, f"Canonical label {name} failed unique match!"
        irreps_5[name] = {
            "a": matches[0]["Ra"],
            "b": matches[0]["Rb"],
            "row": erow,
            "FS": matches[0]["FS"],
        }
    return irreps_5, [(c[0], c[1], c[2]) for c in cclasses]


def build_2t_irreps():
    """Construct all 7 irreducible representations of 2T = SL(2, F_3) via Gamma_m004."""
    def qmat(a, b, c, d):
        return np.array([[a + 1j * b, c + 1j * d], [-c + 1j * d, a - 1j * b]], dtype=complex)

    el = [qmat(x, y, z, t) for x in (0.5, -0.5) for y in (0.5, -0.5) for z in (0.5, -0.5) for t in (0.5, -0.5)]
    order3 = [e for e in el if abs(np.trace(e) + 1.0) < 1e-9]
    T2a = order3[0]
    T2b = None
    for e in order3:
        if np.allclose(e, T2a):
            continue
        w = e @ T2a.conj().T @ e.conj().T @ T2a
        if np.allclose(T2a @ w, w @ e):
            T2b = e
            break
    assert T2b is not None

    # Verify group order 24 and record explicit words for every element g in 2T
    def gkey(M):
        return tuple(np.round(M.ravel().real, 5)) + tuple(np.round(M.ravel().imag, 5))
    G24_words = {gkey(np.eye(2)): ""}
    q = deque([(np.eye(2, dtype=complex), "")])
    while q:
        g, wd = q.popleft()
        for sym, gen in (("a", T2a), ("b", T2b), ("A", T2a.conj().T), ("B", T2b.conj().T)):
            h = g @ gen
            kh = gkey(h)
            if kh not in G24_words:
                G24_words[kh] = wd + sym
                q.append((h, wd + sym))
    assert len(G24_words) == 24
    all_2t_words = list(G24_words.values())

    # Adjoint 3D representation
    paulis = [
        np.array([[0, 1], [1, 0]], dtype=complex),
        np.array([[0, -1j], [1j, 0]], dtype=complex),
        np.array([[1, 0], [0, -1]], dtype=complex),
    ]
    def adj(M):
        Mi = M.conj().T
        return np.array([[np.trace(p @ M @ q @ Mi) / 2.0 for q in paulis] for p in paulis], dtype=complex)

    I1 = np.eye(1, dtype=complex)
    raw_fam = {
        "1":   {"a": I1, "b": I1},
        "1'":  {"a": W3 * I1, "b": W3 * I1},
        "1''": {"a": (W3 ** 2) * I1, "b": (W3 ** 2) * I1},
        "2":   {"a": T2a, "b": T2b},
        "2'":  {"a": W3 * T2a, "b": W3 * T2b},
        "2''": {"a": (W3 ** 2) * T2a, "b": (W3 ** 2) * T2b},
        "3":   {"a": adj(T2a), "b": adj(T2b)},
    }
    fam = {}
    for name, rep in raw_fam.items():
        Ra, Rb = rep["a"], rep["b"]
        d = len(Ra)
        assert np.max(np.abs(Ra @ Ra.conj().T - np.eye(d))) < 1e-13
        assert np.max(np.abs(Rb @ Rb.conj().T - np.eye(d))) < 1e-13
        Rw = Rb @ Ra.conj().T @ Rb.conj().T @ Ra
        assert np.max(np.abs(Ra @ Rw - Rw @ Rb)) < 1e-13
        R_full = {"a": Ra, "b": Rb, "A": Ra.conj().T, "B": Rb.conj().T}
        # Compute Frobenius-Schur indicator directly from all 24 group elements (Guardrail 2!)
        fs_val = sum(np.trace(eval_word(wd + wd, R_full)) for wd in all_2t_words) / 24.0
        fs_int = int(round(fs_val.real))
        assert abs(fs_val - fs_int) < 1e-12, f"Non-integer FS={fs_val} for 2T irrep {name}"
        fam[name] = {"a": Ra, "b": Rb, "FS": fs_int}
    return fam


def eval_word(word, R):
    d = len(R["a"])
    M = np.eye(d, dtype=complex)
    for ch in word:
        M = M @ R[ch]
    return M


def tensor_rep(R1, R2):
    Ra = np.kron(R1["a"], R2["a"])
    Rb = np.kron(R1["b"], R2["b"])
    return {"a": Ra, "b": Rb, "A": Ra.conj().T, "B": Rb.conj().T}


def simultaneous_unitary_diag(Ra, Rlam):
    """Exact orthonormal joint eigenbasis V (V^H V = I) for commuting unitary (Ra, Rlam) with Rlam^2 = I."""
    d = len(Ra)
    assert np.max(np.abs(Ra @ Rlam - Rlam @ Ra)) < 1e-12
    assert np.max(np.abs(Rlam @ Rlam - np.eye(d))) < 1e-12
    H_lam = 0.5 * (Rlam + Rlam.conj().T)
    evals_l, U_l = np.linalg.eigh(H_lam)
    cols = []
    for target in (-1.0, 1.0):
        idx = np.where(np.abs(evals_l - target) < 0.5)[0]
        if len(idx) == 0:
            continue
        B = U_l[:, idx]
        Ra_sub = B.conj().T @ Ra @ B
        # Schur form of unitary matrix is strictly diagonal with exact unitary U_sub
        T_sub, U_sub = schur(Ra_sub, output="complex")
        assert np.max(np.abs(T_sub - np.diag(np.diag(T_sub)))) < 1e-11
        cols.append(B @ U_sub)
    V = np.hstack(cols)
    assert np.max(np.abs(V.conj().T @ V - np.eye(d))) < 1e-12
    Da = V.conj().T @ Ra @ V
    Dl = V.conj().T @ Rlam @ V
    assert np.max(np.abs(Da - np.diag(np.diag(Da)))) < 1e-11
    assert np.max(np.abs(Dl - np.diag(np.diag(Dl)))) < 1e-11
    ea = np.diag(Da)
    el = np.diag(Dl)
    # Canonical deterministic ordering of eigencomponents by (angle(ea), angle(el))
    # so component indices are clean and reproducible
    def canon_ang(z):
        ang = float(np.angle(z)) / (2.0 * math.pi)
        if ang < -0.5 + 1e-9:
            ang += 1.0
        return round(ang, 6)
    order = sorted(range(d), key=lambda j: (canon_ang(ea[j]), canon_ang(el[j]), j))
    V = V[:, order]
    ea = ea[order]
    el = el[order]
    return V, ea, el


# ==============================================================================
# 2. GEOMETRY-ONLY FORD DOMAIN REDUCTION CACHE (SHARED ACROSS ALL 42 BUNDLES)
# ==============================================================================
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
    # Deduplicate by lower row (c, d) with c != 0 (determines isometric sphere)
    rows = {}
    for g, wd in S.items():
        if g[2] != (0, 0):
            rows.setdefault((g[2], g[3]), (g, wd))
    mats = np.array([z_to_np(g) for g, _ in rows.values()], dtype=complex)
    words = [wd for _, wd in rows.values()]
    return mats, words


FORD_MATS, FORD_WORDS = build_ford_moves(max_len=6)
GEO_REP = {"a": z_to_np(ZA), "b": z_to_np(ZB), "A": z_to_np(ZAi), "B": z_to_np(ZBi)}


def move_h3(M, z, t):
    q = M[1, 0] * z + M[1, 1]
    denom = abs(q) ** 2 + (abs(M[1, 0]) * t) ** 2
    zp = ((M[0, 0] * z + M[0, 1]) * np.conj(q) + M[0, 0] * np.conj(M[1, 0]) * t * t) / denom
    return zp, t / denom


def frame_su2(M, z, t):
    q = M[1, 0] * z + M[1, 1]
    c = M[1, 0]
    nrm = math.sqrt(abs(q) ** 2 + (abs(c) * t) ** 2)
    return np.array([[q, -c * t], [np.conj(c) * t, np.conj(q)]], dtype=complex) / nrm


def build_grid_reduction(Y, nx, ny):
    """Precompute exact Ford-domain reduction (z -> z*, t*, spinor frame U, move list) ONCE per grid."""
    z_grid = (
        ((np.arange(nx) + 0.37) / nx)[:, None]
        + 1j * ((np.arange(ny) + 0.21) / ny * 2.0 * SQRT3)[None, :]
    ).ravel()
    zs = np.empty(len(z_grid), dtype=complex)
    ts = np.empty(len(z_grid), dtype=float)
    Us = np.empty((len(z_grid), 2, 2), dtype=complex)
    ops_list = []  # list of ('m', idx) or ('s', na, nb) in left-multiplication order!

    max_geo_err = 0.0
    max_frame_err = 0.0
    moved_count = 0
    for idx_p, p0 in enumerate(z_grid):
        zz = complex(p0)
        tt = float(Y)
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
                # G_shift = a^(-na) * lam^(-nb)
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
        # Exact consistency verification of accumulated SL(2, C) element!
        z_chk, t_chk = move_h3(G_tot, p0, Y)
        U_chk = frame_su2(G_tot, p0, Y)
        max_geo_err = max(max_geo_err, abs(z_chk - zz), abs(t_chk - tt))
        max_frame_err = max(max_frame_err, float(np.max(np.abs(U_chk - Q))))
        if tt > Y * (1.0 + 1e-9):
            moved_count += 1
        zs[idx_p] = zz
        ts[idx_p] = tt
        Us[idx_p] = Q
        ops_list.append(ops)
    assert max_geo_err < 1e-11 and max_frame_err < 1e-11, f"Reduction mismatch: {max_geo_err}, {max_frame_err}"
    return {
        "Y": float(Y),
        "nx": int(nx),
        "ny": int(ny),
        "z": z_grid,
        "zs": zs,
        "ts": ts,
        "Us": Us,
        "ops": ops_list,
        "moved_fraction": float(moved_count / len(z_grid)),
    }


# ==============================================================================
# 3. EXACT LAMBDA = 0 DIRAC COLLOCATION ENGINE (BLOCK-QR PRECONDITIONED)
# ==============================================================================
def eval_bundle_collocation(R, grid, cut, q=6, return_vectors=0):
    """
    Solve D psi = 0 on (m004, R) via exact exponential cusp modes and block-QR preconditioning.
    Returns (smallest q singular values, metadata, optional list of wave coefficient dicts).
    """
    R_full = {
        "a": np.asarray(R["a"], dtype=complex),
        "b": np.asarray(R["b"], dtype=complex),
    }
    R_full["A"] = R_full["a"].conj().T
    R_full["B"] = R_full["b"].conj().T
    d = len(R_full["a"])
    Rlam = eval_word(LAM_WORD, R_full)
    Rlam_inv = Rlam.conj().T

    V, ea, el = simultaneous_unitary_diag(R_full["a"], Rlam)
    tm = np.angle(ea) / (2.0 * math.pi)
    tl = np.angle(el) / (2.0 * math.pi)

    Y = grid["Y"]
    K = cut / Y
    mx = int(K / (2.0 * math.pi)) + 2
    my = int(K * SQRT3 / math.pi) + 2

    ks = []
    n_cusp_periodic = 0
    for j in range(d):
        # Check if (m=0, n=0) hits k=0 (i.e. ea=+1 and el=-1)
        if abs(ea[j] - 1.0) < 1e-9 and abs(el[j] + 1.0) < 1e-9:
            n_cusp_periodic += 1
        arr = []
        for m in range(-mx, mx + 1):
            kx = 2.0 * math.pi * (m + tm[j])
            for n in range(-my, my + 1):
                ky = (math.pi / SQRT3) * (n + 0.5 + tl[j])
                kval = complex(kx, ky)
                ak = abs(kval)
                if 1e-9 < ak < K:
                    arr.append(kval)
        ks.append(np.array(arr, dtype=complex))

    # Evaluate bundle holonomy E_p for every grid point using cached move matrices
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

    # Transform Es into the orthonormal peripheral eigenbasis V: E_tilde = V^H E V
    # Since columns j live strictly on basis vector e_j in this basis:
    # A is strictly block-diagonal across j = 0..d-1!
    Vh = V.conj().T
    Es_V = np.einsum("ab,nbc,cd->nad", Vh, Es, V, optimize=True)

    # Exact lambda = 0 cusp modes:
    # phi_k(z, t) = t * |k|^(-1/2) * exp(i Re(z * conj(k)) - |k|*(t - Y)) * [1, -i*k/|k|]^T
    def eval_modes(z_arr, t_arr, k_arr):
        ak = np.abs(k_arr)
        phase = 1j * np.real(np.outer(z_arr, np.conj(k_arr)))
        decay = np.outer(t_arr - Y, ak)
        # Scale by t * |k|^(-1/2) matching sqrt(pi/2) * t^(3/2) * K_{1/2}(|k| t) * exp(|k| Y)
        amp = (t_arr[:, None] / np.sqrt(ak)[None, :]) * np.exp(phase - decay)
        s0 = amp
        s1 = amp * (-1j * k_arr / ak)[None, :]
        return np.stack([s0, s1], axis=1)  # shape (npts, 2, n_j)

    t_Y = np.full(npts, Y, dtype=float)
    zs = grid["zs"]
    ts = grid["ts"]
    Us = grid["Us"]

    # Build preconditioned matrix X = (B - T) * block_diag(R_0^{-1}, ..., R_{d-1}^{-1})
    total_cols = sum(len(kj) for kj in ks)
    X_blocks = []
    R_invs = []
    for j in range(d):
        kj = ks[j]
        nj = len(kj)
        # M_A: (npts, 2, nj) at (z, Y); M_B: (npts, 2, nj) at (z*, t*)
        M_A = eval_modes(grid["z"], t_Y, kj)
        M_B = eval_modes(zs, ts, kj)

        # Block QR of A_j = M_A reshaped to (2*npts, nj)
        _, R_j = np.linalg.qr(M_A.reshape(2 * npts, nj), mode="reduced")
        R_j_inv = np.linalg.inv(R_j)
        R_invs.append(R_j_inv)

        # Apply R_j_inv on the right to M_A and M_B BEFORE tensoring into (npts, 2, d, nj)
        M_A_p = np.einsum("nsm,mk->nsk", M_A, R_j_inv, optimize=True)
        M_B_p = np.einsum("nsm,mk->nsk", M_B, R_j_inv, optimize=True)

        # T_j(n, s, e, k) = sum_t U(n, s, t) * E_V(n, e, j) * M_A_p(n, t, k)
        UM_A = np.einsum("nst,ntk->nsk", Us, M_A_p, optimize=True)
        diff_j = -np.einsum("ne,nsk->nsek", Es_V[:, :, j], UM_A, optimize=True)
        # Add B_j on bundle component e = j
        diff_j[:, :, j, :] += M_B_p
        X_blocks.append(diff_j.reshape(2 * d * npts, nj))

    X = np.hstack(X_blocks)
    # R-only QR of X followed by SVD of square R_X (identical singular values & right singular vectors, 2.5x faster)
    R_X = np.linalg.qr(X, mode="r")
    if return_vectors <= 0:
        svs = np.linalg.svd(R_X, compute_uv=False)[::-1]
        return [float(x) for x in svs[:q]], {
            "rank": d,
            "n_cols": total_cols,
            "n_rows": int(X.shape[0]),
            "n_cusp_periodic": n_cusp_periodic,
        }, None

    _, svs_desc, vh = np.linalg.svd(R_X, full_matrices=False)
    svs = svs_desc[::-1]
    waves = []
    for idx_v in range(return_vectors):
        u_pre = vh[-(idx_v + 1)].conj()  # right singular vector in preconditioned coords
        # Undo block R_j^{-1} to recover raw expansion coefficients x_j(k) at height Y,
        # then multiply by exp(|k| * Y) to get Y-independent Fourier coefficients c_j(k)!
        c_blocks = []
        off = 0
        for j in range(d):
            nj = len(ks[j])
            x_j = R_invs[j] @ u_pre[off : off + nj]
            c_j = x_j * np.exp(np.abs(ks[j]) * Y)
            c_blocks.append(c_j)
            off += nj
        waves.append(c_blocks)

    return [float(x) for x in svs[:q]], {
        "rank": d,
        "n_cols": total_cols,
        "n_rows": int(X.shape[0]),
        "n_cusp_periodic": n_cusp_periodic,
        "V": V,
        "ea": ea,
        "el": el,
        "ks": ks,
    }, waves


def eval_wave_series(z, t, V, ks, c_blocks):
    """Evaluate extracted cusp Fourier series Psi(z, t) in original bundle frame (shape (2, d))."""
    d = len(ks)
    out_V = np.zeros((2, d), dtype=complex)
    for j in range(d):
        kj = ks[j]
        cj = c_blocks[j]
        ak = np.abs(kj)
        e = cj * (t / np.sqrt(ak)) * np.exp(1j * np.real(z * np.conj(kj)) - ak * t)
        out_V[0, j] = np.sum(e)
        out_V[1, j] = np.sum(e * (-1j * kj / ak))
    # Rotate from V-basis back to original bundle frame: Psi = V @ out_V^T -> shape (2, d)
    return out_V @ V.T


def verify_wave_out_of_sample(R, V, ks, c_blocks):
    """Independently verify automorphy under a, A, b, B AND 3D Dirac PDE on out-of-sample points."""
    Ra = np.asarray(R["a"], dtype=complex)
    Rb = np.asarray(R["b"], dtype=complex)
    gens = [
        ("a", GEO_REP["a"], Ra),
        ("A", GEO_REP["A"], Ra.conj().T),
        ("b", GEO_REP["b"], Rb),
        ("B", GEO_REP["B"], Rb.conj().T),
    ]
    # Balanced independent out-of-sample interior points per generator (NOT on collocation grid),
    # placed near each non-parabolic generator's isometric-sphere center -d/c so both t0 and t1 >= 0.85!
    offsets = [
        (complex(0.13, -0.09), 0.91),
        (complex(-0.17, 0.11), 0.89),
        (complex(0.07, 0.19), 0.93),
        (complex(-0.11, -0.15), 0.87),
    ]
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
            # Expected: psi1[s, e] = sum_{t, f} U[s, t] * rho_g[e, f] * psi0[t, f] = (U @ psi0 @ rho_g.T)
            rhs = U @ psi0 @ rho_g.T
            rel = float(np.linalg.norm(psi1 - rhs) / max(np.linalg.norm(psi1), 1e-30))
            g_err = max(g_err, rel)
        by_gen[gname] = g_err
        worst_auto = max(worst_auto, g_err)

    # Direct 4th-order finite-difference check of 3D hyperbolic Dirac PDE D Psi = 0
    z0, t0 = complex(0.21, 1.19), 0.92
    h = 1e-4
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


def serialize_complex_matrix(M, ndigits=10):
    return [[[round(float(z.real), ndigits), round(float(z.imag), ndigits)] for z in row] for row in M]


def format_top_20_coeffs(ks, c_blocks, ea, el, n_top=20, k_low_ref=6.0):
    """
    Extract canonical first n_top nonzero Fourier coefficients, phases included.
    Strictly follows EXPECTATIONS_AGY_L4.md §3.4: locates leading nonzero coefficient c_lead
    in the clean low-|k| interior (|k| <= k_low_ref), then retains modes with |c_j(k)| / |c_lead| > 1e-5.
    """
    pi3 = math.pi / 3.0
    low_vals = [abs(c_val) for kj, cj in zip(ks, c_blocks) for k_val, c_val in zip(kj, cj) if abs(k_val) <= k_low_ref]
    m_low = max(low_vals) if low_vals else max(float(np.max(np.abs(cb))) for cb in c_blocks if len(cb) > 0)
    # Identify c_lead: smallest (|k|/(pi/3), j, arg(k)) among modes with |c| > 1e-3 * m_low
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

    # Filter strictly by |c_j(k)| / |c_lead| > 1e-5 (EXPECTATIONS_AGY_L4.md §3.4)
    all_entries = []
    for j, (kj, cj) in enumerate(zip(ks, c_blocks)):
        for k_val, c_val in zip(kj, cj):
            if abs(c_val) / abs_lead > 1e-5:
                k_scaled = k_val / pi3
                norm_k = float(abs(k_scaled))
                ang_k = float(np.angle(k_val))
                all_entries.append((round(norm_k, 6), j, round(ang_k, 6), k_scaled, complex(c_val)))
    all_entries.sort(key=lambda r: (r[0], r[1], r[2]))
    out = []
    for idx, (nk, j, _, k_sc, c_val) in enumerate(all_entries[:n_top]):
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
            "phase_rad": round(ang, 8),
            "phase_over_pi": round(ang / math.pi, 8),
        })
    return out


# ==============================================================================
# 4. MAIN BLIND LISTENING SWEEP (CONTROLS + ALL 42 BUNDLES)
# ==============================================================================
def main():
    t_start = time.time()
    print("=" * 84)
    print("AGY-L4 BLIND LISTENING: 42 NEW FLAT BUNDLES (G_160 5D x 2T) ON m004")
    print("Frozen protocol: EXPECTATIONS_AGY_L4.md (commit e5b9361e8) | 0 of 19")
    print("=" * 84, flush=True)

    irreps_5, cc_meta = build_g160_and_5d_irreps()
    fam_2t = build_2t_irreps()
    g160_order = ["5A+", "5A-", "5B+", "5B-", "5C+", "5C-"]
    t2_order = ["1", "1'", "1''", "2", "2'", "2''", "3"]
    print(f"Group G_160 verified (order 160, 10 classes, 6 5D irreps) & 2T verified (order 24, 7 irreps).", flush=True)

    # Precompute shared Ford-domain grids!
    print("\nPrecomputing shared Ford-domain collocation grids...", flush=True)
    grid_cache = {}
    def get_grid(Y, nx, ny):
        key = (round(Y, 4), int(nx), int(ny))
        if key not in grid_cache:
            grid_cache[key] = build_grid_reduction(Y, nx, ny)
        return grid_cache[key]

    # --------------------------------------------------------------------------
    # A. CALIBRATION CONTROLS (CTRL-1, CTRL-2, CTRL-3)
    # --------------------------------------------------------------------------
    print("\n--- CALIBRATION CONTROLS (B2035 & B2038) ---", flush=True)
    I1 = np.eye(1, dtype=complex)
    SIGN1 = {"a": -I1, "b": -I1}
    ONE1 = {"a": I1, "b": I1}
    ctrl_grid = get_grid(0.74, 12, 40)
    ctrl_results = {}

    # CTRL-1: 1 x 1 (B2035 trivial, expect m = 2)
    sv_c1, meta_c1, _ = eval_bundle_collocation(ONE1, ctrl_grid, cut=18.0, q=6)
    print(f"  CTRL-1 (1 x 1, rank 1):    sv = {[round(x, 12) for x in sv_c1[:4]]}", flush=True)
    assert sv_c1[0] < 1e-6 and sv_c1[1] < 1e-6 and sv_c1[2] > 0.5
    ctrl_results["CTRL-1_trivial_1x1"] = {"sv": sv_c1, "expected_m": 2}

    # CTRL-2: sign x 2 (B2038/B2040 doublet with meridian sign, expect m = 1 + match ALL 5 B2040 ratios!)
    R_c2 = tensor_rep(SIGN1, fam_2t["2"])
    sv_c2, meta_c2, waves_c2 = eval_bundle_collocation(R_c2, ctrl_grid, cut=18.0, q=6, return_vectors=1)
    auto_c2, _, pde_c2 = verify_wave_out_of_sample(R_c2, meta_c2["V"], meta_c2["ks"], waves_c2[0])
    top_c2 = format_top_20_coeffs(meta_c2["ks"], waves_c2[0], meta_c2["ea"], meta_c2["el"], n_top=24)
    # Extract component-0 unique norms matching ALL FIVE pre-committed B2038/B2040 ratios: 1, 13, 25, 37, 49
    comp0 = [r for r in top_c2 if r["component_j"] == 0]
    norm_to_sq = {}
    for r in comp0:
        n_int = int(round(r["norm_sq_k_over_pi_3"]))
        if n_int in (1, 13, 25, 37, 49):
            norm_to_sq.setdefault(n_int, r["abs_c_sq"])
    print(f"  CTRL-2 (sign x 2, rank 2): sv = {[round(x, 12) for x in sv_c2[:4]]} | auto={auto_c2:.2e}, pde={pde_c2:.2e}", flush=True)
    print(f"    CTRL-2 comp0 |c|^2 by norm (all 5 pre-committed ratios): {norm_to_sq}", flush=True)
    assert sv_c2[0] < 1e-6 and sv_c2[1] > 0.5 and auto_c2 < 1e-6
    expected_c2_ratios = {
        1: 1.0,
        13: 2.0 * math.sqrt(13.0) - 4.0,
        25: 18.0,
        37: 2.0 * math.sqrt(37.0) + 2.0,
        49: 7.0,
    }
    for n_key, target_val in expected_c2_ratios.items():
        assert n_key in norm_to_sq, f"Missing CTRL-2 ratio for norm {n_key}"
        assert abs(norm_to_sq[n_key] - target_val) < 1e-4, f"CTRL-2 mismatch at norm {n_key}: {norm_to_sq[n_key]} vs {target_val}"
    ctrl_results["CTRL-2_sign_x_2"] = {
        "sv": sv_c2,
        "expected_m": 1,
        "out_of_sample_auto_err": auto_c2,
        "pde_err": pde_c2,
        "comp0_norm_sq_ratios": norm_to_sq,
    }

    # CTRL-3: sign x 1 (opposite spin structure, expect m = 0)
    sv_c3, meta_c3, _ = eval_bundle_collocation(SIGN1, ctrl_grid, cut=18.0, q=6)
    print(f"  CTRL-3 (sign x 1, rank 1): sv = {[round(x, 12) for x in sv_c3[:4]]}", flush=True)
    assert sv_c3[0] > 0.5
    ctrl_results["CTRL-3_sign_x_1"] = {"sv": sv_c3, "expected_m": 0}

    # --------------------------------------------------------------------------
    # B. STAGE 1 & STAGE 2 UNIFORM BLIND SWEEP ACROSS ALL 42 BUNDLES
    # --------------------------------------------------------------------------
    stage_cfg = {
        5:  {"s1": (0.74, 13.0, 9, 30),  "s2": (0.70, 15.0, 10, 34), "s3": (19.0, 13, 44)},
        10: {"s1": (0.74, 12.0, 8, 28),  "s2": (0.70, 14.0, 9, 32),  "s3": (17.5, 12, 40)},
        15: {"s1": (0.74, 11.0, 7, 26),  "s2": (0.70, 13.0, 8, 30),  "s3": (16.0, 11, 36)},
    }

    print("\n--- FULL 42-BUNDLE BLIND SWEEP (STAGE 1 & STAGE 2) ---", flush=True)
    bundles_out = []
    idx_b = 0
    for g_name in g160_order:
        for t_name in t2_order:
            idx_b += 1
            bid = f"{g_name} x {t_name}"
            R_b = tensor_rep(irreps_5[g_name], fam_2t[t_name])
            rank = len(R_b["a"])
            fs = irreps_5[g_name]["FS"] * fam_2t[t_name]["FS"]
            cfg = stage_cfg[rank]

            t0 = time.time()
            Y1, cut1, nx1, ny1 = cfg["s1"]
            sv1, m1, _ = eval_bundle_collocation(R_b, get_grid(Y1, nx1, ny1), cut=cut1, q=6)

            Y2, cut2, nx2, ny2 = cfg["s2"]
            sv2, m2, _ = eval_bundle_collocation(R_b, get_grid(Y2, nx2, ny2), cut=cut2, q=6)
            dt = time.time() - t0

            cand_trigger = (sv1[0] < 0.05) or (sv2[0] < 0.05)
            flag_str = "  <-- CANDIDATE" if cand_trigger else ""
            print(
                f"  [{idx_b:02d}/42] {bid:10s} (rk={rank:2d}, FS={fs:+d}, per={m1['n_cusp_periodic']}) "
                f"| S1: {sv1[0]:.2e}, {sv1[1]:.2e}, {sv1[2]:.2e} "
                f"| S2: {sv2[0]:.2e}, {sv2[1]:.2e}, {sv2[2]:.2e} ({dt:.1f}s){flag_str}",
                flush=True,
            )
            bundles_out.append({
                "index": idx_b,
                "bundle_id": bid,
                "g160_irrep": g_name,
                "t2_irrep": t_name,
                "rank": rank,
                "FS": fs,
                "n_cusp_periodic": m1["n_cusp_periodic"],
                "stage1": {"Y": Y1, "cut": cut1, "nx": nx1, "ny": ny1, "n_cols": m1["n_cols"], "n_rows": m1["n_rows"], "sv": sv1},
                "stage2": {"Y": Y2, "cut": cut2, "nx": nx2, "ny": ny2, "n_cols": m2["n_cols"], "n_rows": m2["n_rows"], "sv": sv2},
                "candidate_triggered": bool(cand_trigger),
            })

    # --------------------------------------------------------------------------
    # C. STAGE 3 HIGH-PRECISION CONFIRMATION & 20-COEFFICIENT EXTRACTION
    # --------------------------------------------------------------------------
    candidates = [b for b in bundles_out if b["candidate_triggered"]]
    # If zero candidates triggered, still run Stage 3 on the 3 lowest-sv2 bundles as a negative confirmation!
    extra_neg_checks = []
    if not candidates:
        extra_neg_checks = sorted(bundles_out, key=lambda b: b["stage2"]["sv"][0])[:3]
        print("\nNo bundle triggered sv_1 < 0.05 at Stage 1 or Stage 2.", flush=True)
        print("Running Stage 3 negative confirmation on the 3 lowest-sv2 bundles...", flush=True)
    else:
        print(f"\n--- STAGE 3 CONFIRMATION ON {len(candidates)} CANDIDATE BUNDLE(S) ---", flush=True)

    stage3_targets = candidates if candidates else extra_neg_checks
    detected_waves = []

    for b in stage3_targets:
        bid = b["bundle_id"]
        R_b = tensor_rep(irreps_5[b["g160_irrep"]], fam_2t[b["t2_irrep"]])
        rank = b["rank"]
        cut3, nx3, ny3 = stage_cfg[rank]["s3"]

        # Count how many singular values satisfy S1 < 1e-3 AND S2 < 1e-4 AND S1/S2 >= 5.0
        sv1 = b["stage1"]["sv"]
        sv2 = b["stage2"]["sv"]
        m_pre = 0
        for j in range(len(sv1)):
            if sv1[j] < 1e-3 and sv2[j] < 1e-4 and (sv1[j] / max(sv2[j], 1e-300)) >= 5.0:
                m_pre += 1
            else:
                break

        n_extract = max(m_pre, 0)
        sv3_a, m3_a, waves_a = eval_bundle_collocation(
            R_b, get_grid(0.70, nx3, ny3), cut=cut3, q=6, return_vectors=n_extract
        )
        sv3_b, m3_b, _ = eval_bundle_collocation(
            R_b, get_grid(0.78, nx3, ny3), cut=cut3, q=6, return_vectors=0
        )

        # Evaluate criteria (1)-(3) purely from computed numbers (Guardrail 2!)
        m_crit3 = 0
        for j in range(m_pre):
            if sv3_a[j] < 1e-6 and sv3_b[j] < 1e-6:
                m_crit3 += 1
            else:
                break
        gap_ok = (m_crit3 > 0) and (sv3_a[m_crit3] > 0.1) and (sv3_b[m_crit3] > 0.1) and (
            sv3_a[m_crit3] / max(sv3_a[m_crit3 - 1], 1e-300) > 1e5
        ) and (
            sv3_b[m_crit3] / max(sv3_b[m_crit3 - 1], 1e-300) > 1e5
        )

        wave_records = []
        all_auto_ok = gap_ok
        if m_crit3 > 0 and waves_a is not None:
            for w_idx in range(m_crit3):
                auto_err, by_gen, pde_err = verify_wave_out_of_sample(
                    R_b, m3_a["V"], m3_a["ks"], waves_a[w_idx]
                )
                top20 = format_top_20_coeffs(m3_a["ks"], waves_a[w_idx], m3_a["ea"], m3_a["el"], n_top=20)
                if auto_err >= 1e-6:
                    all_auto_ok = False
                wave_records.append({
                    "mode_index": w_idx + 1,
                    "out_of_sample_auto_err": auto_err,
                    "out_of_sample_by_gen": by_gen,
                    "pde_rel_err": pde_err,
                    "first_20_nonzero_coeffs": top20,
                })

        accepted_m = m_crit3 if (m_crit3 > 0 and gap_ok and all_auto_ok) else 0
        b["stage3"] = {
            "cut": cut3,
            "nx": nx3,
            "ny": ny3,
            "Y_070": {"sv": sv3_a, "n_cols": m3_a["n_cols"], "n_rows": m3_a["n_rows"]},
            "Y_078": {"sv": sv3_b, "n_cols": m3_b["n_cols"], "n_rows": m3_b["n_rows"]},
            "accepted_zero_modes": accepted_m,
            "waves": wave_records,
        }
        print(
            f"  Stage 3 {bid:10s}: Y=0.70 sv={sv3_a[:4]} | Y=0.78 sv={sv3_b[:4]} => accepted_m={accepted_m}",
            flush=True,
        )
        if accepted_m > 0:
            detected_waves.append({
                "bundle_id": bid,
                "rank": rank,
                "accepted_zero_modes": accepted_m,
                "g160_generator_a": serialize_complex_matrix(irreps_5[b["g160_irrep"]]["a"], ndigits=6),
                "g160_generator_b": serialize_complex_matrix(irreps_5[b["g160_irrep"]]["b"], ndigits=6),
                "t2_generator_a": serialize_complex_matrix(fam_2t[b["t2_irrep"]]["a"], ndigits=10),
                "t2_generator_b": serialize_complex_matrix(fam_2t[b["t2_irrep"]]["b"], ndigits=10),
                "orthonormal_eigenbasis_V": serialize_complex_matrix(m3_a["V"], ndigits=10),
                "eigenvalues_a_phase_over_pi": [round(float(np.angle(z) / math.pi), 6) for z in m3_a["ea"]],
                "eigenvalues_lam_phase_over_pi": [round(float(np.angle(z) / math.pi), 6) for z in m3_a["el"]],
                "waves": wave_records,
            })
            for wr in wave_records:
                print(
                    f"    Mode {wr['mode_index']} (auto={wr['out_of_sample_auto_err']:.2e}, pde={wr['pde_rel_err']:.2e}), first 20 coeffs:",
                    flush=True,
                )
                for row in wr["first_20_nonzero_coeffs"]:
                    print(
                        f"      #{row['index']:02d} j={row['component_j']} k/(pi/3)=({row['k_over_pi_3'][0]:+8.4f},{row['k_over_pi_3'][1]:+8.4f}) "
                        f"|k|^2={row['norm_sq_k_over_pi_3']:6.2f} | c=({row['c_re']:+9.6f},{row['c_im']:+9.6f}i) "
                        f"|c|^2={row['abs_c_sq']:9.6f} ph/pi={row['phase_over_pi']:+8.5f}",
                        flush=True,
                    )

    # Compute exact symmetry consistency diagnostics (complex conj & mirror pairs!)
    by_id = {b["bundle_id"]: b for b in bundles_out}
    conj_diffs = []
    for g_name in g160_order:
        for t1, t2 in (("1'", "1''"), ("2'", "2''")):
            d1 = abs(by_id[f"{g_name} x {t1}"]["stage2"]["sv"][0] - by_id[f"{g_name} x {t2}"]["stage2"]["sv"][0])
            conj_diffs.append({"pair": [f"{g_name} x {t1}", f"{g_name} x {t2}"], "sv1_diff_s2": d1})
    mirror_diffs = []
    for t_name in t2_order:
        for g1, g2 in (("5B+", "5C+"), ("5B-", "5C-")):
            d1 = abs(by_id[f"{g1} x {t_name}"]["stage2"]["sv"][0] - by_id[f"{g2} x {t_name}"]["stage2"]["sv"][0])
            mirror_diffs.append({"pair": [f"{g1} x {t_name}", f"{g2} x {t_name}"], "sv1_diff_s2": d1})

    max_conj_diff = max(x["sv1_diff_s2"] for x in conj_diffs)
    max_mirror_diff = max(x["sv1_diff_s2"] for x in mirror_diffs)
    total_modes = sum(d["accepted_zero_modes"] for d in detected_waves)

    elapsed = time.time() - t_start
    print("\n" + "=" * 84)
    print(f"SUMMARY: {len(detected_waves)} of 42 bundles with zero-energy Dirac waves ({total_modes} total modes).")
    print(f"Symmetry cross-checks (Stage 2 sv_1): max conj-pair diff = {max_conj_diff:.3e}, max mirror-pair diff = {max_mirror_diff:.3e}")
    print(f"Elapsed: {elapsed:.1f}s")
    print("=" * 84, flush=True)

    payload = {
        "protocol_ref": "relays/agy_2026-12-23_l4/EXPECTATIONS_AGY_L4.md",
        "protocol_commit": "e5b9361e8",
        "elapsed_seconds": round(elapsed, 2),
        "group_g160_order": 160,
        "group_2t_order": 24,
        "g160_conjugacy_classes": [{"order": o, "size": s, "word": w} for o, s, w in cc_meta],
        "calibration_controls": ctrl_results,
        "bundles": bundles_out,
        "detected_bundles_count": len(detected_waves),
        "detected_total_modes": total_modes,
        "detected_waves": detected_waves,
        "symmetry_cross_checks": {
            "max_conjugate_pair_sv1_diff_s2": max_conj_diff,
            "max_mirror_pair_sv1_diff_s2": max_mirror_diff,
            "conjugate_pairs": conj_diffs,
            "mirror_pairs": mirror_diffs,
        },
    }
    with open(OUT_JSON, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)
    print(f"Wrote {OUT_JSON}", flush=True)


if __name__ == "__main__":
    main()
