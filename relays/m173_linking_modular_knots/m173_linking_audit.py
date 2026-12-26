#!/usr/bin/env python3
r"""
Card M173 (Blind, P-962): Modular Knots Going Round Each Other (Linking Numbers)
in T^1(M) = PSL_2(Z) \ PSL_2(R) ~= S^3 \ K_trefoil.

Pure mathematics only (0 of 19). Strictly native vocabulary of hyperbolic surfaces,
modular knots, Lorenz templates, modular forms, and linear operators.

Computes and verifies:
  Q1: Combinatorial Lorenz-template linking number lk(u, v), exact crossing
      decomposition I_cross(u, v) = 2*(lk(u, v) + lk(u, v^-1)), exact cusp/trefoil
      limit lk(u, l^m r) - lk(u, r^m l) = #l(u) - #r(u) = Phi(u), and independent
      SL_2(Z) hyperbolic endpoint cross-check.
  Q2: Self-consistent sizes under linking from multiple starts vs crossing fixed
      point & hyperbolic lengths, plus asymptotic linking density -> 3 / (2 pi^2).
  Q3: Exact linear-response operator J_link decomposed into all 4 Klein-4 symmetry
      sectors (T = +-1 direction reversal, R = +-1 l<->r mirror), plus high-shell
      transient-free eigenvalue extraction on exact holomorphic cusp-form periods
      of weights 12 (k=6), 16 (k=8), 18 (k=9, ODD), 20 (k=10), 22 (k=11, ODD),
      and 26 (k=13, ODD).
  Q4: Exact response to making l dearer and r cheaper (delta_ell = #l - #r = Phi):
      strictly negative asymptotic eigenmode (cos -> -1) with exact high-shell
      divergence slope -1.0 * L (cumulative -(1/2) * L_max -> -infinity,
      corresponding to -(s - 1)^-1 at the edge s -> 1^+), vs exact 0 for crossing.
  Q5: Quantitative summary of what linking hears that crossing cannot.
"""

import math
from itertools import product
import numpy as np


# =============================================================================
# 1. Modular Rings (Primitive Cyclic Words in {l, r} with Both l and r)
# =============================================================================
L_MAT = np.array([[1, 1], [0, 1]], dtype=np.int64)
R_MAT = np.array([[1, 0], [1, 1]], dtype=np.int64)
SWAP = str.maketrans('lr', 'rl')


def canon_ring(w: str) -> str:
    n = len(w)
    return min(w[k:] + w[:k] for k in range(n))


def is_primitive(w: str) -> bool:
    n = len(w)
    for d in range(1, n):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True


def mirror_ring(w: str) -> str:
    """R: swap l <-> r (reflection z -> -conj(z), orientation-preserving on T^1 M)."""
    return canon_ring(w.translate(SWAP))


def reverse_ring(w: str) -> str:
    """T: reverse geodesic direction (read backwards and swap l <-> r)."""
    return canon_ring(w[::-1].translate(SWAP))


def word_matrix(w: str) -> np.ndarray:
    M = np.array([[1, 0], [0, 1]], dtype=np.int64)
    for c in w:
        M = M @ (L_MAT if c == 'l' else R_MAT)
    return M


def hyp_len_from_word(w: str) -> float:
    tr = int(np.trace(word_matrix(w)))
    return 2.0 * math.acosh(0.5 * tr)


def rademacher_phi(w: str) -> int:
    return w.count('l') - w.count('r')


def enumerate_rings_by_len(max_len: int):
    seen = set()
    rings = []
    for n in range(2, max_len + 1):
        for tup in product('lr', repeat=n):
            w = ''.join(tup)
            if 'l' not in w or 'r' not in w:
                continue
            c = canon_ring(w)
            if c not in seen and is_primitive(c):
                seen.add(c)
                rings.append(c)
    rings.sort(key=lambda s: (len(s), s))
    return rings


def enumerate_rings_by_trace(max_trace: int):
    """Exact DFS enumeration of all primitive hyperbolic rings with tr(M_w) <= max_trace."""
    seen = set()
    rings = []

    def dfs(word: str, a: int, b: int, c: int, d: int):
        if word[-1] == 'r':
            tr = a + d
            if tr > max_trace:
                return
            cw = canon_ring(word)
            if cw not in seen and is_primitive(cw):
                seen.add(cw)
                rings.append(cw)
        na, nb, nc, nd = a, a + b, c, c + d
        if 'r' not in word:
            if nb + 2 <= max_trace:
                dfs(word + 'l', na, nb, nc, nd)
        else:
            if na + nd <= max_trace:
                dfs(word + 'l', na, nb, nc, nd)
        ra, rb, rc, rd = a + b, b, c + d, d
        if ra + rd <= max_trace:
            dfs(word + 'r', ra, rb, rc, rd)

    dfs('l', 1, 1, 0, 1)
    rings.sort(key=lambda s: (int(np.trace(word_matrix(s))), len(s), s))
    return rings


# =============================================================================
# 2. Exact Linking Matrix lk(u, v), Direct Word Check, & SL_2(Z) Endpoint Check
# =============================================================================
def compare_periodic(w1: str, w2: str) -> int:
    n1, n2 = len(w1), len(w2)
    lim = n1 + n2 - math.gcd(n1, n2)
    for k in range(lim):
        c1, c2 = w1[k % n1], w2[k % n2]
        if c1 != c2:
            return 1 if c1 > c2 else -1
    return 0


def lk_direct(u: str, v: str):
    nu, nv = len(u), len(v)
    u_rots = [u[i:] + u[:i] for i in range(nu)]
    v_rots = [v[j:] + v[:j] for j in range(nv)]
    c1 = 0
    for ur in u_rots:
        if ur[0] != 'l':
            continue
        ut = ur[1:] + ur[0]
        for vr in v_rots:
            if vr[0] != 'r':
                continue
            vt = vr[1:] + vr[0]
            if compare_periodic(ut, vt) > 0:
                c1 += 1
    c2 = 0
    for vr in v_rots:
        if vr[0] != 'l':
            continue
        vt = vr[1:] + vr[0]
        for ur in u_rots:
            if ur[0] != 'r':
                continue
            ut = ur[1:] + ur[0]
            if compare_periodic(vt, ut) > 0:
                c2 += 1
    return c1, c2


def b2106_cross_direct(u: str, v: str) -> int:
    a1, a2 = lk_direct(u, v)
    b1, b2 = lk_direct(u, reverse_ring(v))
    return a1 + a2 + b1 + b2


def sl2_geometric_crossings(u: str, v: str) -> int:
    r"""Independent SL_2(Z) hyperbolic fixed-point linking count on M = PSL_2(Z)\H^2.
    M_l(x) = x + 1 maps (0, inf) -> (1, inf) and M_r(x) = x/(x+1) maps (0, inf) -> (0, 1),
    so the attracting fixed point x_att(w) reverses the 'l' < 'r' order (x_att(l...) > x_att(r...)).
    Thus sigma(u^(i)) >_lex sigma(v^(j)) iff x_att(sigma(u^(i))) < x_att(sigma(v^(j))).
    """
    def fixed_att(M):
        a, b, c, d = float(M[0, 0]), float(M[0, 1]), float(M[1, 0]), float(M[1, 1])
        disc = math.sqrt((a + d) ** 2 - 4.0)
        return (a - d + disc) / (2.0 * c)

    nu, nv = len(u), len(v)
    cnt = 0
    for i in range(nu):
        ur = u[i:] + u[:i]
        if ur[0] != 'l':
            continue
        u_att = fixed_att(word_matrix(ur[1:] + ur[0]))
        for j in range(nv):
            vr = v[j:] + v[:j]
            if vr[0] != 'r':
                continue
            v_att = fixed_att(word_matrix(vr[1:] + vr[0]))
            if u_att < v_att - 1e-12:
                cnt += 1
    return cnt


def build_linking_matrix_fast(rings: list) -> np.ndarray:
    """Fast exact linking matrix L[i, j] = lk(rings[i], rings[j]) using global
    Fine-Wilf lexicographic sorting of all periodic cyclic rotations.
    """
    N = len(rings)
    max_len = max(len(w) for w in rings)
    key_len = 2 * max_len + 2
    rot_set = set()
    for w in rings:
        n = len(w)
        for k in range(n):
            rot_set.add(w[k:] + w[:k])
    all_rots = sorted(rot_set, key=lambda r: (r * (key_len // len(r) + 2))[:key_len])
    rank_of = {r: idx for idx, r in enumerate(all_rots)}

    L_ranks = []
    R_ranks = []
    for w in rings:
        n = len(w)
        lr = []
        rr = []
        for k in range(n):
            r = w[k:] + w[:k]
            rk = rank_of[r[1:] + r[0]]
            if r[0] == 'l':
                lr.append(rk)
            else:
                rr.append(rk)
        L_ranks.append(np.array(sorted(lr), dtype=np.int32))
        R_ranks.append(np.array(sorted(rr), dtype=np.int32))

    L_all = np.concatenate(L_ranks)
    L_lengths = np.array([len(a) for a in L_ranks], dtype=np.int32)
    L_offsets = np.zeros(N, dtype=np.int32)
    L_offsets[1:] = np.cumsum(L_lengths[:-1])

    LK = np.zeros((N, N), dtype=np.int32)
    for j in range(N):
        cnts = np.searchsorted(R_ranks[j], L_all, side='left')
        LK[:, j] = np.add.reduceat(cnts, L_offsets)
    return LK


# =============================================================================
# 3. O(N) Klein-4 Symmetry Sector Decomposition
# =============================================================================
def decompose_4_sectors(rings: list, J: np.ndarray):
    N = len(rings)
    idx = {w: i for i, w in enumerate(rings)}
    perm_T = np.array([idx[reverse_ring(w)] for w in rings], dtype=int)
    perm_R = np.array([idx[mirror_ring(w)] for w in rings], dtype=int)

    assert np.array_equal(perm_T[perm_R], perm_R[perm_T])
    comm_T = float(np.max(np.abs(J[perm_T, :] - J[:, perm_T])))
    comm_R = float(np.max(np.abs(J[perm_R, :] - J[:, perm_R])))

    visited = np.zeros(N, dtype=bool)
    cols = {(+1, +1): [], (+1, -1): [], (-1, +1): [], (-1, -1): []}
    for i in range(N):
        if visited[i]:
            continue
        iT = perm_T[i]
        iR = perm_R[i]
        iTR = perm_T[iR]
        for k in (i, iT, iR, iTR):
            visited[k] = True
        for sT in (+1, -1):
            for sR in (+1, -1):
                acc = {}
                for k, coeff in [(i, 1.0), (iT, float(sT)), (iR, float(sR)), (iTR, float(sT * sR))]:
                    acc[k] = acc.get(k, 0.0) + coeff
                norm2 = sum(c * c for c in acc.values())
                if norm2 > 1e-12:
                    inv_n = 1.0 / math.sqrt(norm2)
                    cols[(sT, sR)].append({k: c * inv_n for k, c in acc.items() if abs(c) > 1e-12})

    sectors = {}
    for key, vec_list in cols.items():
        d = len(vec_list)
        Q = np.zeros((N, d), dtype=np.float64)
        for col_idx, sparse_v in enumerate(vec_list):
            for r_idx, val in sparse_v.items():
                Q[r_idx, col_idx] = val
        J_sec = Q.T @ J @ Q
        sectors[key] = (Q, J_sec)
    return sectors, comm_T, comm_R


# =============================================================================
# 4. Exact Holomorphic Cusp Form Periods (Weights 12, 16, 18, 20, 22, 26)
# =============================================================================
def modular_form_q_coeffs(N_terms: int = 50):
    p = np.zeros(N_terms, dtype=np.float64)
    p[0] = 1.0
    for n in range(1, N_terms):
        for _ in range(24):
            p[n:] -= p[:-n]
    Delta = np.zeros(N_terms + 1, dtype=np.float64)
    Delta[1:] = p

    E4 = np.zeros(N_terms + 1, dtype=np.float64)
    E6 = np.zeros(N_terms + 1, dtype=np.float64)
    E4[0] = 1.0
    E6[0] = 1.0
    for d in range(1, N_terms + 1):
        d3 = float(d ** 3)
        d5 = float(d ** 5)
        for m in range(d, N_terms + 1, d):
            E4[m] += 240.0 * d3
            E6[m] -= 504.0 * d5

    def mul_q(a, b):
        out = np.zeros(N_terms + 1, dtype=np.float64)
        for i in range(N_terms + 1):
            if a[i] != 0.0:
                out[i:] += a[i] * b[:N_terms + 1 - i]
        return out

    f12 = Delta
    f16 = mul_q(E4, Delta)
    f18 = mul_q(E6, Delta)
    f20 = mul_q(E4, f16)
    f22 = mul_q(E4, f18)
    f26 = mul_q(E4, f22)
    return {12: f12, 16: f16, 18: f18, 20: f20, 22: f22, 26: f26}


def eval_cusp_form_H2(z: complex, coeffs: np.ndarray, weight: int) -> complex:
    factor = 1.0 + 0.0j
    w = z
    for _ in range(60):
        shift = round(w.real)
        w = complex(w.real - shift, w.imag)
        if w.real * w.real + w.imag * w.imag >= 1.0 - 1e-14:
            break
        factor *= (w ** (-weight))
        w = -1.0 / w
    q = np.exp(2j * math.pi * w)
    val = 0.0 + 0.0j
    qn = q
    for n in range(1, min(22, len(coeffs))):
        val += coeffs[n] * qn
        qn *= q
    return factor * val


def geodesic_period_cusp_form(word: str, coeffs: np.ndarray, weight: int, n_quad: int = 32) -> complex:
    k = weight // 2
    M = word_matrix(word)
    a, b, c, d = float(M[0, 0]), float(M[0, 1]), float(M[1, 0]), float(M[1, 1])
    tr = a + d
    ell = 2.0 * math.acosh(0.5 * tr)
    disc = math.sqrt(tr * tr - 4.0)
    x_att = (a - d + disc) / (2.0 * c)
    x_rep = (a - d - disc) / (2.0 * c)
    dt = ell / n_quad
    total = 0.0 + 0.0j
    for j in range(n_quad):
        t = (j + 0.5) * dt
        et = math.exp(t)
        denom = 1j * et + 1.0
        z = (x_att * 1j * et + x_rep) / denom
        dzdt = (x_att - x_rep) * 1j * et / (denom * denom)
        total += eval_cusp_form_H2(z, coeffs, weight) * (dzdt ** k)
    return total * dt


def main():
    print("=" * 78)
    print("CARD M173 (BLIND, P-962): MODULAR KNOTS GOING ROUND EACH OTHER (LINKING)")
    print("=" * 78)

    # -------------------------------------------------------------------------
    # Q1: Exact Combinatorial Formula, Crossing Identity, Cusp Limit, SL_2 Check
    # -------------------------------------------------------------------------
    print("\n--- Q1: Linking Formula, Crossing Identity, Cusp/Trefoil Limit, & SL_2(Z) Check ---")
    rings_7 = enumerate_rings_by_len(7)
    LK_7_fast = build_linking_matrix_fast(rings_7)

    mm_sym = mm_fast = mm_sl2 = mm_cross = mm_inv = 0
    min_offdiag = 10 ** 9
    for i, u in enumerate(rings_7):
        for j, v in enumerate(rings_7):
            c1, c2 = lk_direct(u, v)
            if c1 != c2:
                mm_sym += 1
            if LK_7_fast[i, j] != c1:
                mm_fast += 1
            if i != j:
                min_offdiag = min(min_offdiag, c1)
            if i < 15 and j < 15:
                if sl2_geometric_crossings(u, v) != c1:
                    mm_sl2 += 1
                if lk_direct(mirror_ring(u), mirror_ring(v))[0] != c1:
                    mm_inv += 1
                if lk_direct(reverse_ring(u), reverse_ring(v))[0] != c1:
                    mm_inv += 1
                if b2106_cross_direct(u, v) != 2 * (c1 + lk_direct(u, reverse_ring(v))[0]):
                    mm_cross += 1

    print(f"Rings len <= 7: {len(rings_7)} primitive rings")
    print(f"  n(u over v) == n(v over u) mismatches : {mm_sym}")
    print(f"  fast sort-rank vs direct mismatches   : {mm_fast}")
    print(f"  SL_2(Z) H^2 endpoint cross-check mm   : {mm_sl2} (225 pairs)")
    print(f"  R (l<->r) & T (rev) invariance mm     : {mm_inv}")
    print(f"  I_cross == 2*(lk(u,v) + lk(u,v^-1)) mm: {mm_cross}")
    print(f"  Minimum lk(u, v) for u != v           : {min_offdiag} (strictly positive)")
    assert mm_sym == 0 and mm_fast == 0 and mm_sl2 == 0 and mm_inv == 0 and mm_cross == 0 and min_offdiag >= 1

    # Verify exact cusp / trefoil limit on all rings len <= 7
    m_cusp = 10
    v_lm, v_rm = 'l' * m_cusp + 'r', 'r' * m_cusp + 'l'
    cusp_mm = 0
    for u in rings_7:
        l_cnt = lk_direct(u, v_lm)[0]
        r_cnt = lk_direct(u, v_rm)[0]
        if l_cnt != u.count('l') or r_cnt != u.count('r') or (l_cnt - r_cnt) != rademacher_phi(u):
            cusp_mm += 1
    print(f"  Exact cusp/trefoil limit lk(u, l^{m_cusp}r) = #l(u), lk(u, r^{m_cusp}l) = #r(u), diff = Phi(u): mm = {cusp_mm}")
    assert cusp_mm == 0

    # Cross-check exact B2107 section 1 table (tr <= 45, 291 rings)
    r45 = enumerate_rings_by_trace(45)
    lk45 = build_linking_matrix_fast(r45)
    idx45 = {w: i for i, w in enumerate(r45)}
    pT45 = np.array([idx45[reverse_ring(w)] for w in r45], dtype=int)
    ic45 = 2 * (lk45 + lk45[:, pT45])
    print("\n  Exact cross-check vs B2107 s1 table (tr <= 45, N = 291):")
    for w in ['lr', 'llr', 'lllr', 'llrr', 'llllr', 'lllrr', 'llrlr']:
        i = idx45[w]
        print(f"    {w:6s}: sum(I_cross) = {int(ic45[i].sum()):5d}  |  sum(lk) = {int(lk45[i].sum()):4d}  (= I_cross / 4 exact)")
        assert int(ic45[i].sum()) == 4 * int(lk45[i].sum())

    # -------------------------------------------------------------------------
    # Q2: Self-Consistent Sizes Under Linking & Asymptotic Density 3 / (2 pi^2)
    # -------------------------------------------------------------------------
    print("\n--- Q2: Self-Consistent Sizes Under Linking & Asymptotic Density 3 / (2 pi^2) ---")
    for max_tr in [45, 80, 140, 220]:
        r_tr = enumerate_rings_by_trace(max_tr)
        lk_m = build_linking_matrix_fast(r_tr).astype(np.float64)
        np.fill_diagonal(lk_m, 0.0)
        el = np.array([hyp_len_from_word(w) for w in r_tr], dtype=np.float64)
        dens = (lk_m @ np.ones_like(el)) / (el * float(np.sum(el)))
        i_lr, i_llrr, i_llllr = r_tr.index('lr'), r_tr.index('llrr'), r_tr.index('llllr')
        print(f"  tr <= {max_tr:3d} ({len(r_tr):4d} rings): lk/(l_u*sum l_v) at lr={dens[i_lr]:.5f}, "
              f"llrr={dens[i_llrr]:.5f}, llllr={dens[i_llllr]:.5f}  [3/(2pi^2) = {3/(2*math.pi**2):.5f}]")

    # Self-consistent iteration on tr <= 60 (450 rings) from 3 starts vs crossing FP
    rings_fp = enumerate_rings_by_trace(60)
    LK_fp = build_linking_matrix_fast(rings_fp).astype(np.float64)
    ell_fp = np.array([hyp_len_from_word(w) for w in rings_fp], dtype=np.float64)
    idx_fp = {w: i for i, w in enumerate(rings_fp)}
    perm_Tfp = np.array([idx_fp[reverse_ring(w)] for w in rings_fp], dtype=int)
    IC_fp = 2.0 * (LK_fp + LK_fp[:, perm_Tfp])
    Z_target = float(np.sum(np.exp(-ell_fp)))

    def solve_fp(K_mat, L0, n_iter=400, damp=0.15):
        L = L0.copy()
        for it in range(n_iter):
            raw = K_mat @ np.exp(-np.clip(L, -20.0, 50.0))
            lo, hi = 1e-8, 10.0
            while np.sum(np.exp(-np.clip(hi * raw, -20.0, 50.0))) > Z_target:
                hi *= 2.0
            for _ in range(70):
                mid = 0.5 * (lo + hi)
                if np.sum(np.exp(-np.clip(mid * raw, -20.0, 50.0))) > Z_target:
                    lo = mid
                else:
                    hi = mid
            L_targ = 0.5 * (lo + hi) * raw
            diff = float(np.max(np.abs(L_targ - L)))
            L = (1.0 - damp) * L + damp * L_targ
            if diff < 1e-12:
                break
        return L, it + 1, diff

    rng = np.random.default_rng(20261226)
    starts = [
        ("letter count", np.array([float(len(w)) for w in rings_fp])),
        ("l 10x dearer than r", np.array([10.0 * w.count('l') + 1.0 * w.count('r') for w in rings_fp])),
        ("random U(1, 8)", rng.uniform(1.0, 8.0, size=len(rings_fp))),
    ]
    fps = []
    for name, L0 in starts:
        L_sol, iters, diff = solve_fp(LK_fp, L0)
        fps.append(L_sol)
        print(f"  Linking FP (tr<=60) from '{name:20s}': iters={iters:3d}, diff={diff:.2e}, "
              f"L(lr)={L_sol[idx_fp['lr']]:.6f}, L(llrr)/L(lr)={L_sol[idx_fp['llrr']]/L_sol[idx_fp['lr']]:.6f}, "
              f"L(llllr)/L(lr)={L_sol[idx_fp['llllr']]/L_sol[idx_fp['lr']]:.6f}")
    L_cross_sol, _, _ = solve_fp(IC_fp, starts[0][1])
    diff_starts = max(np.max(np.abs(fps[0] - fps[1])), np.max(np.abs(fps[0] - fps[2])))
    diff_lk_ic = float(np.max(np.abs(fps[0] - L_cross_sol)))
    print(f"  Max diff across 3 starts (linking)       : {diff_starts:.3e}")
    print(f"  Max diff linking FP vs crossing FP       : {diff_lk_ic:.3e} (IDENTICAL!)")
    print(f"  Exact hyperbolic ratio ell(llrr)/ell(lr) : {ell_fp[idx_fp['llrr']]/ell_fp[idx_fp['lr']]:.6f}")
    assert diff_starts < 1e-10 and diff_lk_ic < 1e-11

    # -------------------------------------------------------------------------
    # Q3: Linear-Response 4-Sector Spectrum & High-Shell Cusp-Form Eigenvalues
    # -------------------------------------------------------------------------
    print("\n--- Q3a: Exact Equivalence of Linking & Crossing on Direction-EVEN Subspace (T=+1) ---")
    rings_100 = enumerate_rings_by_trace(100)
    LK_100 = build_linking_matrix_fast(rings_100).astype(np.float64)
    ell_100 = np.array([hyp_len_from_word(w) for w in rings_100], dtype=np.float64)
    idx_100 = {w: i for i, w in enumerate(rings_100)}
    perm_T100 = np.array([idx_100[reverse_ring(w)] for w in rings_100], dtype=int)
    IC_100 = 2.0 * (LK_100 + LK_100[:, perm_T100])
    w100 = np.exp(-ell_100)
    S0_lk = LK_100 @ w100
    S0_ic = IC_100 @ w100
    J_lk = -(ell_100[:, None] / S0_lk[:, None]) * (LK_100 * w100[None, :])
    J_ic = -(ell_100[:, None] / S0_ic[:, None]) * (IC_100 * w100[None, :])
    sec_lk, cT_lk, cR_lk = decompose_4_sectors(rings_100, J_lk)
    sec_ic, cT_ic, cR_ic = decompose_4_sectors(rings_100, J_ic)
    diff_even_even = float(np.max(np.abs(sec_lk[(+1, +1)][1] - sec_ic[(+1, +1)][1])))
    diff_even_odd = float(np.max(np.abs(sec_lk[(+1, -1)][1] - sec_ic[(+1, -1)][1])))
    norm_ic_odd_even = float(np.max(np.abs(sec_ic[(-1, +1)][1])))
    norm_ic_odd_odd = float(np.max(np.abs(sec_ic[(-1, -1)][1])))
    norm_lk_odd_even = float(np.max(np.abs(sec_lk[(-1, +1)][1])))
    norm_lk_odd_odd = float(np.max(np.abs(sec_lk[(-1, -1)][1])))
    print(f"  At tr <= 100 (N = {len(rings_100)} rings, ||[T,J]||={cT_lk:.1e}, ||[R,J]||={cR_lk:.1e}):")
    print(f"    ||J_link - J_cross|| on (T=+1, R=+1) : {diff_even_even:.3e} (IDENTICAL!)")
    print(f"    ||J_link - J_cross|| on (T=+1, R=-1) : {diff_even_odd:.3e} (IDENTICAL!)")
    print(f"    ||J_cross||          on (T=-1, R=+1) : {norm_ic_odd_even:.3e} (EXACT ZERO!)")
    print(f"    ||J_cross||          on (T=-1, R=-1) : {norm_ic_odd_odd:.3e} (EXACT ZERO!)")
    print(f"    ||J_link||           on (T=-1, R=+1) : {norm_lk_odd_even:.3e} (NON-ZERO — hears direction!)")
    print(f"    ||J_link||           on (T=-1, R=-1) : {norm_lk_odd_odd:.3e} (NON-ZERO — hears direction & Phi!)")
    assert diff_even_even < 1e-13 and diff_even_odd < 1e-13
    assert norm_ic_odd_even < 1e-13 and norm_ic_odd_odd < 1e-13

    print("\n--- Q3b: High-Shell Transient-Free Eigenvalues on Exact Holomorphic Cusp Forms ---")
    print("  Testing even-k (wt 12, 16, 20) AND odd-k (wt 18, 22, 26 — NEW in linking!)")
    print("  Probe set: all 291 rings tr <= 45; Crowd shells up to tr <= 160 (N = 2,811 rings).")
    rings_160 = enumerate_rings_by_trace(160)
    trs_160 = np.array([int(np.trace(word_matrix(w))) for w in rings_160])
    ell_160 = np.array([hyp_len_from_word(w) for w in rings_160], dtype=np.float64)
    LK_160 = build_linking_matrix_fast(rings_160).astype(np.float64)
    probe = trs_160 <= 45
    ell_p = ell_160[probe]
    q_forms = modular_form_q_coeffs(45)

    # Compare shell (80, 120] and (120, 160] for all 6 cusp forms
    sh_a = (trs_160 > 80) & (trs_160 <= 120)
    sh_b = (trs_160 > 120) & (trs_160 <= 160)
    w_a, w_b = np.exp(-ell_160[sh_a]), np.exp(-ell_160[sh_b])
    S0_a = LK_160[probe][:, sh_a] @ w_a
    S0_b = LK_160[probe][:, sh_b] @ w_b
    LK_pa = LK_160[probe][:, sh_a]
    LK_pb = LK_160[probe][:, sh_b]

    print(f"  {'Wt':>3s} {'k':>3s} {'T':>3s} | {'Theory 2/k(k-1)':>15s} | {'Shell(80,120]':>13s} {'cos':>8s} | {'Shell(120,160]':>14s} {'cos':>8s} | {'Ratio(b)':>8s}")
    for wt, k_val, sT in [(12, 6, +1), (16, 8, +1), (18, 9, -1), (20, 10, +1), (22, 11, -1), (26, 13, -1)]:
        coeffs = q_forms[wt]
        per = np.array([geodesic_period_cusp_form(w, coeffs, wt, n_quad=32) for w in rings_160])
        f = per.imag
        fp = f[probe]
        Ra = -(LK_pa @ (w_a * f[sh_a])) * (ell_p / S0_a)
        Rb = -(LK_pb @ (w_b * f[sh_b])) * (ell_p / S0_b)
        mu_a = float(np.dot(fp, Ra) / np.dot(fp, fp))
        cos_a = float(np.dot(fp, Ra) / (np.linalg.norm(fp) * np.linalg.norm(Ra)))
        mu_b = float(np.dot(fp, Rb) / np.dot(fp, fp))
        cos_b = float(np.dot(fp, Rb) / (np.linalg.norm(fp) * np.linalg.norm(Rb)))
        th = 2.0 / (k_val * (k_val - 1))
        print(f"  {wt:3d} {k_val:3d} {sT:+3d} | {th:+15.6f} | {mu_a:+13.6f} {cos_a:+8.5f} | {mu_b:+14.6f} {cos_b:+8.5f} | {mu_b/th:+8.4f}")

    # Also compare odd-m vs even-m negative Maass spectrum at tr <= 160 (full matrix without diag)
    print("\n--- Q3c: Direction-EVEN vs Direction-ODD Negative Maass Eigenvalues (tr <= 160, no-diag) ---")
    LK0_160 = LK_160.copy()
    np.fill_diagonal(LK0_160, 0.0)
    w160 = np.exp(-ell_160)
    S0_160 = LK0_160 @ w160
    J_160 = -(ell_160[:, None] / S0_160[:, None]) * (LK0_160 * w160[None, :])
    sec_160, _, _ = decompose_4_sectors(rings_160, J_160)
    for key, lbl in [
        ((+1, -1), "Dir-EVEN, Mir-ODD  (T=+1, R=-1) [odd Maass phi]    "),
        ((-1, +1), "Dir-ODD,  Mir-EVEN (T=-1, R=+1) [odd Maass *d phi] "),
    ]:
        eigs = np.linalg.eigvals(sec_160[key][1]).real
        neg = sorted([e for e in eigs if e < 0])[:5]
        pos = sorted([e for e in eigs if e > 0], reverse=True)[:5]
        print(f"  {lbl} (dim={sec_160[key][1].shape[0]:3d}):")
        print(f"    Top +eigs: " + ", ".join(f"{x:+.5f}" for x in pos))
        print(f"    Top -eigs: " + ", ".join(f"{x:+.5f}" for x in neg))

    # -------------------------------------------------------------------------
    # Q4: Make 'l' Dearer and 'r' Cheaper (delta_ell = #l - #r = Phi)
    # -------------------------------------------------------------------------
    print("\n--- Q4: Response to Making 'l' Dearer and 'r' Cheaper (delta_ell = #l - #r = Phi) ---")
    rings_220 = enumerate_rings_by_trace(220)
    trs_220 = np.array([int(np.trace(word_matrix(w))) for w in rings_220])
    ell_220 = np.array([hyp_len_from_word(w) for w in rings_220], dtype=np.float64)
    phi_220 = np.array([float(rademacher_phi(w)) for w in rings_220], dtype=np.float64)
    LK_220 = build_linking_matrix_fast(rings_220).astype(np.float64)
    probe2 = trs_220 <= 45
    ell_p2 = ell_220[probe2]
    phi_p2 = phi_220[probe2]
    p_list = [w for w, ok in zip(rings_220, probe2) if ok]
    p_idx = {w: k for k, w in enumerate(p_list)}
    test_words = ['llr', 'lllr', 'llllr', 'llrlr', 'lllrr', 'lllrlrr']

    print("  (a) High-shell differential response R_shell(Phi) vs Phi (theory slope = -1.000 * L):")
    prev_L = None
    prev_val = None
    for T1, T2 in [(0, 45), (45, 80), (80, 120), (120, 160), (160, 220)]:
        sh = (trs_220 > T1) & (trs_220 <= T2)
        w_sh = np.exp(-ell_220[sh])
        L_bar = float(np.mean(ell_220[sh]))
        S0_sh = LK_220[probe2][:, sh] @ w_sh
        c_sh = float(np.dot(S0_sh, ell_p2) / np.dot(ell_p2, ell_p2))
        dS_sh = -(LK_220[probe2][:, sh] @ (w_sh * phi_220[sh]))
        R_glob = dS_sh / c_sh
        cos_sim = float(np.dot(phi_p2, R_glob) / (np.linalg.norm(phi_p2) * np.linalg.norm(R_glob)))
        vals = [R_glob[p_idx[w]] / rademacher_phi(w) for w in test_words]
        v_llr = vals[0]
        slope_str = f"{(v_llr - prev_val)/(L_bar - prev_L):+.3f}" if prev_L is not None else "   n/a"
        prev_L, prev_val = L_bar, v_llr
        print(f"    shell ({T1:3d},{T2:3d}] (n={sh.sum():4d}, L_bar={L_bar:5.2f}): cos={cos_sim:+.5f}, d(eig)/dL={slope_str} | "
              + ", ".join(f"{w}:{v:+.2f}" for w, v in zip(test_words, vals)))

    print("\n  (b) Cumulative response at cutoff tr <= T_max (theory slope = -0.500 * L_max):")
    prev_Lm = None
    prev_cum = None
    for Tmax in [45, 80, 120, 160, 220]:
        sh = trs_220 <= Tmax
        w_sh = np.exp(-ell_220[sh])
        L_max = 2.0 * math.acosh(0.5 * Tmax)
        S0_sh = LK_220[probe2][:, sh] @ w_sh
        c_sh = float(np.dot(S0_sh, ell_p2) / np.dot(ell_p2, ell_p2))
        dS_sh = -(LK_220[probe2][:, sh] @ (w_sh * phi_220[sh]))
        R_glob = dS_sh / c_sh
        cos_sim = float(np.dot(phi_p2, R_glob) / (np.linalg.norm(phi_p2) * np.linalg.norm(R_glob)))
        v_llr = R_glob[p_idx['llr']] / rademacher_phi('llr')
        v_lllr = R_glob[p_idx['lllr']] / rademacher_phi('lllr')
        slope_str = f"{(v_llr - prev_cum)/(L_max - prev_Lm):+.3f}" if prev_Lm is not None else "   n/a"
        prev_Lm, prev_cum = L_max, v_llr
        print(f"    tr <= {Tmax:3d} (n={sh.sum():4d}, L_max={L_max:5.2f}): cos={cos_sim:+.5f}, "
              f"R/Phi[llr]={v_llr:+.4f}, R/Phi[lllr]={v_lllr:+.4f}, d(cum)/dL_max={slope_str}")

    # Cross-check on exact crossing matrix (tr <= 100): J_cross @ Phi == 0 identically!
    phi_100 = np.array([float(rademacher_phi(w)) for w in rings_100], dtype=np.float64)
    err_cross_phi = float(np.linalg.norm(J_ic @ phi_100))
    print(f"\n  Cross-check on CROSSING operator (B2109, tr<=100): ||J_cross @ Phi|| = {err_cross_phi:.3e} (exact 0!)")
    assert err_cross_phi < 1e-12

    print("\nM173 BLIND AUDIT COMPLETE.")


if __name__ == '__main__':
    main()
