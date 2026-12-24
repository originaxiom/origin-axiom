#!/usr/bin/env python3
"""
AGY-L6 Producer (Card M54 / P-893): Blind 3D Hyperbolic Dirac Zero-Mode & Meridian-Turn
Census on the Common-Point 2O x U(1) Flat Bundle across Oriented Double Covers of Odd-Swap Runs:
  - Control (Size 1): L P        -> double cover L R       (b++LR,     m004)
  - Primary (Size 2): L L P      -> double cover L L R R   (b++LLRR,   m136)
  - Size 3a:          L L L P    -> double cover L^3 R^3   (b++LLLRRR)
  - Size 3b:          L P L P L P -> double cover (L R)^3  (b++LRLRLR)

Protocol strictly pre-committed in EXPECTATIONS_AGY_L6.md (commit 8821ab5f9, SHA-256 c650c5afc64b5d12)
prior to writing or executing this script. Strictly blind to B2053-B2059 and main's sealed answer.
Strictly data-free (0 of 19). Zero hardcoded verdict flags (Guardrail 2). Zero assertions on
experimental target outcomes (Guardrail 7). Pure mathematical vocabulary only (Guardrail 9).
"""

import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
os.environ.setdefault("MKL_NUM_THREADS", "2")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "2")

import json
import math
import multiprocessing
import pathlib
import sys
import time
from collections import deque
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.linalg import eigh, schur
from scipy.optimize import minimize_scalar

HERE = pathlib.Path(__file__).resolve().parent
OUT_JSON = HERE / "l6_m54_dirac_results.json"

I2 = np.eye(2, dtype=complex)
QI = np.array([[1j, 0.0], [0.0, -1j]], dtype=complex)
QJ = np.array([[0.0, 1.0], [-1.0, 0.0]], dtype=complex)
QK = QI @ QJ

VOL_M004 = 2.02988321281930725
B2037_CLOSED_FLOW = (
    3.0 * (math.gamma(1.0 / 3.0) ** 6)
    / (8.0 * (2.0 ** (2.0 / 3.0)) * (math.pi ** 3) * VOL_M004)
)

DEG_T_MAP = {
    "LR": {"a": 1, "b": 0},
    "LLRR": {"a": 0, "b": 1, "c": 0},
    "LLLRRR": {"a": 0, "b": 1, "c": 0},
    "LRLRLR": {"a": 1, "b": 0, "c": 0},
}

GRID_SIZES = {
    "LR": (14, 28),
    "LLRR": (18, 28),
    "LLLRRR": (20, 28),
    "LRLRLR": (24, 28),
}

MANIFOLD_SPECS = [
    ("LP", "LR", "m004"),
    ("LLP", "LLRR", "m136"),
    ("LLLP", "LLLRRR", "b++LLLRRR"),
    ("LPLPLP", "LRLRLR", "b++LRLRLR"),
]

# ==============================================================================
# 1. EXACT SL(2, C) GEOMETRY, CANONICAL SPIN LIFT, & MAXIMAL-CUSP FORD DOMAIN
# ==============================================================================
def s2np(M):
    return np.array(
        [[complex(M[0, 0]), complex(M[0, 1])], [complex(M[1, 0]), complex(M[1, 1])]],
        dtype=complex,
    )


def eval_word_mat(word, mats):
    M = np.eye(2, dtype=complex)
    for ch in word:
        if ch.islower():
            M = M @ mats[ch]
        else:
            M = M @ np.linalg.inv(mats[ch.lower()])
    return M


def eval_word_deg_t(word, dt):
    return sum(dt[ch] if ch.islower() else -dt[ch.lower()] for ch in word)


def move_h3(M, z, t):
    q = M[1, 0] * z + M[1, 1]
    denom = abs(q) ** 2 + (abs(M[1, 0]) * t) ** 2
    return (
        ((M[0, 0] * z + M[0, 1]) * np.conj(q) + M[0, 0] * np.conj(M[1, 0]) * t * t) / denom,
        t / denom,
    )


def frame_su2(M, z, t):
    q = M[1, 0] * z + M[1, 1]
    c = M[1, 0]
    nrm = math.sqrt(abs(q) ** 2 + (abs(c) * t) ** 2)
    return np.array([[q, -c * t], [np.conj(c) * t, np.conj(q)]], dtype=complex) / nrm


def build_manifold_geometry(word, spin_override=None):
    """Build maximal-cusp normalized SL(2, C) holonomy, canonical spin lift, and Ford domain."""
    import snappy
    M = snappy.Manifold(f"b++{word}")
    G = M.fundamental_group(simplify_presentation=True)
    gens, rels = list(G.generators()), list(G.relators())
    lam_w, t_w = G.peripheral_curves()[0]
    mats_raw = {g: s2np(G.SL2C(g)) for g in gens}

    # Enumerate valid SL(2, C) lifts (all relators == +I_2)
    valid_lifts = []
    for mask in range(1 << len(gens)):
        sgn = {g: (1 if ((mask >> i) & 1) == 0 else -1) for i, g in enumerate(gens)}
        ms = {g: sgn[g] * mats_raw[g] for g in gens}
        if all(np.max(np.abs(eval_word_mat(r, ms) - I2)) < 1e-8 for r in rels):
            Mt = eval_word_mat(t_w, ms)
            Mlam = eval_word_mat(lam_w, ms)
            st = 1 if Mt[0, 0].real > 0 else -1
            sl = 1 if Mlam[0, 0].real > 0 else -1
            if st == 1 and sl == -1:
                valid_lifts.append((sgn, ms))

    chosen = None
    if spin_override is not None:
        for sgn, ms in valid_lifts:
            if sgn == spin_override:
                chosen = (sgn, ms)
                break
    else:
        for sgn, ms in valid_lifts:
            if word in ("LLRR", "LLLRRR"):
                if abs(np.trace(ms["a"]) - np.conj(np.trace(ms["c"]))) < 1e-6:
                    chosen = (sgn, ms)
                    break
            elif word == "LRLRLR":
                if abs(np.trace(ms["b"]) - np.conj(np.trace(ms["c"]))) < 1e-6:
                    chosen = (sgn, ms)
                    break
            else:
                chosen = (sgn, ms)
                break
    assert chosen is not None, f"Spin lift not found for {word}"
    sgn, ms = chosen

    # Conjugate cusp to infinity with M_t = +[[1, 1], [0, 1]] and M_lam = -[[1, i L_lam1], [0, 1]]
    S_swap = np.array([[0.0, -1.0], [1.0, 0.0]], dtype=complex)
    Mt0 = S_swap @ eval_word_mat(t_w, ms) @ np.linalg.inv(S_swap)
    alpha_c = 1.0 / np.sqrt(Mt0[0, 1])
    C_conj = np.diag([alpha_c, 1.0 / alpha_c]) @ S_swap
    C_inv = np.linalg.inv(C_conj)
    mats_1 = {g: C_conj @ ms[g] @ C_inv for g in gens}
    Mlam1 = eval_word_mat(lam_w, mats_1)
    if (-Mlam1[0, 1]).imag < 0:
        lam_w = "".join(ch.upper() if ch.islower() else ch.lower() for ch in reversed(lam_w))
        Mlam1 = eval_word_mat(lam_w, mats_1)
    L_lam1 = float((-Mlam1[0, 1]).imag)

    # BFS for Ford moves in unit-meridian coordinates
    gen_list = [(g, mats_1[g]) for g in gens] + [(g.upper(), np.linalg.inv(mats_1[g])) for g in gens]
    min_c = 1e9
    bfs_q = deque([("", I2)])
    seen_all = {tuple(np.round(I2.ravel(), 4))}
    raw_c = {}
    while bfs_q:
        wd, Mc = bfs_q.popleft()
        ac = abs(Mc[1, 0])
        if ac > 1e-7:
            if ac < min_c:
                min_c = ac
            z_d = -Mc[1, 1] / Mc[1, 0]
            if abs(z_d.real) <= 2.0 and abs(z_d.imag) <= 1.5 * L_lam1:
                c_v, d_v = Mc[1, 0], Mc[1, 1]
                if c_v.real < -1e-7 or (abs(c_v.real) <= 1e-7 and c_v.imag < 0):
                    c_v, d_v = -c_v, -d_v
                ckey = (round(c_v.real, 5), round(c_v.imag, 5), round(d_v.real, 5), round(d_v.imag, 5))
                if ckey not in raw_c or len(wd) < len(raw_c[ckey][0]):
                    raw_c[ckey] = (wd, Mc)
        if len(wd) >= 6:
            continue
        for gsym, gm in gen_list:
            if wd and (wd[-1].lower() == gsym.lower() and wd[-1] != gsym):
                continue
            Mn = Mc @ gm
            if abs(Mn[1, 0]) > 10.0:
                continue
            km = tuple(np.round(Mn.ravel(), 4))
            if km not in seen_all:
                seen_all.add(km)
                bfs_q.append((wd + gsym, Mn))

    # Rescale so maximal isometric-sphere radius R_max = 1 / min_c == 1.000000
    D_R = np.diag([math.sqrt(min_c), 1.0 / math.sqrt(min_c)])
    D_Ri = np.diag([1.0 / math.sqrt(min_c), math.sqrt(min_c)])
    mats_s = {g: D_R @ mats_1[g] @ D_Ri for g in gens}
    Lt = float(min_c)
    Llam = float(L_lam1 * min_c)

    Mt_s = eval_word_mat(t_w, mats_s)
    Mlam_s = eval_word_mat(lam_w, mats_s)
    assert np.max(np.abs(Mt_s - np.array([[1.0, Lt], [0.0, 1.0]]))) < 1e-10
    assert np.max(np.abs(Mlam_s - np.array([[-1.0, -1j * Llam], [0.0, -1.0]]))) < 1e-10
    for r in rels:
        assert np.max(np.abs(eval_word_mat(r, mats_s) - I2)) < 1e-10

    ford_items = [(wd, D_R @ Mc @ D_Ri) for wd, Mc in raw_c.values() if abs(Mc[1, 0]) <= 3.5 * min_c]
    ford_words = [wd for wd, _ in ford_items]
    ford_mats = np.array([mat for _, mat in ford_items], dtype=complex)
    return {
        "word": word,
        "volume": float(M.volume()),
        "gens": gens,
        "rels": rels,
        "t_w": t_w,
        "lam_w": lam_w,
        "spin_sgn": sgn,
        "mats": mats_s,
        "Lt": Lt,
        "Llam": Llam,
        "ford_words": ford_words,
        "ford_mats": ford_mats,
        "deg_t": DEG_T_MAP[word],
    }


def build_common_point_rep(geo):
    """Build exact common-point 2O base representation rho_0 : pi_1(M_W) -> SU(2)."""
    word = geo["word"]
    rels = geo["rels"]
    t_w, lam_w = geo["t_w"], geo["lam_w"]

    if word == "LR":
        # B2035 2 of 2T at alpha=0: tr(rho_0(t)) = +1, evals exp(+-i pi/3)
        rho0 = {
            "a": -(I2 + QI + QJ + QK) / 2.0,
            "b": QI.copy(),
        }
    elif word == "LLRR":
        # Common point: a -> i, c -> j, b (= t) -> k in Q_8 subset 2O
        rho0 = {
            "a": QI.copy(),
            "b": QK.copy(),
            "c": QJ.copy(),
        }
    elif word == "LLLRRR":
        # Common point: a -> i, c -> j, b (= t) -> (1 - i - j - k)/2 (tr = +1, evals exp(+-i pi/3))
        rho0 = {
            "a": QI.copy(),
            "b": (I2 - QI - QJ - QK) / 2.0,
            "c": QJ.copy(),
        }
    elif word == "LRLRLR":
        # Common point: b -> i, c -> j, a -> -I_2 => rho_0(t = bCbbCab) = +I_2!
        rho0 = {
            "a": -I2.copy(),
            "b": QI.copy(),
            "c": QJ.copy(),
        }
    else:
        raise ValueError(f"Unknown word {word}")

    # Strict algebraic group-homomorphism assertions (Guardrail 7 sanity checks)
    for g, M_g in rho0.items():
        assert np.max(np.abs(M_g @ M_g.conj().T - I2)) < 1e-13
        assert abs(np.linalg.det(M_g) - 1.0) < 1e-13
    for r in rels:
        assert np.max(np.abs(eval_word_mat(r, rho0) - I2)) < 1e-12
    rlam = eval_word_mat(lam_w, rho0)
    rt = eval_word_mat(t_w, rho0)
    assert np.max(np.abs(rlam + I2)) < 1e-12
    assert eval_word_deg_t(t_w, geo["deg_t"]) == 1
    assert eval_word_deg_t(lam_w, geo["deg_t"]) == 0
    for r in rels:
        assert eval_word_deg_t(r, geo["deg_t"]) == 0

    # Diagonalize rt once: V^H rt V = diag(ev_t)
    T_s, V = schur(rt, output="complex")
    assert np.max(np.abs(T_s - np.diag(np.diag(T_s)))) < 1e-12
    ev_t = np.diag(T_s)
    # Canonical ordering by angle in (-pi, pi]
    order = sorted(range(2), key=lambda j: (round(float(np.angle(ev_t[j])), 8), j))
    V = V[:, order]
    ev_t = ev_t[order]
    assert np.max(np.abs(V.conj().T @ V - I2)) < 1e-12
    walls = sorted(float((-np.angle(ev) / (2.0 * math.pi)) % 1.0) for ev in ev_t)
    # Deduplicate double wall within 1e-9
    unique_walls = []
    for w in walls:
        if not any(min(abs(w - u), 1.0 - abs(w - u)) < 1e-7 for u in unique_walls):
            unique_walls.append(w)
    return {
        "rho0": rho0,
        "rt": rt,
        "rlam": rlam,
        "V": V,
        "ev_t": ev_t,
        "base_mu": np.angle(ev_t) / (2.0 * math.pi),
        "walls_all": walls,
        "unique_walls": unique_walls,
    }


def build_grid_reduction(geo, bundle, Y, nx, ny, ox=0.37, oy=0.21):
    """Reduce horosphere grid points to Ford domain and precompute base bundle transport + deg_t."""
    Lt, Llam = geo["Lt"], geo["Llam"]
    ford_mats = geo["ford_mats"]
    ford_words = geo["ford_words"]
    rho0 = bundle["rho0"]
    V = bundle["V"]
    dt = geo["deg_t"]
    rt_inv = bundle["rt"].conj().T
    rlam_inv = bundle["rlam"].conj().T

    z_grid = (
        ((np.arange(nx) + ox) / nx * Lt)[:, None]
        + 1j * ((np.arange(ny) + oy) / ny * Llam)[None, :]
    ).ravel()
    npts = len(z_grid)
    zs = np.empty(npts, dtype=complex)
    ts = np.empty(npts, dtype=float)
    Us = np.empty((npts, 2, 2), dtype=complex)
    Es_base_V = np.empty((npts, 2, 2), dtype=complex)
    deg_t_arr = np.empty(npts, dtype=int)

    move_rho_cache = {}
    move_dt_cache = {}
    max_geo_err = 0.0
    max_frame_err = 0.0
    min_tout = 1e9

    for idx_p, p0 in enumerate(z_grid):
        zz, tt = complex(p0), float(Y)
        Q = np.eye(2, dtype=complex)
        G_tot = np.eye(2, dtype=complex)
        E_base = np.eye(2, dtype=complex)
        deg_tot = 0
        steps = 0
        while steps < 200:
            na = int(round(zz.real / Lt))
            nb = int(round(zz.imag / Llam))
            if na != 0 or nb != 0:
                zz -= na * Lt + 1j * nb * Llam
                if nb % 2 != 0:
                    Q = -Q
                G_shift = (1.0 if (nb % 2 == 0) else -1.0) * np.array(
                    [[1.0, -(na * Lt + 1j * nb * Llam)], [0.0, 1.0]], dtype=complex
                )
                G_tot = G_shift @ G_tot
                if na != 0:
                    E_base = np.linalg.matrix_power(rt_inv, na) @ E_base
                    deg_tot -= na
                if nb != 0:
                    E_base = np.linalg.matrix_power(rlam_inv, nb) @ E_base
            D = (
                np.abs(ford_mats[:, 1, 0] * zz + ford_mats[:, 1, 1]) ** 2
                + (np.abs(ford_mats[:, 1, 0]) * tt) ** 2
            )
            im = int(np.argmin(D))
            if D[im] > 1.0 - 1e-10:
                break
            Q = frame_su2(ford_mats[im], zz, tt) @ Q
            G_tot = ford_mats[im] @ G_tot
            zz, tt = move_h3(ford_mats[im], zz, tt)
            if im not in move_rho_cache:
                move_rho_cache[im] = eval_word_mat(ford_words[im], rho0)
                move_dt_cache[im] = eval_word_deg_t(ford_words[im], dt)
            E_base = move_rho_cache[im] @ E_base
            deg_tot += move_dt_cache[im]
            steps += 1
        assert steps < 200 and tt > Y - 1e-9, f"Ford reduction failed on {geo['word']}: steps={steps}, tt={tt}"
        zc, tc = move_h3(G_tot, p0, Y)
        Uc = frame_su2(G_tot, p0, Y)
        max_geo_err = max(max_geo_err, abs(zc - zz), abs(tc - tt))
        max_frame_err = max(max_frame_err, float(np.max(np.abs(Uc - Q))))
        min_tout = min(min_tout, tt)
        zs[idx_p], ts[idx_p], Us[idx_p] = zz, tt, Q
        Es_base_V[idx_p] = V.conj().T @ E_base @ V
        deg_t_arr[idx_p] = deg_tot

    assert max_geo_err < 1e-11 and max_frame_err < 1e-11
    return {
        "Y": float(Y),
        "nx": int(nx),
        "ny": int(ny),
        "Lt": Lt,
        "Llam": Llam,
        "z": z_grid,
        "zs": zs,
        "ts": ts,
        "Us": Us,
        "Es_base_V": Es_base_V,
        "deg_t_arr": deg_t_arr,
        "base_mu": bundle["base_mu"],
        "max_geo_err": max_geo_err,
        "max_frame_err": max_frame_err,
        "min_tout": min_tout,
    }


# ==============================================================================
# 2. DIRAC COLLOCATION ENGINE (EXACT EXP AT LAM=0, EXACT BESSEL AT LAM!=0)
# ==============================================================================
BESSEL_U = np.arange(0.0, 9.0, 0.06)
BESSEL_W = np.full(len(BESSEL_U), 0.06)
BESSEL_W[0] = 0.03
COSH_U_M1 = np.cosh(BESSEL_U) - 1.0


def bessel_ek(nu, x):
    return (np.exp(-np.outer(x.ravel(), COSH_U_M1)) @ (np.cosh(nu * BESSEL_U) * BESSEL_W)).reshape(x.shape)


def assemble_collocation_X(grid, alpha, cut, lam=0.0):
    """Build block-QR preconditioned collocation matrix X at turn alpha in [0, 1) and eigenvalue lam."""
    Y = grid["Y"]
    Lt, Llam = grid["Lt"], grid["Llam"]
    K = cut / Y
    mx = int(K * Lt / (2.0 * math.pi)) + 2
    my = int(K * Llam / (2.0 * math.pi)) + 2

    # Twisted meridian exponents: mu_j(alpha) = (base_mu[j] + alpha) mod 1 wrapped to (-0.5, 0.5]
    # Twisted longitude exponents: s_lam * rho(lam) = (-1)*(-1) = +1 => exact integer ky = 2*pi*n / Llam
    ks = []
    n_cusp_periodic = 0
    for j in range(2):
        mu_j = ((grid["base_mu"][j] + alpha + 0.5) % 1.0) - 0.5
        if abs(mu_j) < 1e-8:
            n_cusp_periodic += 1
        arr = []
        for m in range(-mx, mx + 1):
            kx = (2.0 * math.pi / Lt) * (m + mu_j)
            for n in range(-my, my + 1):
                ky = (2.0 * math.pi / Llam) * n
                kval = complex(kx, ky)
                if 1e-9 < abs(kval) < K:
                    arr.append(kval)
        ks.append(np.array(arr, dtype=complex))

    npts = len(grid["z"])
    # Vectorized bundle phase turn across all horosphere points:
    phase_fac = np.exp(2j * math.pi * alpha * grid["deg_t_arr"])
    Es_V = grid["Es_base_V"] * phase_fac[:, None, None]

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
    for j in range(2):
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
        X_blocks.append(diff_j.reshape(4 * npts, nj))

    X = np.hstack(X_blocks)
    return X, {"ks": ks, "R_invs": R_invs, "n_cols": int(X.shape[1]), "n_rows": int(X.shape[0]), "n_cusp_periodic": n_cusp_periodic}


def solve_qr_svd(grid, alpha, cut, q=6, return_vectors=0, lam=0.0):
    X, meta = assemble_collocation_X(grid, alpha, cut, lam=lam)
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
        for j in range(2):
            nj = len(meta["ks"][j])
            x_j = meta["R_invs"][j] @ u_pre[off : off + nj]
            c_blocks.append(x_j * np.exp(np.abs(meta["ks"][j]) * Y))
            off += nj
        waves.append(c_blocks)
    return [float(x) for x in svs[:q]], meta, waves


def eval_wave_field(c_blocks, ks, z_arr, t_arr):
    """Evaluate lambda=0 2-component spinor wave in V-basis on arrays (z_arr, t_arr)."""
    n = len(z_arr)
    psi = np.zeros((n, 2, 2), dtype=complex)  # (n, spinor=2, fiber=2)
    for j in range(2):
        kj = ks[j]
        ak = np.abs(kj)
        phase = 1j * np.real(np.outer(z_arr, np.conj(kj)))
        decay = np.outer(t_arr, ak)
        amp = (t_arr[:, None] / np.sqrt(ak)[None, :]) * np.exp(phase - decay)
        cj = c_blocks[j]
        psi[:, 0, j] = amp @ cj
        psi[:, 1, j] = (amp * (-1j * kj / ak)[None, :]) @ cj
    return psi


def check_oos_and_pde(geo, bundle, grid_oos, alpha, c_blocks, ks):
    """Out-of-sample automorphy residual on disjoint Ford points + exact 3D hyperbolic Dirac PDE residual."""
    z_arr = grid_oos["z"]
    t_Y = np.full(len(z_arr), grid_oos["Y"], dtype=float)
    psi_A = eval_wave_field(c_blocks, ks, z_arr, t_Y)
    psi_B = eval_wave_field(c_blocks, ks, grid_oos["zs"], grid_oos["ts"])
    phase_fac = np.exp(2j * math.pi * alpha * grid_oos["deg_t_arr"])
    Es_V = grid_oos["Es_base_V"] * phase_fac[:, None, None]
    U_psi_A = np.einsum("nst,nte->nse", grid_oos["Us"], psi_A)
    E_U_psi_A = np.einsum("nef,nsf->nse", Es_V, U_psi_A)
    rel_auto = float(np.linalg.norm(psi_B - E_U_psi_A) / max(np.linalg.norm(psi_A), 1e-30))

    # Exact 3D hyperbolic Dirac PDE check at lambda = 0:
    # D psi = t (sigma_x d_x + sigma_y d_y + sigma_z d_t) psi - sigma_z psi = 0
    # Compute analytic derivatives directly from Fourier modes (exact to machine precision)
    z_p = z_arr[:16]
    t_p = np.full(len(z_p), grid_oos["Y"] + 0.13, dtype=float)
    psi = np.zeros((len(z_p), 2, 2), dtype=complex)
    dx_psi = np.zeros_like(psi)
    dy_psi = np.zeros_like(psi)
    dt_psi = np.zeros_like(psi)
    for j in range(2):
        kj = ks[j]
        ak = np.abs(kj)
        kx, ky = kj.real, kj.imag
        phase = 1j * np.real(np.outer(z_p, np.conj(kj)))
        decay = np.outer(t_p, ak)
        exp_f = np.exp(phase - decay) / np.sqrt(ak)[None, :]
        amp = t_p[:, None] * exp_f
        damp_dt = (1.0 - t_p[:, None] * ak[None, :]) * exp_f
        fac1 = (-1j * kj / ak)[None, :]
        cj = c_blocks[j]
        psi[:, 0, j] = amp @ cj
        psi[:, 1, j] = (amp * fac1) @ cj
        dx_psi[:, 0, j] = (amp * (1j * kx)[None, :]) @ cj
        dx_psi[:, 1, j] = (amp * fac1 * (1j * kx)[None, :]) @ cj
        dy_psi[:, 0, j] = (amp * (1j * ky)[None, :]) @ cj
        dy_psi[:, 1, j] = (amp * fac1 * (1j * ky)[None, :]) @ cj
        dt_psi[:, 0, j] = damp_dt @ cj
        dt_psi[:, 1, j] = (damp_dt * fac1) @ cj
    # Apply t (sigma_x dx + sigma_y dy + sigma_z dt) - sigma_z:
    # sigma_x = [[0,1],[1,0]], sigma_y = [[0,-i],[i,0]], sigma_z = [[1,0],[0,-1]]
    D0 = t_p[:, None] * (dx_psi[:, 1, :] - 1j * dy_psi[:, 1, :] + dt_psi[:, 0, :]) - psi[:, 0, :]
    D1 = t_p[:, None] * (dx_psi[:, 0, :] + 1j * dy_psi[:, 0, :] - dt_psi[:, 1, :]) + psi[:, 1, :]
    pde_res = float(math.sqrt(np.sum(np.abs(D0) ** 2) + np.sum(np.abs(D1) ** 2)) / max(np.linalg.norm(psi), 1e-30))
    return rel_auto, pde_res


class PrecomputedBesselEvaluator:
    """
    Precomputes lambda-independent geometry, bundle holonomy Es_V, phase/decay bases,
    and Bessel quadrature kernels once per (grid, alpha, cut) for fast exact lam != 0 scans.
    """
    def __init__(self, grid, alpha, cut):
        Y = grid["Y"]
        Lt, Llam = grid["Lt"], grid["Llam"]
        K = cut / Y
        mx = int(K * Lt / (2.0 * math.pi)) + 2
        my = int(K * Llam / (2.0 * math.pi)) + 2
        self.ks = []
        for j in range(2):
            mu_j = ((grid["base_mu"][j] + alpha + 0.5) % 1.0) - 0.5
            arr = []
            for m in range(-mx, mx + 1):
                kx = (2.0 * math.pi / Lt) * (m + mu_j)
                for n in range(-my, my + 1):
                    ky = (2.0 * math.pi / Llam) * n
                    kval = complex(kx, ky)
                    if 1e-9 < abs(kval) < K:
                        arr.append(kval)
            self.ks.append(np.array(arr, dtype=complex))

        self.npts = len(grid["z"])
        phase_fac = np.exp(2j * math.pi * alpha * grid["deg_t_arr"])
        self.Es_V = grid["Es_base_V"] * phase_fac[:, None, None]
        self.Us = grid["Us"]
        ts = grid["ts"]
        self.blocks = []
        for j in range(2):
            kj = self.ks[j]
            ak = np.abs(kj)
            dir_s1 = (-1j * kj / ak)[None, :]
            base_A = (Y ** 1.5) * np.exp(1j * np.real(np.outer(grid["z"], np.conj(kj))))
            base_B = (ts[:, None] ** 1.5) * np.exp(
                1j * np.real(np.outer(grid["zs"], np.conj(kj))) - np.outer(ts - Y, ak)
            )
            W_A = np.exp(-np.outer(Y * ak, COSH_U_M1)) * BESSEL_W[None, :]
            x_B = np.outer(ts, ak)
            W_B = np.exp(-np.outer(x_B.ravel(), COSH_U_M1)) * BESSEL_W[None, :]
            self.blocks.append((j, len(kj), dir_s1, base_A, base_B, W_A, W_B, x_B.shape))

    def svs_at_lam(self, lam, q=2, use_gram=False):
        c_minus = np.cosh((0.5 - 1j * lam) * BESSEL_U)
        c_plus = np.cosh((0.5 + 1j * lam) * BESSEL_U)
        X_blocks = []
        for j, nj, dir_s1, base_A, base_B, W_A, W_B, sh_B in self.blocks:
            ekA_m = W_A @ c_minus
            ekA_p = W_A @ c_plus
            M_A = np.stack([base_A * ekA_m[None, :], base_A * ekA_p[None, :] * dir_s1], axis=1)
            ekB_m = (W_B @ c_minus).reshape(sh_B)
            ekB_p = (W_B @ c_plus).reshape(sh_B)
            M_B = np.stack([base_B * ekB_m, base_B * ekB_p * dir_s1], axis=1)
            _, R_j = np.linalg.qr(M_A.reshape(2 * self.npts, nj), mode="reduced")
            R_j_inv = np.linalg.inv(R_j)
            M_A_p = np.einsum("nsm,mk->nsk", M_A, R_j_inv, optimize=True)
            M_B_p = np.einsum("nsm,mk->nsk", M_B, R_j_inv, optimize=True)
            UM_A = np.einsum("nst,ntk->nsk", self.Us, M_A_p, optimize=True)
            diff_j = -np.einsum("ne,nsk->nsek", self.Es_V[:, :, j], UM_A, optimize=True)
            diff_j[:, :, j, :] += M_B_p
            X_blocks.append(diff_j.reshape(4 * self.npts, nj))
        X = np.hstack(X_blocks)
        if use_gram:
            G = X.conj().T @ X
            ev = eigh(G, eigvals_only=True, subset_by_index=[0, min(q - 1, G.shape[0] - 1)], check_finite=False)
            return [float(math.sqrt(max(float(v), 0.0))) for v in ev]
        R_X = np.linalg.qr(X, mode="r")
        svs = np.linalg.svd(R_X, compute_uv=False)[::-1]
        return [float(x) for x in svs[:q]]


def find_lowest_nonzero_lambdas(grid, alpha, cut, lam_max=1.0, n_scan=37):
    """Scan real lambda in [-lam_max, lam_max] for local minima of sv_1(lambda) via exact Bessel solver."""
    ev = PrecomputedBesselEvaluator(grid, alpha, cut)
    lams = np.linspace(-lam_max, lam_max, n_scan)
    svs = [ev.svs_at_lam(float(lv), q=2, use_gram=True)[0] for lv in lams]
    found = []
    for i in range(1, n_scan - 1):
        if svs[i] < svs[i - 1] and svs[i] <= svs[i + 1] and svs[i] < 0.25:
            res = minimize_scalar(
                lambda lv: ev.svs_at_lam(float(lv), q=1, use_gram=True)[0],
                bounds=(float(lams[i - 1]), float(lams[i + 1])),
                method="bounded",
                options={"xatol": 1e-5},
            )
            if float(res.fun) < 0.05:
                sv_qr = ev.svs_at_lam(float(res.x), q=2, use_gram=False)[0]
                if sv_qr < 0.02:
                    found.append({"lam": float(res.x), "sv": float(sv_qr)})
    dedup = []
    for item in sorted(found, key=lambda d: abs(d["lam"])):
        if not any(abs(item["lam"] - x["lam"]) < 1e-3 for x in dedup):
            dedup.append(item)
    return dedup


_FORK_GRID = None
_FORK_WALLS = None


def _init_worker(grid_obj, walls_obj):
    global _FORK_GRID, _FORK_WALLS
    _FORK_GRID = grid_obj
    _FORK_WALLS = walls_obj


def _stage1_one_angle(item):
    a, kind = item
    dist_wall = min(min(abs(a - w), 1.0 - abs(a - w)) for w in _FORK_WALLS)
    svs, meta, _ = solve_qr_svd(_FORK_GRID, a, cut=12, q=6)
    m_est = sum(1 for x in svs if x < 1e-3) if dist_wall >= 0.004 else -1
    return {
        "alpha": a,
        "kind": kind,
        "dist_wall": dist_wall,
        "n_cusp_periodic": meta["n_cusp_periodic"],
        "n_cols": meta["n_cols"],
        "sv": svs,
        "m_stage1": m_est,
    }


def _lam_track_one_angle(a_pt):
    lams_found = find_lowest_nonzero_lambdas(_FORK_GRID, a_pt, cut=9, lam_max=0.9, n_scan=37)
    return {"alpha": a_pt, "lowest_lambdas": lams_found[:6]}


def measure_linear_flow_at_alpha(grid, alpha0, cut, d_alpha=0.0025):
    """Measure exact linear flow slope d(lambda)/d(theta) (theta = 2*pi*alpha) around an isolated zero mode."""
    a_plus = (alpha0 + d_alpha) % 1.0
    lams_p = find_lowest_nonzero_lambdas(grid, a_plus, cut, lam_max=0.35, n_scan=35)
    d_theta = 2.0 * math.pi * d_alpha
    slopes = [item["lam"] / d_theta for item in lams_p]
    return {"d_alpha": d_alpha, "lams_at_plus": lams_p, "slopes_dlam_dtheta": slopes}


def solve_trivial_1x1_control(grid, alpha, cut, lam=0.0, q=4):
    """Exact rank-1 trivial-bundle solver on b++LR (s_t=+1, s_lam=-1) for B2035/B2037 flow control."""
    Y, Lt, Llam = grid["Y"], grid["Lt"], grid["Llam"]
    K = cut / Y
    mx = int(K * Lt / (2.0 * math.pi)) + 2
    my = int(K * Llam / (2.0 * math.pi)) + 2
    mu = ((alpha + 0.5) % 1.0) - 0.5
    ks = np.array([
        complex((2.0 * math.pi / Lt) * (m + mu), (2.0 * math.pi / Llam) * (n + 0.5))
        for m in range(-mx, mx + 1)
        for n in range(-my, my + 1)
        if 1e-9 < abs(complex((2.0 * math.pi / Lt) * (m + mu), (2.0 * math.pi / Llam) * (n + 0.5))) < K
    ], dtype=complex)
    npts = len(grid["z"])
    t_Y = np.full(npts, Y, dtype=float)
    ak = np.abs(ks)
    def evm(za, ta):
        ph = 1j * np.real(np.outer(za, np.conj(ks)))
        dc = np.outer(ta - Y, ak)
        if lam == 0.0:
            amp = (ta[:, None] / np.sqrt(ak)[None, :]) * np.exp(ph - dc)
            return np.stack([amp, amp * (-1j * ks / ak)[None, :]], axis=1)
        xm = np.outer(ta, ak)
        bs = (ta[:, None] ** 1.5) * np.exp(ph - dc)
        return np.stack([bs * bessel_ek(0.5 - 1j * lam, xm), bs * bessel_ek(0.5 + 1j * lam, xm) * (-1j * ks / ak)[None, :]], axis=1)
    MA = evm(grid["z"], t_Y)
    MB = evm(grid["zs"], grid["ts"])
    _, Rj = np.linalg.qr(MA.reshape(2 * npts, len(ks)), mode="reduced")
    Rji = np.linalg.inv(Rj)
    MAp = np.einsum("nsm,mk->nsk", MA, Rji, optimize=True)
    MBp = np.einsum("nsm,mk->nsk", MB, Rji, optimize=True)
    pf = np.exp(2j * math.pi * alpha * grid["deg_t_arr"])
    UMA = np.einsum("nst,ntk->nsk", grid["Us"], MAp, optimize=True) * pf[:, None, None]
    X = (MBp - UMA).reshape(2 * npts, len(ks))
    RX = np.linalg.qr(X, mode="r")
    svs = np.linalg.svd(RX, compute_uv=False)[::-1]
    return [float(x) for x in svs[:q]]


# ==============================================================================
# 3. MAIN BLIND EXECUTION PIPELINE
# ==============================================================================
def run_manifold_full(half_word, word, census_name):
    t0 = time.time()
    print(f"\n================ {half_word} -> {word} ({census_name}) ================", flush=True)
    geo = build_manifold_geometry(word)
    bundle = build_common_point_rep(geo)
    nx, ny = GRID_SIZES[word]
    grid_y1 = build_grid_reduction(geo, bundle, Y=0.60, nx=nx, ny=ny, ox=0.37, oy=0.21)
    grid_y2 = build_grid_reduction(geo, bundle, Y=0.65, nx=nx, ny=ny, ox=0.53, oy=0.41)
    grid_oos = build_grid_reduction(geo, bundle, Y=0.62, nx=8, ny=12, ox=0.71, oy=0.67)

    walls = sorted(bundle["unique_walls"])
    # Build frozen Stage-1 angle list: 72 uniform k/72 + 6 near-wall probes around every wall
    alpha_set = {round(k / 72.0, 10): ("uniform", k) for k in range(72)}
    for w in walls:
        for delta in (-0.030, -0.015, -0.005, 0.005, 0.015, 0.030):
            a_p = round((w + delta) % 1.0, 10)
            if a_p not in alpha_set:
                alpha_set[a_p] = ("near_wall", delta)
    angles_sorted = sorted(alpha_set.keys())

    # Stage 1: full-circle sweep at Y=0.60, cut=12 (parallelized across 6 spawn workers, exact R-only QR+SVD)
    mp_ctx = multiprocessing.get_context("spawn")
    t_s1 = time.time()
    with ProcessPoolExecutor(
        max_workers=6, mp_context=mp_ctx, initializer=_init_worker, initargs=(grid_y1, walls)
    ) as ex:
        sweep_rows = list(ex.map(_stage1_one_angle, [(a, alpha_set[a][0]) for a in angles_sorted]))
    print(f"  Stage 1 ({len(sweep_rows)} angles, cut=12) done in {time.time() - t_s1:.1f}s", flush=True)

    # Partition circle into open arcs bounded by walls
    arcs = []
    if len(walls) == 1:
        w0 = walls[0]
        arcs.append({"id": "arc_0", "start": w0, "end": w0 + 1.0, "length": 1.0})
    else:
        for i in range(len(walls)):
            w_a = walls[i]
            w_b = walls[i + 1] if i + 1 < len(walls) else walls[0] + 1.0
            arcs.append({"id": f"arc_{i}", "start": w_a, "end": w_b, "length": w_b - w_a})

    def in_arc(a, arc):
        aa = a if a >= arc["start"] - 1e-12 else a + 1.0
        return (arc["start"] + 1e-7) < aa < (arc["end"] - 1e-7)

    # Summarize each arc's pinned multiplicity and detect any extra isolated crossings!
    arc_summaries = []
    isolated_candidates = []
    for arc in arcs:
        rows_in = [r for r in sweep_rows if in_arc(r["alpha"], arc) and r["dist_wall"] >= 0.02]
        # Generic pinned multiplicity = minimum m_stage1 across interior of arc (dist >= 0.02)
        m_pinned = min(r["m_stage1"] for r in rows_in) if rows_in else 0
        # Check near-wall rows inside this arc too
        rows_near = [r for r in sweep_rows if in_arc(r["alpha"], arc) and r["dist_wall"] < 0.02]
        # Scan sv[m_pinned] across ALL rows inside this arc for any local minimum < 0.20 (extra isolated crossing!)
        arc_all = sorted(
            [r for r in sweep_rows if in_arc(r["alpha"], arc)],
            key=lambda r: (r["alpha"] if r["alpha"] >= arc["start"] else r["alpha"] + 1.0),
        )
        sv_next_idx = min(m_pinned, 5)
        for idx_r in range(1, len(arc_all) - 1):
            r_prev, r_cur, r_nxt = arc_all[idx_r - 1], arc_all[idx_r], arc_all[idx_r + 1]
            if r_cur["dist_wall"] < 0.02:
                continue
            v_p, v_c, v_n = r_prev["sv"][sv_next_idx], r_cur["sv"][sv_next_idx], r_nxt["sv"][sv_next_idx]
            if (v_c <= v_p and v_c <= v_n and v_c < 0.30) or (r_cur["m_stage1"] > m_pinned):
                a_lo = r_prev["alpha"] if r_prev["alpha"] >= arc["start"] else r_prev["alpha"] + 1.0
                a_hi = r_nxt["alpha"] if r_nxt["alpha"] >= arc["start"] else r_nxt["alpha"] + 1.0
                isolated_candidates.append((arc["id"], sv_next_idx, a_lo, a_hi, r_cur["alpha"], v_c))

        arc_summaries.append({
            "id": arc["id"],
            "start": arc["start"] % 1.0,
            "end": arc["end"] % 1.0,
            "length": arc["length"],
            "m_pinned_stage1": m_pinned,
            "max_pinned_sv_interior": max((r["sv"][m_pinned - 1] for r in rows_in), default=None) if m_pinned > 0 else None,
            "min_gap_sv_interior": min(r["sv"][m_pinned] for r in rows_in),
            "near_wall_probes": [
                {"alpha": r["alpha"], "dist_wall": r["dist_wall"], "sv": r["sv"][:4]}
                for r in rows_near
            ],
        })

    # Stage 2: refine every isolated candidate crossing & track nonzero-lambda flow!
    isolated_verified = []
    for arc_id, sv_idx, a_lo, a_hi, a_seed, v_seed in isolated_candidates:
        res = minimize_scalar(
            lambda aa: solve_qr_svd(grid_y1, float(aa % 1.0), cut=12, q=sv_idx + 2)[0][sv_idx],
            bounds=(a_lo, a_hi),
            method="bounded",
            options={"xatol": 1e-6},
        )
        a_star = float(res.x % 1.0)
        sv10, _, _ = solve_qr_svd(grid_y1, a_star, cut=10, q=6)
        sv12, _, _ = solve_qr_svd(grid_y1, a_star, cut=12, q=6)
        sv14_y1, m14_y1, w14_y1 = solve_qr_svd(grid_y1, a_star, cut=14, q=6, return_vectors=4)
        sv14_y2, _, _ = solve_qr_svd(grid_y2, a_star, cut=14, q=6)
        m_star = sum(1 for k in range(6) if sv14_y1[k] < 1e-4 and sv14_y2[k] < 1e-4)
        oos_list, pde_list = [], []
        for k_v in range(min(m_star, 4)):
            auto_r, pde_r = check_oos_and_pde(geo, bundle, grid_oos, a_star, w14_y1[k_v], m14_y1["ks"])
            oos_list.append(auto_r)
            pde_list.append(pde_r)
        flow_info = measure_linear_flow_at_alpha(grid_y1, a_star, cut=12, d_alpha=0.0025) if m_star > 0 else None
        isolated_verified.append({
            "arc_id": arc_id,
            "alpha_star": a_star,
            "m_confirmed": m_star,
            "sv_cut10_y1": sv10,
            "sv_cut12_y1": sv12,
            "sv_cut14_y1": sv14_y1,
            "sv_cut14_y2": sv14_y2,
            "oos_automorphy": oos_list,
            "pde_residuals": pde_list,
            "flow": flow_info,
        })

    # Stage 3: High-resolution dual-height + OOS + PDE confirmation at midpoint & quarter-points of every arc!
    stage3_arc_checks = []
    for arc in arcs:
        a_mid = (0.5 * (arc["start"] + arc["end"])) % 1.0
        a_q1 = (0.75 * arc["start"] + 0.25 * arc["end"]) % 1.0
        a_q3 = (0.25 * arc["start"] + 0.75 * arc["end"]) % 1.0
        for tag, a_pt in [("q1", a_q1), ("mid", a_mid), ("q3", a_q3)]:
            sv10, _, _ = solve_qr_svd(grid_y1, a_pt, cut=10, q=6)
            sv12, _, _ = solve_qr_svd(grid_y1, a_pt, cut=12, q=6)
            sv14_y1, m14_y1, w14_y1 = solve_qr_svd(grid_y1, a_pt, cut=14, q=6, return_vectors=4)
            sv14_y2, _, _ = solve_qr_svd(grid_y2, a_pt, cut=14, q=6)
            m_conf = sum(1 for k in range(6) if sv14_y1[k] < 1e-4 and sv14_y2[k] < 1e-4)
            oos_list, pde_list = [], []
            for k_v in range(min(m_conf, 4)):
                auto_r, pde_r = check_oos_and_pde(geo, bundle, grid_oos, a_pt, w14_y1[k_v], m14_y1["ks"])
                oos_list.append(auto_r)
                pde_list.append(pde_r)
            stage3_arc_checks.append({
                "arc_id": arc["id"],
                "point": tag,
                "alpha": a_pt,
                "m_confirmed": m_conf,
                "sv_cut10_y1": sv10,
                "sv_cut12_y1": sv12,
                "sv_cut14_y1": sv14_y1,
                "sv_cut14_y2": sv14_y2,
                "oos_automorphy": oos_list,
                "pde_residuals": pde_list,
            })

    # Also track lowest nonzero-lambda eigenvalues at selected points across circle (including near walls!)
    t_lm = time.time()
    sample_lams = sorted(
        {round((0.5 * (arc["start"] + arc["end"])) % 1.0, 6) for arc in arcs}
        | {round((w + d) % 1.0, 6) for w in walls for d in (-0.025, 0.025)}
    )
    with ProcessPoolExecutor(
        max_workers=6, mp_context=mp_ctx, initializer=_init_worker, initargs=(grid_y1, walls)
    ) as ex:
        lam_tracks = list(ex.map(_lam_track_one_angle, sample_lams))
    print(f"  Nonzero-lambda tracks ({len(lam_tracks)} angles, cut=9) done in {time.time() - t_lm:.1f}s", flush=True)

    elapsed = time.time() - t0
    print(f"  Completed {word} in {elapsed:.1f}s | walls={walls}", flush=True)
    for asu in arc_summaries:
        print(f"    {asu['id']} ({asu['start']:.4f}, {asu['end']:.4f}) len={asu['length']:.4f}: m_pinned={asu['m_pinned_stage1']}, max_pin_sv={asu['max_pinned_sv_interior']}, min_gap_sv={asu['min_gap_sv_interior']:.4f}", flush=True)
    for iso in isolated_verified:
        print(f"    ISOLATED {iso['arc_id']} alpha*={iso['alpha_star']:.6f}: m_confirmed={iso['m_confirmed']}, sv14_y1={iso['sv_cut14_y1'][:4]}, flow={iso['flow']['slopes_dlam_dtheta'] if iso['flow'] else None}", flush=True)

    return {
        "half_word": half_word,
        "double_cover_word": word,
        "census_name": census_name,
        "volume": geo["volume"],
        "Lt_max_cusp": geo["Lt"],
        "Llam_max_cusp": geo["Llam"],
        "cusp_area": geo["Lt"] * geo["Llam"],
        "spin_lift_signs": geo["spin_sgn"],
        "rho0_t_trace_real": float(np.trace(bundle["rt"]).real),
        "rho0_t_evals": [[float(z.real), float(z.imag)] for z in bundle["ev_t"]],
        "walls": walls,
        "grid_metrics": {
            "Y1": {"Y": grid_y1["Y"], "nx": nx, "ny": ny, "min_tout": grid_y1["min_tout"], "max_geo_err": grid_y1["max_geo_err"], "max_frame_err": grid_y1["max_frame_err"]},
            "Y2": {"Y": grid_y2["Y"], "nx": nx, "ny": ny, "min_tout": grid_y2["min_tout"], "max_geo_err": grid_y2["max_geo_err"], "max_frame_err": grid_y2["max_frame_err"]},
        },
        "arcs": arc_summaries,
        "isolated_zero_modes": isolated_verified,
        "stage3_arc_checks": stage3_arc_checks,
        "nonzero_lambda_tracks": lam_tracks,
        "stage1_sweep": sweep_rows,
        "elapsed_seconds": elapsed,
    }, geo, bundle, grid_y1


def main():
    t_all = time.time()
    results = {}
    geo_map, bundle_map, grid_map = {}, {}, {}

    for half_w, full_w, cname in MANIFOLD_SPECS:
        res, geo, bnd, grd = run_manifold_full(half_w, full_w, cname)
        results[full_w] = res
        geo_map[full_w], bundle_map[full_w], grid_map[full_w] = geo, bnd, grd

    # ==========================================================================
    # MANDATORY CALIBRATION CONTROLS (CTRL-1 .. CTRL-4)
    # ==========================================================================
    print("\n================ CALIBRATION CONTROLS ================", flush=True)
    # CTRL-1: Trivial 1x1 bundle on b++LR (B2035 first wave: m=2 at alpha=0, B2037 Bessel flow +-1.3873960)
    sv_triv_0 = solve_trivial_1x1_control(grid_map["LR"], 0.0, cut=14, lam=0.0, q=4)
    da_fl = 0.002
    dth_fl = 2.0 * math.pi * da_fl
    res_fl_pos = minimize_scalar(
        lambda lv: solve_trivial_1x1_control(grid_map["LR"], da_fl, cut=12, lam=float(lv), q=1)[0],
        bounds=(0.005, 0.030),
        method="bounded",
        options={"xatol": 1e-7},
    )
    res_fl_neg = minimize_scalar(
        lambda lv: solve_trivial_1x1_control(grid_map["LR"], da_fl, cut=12, lam=float(lv), q=1)[0],
        bounds=(-0.030, -0.005),
        method="bounded",
        options={"xatol": 1e-7},
    )
    slope_pos = float(res_fl_pos.x) / dth_fl
    slope_neg = float(res_fl_neg.x) / dth_fl
    ctrl1_flow_err = max(abs(slope_pos - B2037_CLOSED_FLOW), abs(slope_neg + B2037_CLOSED_FLOW))
    ctrl1_ok = bool(sv_triv_0[0] < 1e-5 and sv_triv_0[1] < 1e-5 and sv_triv_0[2] > 0.5 and ctrl1_flow_err < 1e-3)
    print(f"  CTRL-1 (m004 1x1 B2035/B2037): sv0={sv_triv_0[:3]}, slopes=[{slope_neg:.6f}, {slope_pos:.6f}] vs +-{B2037_CLOSED_FLOW:.6f} (err={ctrl1_flow_err:.2e}), ok={ctrl1_ok}", flush=True)

    # CTRL-2: Common-point 2T bundle on b++LR (B2040 second wave):
    #   Arc 1 (-1/6, 1/6) (tr(rho_0(t))=+1 at alpha=0, len 1/3) holds pinned m=1;
    #   Arc 2 (1/6, 5/6) (tr=-1 at alpha=1/2, len 2/3) holds m=0; leaves at walls 1/6, 5/6.
    lr_arc_small = [a for a in results["LR"]["arcs"] if abs(a["length"] - 1.0 / 3.0) < 1e-6][0]
    lr_arc_big = [a for a in results["LR"]["arcs"] if abs(a["length"] - 2.0 / 3.0) < 1e-6][0]
    lr_s3_small = [x for x in results["LR"]["stage3_arc_checks"] if x["arc_id"] == lr_arc_small["id"] and x["point"] == "mid"][0]
    lr_s3_big = [x for x in results["LR"]["stage3_arc_checks"] if x["arc_id"] == lr_arc_big["id"] and x["point"] == "mid"][0]
    ctrl2_ok = bool(
        lr_arc_small["m_pinned_stage1"] == 1
        and lr_s3_small["m_confirmed"] == 1
        and lr_s3_small["sv_cut14_y1"][0] < 1e-5
        and lr_s3_small["sv_cut14_y1"][1] > 0.5
        and lr_arc_big["m_pinned_stage1"] == 0
        and lr_s3_big["m_confirmed"] == 0
        and lr_s3_big["sv_cut14_y1"][0] > 0.5
    )
    print(f"  CTRL-2 (m004 2T B2040): arc(-1/6,1/6) m={lr_s3_small['m_confirmed']} sv={lr_s3_small['sv_cut14_y1'][:2]} | arc(1/6,5/6) m={lr_s3_big['m_confirmed']} sv={lr_s3_big['sv_cut14_y1'][:2]} | ok={ctrl2_ok}", flush=True)

    # CTRL-3: Q_8 spin-structure gauge equivalence on LLRR and LRLRLR
    geo_m136_mm = build_manifold_geometry("LLRR", spin_override={"a": -1, "b": 1, "c": -1})
    bnd_m136_mm = build_common_point_rep(geo_m136_mm)
    grd_m136_mm = build_grid_reduction(geo_m136_mm, bnd_m136_mm, Y=0.60, nx=18, ny=28, ox=0.37, oy=0.21)
    sv_pp_01, _, _ = solve_qr_svd(grid_map["LLRR"], 0.10, cut=10, q=4)
    sv_mm_01, _, _ = solve_qr_svd(grd_m136_mm, 0.10, cut=10, q=4)
    diff_m136_same = float(np.max(np.abs(np.array(sv_pp_01) - np.array(sv_mm_01))))

    geo_m136_pm = build_manifold_geometry("LLRR", spin_override={"a": 1, "b": 1, "c": -1})
    bnd_m136_pm = build_common_point_rep(geo_m136_pm)
    grd_m136_pm = build_grid_reduction(geo_m136_pm, bnd_m136_pm, Y=0.60, nx=18, ny=28, ox=0.37, oy=0.21)
    sv_pp_06, _, _ = solve_qr_svd(grid_map["LLRR"], 0.60, cut=10, q=4)
    sv_pm_01, _, _ = solve_qr_svd(grd_m136_pm, 0.10, cut=10, q=4)
    diff_m136_shift = float(np.max(np.abs(np.array(sv_pp_06) - np.array(sv_pm_01))))

    geo_lr3_alt = build_manifold_geometry("LRLRLR", spin_override={"a": -1, "b": 1, "c": 1})
    bnd_lr3_alt = build_common_point_rep(geo_lr3_alt)
    grd_lr3_alt = build_grid_reduction(geo_lr3_alt, bnd_lr3_alt, Y=0.60, nx=24, ny=28, ox=0.37, oy=0.21)
    sv_lr3_a, _, _ = solve_qr_svd(grid_map["LRLRLR"], 0.20, cut=10, q=4)
    sv_lr3_b, _, _ = solve_qr_svd(grd_lr3_alt, 0.20, cut=10, q=4)
    diff_lr3_spin = float(np.max(np.abs(np.array(sv_lr3_a) - np.array(sv_lr3_b))))
    ctrl3_ok = bool(diff_m136_same < 1e-11 and diff_m136_shift < 1e-11 and diff_lr3_spin < 1e-11)
    print(f"  CTRL-3 (Q_8 spin gauge): m136_same={diff_m136_same:.2e}, m136_shift={diff_m136_shift:.2e}, lr3_alt={diff_lr3_spin:.2e}, ok={ctrl3_ok}", flush=True)

    # CTRL-4: Exact 3-fold covering relation LRLRLR(beta) == union_{j=0}^2 LR((beta + 0.5 + j)/3 mod 1)
    cov_checks = []
    for beta_t in (0.125, 0.25, 0.50):
        m_lr3 = sum(1 for x in solve_qr_svd(grid_map["LRLRLR"], beta_t, cut=12, q=6)[0] if x < 1e-3)
        pre_ms = []
        pre_alphas = []
        for j in range(3):
            aj = ((beta_t + 0.5 + j) / 3.0) % 1.0
            pre_alphas.append(aj)
            mj = sum(1 for x in solve_qr_svd(grid_map["LR"], aj, cut=12, q=6)[0] if x < 1e-3)
            pre_ms.append(mj)
        cov_checks.append({
            "beta": beta_t,
            "m_LRLRLR": m_lr3,
            "preimage_alphas": pre_alphas,
            "m_LR_preimages": pre_ms,
            "sum_preimages": sum(pre_ms),
        })
    ctrl4_ok = all(c["m_LRLRLR"] == c["sum_preimages"] for c in cov_checks)
    print(f"  CTRL-4 (3-fold cover LRLRLR -> LR): {cov_checks}, ok={ctrl4_ok}", flush=True)

    controls_payload = {
        "CTRL_1_m004_1x1_B2035_B2037": {
            "sv_alpha0_cut14": sv_triv_0,
            "slopes_dlam_dtheta": [slope_neg, slope_pos],
            "B2037_exact": B2037_CLOSED_FLOW,
            "max_flow_err": ctrl1_flow_err,
            "passed": ctrl1_ok,
        },
        "CTRL_2_m004_2T_B2040_arcs": {
            "arc_short_m_pinned": lr_arc_small["m_pinned_stage1"],
            "arc_short_mid_sv": lr_s3_small["sv_cut14_y1"][:3],
            "arc_long_m_pinned": lr_arc_big["m_pinned_stage1"],
            "arc_long_mid_sv": lr_s3_big["sv_cut14_y1"][:3],
            "passed": ctrl2_ok,
        },
        "CTRL_3_Q8_spin_gauge_equiv": {
            "diff_m136_same": diff_m136_same,
            "diff_m136_shift": diff_m136_shift,
            "diff_lr3_spin": diff_lr3_spin,
            "passed": ctrl3_ok,
        },
        "CTRL_4_3fold_cover_LRLRLR_to_LR": {"checks": cov_checks, "passed": ctrl4_ok},
        "all_controls_passed": bool(ctrl1_ok and ctrl2_ok and ctrl3_ok and ctrl4_ok),
    }

    payload = {
        "task": "AGY-L6 (Card M54 / P-893)",
        "score": "0 of 19",
        "expectations_commit": "8821ab5f99851b2e0b32038776509b618765abf3",
        "expectations_sha256_16": "c650c5afc64b5d12",
        "controls": controls_payload,
        "manifolds": results,
        "total_elapsed_seconds": time.time() - t_all,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"\nWrote {OUT_JSON} in {payload['total_elapsed_seconds']:.1f}s (all_controls_passed={controls_payload['all_controls_passed']})", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
