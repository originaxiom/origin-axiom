#!/usr/bin/env python3
"""
Cold-Room Zero-Trust Referee Script for the A2-ALL-ALLOWED-BRIDGE Campaign.

Strict Guardrails Compliance:
- COMPLETELY DISJOINT standalone implementation: zero imports from any producer script.
- Zero measured physical numbers (0 of 19); never touches verification/sealed/.
- Every algebraic, spectral, representation-theoretic, and asymptotic claim is computed
  from scratch and verified numerically (no literal boolean/zero assignments).
- Mandatory Haar unitary basis-scrambling invariance check (< 1e-12) in R3.
- Disjoint algorithms:
    R1: Infinite-ray numeric boundary encoding on S^1 = partial F_2 -> [0, 1)
    R2: Explicit finite coset P^1(Z/NZ) induction + Laplace-transform Gauss-Laguerre
        and 30-digit mpmath quadrature (no Euler-Maclaurin)
    R3: Independent Haar SU(N)/SO(N) + basis scrambling + R1 Turaev cobracket scalar
    R4: Full PGL_2(Z) continued-fraction orbit DFS up to tr <= 250 + 40-digit mpmath
        1-variable Markoff solver, K-recurrence, block-free SO^+(3,1) Fox eigenvalues,
        and 4-point Richardson extrapolation.
"""

import math
import sys
import time
from collections import defaultdict

import mpmath as mp
import numpy as np
from scipy.special import j1


# =============================================================================
# Utility: Referee Ledger
# =============================================================================

class RefereeLedger:
    def __init__(self):
        self.rows = []

    def check(self, tag, desc, passed, metric_str):
        status = "PASS" if bool(passed) else "FAIL"
        self.rows.append((tag, desc, status, metric_str))
        print(f"  [{status}] {tag:<10s} | {desc:<48s} | {metric_str}")
        return bool(passed)

    def violations(self):
        return sum(1 for r in self.rows if r[2] != "PASS")

    def print_summary(self):
        print("\n" + "=" * 96)
        print("COLD-ROOM ZERO-TRUST REFEREE SUMMARY TABLE (A2-ALL-ALLOWED-BRIDGE)")
        print("=" * 96)
        print(f"{'Check':<10s} | {'Status':<6s} | {'Description':<48s} | Metric")
        print("-" * 96)
        for tag, desc, status, metric in self.rows:
            print(f"{tag:<10s} | {status:<6s} | {desc:<48s} | {metric}")
        print("-" * 96)
        v = self.violations()
        print(f"TOTAL CHECKS: {len(self.rows)}   PASSED: {len(self.rows) - v}   VIOLATIONS: {v}")
        print("=" * 96)
        return v


# =============================================================================
# R1: Involutive Lie Bialgebra & Quarter-Turn Isospectrality on Sigma_{1,1}
#     Disjoint Infinite-Ray Numeric Boundary Encoding on S^1 = partial F_2
# =============================================================================

INV4 = (2, 3, 0, 1)   # 0='a', 1='b', 2='A'=a^-1, 3='B'=b^-1
JMAP4 = (1, 0, 3, 2)  # J: a <-> b, A <-> B (orientation-reversing on Sigma_{1,1})

RAY_DEPTH = 30
POW3 = [0.25 / (3.0 ** k) for k in range(1, RAY_DEPTH + 1)]
_RAY_CACHE = {}


def reduce_f2(w):
    st = []
    for c in w:
        if st and st[-1] == INV4[c]:
            st.pop()
        else:
            st.append(c)
    return tuple(st)


def cyc_reduce_f2(w):
    st = list(reduce_f2(w))
    i, j = 0, len(st) - 1
    while i < j and st[i] == INV4[st[j]]:
        i += 1
        j -= 1
    if i > j:
        return ()
    return tuple(st[i:j + 1])


def canon_cyc_f2(w):
    w = cyc_reduce_f2(w)
    if not w:
        return ()
    n = len(w)
    return min(w[k:] + w[:k] for k in range(n))


def inv_word_f2(w):
    return tuple(INV4[c] for c in reversed(w))


def J_word_f2(w):
    return tuple(JMAP4[c] for c in w)


def periodic_ray_coord(w):
    """
    Map periodic reduced ray w^infinity starting at root 1 of Cayley tree T(F_2)
    to its counterclockwise numeric coordinate in [0, 1) on S^1 = partial F_2.
    Root sector uses base-4 in CCW order (a, b, A, B); each step uses base-3
    in CCW order after the incoming back-edge INV4[prev].
    """
    res = _RAY_CACHE.get(w)
    if res is not None:
        return res
    n = len(w)
    c0 = w[0]
    val = c0 * 0.25
    prev = c0
    for k in range(1, RAY_DEPTH + 1):
        c = w[k % n]
        d = ((c - INV4[prev]) % 4) - 1  # in {0, 1, 2}
        val += d * POW3[k - 1]
        prev = c
    _RAY_CACHE[w] = val
    return val


def boundary_link_sign(u, v):
    """
    Signed linking number in {-1, 0, +1} of two axes (u^-inf, u^+inf) and
    (v^-inf, v^+inf) at the unique entry vertex of u into axis(u) cap axis(v).
    Entry-vertex condition: backward edge of u is not incident to axis(v) at root.
    """
    u_back = INV4[u[-1]]
    if u_back == INV4[v[-1]] or u_back == v[0]:
        return 0
    um = periodic_ray_coord(inv_word_f2(u))
    up = periodic_ray_coord(u)
    vm = periodic_ray_coord(inv_word_f2(v))
    vp = periodic_ray_coord(v)
    if min(abs(um - vm), abs(um - vp), abs(up - vm), abs(up - vp)) < 1e-12:
        return 0
    tu = (up - um) % 1.0
    tvm = (vm - um) % 1.0
    tvp = (vp - um) % 1.0
    if tvm < tu and tvp > tu:
        return 1
    if tvm > tu and tvp < tu:
        return -1
    return 0


def goldman_bracket_ray(u, v):
    res = defaultdict(int)
    lu, lv = len(u), len(v)
    for i in range(lu):
        ui = u[i:] + u[:i]
        for j in range(lv):
            vj = v[j:] + v[:j]
            s = boundary_link_sign(ui, vj)
            if s != 0:
                w = canon_cyc_f2(ui + vj)
                if w:
                    res[w] += s
    return {k: c for k, c in res.items() if c != 0}


def turaev_cobracket_ray(w):
    res = defaultdict(int)
    L = len(w)
    for i in range(L):
        wi = w[i:] + w[:i]
        for j in range(L):
            if i == j:
                continue
            wj = w[j:] + w[:j]
            s = boundary_link_sign(wi, wj)
            if s != 0:
                if i < j:
                    s1 = w[i:j]
                    s2 = w[j:] + w[:i]
                else:
                    s1 = w[i:] + w[:j]
                    s2 = w[j:i]
                w1 = canon_cyc_f2(s1)
                w2 = canon_cyc_f2(s2)
                if not w1 or not w2 or w1 == w2:
                    continue
                if w1 < w2:
                    res[(w1, w2)] += s
                else:
                    res[(w2, w1)] -= s
    out = {}
    for k, c in res.items():
        if c % 2 != 0:
            raise RuntimeError(f"Non-even double count {c} in turaev_cobracket_ray for {w}")
        if c != 0:
            out[k] = c // 2
    return out


def run_r1(ledger):
    print("\n" + "=" * 96)
    print("R1: Involutive Lie Bialgebra & Quarter-Turn Isospectrality on Sigma_{1,1} (M=5)")
    print("=" * 96)
    M = 5
    words_by_len = defaultdict(set)

    def gen_words(cur):
        if cur:
            c = canon_cyc_f2(cur)
            if len(c) == len(cur):
                words_by_len[len(c)].add(c)
        if len(cur) == M:
            return
        for ch in range(4):
            if cur and ch == INV4[cur[-1]]:
                continue
            gen_words(cur + (ch,))

    gen_words(())
    all_words = []
    for l in range(1, M + 1):
        all_words.extend(sorted(words_by_len[l]))
    word_order = {w: idx for idx, w in enumerate(all_words)}

    # Basis of Lambda^bullet(L)_{<=5} with k >= 1
    basis = []

    def build_wedge(start_idx, cur_tuple, cur_len):
        if cur_tuple:
            basis.append(cur_tuple)
        for idx in range(start_idx, len(all_words)):
            w = all_words[idx]
            if cur_len + len(w) <= M:
                build_wedge(idx + 1, cur_tuple + (w,), cur_len + len(w))

    build_wedge(0, (), 0)
    basis.sort(key=lambda t: (len(t), sum(len(w) for w in t), tuple(word_order[w] for w in t)))
    basis_idx = {b: i for i, b in enumerate(basis)}
    dim = len(basis)

    # Precompute Goldman brackets and Turaev cobrackets
    br_cache = {}
    for i, u in enumerate(all_words):
        for j in range(i + 1, len(all_words)):
            v = all_words[j]
            if len(u) + len(v) <= M:
                br_cache[(u, v)] = goldman_bracket_ray(u, v)
    cobr_cache = {w: turaev_cobracket_ray(w) for w in all_words}

    def wedge_insert(elems):
        if len(set(elems)) < len(elems):
            return 0, None
        arr = list(elems)
        sign = 1
        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                if word_order[arr[i]] > word_order[arr[j]]:
                    arr[i], arr[j] = arr[j], arr[i]
                    sign = -sign
        return sign, tuple(arr)

    d_mat = np.zeros((dim, dim), dtype=float)
    delta_mat = np.zeros((dim, dim), dtype=float)
    iota_mat = np.zeros((dim, dim), dtype=float)
    J_mat = np.zeros((dim, dim), dtype=float)

    for col, b in enumerate(basis):
        k = len(b)
        sg, sb = wedge_insert(tuple(canon_cyc_f2(inv_word_f2(w)) for w in b))
        iota_mat[basis_idx[sb], col] = sg
        sg, sb = wedge_insert(tuple(canon_cyc_f2(J_word_f2(w)) for w in b))
        J_mat[basis_idx[sb], col] = sg

        if k >= 2:
            for i in range(k):
                for j in range(i + 1, k):
                    u, v = b[i], b[j]
                    br = br_cache[(u, v)]
                    ce_sign = (-1) ** (i + j - 1)
                    rest = b[:i] + b[i + 1:j] + b[j + 1:]
                    for w_out, coeff in br.items():
                        sg, sb = wedge_insert((w_out,) + rest)
                        if sg != 0:
                            d_mat[basis_idx[sb], col] += ce_sign * coeff * sg

        for i in range(k):
            cobr = cobr_cache[b[i]]
            left = b[:i]
            right = b[i + 1:]
            co_sign = (-1) ** i
            for (w1, w2), coeff in cobr.items():
                sg, sb = wedge_insert(left + (w1, w2) + right)
                if sg != 0:
                    delta_mat[basis_idx[sb], col] += co_sign * coeff * sg

    norm_d = np.linalg.norm(d_mat)
    norm_delta = np.linalg.norm(delta_mat)
    norm_d2 = np.linalg.norm(d_mat @ d_mat)
    norm_del2 = np.linalg.norm(delta_mat @ delta_mat)
    norm_anticomm = np.linalg.norm(d_mat @ delta_mat + delta_mat @ d_mat)

    ledger.check(
        "R1a.1", "Dimension of Lambda^bullet(L)_{<=5} == 685",
        dim == 685 and norm_d > 1.0 and norm_delta > 1.0,
        f"dim={dim}, ||d||={norm_d:.3f}, ||delta||={norm_delta:.3f}"
    )
    ledger.check(
        "R1a.2", "Exact involutive Lie bialgebra (d^2, delta^2, {d,delta})",
        max(norm_d2, norm_del2, norm_anticomm) < 1e-12,
        f"||d^2||={norm_d2:.2e}, ||del^2||={norm_del2:.2e}, ||{{d,del}}||={norm_anticomm:.2e}"
    )

    n_io_d = np.linalg.norm(iota_mat @ d_mat - d_mat @ iota_mat)
    n_io_del = np.linalg.norm(iota_mat @ delta_mat + delta_mat @ iota_mat)
    n_J_d = np.linalg.norm(J_mat @ d_mat @ J_mat + d_mat)
    n_J_del = np.linalg.norm(J_mat @ delta_mat @ J_mat + delta_mat)
    ledger.check(
        "R1b", "Symmetry algebra [iota,d], {iota,delta}, JdJ+d, JdelJ+del",
        max(n_io_d, n_io_del, n_J_d, n_J_del) < 1e-12,
        f"[io,d]={n_io_d:.1e}, {{io,del}}={n_io_del:.1e}, JdJ+d={n_J_d:.1e}, JdelJ+del={n_J_del:.1e}"
    )

    # Quarter-turn isospectrality
    D0 = d_mat + d_mat.T
    H0 = D0 + delta_mat + delta_mat.T
    k_deg = np.array([len(b) for b in basis], dtype=float)
    ev_D0, V_all_D0 = np.linalg.eigh(D0)
    ev_H0, V_all_H0 = np.linalg.eigh(H0)

    for lbl, theta in [("pi/2", math.pi / 2.0), ("0.777", 0.777)]:
        H_th = D0 + np.exp(1j * theta) * delta_mat + np.exp(-1j * theta) * delta_mat.T
        W_th = np.diag(np.exp(0.5j * theta * k_deg))
        err_sq = np.linalg.norm(W_th @ (H0 @ H0) @ W_th.conj().T - (H_th @ H_th))
        ev_th = np.linalg.eigvalsh(H_th)
        err_sp = float(np.max(np.abs(ev_H0 - ev_th)))
        ledger.check(
            f"R1c({lbl})", f"Quarter-turn isospectrality at theta={lbl}",
            err_sq < 1e-12 and err_sp < 1e-12,
            f"||W H0^2 W^dag - H_th^2||={err_sq:.2e}, max|spec diff|={err_sp:.2e}"
        )

    # Kernel dimensions & Tr_{ker}(iota) invariance on (0, 0, *) blocks
    ker_D0 = int(np.sum(np.abs(ev_D0) < 1e-10))
    ker_H0 = int(np.sum(np.abs(ev_H0) < 1e-10))
    lifted = ker_D0 - ker_H0
    ledger.check(
        "R1d.1", "Exact kernel dims ker(d+d^T)==111, ker(H0)==95 (16 lifted)",
        ker_D0 == 111 and ker_H0 == 95 and lifted == 16,
        f"ker(d+d^T)={ker_D0}, ker(H0)={ker_H0}, lifted={lifted}"
    )

    V_D0 = V_all_D0[:, np.abs(ev_D0) < 1e-10]
    V_H0 = V_all_H0[:, np.abs(ev_H0) < 1e-10]

    def hom_class(b):
        na = sum(w.count(0) - w.count(2) for w in b)
        nb = sum(w.count(1) - w.count(3) for w in b)
        return (na, nb)

    idx_00 = [i for i, b in enumerate(basis) if hom_class(b) == (0, 0)]
    max_tr_diff = 0.0
    block_reports = []
    # Check (0, 0, k) blocks and (0, 0, k%2) blocks
    for k_val in range(1, M + 1):
        sub = [i for i in idx_00 if len(basis[i]) == k_val]
        if not sub:
            continue
        P_D0 = V_D0[sub, :] @ V_D0[sub, :].T
        P_H0 = V_H0[sub, :] @ V_H0[sub, :].T
        io_sub = iota_mat[np.ix_(sub, sub)]
        tr_d = float(np.trace(P_D0 @ io_sub))
        tr_h = float(np.trace(P_H0 @ io_sub))
        max_tr_diff = max(max_tr_diff, abs(tr_d - tr_h))
        block_reports.append(f"k={k_val}:{tr_d:+.0f}/{tr_h:+.0f}")
    for p in (0, 1):
        sub = [i for i in idx_00 if len(basis[i]) % 2 == p]
        P_D0 = V_D0[sub, :] @ V_D0[sub, :].T
        P_H0 = V_H0[sub, :] @ V_H0[sub, :].T
        io_sub = iota_mat[np.ix_(sub, sub)]
        tr_d = float(np.trace(P_D0 @ io_sub))
        tr_h = float(np.trace(P_H0 @ io_sub))
        max_tr_diff = max(max_tr_diff, abs(tr_d - tr_h))
    # Also check (0, 0, J=+-1)
    J_00 = J_mat[np.ix_(idx_00, idx_00)]
    io_00 = iota_mat[np.ix_(idx_00, idx_00)]
    P_D0_00 = V_D0[idx_00, :] @ V_D0[idx_00, :].T
    P_H0_00 = V_H0[idx_00, :] @ V_H0[idx_00, :].T
    for sJ in (+1, -1):
        proj_J = 0.5 * (np.eye(len(idx_00)) + sJ * J_00)
        tr_d = float(np.trace(proj_J @ P_D0_00 @ io_00))
        tr_h = float(np.trace(proj_J @ P_H0_00 @ io_00))
        max_tr_diff = max(max_tr_diff, abs(tr_d - tr_h))

    ledger.check(
        "R1d.2", "Exact Tr_{ker}(iota) invariance on (0,0,*) blocks",
        max_tr_diff < 1e-12,
        f"max|Delta Tr|={max_tr_diff:.2e} ({', '.join(block_reports)})"
    )

    # Global Euler characteristic
    parity = np.diag((-1.0) ** k_deg)
    chi_chain = int(np.sum((-1) ** k_deg.astype(int)))
    chi_hom_D0 = float(np.trace(V_D0.T @ parity @ V_D0))
    chi_hom_H0 = float(np.trace(V_H0.T @ parity @ V_H0))
    ledger.check(
        "R1e", "Global Euler characteristic chi_chain == chi_hom == 9",
        chi_chain == 9 and abs(chi_hom_D0 - 9.0) < 1e-12 and abs(chi_hom_H0 - 9.0) < 1e-12,
        f"chi_chain={chi_chain}, chi_hom(D0)={chi_hom_D0:.6f}, chi_hom(H0)={chi_hom_H0:.6f}"
    )


# =============================================================================
# R2: Level N = 2..7 Congruence Chiral Blindness vs Gamma_0(N) Nebentypus
#     & Cusp-Pole Killing via Disjoint Laplace-Transform Gauss-Laguerre / mpmath
# =============================================================================

L2 = np.array([[1, 0], [1, 1]], dtype=int)
R2 = np.array([[1, 1], [0, 1]], dtype=int)
J2 = np.array([[0, 1], [1, 0]], dtype=int)


def lr_word_to_mat(w):
    M = np.eye(2, dtype=int)
    for ch in w:
        M = M @ (L2 if ch == "L" else R2)
    return M


def cyc_canon_str(w):
    return min(w[k:] + w[:k] for k in range(len(w)))


def is_prim_str(w):
    n = len(w)
    for d in range(1, n):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True


def mirror_lr(w):
    return "".join("R" if c == "L" else "L" for c in w)


def all_dirichlet_chars(N):
    """Return all non-trivial Dirichlet characters mod N for N in {2,3,4,5,6,7}."""
    units = [u for u in range(1, N) if math.gcd(u, N) == 1]
    phi = len(units)
    if phi == 1:
        return []
    # (Z/NZ)^* is cyclic for N <= 7
    gen = next(u for u in units if len({pow(u, k, N) for k in range(phi)}) == phi)
    chars = []
    for k in range(1, phi):
        ord_k = phi // math.gcd(k, phi)
        zeta = np.exp(2j * np.pi * k / phi)
        cmap = {0: 0.0 + 0.0j}
        for u in range(1, N):
            cmap[u] = 0.0 + 0.0j
        for m in range(phi):
            cmap[pow(gen, m, N)] = zeta ** m
        is_cplx = any(abs(v.imag) > 1e-10 for v in cmap.values())
        chars.append((f"chi_{k}(ord={ord_k})", ord_k, is_cplx, cmap))
    return chars


def build_p1_cosets(N):
    """
    Build exact coset representatives of Gamma_0(N) \\ SL_2(Z/NZ),
    indexed by projective line P^1(Z/NZ) = {(c, d) mod units : gcd(c, d, N) = 1}.
    Returns list of canonical representatives (a, b, c, d) in SL_2(Z/NZ)
    together with canonicalization map for bottom row (c, d).
    """
    units = [u for u in range(1, N) if math.gcd(u, N) == 1]
    orbit_id = {}
    canon_rows = []
    for c in range(N):
        for d in range(N):
            if math.gcd(math.gcd(c, d), N) != 1:
                continue
            if (c, d) in orbit_id:
                continue
            idx = len(canon_rows)
            canon_rows.append((c, d))
            for u in units:
                orbit_id[((u * c) % N, (u * d) % N)] = (idx, u)
    # Build one SL_2(Z/NZ) lift for each canonical bottom row (c, d)
    reps = []
    for c, d in canon_rows:
        found = None
        for a in range(N):
            for b in range(N):
                if (a * d - b * c) % N == 1:
                    found = np.array([[a, b], [c, d]], dtype=int)
                    break
            if found is not None:
                break
        if found is None:
            raise RuntimeError(f"Failed to lift ({c}, {d}) to SL_2(Z/{N}Z)")
        reps.append(found)
    return reps, orbit_id


def induced_class_function(M, N, reps, orbit_id, cmap):
    """
    Canonical induced character Ind_{Gamma_0(N)}^{SL_2(Z)}(chi)(M)
    computed directly from right cosets Gamma_0(N) \\ SL_2(Z/NZ):
      sum_{i : r_i M r_i^{-1} in Gamma_0(N)} chi(bottom-right of r_i M r_i^{-1}).
    """
    Mm = M % N
    total = 0.0 + 0.0j
    for i, r in enumerate(reps):
        prod = (r @ Mm) % N
        j, u = orbit_id[(int(prod[1, 0]), int(prod[1, 1]))]
        if j == i:
            # r_i M = h r_i with h in Gamma_0(N) and bottom-right(h) = u mod N
            total += cmap[u]
    return total


def mayer_gauss_laguerre_top(N, cmap, Q):
    """
    Disjoint Laplace-transform Gauss-Laguerre quadrature for the twisted
    Mayer-Gauss operator:
      (L_{s=1, chi} f)(z) = sum_{n=1}^infty chi(n) / (z+n)^2 * f(1/(z+n)).
    In Laplace space f(z) = int_0^infty e^{-zt} e^{-t} Psi(t) dt:
      (L Psi)(u) = [sum_{r=1}^N chi(r) e^{-(r-1)u}/(1 - e^{-Nu})]
                   * int_0^infty sqrt(u/t) J_1(2 sqrt(u t)) e^{-t} Psi(t) dt.
    """
    nodes, weights = np.polynomial.laguerre.laggauss(Q)
    U, T = np.meshgrid(nodes, nodes, indexing="ij")
    K = weights[None, :] * np.sqrt(U / T) * j1(2.0 * np.sqrt(U * T))
    fac = np.zeros(Q, dtype=complex)
    for r in range(1, N + 1):
        c = cmap[r % N]
        if abs(c) > 0:
            fac += c * np.exp(-(r - 1) * nodes) / (-np.expm1(-N * nodes))
    A = fac[:, None] * K
    evals = np.linalg.eigvals(A)
    idx = int(np.argmax(np.abs(evals)))
    return evals[idx]


def mayer_gauss_mpmath_top(N, cmap_mp, Q=40, dps=30):
    """
    Independent high-precision mpmath Laplace-transform Gauss-Laguerre
    verification (30-digit arithmetic, mpmath.besselj + Golub-Welsch Laguerre
    nodes/weights computed from scratch via symmetric tridiagonal eigensystem).
    """
    with mp.workdps(dps):
        # Symmetric tridiagonal Jacobi matrix for Laguerre polynomials L_Q(t):
        # diag_k = 2k + 1, subdiag_k = k + 1 (k = 0..Q-1)
        J_lag = mp.zeros(Q, Q)
        for k in range(Q):
            J_lag[k, k] = 2 * k + 1
            if k + 1 < Q:
                J_lag[k, k + 1] = k + 1
                J_lag[k + 1, k] = k + 1
        evals_l, evecs_l = mp.eigh(J_lag)
        nodes = [evals_l[k] for k in range(Q)]
        weights = [evecs_l[0, k] ** 2 for k in range(Q)]

        # Build Q x Q operator matrix in mpmath
        fac = []
        for i in range(Q):
            u = nodes[i]
            s = mp.mpc(0)
            denom = -mp.expm1(-N * u)
            for r in range(1, N + 1):
                c = cmap_mp[r % N]
                if c != 0:
                    s += c * mp.exp(-(r - 1) * u) / denom
            fac.append(s)

        A = mp.matrix(Q, Q)
        for i in range(Q):
            ui = nodes[i]
            fi = fac[i]
            for j in range(Q):
                tj = nodes[j]
                A[i, j] = fi * weights[j] * mp.sqrt(ui / tj) * mp.besselj(1, 2 * mp.sqrt(ui * tj))

        # Power iteration with Rayleigh quotient to find dominant eigenvalue
        v = mp.matrix([mp.mpc(1)] * Q)
        lam = mp.mpc(0)
        for _ in range(80):
            w = A * v
            # Normalize by largest-magnitude component
            nrm = max(abs(w[i]) for i in range(Q))
            v = w / nrm
            Aw = A * v
            num = sum(mp.conj(v[i]) * Aw[i] for i in range(Q))
            den = sum(mp.conj(v[i]) * v[i] for i in range(Q))
            lam_new = num / den
            if abs(lam_new - lam) < mp.mpf("1e-24"):
                lam = lam_new
                break
            lam = lam_new
        return complex(lam)


def run_r2(ledger):
    print("\n" + "=" * 96)
    print("R2: Level N=2..7 Congruence Chiral Blindness vs Gamma_0(N) Nebentypus & Cusp-Pole Killing")
    print("=" * 96)

    # Enumerate primitive chiral pairs (w, JwJ, rev(w)) of len 6..12
    chiral_pairs = []
    for n in range(6, 13):
        seen = set()
        prim = []
        for mask in range(1, (1 << n) - 1):
            w = "".join("L" if ((mask >> i) & 1) == 0 else "R" for i in range(n))
            c = cyc_canon_str(w)
            if c not in seen and is_prim_str(c):
                seen.add(c)
                prim.append(c)
        prim.sort()
        used = set()
        for w in prim:
            if w in used:
                continue
            rw = cyc_canon_str(w[::-1])
            jw = cyc_canon_str(mirror_lr(w))
            if w != rw and w != jw:
                chiral_pairs.append((w, jw, rw))
                used.add(w)
                used.add(rw)

    ledger.check(
        "R2.0", "Primitive chiral pairs (len 6..12) count == 241",
        len(chiral_pairs) == 241,
        f"count={len(chiral_pairs)}"
    )

    # Precompute matrices for each pair (unshifted M(w), mirror J M(w) J, rev J M(w)^T J)
    pair_mats = []
    for w, jw, rw in chiral_pairs:
        M = lr_word_to_mat(w)
        Mj = J2 @ M @ J2
        Mr = J2 @ M.T @ J2
        # Sanity: Mj == M(mirror_lr(w)) and Mr == M(w[::-1])
        pair_mats.append((w, M, Mj, Mr))

    # R2(a): Gamma_0(N) cap J Gamma_0(N) J Nebentypus discrimination for N = 2..7
    r2a_ok = True
    r2a_summary = []
    for N in range(2, 8):
        in_sub = [(w, M, Mj, Mr) for (w, M, Mj, Mr) in pair_mats if (M[1, 0] % N == 0 and M[0, 1] % N == 0)]
        chars = all_dirichlet_chars(N)
        if N == 2:
            r2a_summary.append(f"N=2:no_nontriv")
            continue
        for cname, ord_k, is_cplx, cmap in chars:
            dj = sum(1 for (_, M, Mj, _) in in_sub if abs(cmap[int(M[1, 1] % N)] - cmap[int(Mj[1, 1] % N)]) > 1e-10)
            dr = sum(1 for (_, M, _, Mr) in in_sub if abs(cmap[int(M[1, 1] % N)] - cmap[int(Mr[1, 1] % N)]) > 1e-10)
            if not is_cplx:
                if dj != 0 or dr != 0:
                    r2a_ok = False
            else:
                if N == 5 and (len(in_sub) != 5 or dj != 5 or dr != 5):
                    r2a_ok = False
                if N == 7 and (len(in_sub) != 4 or dj != 4 or dr != 4):
                    r2a_ok = False
            if (N in (3, 4, 6)) or (N == 5 and ord_k in (2, 4) and cname in ("chi_1(ord=4)", "chi_2(ord=2)")) or (N == 7 and cname in ("chi_1(ord=6)", "chi_2(ord=3)", "chi_3(ord=2)")):
                r2a_summary.append(f"N={N} {cname}:{dj}/{len(in_sub)}")

    ledger.check(
        "R2a", "Gamma_0(N) cap J Gamma_0(N) J Nebentypus threshold at N=5",
        r2a_ok,
        "; ".join(r2a_summary)
    )

    # R2(b): Induced class function Ind_{Gamma_0(N)}^{SL_2(Z)}(chi) on ALL 241 pairs for N=3..7
    ind_max_dist = 0
    ind_max_diff = 0.0
    ind_counts = []
    for N in (3, 4, 5, 6, 7):
        reps, orbit_id = build_p1_cosets(N)
        chars = all_dirichlet_chars(N)
        n_dist_N = 0
        for cname, ord_k, is_cplx, cmap in chars:
            for (_, M, Mj, Mr) in pair_mats:
                v0 = induced_class_function(M, N, reps, orbit_id, cmap)
                vj = induced_class_function(Mj, N, reps, orbit_id, cmap)
                vr = induced_class_function(Mr, N, reps, orbit_id, cmap)
                diff = max(abs(v0 - vj), abs(v0 - vr))
                ind_max_diff = max(ind_max_diff, diff)
                if diff > 1e-10:
                    n_dist_N += 1
        ind_max_dist = max(ind_max_dist, n_dist_N)
        ind_counts.append(f"N={N}({len(reps)} cosets):{n_dist_N}/241")

    ledger.check(
        "R2b", "Ind_{Gamma_0(N)}^{SL_2(Z)}(chi) distinguishes 0/241 (N=3..7)",
        ind_max_dist == 0 and ind_max_diff < 1e-12,
        f"max|diff|={ind_max_diff:.1e}; " + ", ".join(ind_counts)
    )

    # R2(c): Disjoint Laplace-transform Gauss-Laguerre + 25-digit mpmath Mayer-Gauss
    w3 = np.exp(2j * np.pi / 3.0)
    with mp.workdps(25):
        w3_mp = mp.exp(2j * mp.pi / 3)
        cases = [
            ("N=1 triv", 1, {0: 1.0}, {0: mp.mpf(1)}, 1.0000, 1e-12),
            ("N=5 chi_1(ord=4)", 5, {0: 0, 1: 1, 2: 1j, 4: -1, 3: -1j},
             {0: mp.mpf(0), 1: mp.mpc(1), 2: mp.mpc(0, 1), 4: mp.mpc(-1), 3: mp.mpc(0, -1)}, 0.3498, 5e-5),
            ("N=5 chi_2(ord=2)", 5, {0: 0, 1: 1, 2: -1, 4: 1, 3: -1},
             {0: mp.mpf(0), 1: mp.mpf(1), 2: mp.mpf(-1), 4: mp.mpf(1), 3: mp.mpf(-1)}, 0.1576, 5e-5),
            ("N=7 chi_2(ord=3)", 7, {0: 0, 1: 1, 3: w3, 2: w3**2, 6: 1, 4: w3, 5: w3**2},
             {0: mp.mpf(0), 1: mp.mpc(1), 3: w3_mp, 2: w3_mp**2, 6: mp.mpc(1), 4: w3_mp, 5: w3_mp**2}, 0.2178, 5e-5),
        ]

    for idx_c, (name, N, cmap_np, cmap_mp, approx_4d, tol_4d) in enumerate(cases, start=1):
        l100 = mayer_gauss_laguerre_top(N, cmap_np, Q=100)
        l140 = mayer_gauss_laguerre_top(N, cmap_np, Q=140)
        lmp = mayer_gauss_mpmath_top(N, cmap_mp, Q=55, dps=25)
        conv_q = abs(l140 - l100)
        conv_mp = abs(l140 - lmp)
        err_4d = abs(abs(l140) - approx_4d)
        cusp_ok = (abs(abs(l140) - 1.0) < 1e-12) if N == 1 else (abs(l140) < 0.99)
        ok = (conv_q < 1e-10) and (conv_mp < 1e-7) and (err_4d < tol_4d) and cusp_ok
        ledger.check(
            f"R2c.{idx_c}", f"Mayer-Gauss L_{{s=1,chi}} ({name})",
            ok,
            f"|lam1|={abs(l140):.10f}, |Q140-Q100|={conv_q:.1e}, |Q140-mp55|={conv_mp:.1e}"
        )


# =============================================================================
# R3: Universal Length-Only Chiral Cancellation & Turaev-Paired Survivor
#     Thresholds (SU(3) & SO(5)) + Haar Basis-Scrambling + Adjoint Partitions
# =============================================================================

def haar_u(N, rng):
    Z = (rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))) / math.sqrt(2.0)
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    return Q * (d / np.abs(d))[None, :]


def haar_su(N, rng):
    Q = haar_u(N, rng)
    det = np.linalg.det(Q)
    return Q * (det ** (-1.0 / N))


def haar_so(N, rng):
    Z = rng.normal(size=(N, N))
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    Q = Q * np.where(d >= 0, 1.0, -1.0)[None, :]
    if np.linalg.det(Q) < 0:
        Q[:, 0] = -Q[:, 0]
    return Q


def run_r3(ledger):
    print("\n" + "=" * 96)
    print("R3: Universal Length-Only Chiral Cancellation & Turaev-Paired Survivor Thresholds")
    print("=" * 96)

    # Enumerate primitive hyperbolic orbits in {L, R}^* len 2..10
    orbits = []
    for n in range(2, 11):
        seen = set()
        for mask in range(1, (1 << n) - 1):
            w = tuple((mask >> i) & 1 for i in range(n))  # 0='L' ('a'), 1='R' ('b')
            c = min(w[k:] + w[:k] for k in range(n))
            if c not in seen and not any(n % d == 0 and c == c[:d] * (n // d) for d in range(1, n)):
                seen.add(c)
        orbits.extend(sorted(seen))

    ledger.check("R3.0", "Primitive hyperbolic orbits (len 2..10) == 224", len(orbits) == 224, f"count={len(orbits)}")

    # Precompute geodesic lengths & matrix traces
    def tr_pos(w):
        M = np.eye(2, dtype=int)
        for b in w:
            M = M @ (L2 if b == 0 else R2)
        return int(M[0, 0] + M[1, 1])

    lengths = {}
    for w in orbits:
        t = float(tr_pos(w))
        lengths[w] = 2.0 * math.acosh(t / 2.0)

    # Independent reversal-odd Turaev scalar sigma_T(w) from disjoint R1 cobracket:
    # sigma_T(w) = sum_{(u,v) in delta(w)} c_{u,v} * (tr(M(u)) - tr(M(v)))
    sigs = {}
    for w in orbits:
        cobr = turaev_cobracket_ray(w)
        sigs[w] = sum(c * (tr_pos(u) - tr_pos(v)) for (u, v), c in cobr.items())

    max_odd_err = max(abs(sigs[w] + sigs[min(w[::-1][k:] + w[::-1][:k] for k in range(len(w)))]) for w in orbits)
    nz_sigs = sum(1 for v in sigs.values() if v != 0)
    chiral_count_2_10 = sum(1 for w in orbits if w != min(w[::-1][k:] + w[::-1][:k] for k in range(len(w))))
    ledger.check(
        "R3b.0", "Disjoint Turaev scalar sigma_T(rev(w)) == -sigma_T(w)",
        max_odd_err == 0 and nz_sigs == chiral_count_2_10 and nz_sigs > 0,
        f"max|sig(w)+sig(rev(w))|={max_odd_err}, nonzero={nz_sigs}/{chiral_count_2_10} chiral orbits"
    )

    rng = np.random.default_rng(2026122901)
    r_val = 1.7320508

    max_scramble_err = 0.0
    max_len_only_su = 0.0
    max_len_only_so = 0.0
    su_chiral = {}
    so_chiral = {}

    for grp, sampler, out_dict in [("SU", haar_su, su_chiral), ("SO", haar_so, so_chiral)]:
        for N in range(2, 8):
            A = sampler(N, rng)
            B = sampler(N, rng)
            # Guardrail 3: independent random Haar unitary basis scrambling U A U^dag, U B U^dag
            U = haar_u(N, rng)
            Ap = U @ A @ U.conj().T
            Bp = U @ B @ U.conj().T

            s_len_only = 0.0 + 0.0j
            s_chiral = 0.0 + 0.0j
            for w in orbits:
                M = np.eye(N, dtype=A.dtype)
                Mp = np.eye(N, dtype=complex)
                Mr = np.eye(N, dtype=A.dtype)
                for b in w:
                    M = M @ (A if b == 0 else B)
                    Mp = Mp @ (Ap if b == 0 else Bp)
                for b in reversed(w):
                    Mr = Mr @ (A if b == 0 else B)
                tr_w = np.trace(M)
                tr_p = np.trace(Mp)
                tr_r = np.trace(Mr)
                max_scramble_err = max(max_scramble_err, abs(tr_w - tr_p))
                l = lengths[w]
                s_len_only += 0.5 * (tr_w - tr_r) * math.exp(-0.5 * l) * math.sin(r_val * l)
                s_chiral += sigs[w] * tr_w * math.exp(-0.5 * l) * math.cos(r_val * l)

            if grp == "SU":
                max_len_only_su = max(max_len_only_su, abs(s_len_only))
            else:
                max_len_only_so = max(max_len_only_so, abs(s_len_only))
            out_dict[N] = abs(s_chiral)

    ledger.check(
        "R3.G3", "Haar unitary basis-scrambling invariance (N=2..7, SU&SO)",
        max_scramble_err < 1e-12,
        f"max|tr(U rho U^dag) - tr(rho)|={max_scramble_err:.2e}"
    )
    ledger.check(
        "R3a", "Universal length-only chiral cancellation (N=2..7, SU&SO)",
        max(max_len_only_su, max_len_only_so) < 1e-14,
        f"max|S_len| SU={max_len_only_su:.2e}, SO={max_len_only_so:.2e}"
    )

    su_ok = (su_chiral[2] < 1e-14) and all(su_chiral[N] > 0.1 for N in range(3, 8))
    so_ok = all(so_chiral[N] < 1e-14 for N in (2, 3, 4)) and all(so_chiral[N] > 0.1 for N in (5, 6, 7))
    ledger.check(
        "R3b.1", "Turaev-paired chiral threshold SU(2)=0, SU(3..7)=O(1)",
        su_ok,
        " ".join(f"SU({N}):{su_chiral[N]:.2e}" if N == 2 else f"SU({N}):{su_chiral[N]:.3f}" for N in range(2, 8))
    )
    ledger.check(
        "R3b.2", "Turaev-paired chiral threshold SO(2..4)=0, SO(5..7)=O(1)",
        so_ok,
        " ".join(f"SO({N}):{so_chiral[N]:.2e}" if N <= 4 else f"SO({N}):{so_chiral[N]:.3f}" for N in range(2, 8))
    )

    # R3(c): Exact adjoint reflection-partition identity p^2 + q^2 - 1 == 2 p q
    # Verified BOTH algebraically AND by explicit Ad_R eigenspace counting on su(N)
    splits = [(3, 2, 1), (5, 3, 2), (7, 4, 3)]
    part_ok = True
    part_strs = []
    for N, p, q in splits:
        # Build explicit Hermitian traceless basis of su(N) (dim N^2 - 1)
        R_refl = np.diag([1.0] * p + [-1.0] * q)
        basis_su = []
        for i in range(N):
            for j in range(i + 1, N):
                E1 = np.zeros((N, N), dtype=complex)
                E1[i, j] = E1[j, i] = 1.0
                basis_su.append(E1)
                E2 = np.zeros((N, N), dtype=complex)
                E2[i, j] = -1j
                E2[j, i] = 1j
                basis_su.append(E2)
        for i in range(N - 1):
            H = np.zeros((N, N), dtype=complex)
            H[i, i] = 1.0
            H[i + 1, i + 1] = -1.0
            basis_su.append(H)
        n_plus = sum(1 for X in basis_su if np.linalg.norm(R_refl @ X @ R_refl - X) < 1e-12)
        n_minus = sum(1 for X in basis_su if np.linalg.norm(R_refl @ X @ R_refl + X) < 1e-12)
        if not (n_plus == p * p + q * q - 1 and n_minus == 2 * p * q and n_plus == n_minus):
            part_ok = False
        part_strs.append(f"N={N}({p},{q}):{n_plus}=={n_minus}")

    ledger.check(
        "R3c", "Adjoint reflection partition p^2+q^2-1 == 2pq on su(N)",
        part_ok,
        ", ".join(part_strs)
    )


# =============================================================================
# R4: Characteristic Decomposition k_2 = 1 + chi_2 on PGL_2(Z) (tr <= 250)
#     & 40-Digit Independent Verification of tau(L^k F) ~ k^3 / pi^2
# =============================================================================

def enumerate_pgl2_orbits(max_trace=250):
    """
    Enumerate ALL primitive hyperbolic conjugacy classes in PGL_2(Z) with
    trace <= max_trace via continued-fraction words M_{c_1} ... M_{c_p},
    where M_c = [[0, 1], [1, c]] (det = -1; p even -> det=+1, p odd -> det=-1).
    Strict monotonicity of entries guarantees completeness.
    """
    seen = set()
    orbits = []  # (tuple, matrix, det, trace)

    def dfs(seq, M):
        tr = int(M[0, 0] + M[1, 1])
        if seq:
            # Check primitivity and cyclic canonical form
            p = len(seq)
            if tr <= max_trace:
                # For det=+1 (p even), hyperbolic requires tr >= 3 (always true for p >= 2)
                # For det=-1 (p odd), hyperbolic requires tr >= 1 (always true for p >= 1)
                c = min(seq[k:] + seq[:k] for k in range(p))
                if c not in seen:
                    is_prim = not any(p % d == 0 and c == c[:d] * (p // d) for d in range(1, p))
                    if is_prim:
                        seen.add(c)
                        det = 1 if (p % 2 == 0) else -1
                        orbits.append((c, M.copy(), det, tr))
        # Extend seq by appending c >= 1:
        # Next matrix M_next = M @ [[0, 1], [1, c]] has trace:
        #   tr(M_next) = M[0,1] + M[1,0] + c * M[1,1]
        # Note: if seq is empty, M = I, tr(M_c) = c.
        # Even if current tr > max_trace, appending c>=1 ONLY increases trace because
        # all entries of M are >= 0 and M[1,1] >= 1 (for len(seq) >= 1).
        if seq:
            base = int(M[0, 1] + M[1, 0])
            m11 = int(M[1, 1])
            if base + m11 > max_trace:
                return
            max_c = (max_trace - base) // m11
        else:
            max_c = max_trace

        for c in range(1, max_c + 1):
            # M @ [[0, 1], [1, c]]
            M_next = np.array([
                [M[0, 1], M[0, 0] + c * M[0, 1]],
                [M[1, 1], M[1, 0] + c * M[1, 1]],
            ], dtype=int)
            # Prune: for any further extension, future trace >= M_next[0,1] + M_next[1,0] + M_next[1,1]
            dfs(seq + (c,), M_next)

    dfs((), np.eye(2, dtype=int))
    return orbits


def k2_and_chi2_mod2(M):
    """
    Compute k_2(M) = #Fix_{P^1(F_2)}(M) = #{v in F_2^2 \\ {0} : M v = v (mod 2)}
    and chi_2(M mod 2) = trace of 2-dim standard irrep of S_3 = GL_2(F_2).
    """
    A = M % 2
    vecs = [(1, 0), (0, 1), (1, 1)]
    k2 = 0
    for x, y in vecs:
        nx = (A[0, 0] * x + A[0, 1] * y) % 2
        ny = (A[1, 0] * x + A[1, 1] * y) % 2
        if nx == x and ny == y:
            k2 += 1
    # Determine exact order of A in GL_2(F_2) ~= S_3
    I2 = np.eye(2, dtype=int)
    if np.array_equal(A, I2):
        chi2 = 2     # identity in S_3
    elif np.array_equal((A @ A) % 2, I2):
        chi2 = 0     # order 2 transposition in S_3
    else:
        chi2 = -1    # order 3 3-cycle in S_3
    return k2, chi2


def solve_markoff_LkF_40dps(k):
    """
    Solve the 1-variable Markoff equation for phi = L^k F = L^{k+1} R in 40-digit mpmath.
    Parameterize x^2 + 2 y^2 = x y^2 by w = sqrt(x - 2):
      x = w^2 + 2,  y = z = w + 2/w.
    Fixed-point equation: u_m(w) = x(w), where m = k + 1,
      u_0 = x, u_1 = y(x - 1), u_{n+1} = y u_n - u_{n-1}.
    """
    m = k + 1

    def F_eq(w):
        x = w * w + 2
        y = w + 2 / w
        u0 = x
        u1 = y * (x - 1)
        for _ in range(m):
            u0, u1 = u1, y * u1 - u0
        return u0 - x

    if m == 1:
        w_guess = mp.mpc("0.5", mp.sqrt(3) / 2)
    else:
        theta = mp.pi / (m + 2)
        y_g = 2 * mp.cos(theta)
        w_guess = (y_g + mp.sqrt(y_g * y_g - 8)) / 2

    w = mp.findroot(F_eq, w_guess, tol=mp.mpf("1e-36"))
    x = w * w + 2
    y = w + 2 / w
    # Verify both Markoff equation and recurrence fixed point
    u0, u1 = x, y * (x - 1)
    for _ in range(m):
        u0, u1 = u1, y * u1 - u0
    res_markoff = abs(x * x + 2 * y * y - x * y * y)
    res_fix = max(abs(u0 - x), abs(u1 - y))
    return w, x, y, res_markoff, res_fix


def build_jorgensen_sl2(x, y, z=None):
    """Exact SL_2(C) representation with tr(A)=x, tr(B)=y, tr(AB)=z, tr([A,B])=-2."""
    if z is None:
        z = y
    A = mp.matrix([[x - y / z, x / z], [x / z, y / z]])
    B = mp.matrix([[y - x / z, -y / z], [-y / z, x / z]])
    return A, B


def solve_markoff_nonor_LkF_dps(k):
    """
    Solve the 1-variable Markoff equation for the non-orientable family
    phi = L^k F (F: (a, b) -> (b, ab), det(F) = -1, orientation-reversing)
    via z = conj(y) = 2 cos(theta), conj(x) = y * (U_{k-1}(z/2) + 1) / U_k(z/2),
    and damped central-difference 2D Newton in theta = (tr, ti).
    """
    def F_eq(tr, ti):
        th = mp.mpc(tr, ti)
        z = 2 * mp.cos(th)
        y = mp.conj(z)
        s1 = mp.sin(th)
        uk_1 = mp.sin(k * th) / s1
        uk = mp.sin((k + 1) * th) / s1
        cx = y * (uk_1 + 1) / uk
        x = mp.conj(cx)
        eM = x * x + y * y + z * z - x * y * z
        return mp.re(eM), mp.im(eM)

    if k == 0:
        th0 = mp.acos(mp.mpc("1.5", mp.sqrt(3) / 2) / 2)
        tr, ti = mp.re(th0), mp.im(th0)
    elif k == 1:
        th0 = mp.acos(mp.mpc("1.55377", "0.64359") / 2)
        tr, ti = mp.re(th0), mp.im(th0)
    else:
        tr = mp.pi / (k + 2)
        ti = -mp.mpf("1.0") / (k + 2)

    h = mp.mpf("1e-22")
    max_step = mp.mpf("0.25") / (k + 2)
    for _ in range(60):
        f0, f1 = F_eq(tr, ti)
        if mp.hypot(f0, f1) < mp.mpf("1e-46"):
            break
        fp0, fp1 = F_eq(tr + h, ti)
        fm0, fm1 = F_eq(tr - h, ti)
        gp0, gp1 = F_eq(tr, ti + h)
        gm0, gm1 = F_eq(tr, ti - h)
        j00, j10 = (fp0 - fm0) / (2 * h), (fp1 - fm1) / (2 * h)
        j01, j11 = (gp0 - gm0) / (2 * h), (gp1 - gm1) / (2 * h)
        det = j00 * j11 - j01 * j10
        dtr = (j11 * f0 - j01 * f1) / det
        dti = (-j10 * f0 + j00 * f1) / det
        step = mp.hypot(dtr, dti)
        if step > max_step:
            scale = max_step / step
            dtr *= scale
            dti *= scale
        tr -= dtr
        ti -= dti

    th = mp.mpc(tr, ti)
    z = 2 * mp.cos(th)
    y = mp.conj(z)
    s1 = mp.sin(th)
    cx = y * (mp.sin(k * th) / s1 + 1) / (mp.sin((k + 1) * th) / s1)
    x = mp.conj(cx)
    # Independently verify Markoff equation and L^k F recurrence fixed point
    res_markoff = abs(x * x + y * y + z * z - x * y * z)
    u0, u1 = y, y * z - x
    for _ in range(k):
        u0, u1 = u1, z * u1 - u0
    res_fix = max(abs(u0 - mp.conj(x)), abs(u1 - mp.conj(z)))
    return x, y, z, res_markoff, res_fix


def find_sl2_anti_conjugator_dps(A, B, Ap, Bp):
    """Solve Ap P - P conj(A) = 0 and Bp P - P conj(B) = 0 in high-precision mpmath, det(P) = 1."""
    Ac, Bc = A.conjugate(), B.conjugate()
    rows = []
    for Pmat, Qmat in ((Ap, Ac), (Bp, Bc)):
        for i in range(2):
            for j in range(2):
                row = [mp.mpc(0)] * 4
                for r in range(2):
                    row[r * 2 + j] += Pmat[i, r]
                    row[i * 2 + r] -= Qmat[r, j]
                rows.append(row)
    M_np = np.array([[complex(c) for c in row] for row in rows])
    _, _, Vh = np.linalg.svd(M_np)
    tv = Vh[-1].conj()
    idx_max = int(np.argmax(np.abs(tv)))
    other = [i for i in range(4) if i != idx_max]
    C = mp.matrix([[rows[r][c] for c in other] for r in range(8)])
    rhs = mp.matrix([[-rows[r][idx_max]] for r in range(8)])
    Ch = C.conjugate().T
    sol = mp.lu_solve(Ch * C, Ch * rhs)
    t_vec = [mp.mpc(0)] * 4
    t_vec[idx_max] = mp.mpc(1)
    for idx_k, c in enumerate(other):
        t_vec[c] = sol[idx_k]
    P = mp.matrix([[t_vec[0], t_vec[1]], [t_vec[2], t_vec[3]]])
    P = P / mp.sqrt(P[0, 0] * P[1, 1] - P[0, 1] * P[1, 0])
    return P


def find_sl2_conjugator_40dps(A, B, Ap, Bp):
    """Solve Ap T - T A = 0 and Bp T - T B = 0 in 40-digit mpmath, det(T) = 1, tr(T) = +2."""
    rows = []
    for P, Q in ((Ap, A), (Bp, B)):
        for i in range(2):
            for j in range(2):
                row = [mp.mpc(0)] * 4
                for r in range(2):
                    row[r * 2 + j] += P[i, r]
                    row[i * 2 + r] -= Q[r, j]
                rows.append(row)
    M_np = np.array([[complex(c) for c in row] for row in rows])
    _, _, Vh = np.linalg.svd(M_np)
    tv = Vh[-1].conj()
    idx_max = int(np.argmax(np.abs(tv)))
    other = [i for i in range(4) if i != idx_max]
    C = mp.matrix([[rows[r][c] for c in other] for r in range(8)])
    rhs = mp.matrix([[-rows[r][idx_max]] for r in range(8)])
    Ch = C.conjugate().T
    sol = mp.lu_solve(Ch * C, Ch * rhs)
    t_vec = [mp.mpc(0)] * 4
    t_vec[idx_max] = mp.mpc(1)
    for idx_k, c in enumerate(other):
        t_vec[c] = sol[idx_k]
    T = mp.matrix([[t_vec[0], t_vec[1]], [t_vec[2], t_vec[3]]])
    T = T / mp.sqrt(T[0, 0] * T[1, 1] - T[0, 1] * T[1, 0])
    if mp.re(T[0, 0] + T[1, 1]) < 0:
        T = -T
    return T


def sl2_to_so31_mp(M):
    """Exact 40-digit map SL_2(C) -> SO^+(3,1) acting on Herm(2) via X -> M X M^dag."""
    s0 = mp.matrix([[1, 0], [0, 1]])
    s1 = mp.matrix([[0, 1], [1, 0]])
    s2 = mp.matrix([[0, mp.mpc(0, -1)], [mp.mpc(0, 1), 0]])
    s3 = mp.matrix([[1, 0], [0, -1]])
    basis = (s0, s1, s2, s3)
    Md = M.conjugate().T
    R = mp.matrix(4, 4)
    for j, Bj in enumerate(basis):
        Y = M * Bj * Md
        for i, Bi in enumerate(basis):
            val = (Y * Bi)[0, 0] + (Y * Bi)[1, 1]
            R[i, j] = mp.re(val) / 2
    return R


def run_r4(ledger):
    print("\n" + "=" * 96)
    print("R4: PGL_2(Z) Decomposition k_2 = 1 + chi_2 & 40-Digit Verification of tau(L^k F) ~ k^3/pi^2")
    print("=" * 96)

    # R4(a): PGL_2(Z) primitive orbits up to trace 250
    orbits = enumerate_pgl2_orbits(max_trace=250)
    n_pos = sum(1 for o in orbits if o[2] == 1)
    n_neg = sum(1 for o in orbits if o[2] == -1)
    errors = 0
    hist = defaultdict(int)
    for _, M, det, tr in orbits:
        k2, chi2 = k2_and_chi2_mod2(M)
        if k2 != 1 + chi2:
            errors += 1
        hist[k2] += 1

    ledger.check(
        "R4a", "k_2(M) == 1 + chi_2(M mod 2) on all PGL_2(Z) orbits (tr<=250)",
        errors == 0 and len(orbits) > 100,
        f"total={len(orbits)} (det+1:{n_pos}, det-1:{n_neg}), hist={dict(sorted(hist.items()))}, errors={errors}"
    )

    # R4(b_or): Orientable family L^{k+1} R (det = +1, tau_or = lam + 1/lam - 2)
    ks = [0, 1, 2, 3, 4, 5, 10, 20, 40, 60, 80, 100]
    taus = {}
    max_markoff_res = mp.mpf(0)
    max_conj_res = mp.mpf(0)
    max_fox_eig_diff = 0.0

    with mp.workdps(40):
        I4 = mp.eye(4)
        print("\n  [R4b_or] 40-digit Markoff & K-recurrence table for orientable L^{k+1} R (det=+1):")
        print(f"  {'k':>4s} | {'tau_or(L^{k+1}R)':>22s} | {'pi^2 * tau / k^3':>16s} | {'Markoff res':>11s} | {'Fox eig diff':>12s}")
        print("  " + "-" * 78)
        for k in ks:
            m = k + 1
            w, x, y, r_m, r_f = solve_markoff_LkF_40dps(k)
            max_markoff_res = max(max_markoff_res, r_m, r_f)
            A, B = build_jorgensen_sl2(x, y)
            AB = A * B
            Ap = A * (AB ** m)
            Bp = AB
            T = find_sl2_conjugator_40dps(A, B, Ap, Bp)
            errT = max(abs((T * A - Ap * T)[i, j]) for i in range(2) for j in range(2))
            errT = max(errT, max(abs((T * B - Bp * T)[i, j]) for i in range(2) for j in range(2)))
            max_conj_res = max(max_conj_res, errT)

            A4 = sl2_to_so31_mp(A)
            B4 = sl2_to_so31_mp(B)
            T4 = sl2_to_so31_mp(T)
            AB4 = A4 * B4

            # K-recurrence: K_0 = 0, K_{j+1} = I4 + AB4 * K_j
            K4 = mp.zeros(4, 4)
            for _ in range(m):
                K4 = I4 + AB4 * K4

            T4inv = T4 ** -1
            M00 = T4inv * (I4 + A4 * K4)
            M11 = T4inv * A4
            tau_K = sum(M00[i, i] + M11[i, i] for i in range(4)) - 8
            taus[k] = tau_K

            fox_str = "   --       "
            if k in (0, 1, 2, 3):
                M01 = T4inv * (A4 * K4 * A4)
                M10 = T4inv
                M8_np = np.zeros((8, 8), dtype=float)
                for i in range(4):
                    for j in range(4):
                        M8_np[i, j] = float(M00[i, j])
                        M8_np[i, j + 4] = float(M01[i, j])
                        M8_np[i + 4, j] = float(M10[i, j])
                        M8_np[i + 4, j + 4] = float(M11[i, j])
                evals_8 = np.linalg.eigvals(M8_np)
                order_ev = np.argsort(-np.abs(evals_8 - 1.0))
                lam_hi = evals_8[order_ev[0]]
                lam_lo = evals_8[order_ev[1]]
                tau_eig = float(np.real(lam_hi + lam_lo - 2.0))
                diff_eig = abs(float(tau_K) - tau_eig)
                max_fox_eig_diff = max(max_fox_eig_diff, diff_eig)
                fox_str = f"{diff_eig:12.3e}"

            ratio_str = f"{float(mp.pi**2 * tau_K / (k**3)):16.10f}" if k > 0 else "             N/A"
            print(f"  {k:4d} | {float(tau_K):22.10f} | {ratio_str} | {float(max(r_m, r_f)):11.2e} | {fox_str}")

        k_rich = [40, 60, 80, 100]
        V_rich = mp.matrix([[mp.mpf(1) / (mp.mpf(kv) ** p) for p in range(4)] for kv in k_rich])
        y_rich = mp.matrix([[taus[kv] / (mp.mpf(kv) ** 3)] for kv in k_rich])
        coeffs = mp.lu_solve(V_rich, y_rich)
        c_est = coeffs[0]
        pi2_c = mp.pi * mp.pi * c_est
        err_asym = abs(pi2_c - 1)

    ledger.check(
        "R4b_or.1", "Orientable L^{k+1}R 40-digit Markoff + conj (< 1e-34)",
        float(max_markoff_res) < 1e-34 and float(max_conj_res) < 1e-34,
        f"max Markoff={float(max_markoff_res):.2e}, max conj={float(max_conj_res):.2e}"
    )
    ledger.check(
        "R4b_or.2", "Orientable K-rec vs SO^+(3,1) Fox eigs (k=0..3)",
        max_fox_eig_diff < 1e-11 and abs(float(taus[0]) - 4.0) < 1e-14,
        f"tau_or(0)={float(taus[0]):.12f}, max|tau_K - tau_Fox|={max_fox_eig_diff:.2e}"
    )
    ledger.check(
        "R4b_or.3", "Orientable 4-pt Richardson (k=40..100): |pi^2*c-1|<1e-5",
        float(err_asym) < 1e-5,
        f"c={float(c_est):.12f}, pi^2*c={float(pi2_c):.10f}, |pi^2*c-1|={float(err_asym):.3e}"
    )

    # R4(b_nonor): Non-orientable family L^k F (F:(A,B)->(B,AB), det=-1, tau = lam - 1/lam)
    taus_nr = {}
    max_nr_markoff = mp.mpf(0)
    max_nr_conj = mp.mpf(0)
    max_nr_fox_diff = 0.0

    with mp.workdps(55):
        I4 = mp.eye(4)
        C_conj = mp.diag([1, 1, -1, 1])
        print("\n  [R4b_nonor] 55-digit Markoff & K-recurrence table for non-orientable L^k F (det=-1):")
        print(f"  {'k':>4s} | {'tau(L^k F)':>22s} | {'pi^2 * tau / k^3':>16s} | {'Markoff res':>11s} | {'Fox eig diff':>12s}")
        print("  " + "-" * 78)
        for k in ks:
            x, y, z, r_m, r_f = solve_markoff_nonor_LkF_dps(k)
            max_nr_markoff = max(max_nr_markoff, r_m, r_f)
            A, B = build_jorgensen_sl2(x, y, z)
            AB = A * B
            Ap = B * (AB ** k)
            Bp = AB
            P_F = find_sl2_anti_conjugator_dps(A, B, Ap, Bp)
            errP = max(abs((P_F * A.conjugate() - Ap * P_F)[i, j]) for i in range(2) for j in range(2))
            errP = max(errP, max(abs((P_F * B.conjugate() - Bp * P_F)[i, j]) for i in range(2) for j in range(2)))
            max_nr_conj = max(max_nr_conj, errP)

            LPhi_F = sl2_to_so31_mp(P_F) * C_conj
            A4 = sl2_to_so31_mp(A)
            B4 = sl2_to_so31_mp(B)
            AB4 = A4 * B4

            # K-recurrence: K_0 = 0, K_{j+1} = I4 + AB4 * K_j
            K4 = mp.zeros(4, 4)
            for _ in range(k):
                K4 = I4 + AB4 * K4

            LPhi_inv = LPhi_F ** -1
            M00 = LPhi_inv * (B4 * K4)
            M11 = LPhi_inv * A4
            # Three +1 and three -1 trivial eigenvalues cancel in trace: tr(M8) == lam - 1/lam
            tau_K = sum(M00[i, i] + M11[i, i] for i in range(4))
            taus_nr[k] = tau_K

            fox_str = "   --       "
            if k in (0, 1, 2, 3):
                M01 = LPhi_inv * (I4 + B4 * K4 * A4)
                M10 = LPhi_inv
                M8_np = np.zeros((8, 8), dtype=float)
                for i in range(4):
                    for j in range(4):
                        M8_np[i, j] = float(M00[i, j])
                        M8_np[i, j + 4] = float(M01[i, j])
                        M8_np[i + 4, j] = float(M10[i, j])
                        M8_np[i + 4, j + 4] = float(M11[i, j])
                evals_8 = np.linalg.eigvals(M8_np)
                ev_sorted = sorted(evals_8, key=lambda v: -abs(v))
                lam_hi = float(np.real(ev_sorted[0]))
                lam_lo = float(np.real(ev_sorted[-1]))
                tau_eig = lam_hi + lam_lo  # lam_lo == -1/lam_hi, so lam_hi + lam_lo == lam_hi - 1/lam_hi
                diff_eig = max(abs(float(tau_K) - tau_eig), abs(float(tau_K) - (lam_hi - 1.0 / lam_hi)))
                max_nr_fox_diff = max(max_nr_fox_diff, diff_eig)
                fox_str = f"{diff_eig:12.3e}"

            ratio_str = f"{float(mp.pi**2 * tau_K / (k**3)):16.10f}" if k > 0 else "             N/A"
            print(f"  {k:4d} | {float(tau_K):22.10f} | {ratio_str} | {float(max(r_m, r_f)):11.2e} | {fox_str}")

        k_rich = [40, 60, 80, 100]
        V_nr = mp.matrix([[mp.mpf(1) / (mp.mpf(kv) ** p) for p in range(4)] for kv in k_rich])
        y_nr = mp.matrix([[taus_nr[kv] / (mp.mpf(kv) ** 3)] for kv in k_rich])
        c_nr = mp.lu_solve(V_nr, y_nr)[0]
        pi2_c_nr = mp.pi * mp.pi * c_nr
        err_asym_nr = abs(pi2_c_nr - 1)

    ledger.check(
        "R4b_nr.1", "Non-orientable L^k F Markoff + anti-conj (< 1e-40)",
        float(max_nr_markoff) < 1e-40 and float(max_nr_conj) < 1e-40,
        f"max Markoff={float(max_nr_markoff):.2e}, max conj={float(max_nr_conj):.2e}"
    )
    ledger.check(
        "R4b_nr.2", "Non-orientable K-rec vs O^+(3,1) Fox eigs (k=0..3)",
        max_nr_fox_diff < 1e-11 and abs(float(taus_nr[0]) - 2.0) < 1e-14,
        f"tau(0)={float(taus_nr[0]):.12f}, max|tau_K - tau_Fox|={max_nr_fox_diff:.2e}"
    )
    ledger.check(
        "R4b_nr.3", "Non-orientable 4-pt Richardson (k=40..100): |pi^2*c-1|<1e-5",
        float(err_asym_nr) < 1e-5,
        f"c={float(c_nr):.12f}, pi^2*c={float(pi2_c_nr):.10f}, |pi^2*c-1|={float(err_asym_nr):.3e}"
    )


def main():
    t0 = time.time()
    print("=" * 96)
    print("A2-ALL-ALLOWED-BRIDGE: COLD-ROOM ZERO-TRUST REFEREE RUN")
    print("Disjoint standalone verification — zero producer imports, 0 of 19")
    print("=" * 96)

    ledger = RefereeLedger()
    run_r1(ledger)
    run_r2(ledger)
    run_r3(ledger)
    run_r4(ledger)

    v = ledger.print_summary()
    print(f"Elapsed: {time.time() - t0:.2f} s")
    sys.exit(0 if v == 0 else 1)


if __name__ == "__main__":
    main()
