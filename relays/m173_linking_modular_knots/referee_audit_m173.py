#!/usr/bin/env python3
"""
Independent Cold-Room Zero-Trust Referee Audit for Blind Card M173 (P-962):
Modular Knots Linking Numbers in T^1 M = S^3 \\ K_trefoil.

Built 100% from scratch without importing, reading, or copying any code from
m173_linking_audit.py or any other file outside EXPECT_M173.md / m173_run.txt.
"""

import math
import time
from functools import cmp_to_key
import numpy as np
from numpy.polynomial.legendre import leggauss

# =============================================================================
# 0. Exact Primitive Ring Enumeration & Basic Algebra on SL_2(Z)
# =============================================================================

# Generators: L = [[1, 0], [1, 1]], R = [[1, 1], [0, 1]]
def word_to_mat(w):
    a, b, c, d = 1, 0, 0, 1
    for ch in w:
        if ch == 'l':
            a, b, c, d = a + b, b, c + d, d
        else:
            a, b, c, d = a, a + b, c, c + d
    return (a, b, c, d)


def canonical_cyclic(w):
    """Minimal lexicographic cyclic rotation of word w."""
    n = len(w)
    best = w
    for i in range(1, n):
        rot = w[i:] + w[:i]
        if rot < best:
            best = rot
    return best


def is_primitive(w):
    """True iff w is not a proper power v^k (k >= 2)."""
    n = len(w)
    for d in range(1, n // 2 + 1):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True


def swap_word(w):
    """Mirror involution R: l <-> r, canonicalized."""
    return canonical_cyclic(''.join('r' if ch == 'l' else 'l' for ch in w))


def reverse_word(w):
    """Orientation-reversal involution T: w^{-1} = rev(swap(w)), canonicalized."""
    return canonical_cyclic(''.join('r' if ch == 'l' else 'l' for ch in reversed(w)))


def hyperbolic_length(tr):
    return 2.0 * math.acosh(0.5 * tr)


def enumerate_rings_by_length(max_len):
    """All primitive cyclic words over {l, r} with both letters and len <= max_len."""
    seen = set()
    rings = []
    for n in range(2, max_len + 1):
        for mask in range(1, (1 << n) - 1):
            w = ''.join('l' if ((mask >> (n - 1 - i)) & 1) == 0 else 'r' for i in range(n))
            if not is_primitive(w):
                continue
            cw = canonical_cyclic(w)
            if cw not in seen:
                seen.add(cw)
                a, b, c, d = word_to_mat(cw)
                rings.append((cw, a + d, (a, b, c, d)))
    rings.sort(key=lambda x: (len(x[0]), x[0]))
    return rings


def enumerate_rings_by_trace(max_tr):
    """
    Exact DFS enumeration of all primitive cyclic words with tr(M_w) <= max_tr.
    Every canonical primitive word with both 'l' and 'r' starts with 'l^k r' for
    1 <= k <= max_tr - 2. Once both letters appear, a,b,c,d >= 1 so every further
    letter strictly increases tr = a + d.
    """
    seen = set()
    rings = []

    def dfs(w, a, b, c, d):
        tr = a + d
        if tr > max_tr:
            return
        if is_primitive(w):
            cw = canonical_cyclic(w)
            if cw not in seen:
                seen.add(cw)
                mat = word_to_mat(cw)
                rings.append((cw, mat[0] + mat[3], mat))
        if a + b + d <= max_tr:
            dfs(w + 'l', a + b, b, c + d, d)
        if a + c + d <= max_tr:
            dfs(w + 'r', a, a + b, c, c + d)

    for k in range(1, max_tr - 1):
        dfs('l' * k + 'r', 1, 1, k, k + 1)

    rings.sort(key=lambda x: (x[1], len(x[0]), x[0]))
    return rings


# =============================================================================
# 1. Exact Periodic Lexicographic Comparison & Birman-Williams Braid Engine
# =============================================================================

def cmp_periodic(x, y):
    """Exact lexicographic comparison of infinite periodic words x^inf and y^inf."""
    xy = x + y
    yx = y + x
    if xy < yx:
        return -1
    if xy > yx:
        return 1
    return 0


def birman_williams_braid_linking(u, v):
    """
    Independently construct the explicit Birman-Williams positive permutation braid
    on n = |u| + |v| strands for distinct primitive modular knots (u, v), and compute
        lk(u, v) = (1/2) * sum_{inter-component crossings} (+1)
    directly from the explicit positive Artin braid word beta in B_n^+.
    For u == v, constructs the single-component positive Lorenz braid beta_u on |u|
    strands and returns its template writhe / self-linking number w(beta_u).
    """
    if u == v:
        p = len(u)
        strands = [(u[i:] + u[:i], 0, i) for i in range(p)]
        strands.sort(key=cmp_to_key(lambda s1, s2: cmp_periodic(s1[0], s2[0])))
        rank_of = {s[0]: idx for idx, s in enumerate(strands)}
        pi = [rank_of[s[0][1:] + s[0][0]] for s in strands]
        slot_strand = list(range(p))
        braid_word = []
        changed = True
        while changed:
            changed = False
            for j in range(p - 1):
                s_left = slot_strand[j]
                s_right = slot_strand[j + 1]
                if pi[s_left] > pi[s_right]:
                    assert strands[s_left][0][0] == 'l' and strands[s_right][0][0] == 'r'
                    braid_word.append((j + 1, s_left, s_right))
                    slot_strand[j], slot_strand[j + 1] = s_right, s_left
                    changed = True
        for target_pos, sid in enumerate(slot_strand):
            assert pi[sid] == target_pos
        return len(braid_word), braid_word

    p, q = len(u), len(v)
    strands = []
    for i in range(p):
        strands.append((u[i:] + u[:i], 0, i))
    for j in range(q):
        strands.append((v[j:] + v[:j], 1, j))

    # Exact periodic lexicographic sort (l < r)
    strands.sort(key=cmp_to_key(lambda s1, s2: cmp_periodic(s1[0], s2[0])))
    n = len(strands)
    rank_of = {s[0]: idx for idx, s in enumerate(strands)}
    assert len(rank_of) == n, f"Duplicate rotations for distinct rings {u}, {v}"

    # Lorenz template return permutation pi
    pi = [rank_of[s[0][1:] + s[0][0]] for s in strands]

    # Verify exact 2-cycle decomposition matching |u| and |v|
    visited = [False] * n
    cycle_lens = []
    for k in range(n):
        if not visited[k]:
            cur = k
            clen = 0
            comp_set = set()
            while not visited[cur]:
                visited[cur] = True
                comp_set.add(strands[cur][1])
                cur = pi[cur]
                clen += 1
            assert len(comp_set) == 1
            cycle_lens.append((next(iter(comp_set)), clen))
    assert sorted(cycle_lens) == [(0, p), (1, q)]

    # Verify l-band and r-band are each order-preserving
    n_l = sum(1 for s in strands if s[0][0] == 'l')
    for k in range(n_l):
        assert strands[k][0][0] == 'l'
        if k + 1 < n_l:
            assert pi[k] < pi[k + 1]
    for k in range(n_l, n):
        assert strands[k][0][0] == 'r'
        if k + 1 < n:
            assert pi[k] < pi[k + 1]

    # Construct explicit positive Artin braid word beta = sigma_{j_1} ... sigma_{j_M}
    slot_strand = list(range(n))
    braid_word = []
    changed = True
    while changed:
        changed = False
        for j in range(n - 1):
            s_left = slot_strand[j]
            s_right = slot_strand[j + 1]
            if pi[s_left] > pi[s_right]:
                assert strands[s_left][0][0] == 'l' and strands[s_right][0][0] == 'r'
                braid_word.append((j + 1, s_left, s_right))
                slot_strand[j], slot_strand[j + 1] = s_right, s_left
                changed = True

    for target_pos, sid in enumerate(slot_strand):
        assert pi[sid] == target_pos

    u_over_v = 0
    v_over_u = 0
    for (_, s_over, s_under) in braid_word:
        c_over = strands[s_over][1]
        c_under = strands[s_under][1]
        if c_over == 0 and c_under == 1:
            u_over_v += 1
        elif c_over == 1 and c_under == 0:
            v_over_u += 1

    assert u_over_v == v_over_u
    total_inter = u_over_v + v_over_u
    assert total_inter % 2 == 0
    return total_inter // 2, braid_word


def direct_lWr_linking(u, v):
    """
    Direct character-by-character count of pairs (i, j) with
      u^(i) = l W r ...  and  v^(j) = r W l ...
    (no sorting / no searchsorted).
    """
    p, q = len(u), len(v)
    u_rots = [u[i:] + u[:i] for i in range(p)]
    v_rots = [v[j:] + v[:j] for j in range(q)]

    def count_a_over_b(a_rots, b_rots):
        pa, pb = len(a_rots), len(b_rots)
        cnt = 0
        for a in a_rots:
            if a[0] != 'l':
                continue
            for b in b_rots:
                if b[0] != 'r':
                    continue
                for k in range(1, pa + pb + 1):
                    ca = a[k % pa]
                    cb = b[k % pb]
                    if ca != cb:
                        if ca == 'r' and cb == 'l':
                            cnt += 1
                        break
        return cnt

    return count_a_over_b(u_rots, v_rots), count_a_over_b(v_rots, u_rots)


def h2_axis_endpoints(mat):
    """Real fixed points (x_minus, x_plus) of M = [[a, b], [c, d]] in SL_2(Z)."""
    a, b, c, d = mat
    D = (a + d) * (a + d) - 4
    sqD = math.sqrt(D)
    x_plus = ((a - d) + sqD) / (2.0 * c)
    x_minus = ((a - d) - sqD) / (2.0 * c)
    return x_minus, x_plus


def h2_crossing_number(u, v):
    """
    Independent hyperbolic H^2 crossing engine:
    Count canonical first-shared-Farey-edge intersections of oriented geodesic lifts
      (x1^- < -1 < x2^- < 0 < x1^+ < x2^+  or  x2^- < -1 < x1^- < 0 < x2^+ < x1^+)
    over both orientations v and v^{-1}.
    """
    def shift_endpoints(w):
        n = len(w)
        return [h2_axis_endpoints(word_to_mat(w[i:] + w[:i])) for i in range(n)]

    ep_u = shift_endpoints(u)
    ep_v = shift_endpoints(v)
    ep_vinv = shift_endpoints(reverse_word(v))

    def count_same_dir(ep1, ep2):
        cnt = 0
        for (xm1, xp1) in ep1:
            for (xm2, xp2) in ep2:
                if xm1 < -1.0 < xm2 < 0.0 and 0.0 < xp1 < xp2:
                    cnt += 1
                elif xm2 < -1.0 < xm1 < 0.0 and 0.0 < xp2 < xp1:
                    cnt += 1
        return cnt

    return count_same_dir(ep_u, ep_v) + count_same_dir(ep_u, ep_vinv)


# =============================================================================
# 2. Fast Exact Merge-Sweep Linking Matrix (Cross-Checked vs Explicit Braid)
# =============================================================================

def build_linking_matrix(probe_words, crowd_words, include_diag=True):
    """
    Exact linking matrix lk[i, j] between probe_words[i] and crowd_words[j]
    via a two-pointer merge-sweep over globally sorted Lorenz shift-ranks.
    """
    n_p = len(probe_words)
    n_c = len(crowd_words)

    l_items = []
    for idx, w in enumerate(probe_words):
        m = len(w)
        for k in range(m):
            if w[k] == 'l':
                rot = w[k:] + w[:k]
                l_items.append((rot[1:] + rot[0], idx))

    r_items = []
    for idx, w in enumerate(crowd_words):
        m = len(w)
        for k in range(m):
            if w[k] == 'r':
                rot = w[k:] + w[:k]
                r_items.append((rot[1:] + rot[0], idx))

    key_fn = cmp_to_key(lambda a, b: cmp_periodic(a[0], b[0]))
    l_items.sort(key=key_fn)
    r_items.sort(key=key_fn)

    lk = np.zeros((n_p, n_c), dtype=np.int64)
    r_counts = np.zeros(n_c, dtype=np.int64)
    r_ptr = 0
    n_r = len(r_items)

    for (lw, p_idx) in l_items:
        while r_ptr < n_r and cmp_periodic(r_items[r_ptr][0], lw) < 0:
            r_counts[r_items[r_ptr][1]] += 1
            r_ptr += 1
        lk[p_idx] += r_counts

    if not include_diag:
        crowd_map = {w: j for j, w in enumerate(crowd_words)}
        for i, w in enumerate(probe_words):
            j = crowd_map.get(w)
            if j is not None:
                lk[i, j] = 0

    return lk


# =============================================================================
# 3. Modular Forms (Delta, E4, E6) & Independent Quadrature for Geodesic Periods
# =============================================================================

def build_modular_form_coeffs(n_terms=35):
    """
    Exact integer q-series coefficients up to q^(n_terms-1) via pentagonal theorem
    for eta(z)^24 = Delta(z) and divisor sums for E4(z), E6(z).
    Asserts exact Ramanujan identity: E4^3 - E6^2 == 1728 * Delta.
    """
    def poly_mul(a, b, N):
        c = [0] * N
        for i in range(N):
            ai = a[i]
            if ai == 0:
                continue
            for j in range(N - i):
                c[i + j] += ai * b[j]
        return c

    eta1 = [0] * n_terms
    eta1[0] = 1
    k = 1
    while True:
        p1 = k * (3 * k - 1) // 2
        p2 = k * (3 * k + 1) // 2
        if p1 >= n_terms and p2 >= n_terms:
            break
        sign = -1 if (k % 2 == 1) else 1
        if p1 < n_terms:
            eta1[p1] += sign
        if p2 < n_terms:
            eta1[p2] += sign
        k += 1

    e2 = poly_mul(eta1, eta1, n_terms)
    e4 = poly_mul(e2, e2, n_terms)
    e8 = poly_mul(e4, e4, n_terms)
    e16 = poly_mul(e8, e8, n_terms)
    e24 = poly_mul(e16, e8, n_terms)
    delta = [0] + e24[:-1]

    E4 = [0] * n_terms
    E6 = [0] * n_terms
    E4[0] = 1
    E6[0] = 1
    for n in range(1, n_terms):
        s3 = sum(d ** 3 for d in range(1, n + 1) if n % d == 0)
        s5 = sum(d ** 5 for d in range(1, n + 1) if n % d == 0)
        E4[n] = 240 * s3
        E6[n] = -504 * s5

    E4_3 = poly_mul(poly_mul(E4, E4, n_terms), E4, n_terms)
    E6_2 = poly_mul(E6, E6, n_terms)
    for n in range(n_terms):
        assert E4_3[n] - E6_2[n] == 1728 * delta[n], f"1728*Delta != E4^3-E6^2 at n={n}"

    f12 = np.array(delta, dtype=np.float64)
    f18 = np.array(poly_mul(E6, delta, n_terms), dtype=np.float64)
    f22 = np.array(poly_mul(E4, poly_mul(E6, delta, n_terms), n_terms), dtype=np.float64)
    return f12, f18, f22


def eval_cusp_form_vec(z_arr, coeffs, weight):
    """Exact SL_2(Z)-reduced vectorized evaluation of a modular form of given weight."""
    z = z_arr.astype(np.complex128).copy()
    prod_z = np.ones_like(z)
    for _ in range(40):
        z = z - np.round(z.real)
        mask = (z.real * z.real + z.imag * z.imag) < (1.0 - 1e-14)
        if not np.any(mask):
            break
        zm = z[mask]
        prod_z[mask] *= zm
        z[mask] = -1.0 / zm

    q = np.exp(2.0j * math.pi * z)
    val = np.zeros_like(z)
    for c in coeffs[::-1]:
        val = val * q + c
    return val * (prod_z ** (-weight))


def compute_cusp_periods(rings, coeffs_dict, rule="shifted_trap", n_quad=40, shift=0.37):
    """
    Compute exact normalized hyperbolic periods
        P_f(w) = D_w^{-(k-1)/2} int_{z0}^{M_w z0} f(z) Q_w(z)^{k-1} dz
    using either shifted trapezoidal rule (exponentially convergent for periodic
    geodesic integrands) or Gauss-Legendre quadrature on s in [0, ell(w)].
    """
    if rule == "shifted_trap":
        u_nodes = (np.arange(n_quad, dtype=np.float64) + shift) / n_quad
        u_weights = np.full(n_quad, 1.0 / n_quad, dtype=np.float64)
    elif rule == "gauss_legendre":
        xi, wi = leggauss(n_quad)
        u_nodes = 0.5 * (xi + 1.0)
        u_weights = 0.5 * wi
    else:
        raise ValueError(f"Unknown quadrature rule: {rule}")

    N = len(rings)
    z_grid = np.empty((N, n_quad), dtype=np.complex128)
    jbase_grid = np.empty((N, n_quad), dtype=np.complex128)
    ells = np.empty(N, dtype=np.float64)

    for idx, (w, tr, mat) in enumerate(rings):
        xm, xp = h2_axis_endpoints(mat)
        ell = hyperbolic_length(tr)
        ells[idx] = ell
        s = ell * u_nodes
        ies = 1.0j * np.exp(s)
        denom = ies + 1.0
        z_grid[idx] = (ies * xp + xm) / denom
        jbase_grid[idx] = ies * (xp - xm) / (denom * denom)

    z_flat = z_grid.ravel()
    periods = {}
    for wt, coeffs in coeffs_dict.items():
        k = wt // 2
        f_vals = eval_cusp_form_vec(z_flat, coeffs, wt).reshape(N, n_quad)
        sign_k = -1.0 if ((k - 1) % 2 == 1) else 1.0
        integrand = sign_k * f_vals * (jbase_grid ** k)
        periods[wt] = (integrand @ u_weights) * ells
    return periods


# =============================================================================
# MAIN REFEREE AUDIT
# =============================================================================

def main():
    t0 = time.time()
    print("=" * 78)
    print("COLD-ROOM ZERO-TRUST REFEREE AUDIT: BLIND CARD M173 (P-962)")
    print("=" * 78)
    violations = []

    # -------------------------------------------------------------------------
    # PART 1: Independent Q1 (Birman-Williams Braid & Topological Identities)
    # -------------------------------------------------------------------------
    print("\n--- PART 1 (Q1): Explicit Birman-Williams Braid & Topological Identities ---")
    rings_len6 = enumerate_rings_by_length(6)
    words_len6 = [r[0] for r in rings_len6]
    assert len(words_len6) == 21
    print(f"Enumerated rings len <= 6: {len(words_len6)} rings ({len(words_len6)**2} pairs)")

    mm_lWr = 0
    mm_sym = 0
    mm_cross_all = 0
    mm_cross_distinct_unor = 0
    min_pos_lk = 10**9
    braid_lk = np.zeros((21, 21), dtype=np.int64)
    total_braid_gens = 0

    for i, u in enumerate(words_len6):
        for j, v in enumerate(words_len6):
            lk_b, bword = birman_williams_braid_linking(u, v)
            total_braid_gens += len(bword)
            braid_lk[i, j] = lk_b
            c_uv, c_vu = direct_lWr_linking(u, v)
            if c_uv != c_vu or c_uv != lk_b:
                mm_lWr += 1
            if i != j and lk_b < min_pos_lk:
                min_pos_lk = lk_b

    idx_len6 = {w: i for i, w in enumerate(words_len6)}
    for i, u in enumerate(words_len6):
        for j, v in enumerate(words_len6):
            if braid_lk[i, j] != braid_lk[j, i]:
                mm_sym += 1
            v_inv = reverse_word(v)
            ic_h2 = h2_crossing_number(u, v)
            ic_pred = 2 * (braid_lk[i, j] + braid_lk[i, idx_len6[v_inv]])
            if ic_h2 != ic_pred:
                mm_cross_all += 1
                if u != v and u != v_inv:
                    mm_cross_distinct_unor += 1

    merge_lk_len6 = build_linking_matrix(words_len6, words_len6, include_diag=True)
    mm_merge = int(np.sum(merge_lk_len6 != braid_lk))

    # Exact cusp / trefoil limit: lk(u, l^12 r) - lk(u, r^12 l) = #l(u) - #r(u) = Phi(u)
    cusp_l = 'l' * 12 + 'r'
    cusp_r = 'r' * 12 + 'l'
    mm_cusp = 0
    for u in words_len6:
        lk_cl, _ = birman_williams_braid_linking(u, cusp_l)
        lk_cr, _ = birman_williams_braid_linking(u, cusp_r)
        nl, nr = u.count('l'), u.count('r')
        if lk_cl != nl or lk_cr != nr or (lk_cl - lk_cr) != (nl - nr):
            mm_cusp += 1

    print(f"  Total explicit Artin braid generators checked : {total_braid_gens}")
    print(f"  Braid lk vs direct lWr/rWl mismatches (441)   : {mm_lWr}")
    print(f"  Braid lk symmetry mismatches                  : {mm_sym}")
    print(f"  Braid lk vs fast merge-sweep mismatches (441) : {mm_merge}")
    print(f"  Min lk(u, v) for u != v                       : {min_pos_lk}")
    print(f"  H^2 I_cross == 2*(lk(u,v)+lk(u,v^-1)) mm (441): {mm_cross_all} (distinct unoriented: {mm_cross_distinct_unor})")
    print(f"  Cusp/trefoil limit lk(u,l^12r)-lk(u,r^12l)=Phi: {mm_cusp} mismatches")

    if mm_lWr or mm_sym or mm_merge or mm_cross_all or mm_cusp or min_pos_lk < 1:
        violations.append("Q1 topological identity failure")

    # Exact B2107 s1 counts at tr <= 45 (291 rings)
    rings_160 = enumerate_rings_by_trace(160)
    words_160 = [r[0] for r in rings_160]
    trs_160 = np.array([r[1] for r in rings_160], dtype=np.int64)
    ells_160 = np.array([hyperbolic_length(tr) for tr in trs_160], dtype=np.float64)

    # Verify all ring counts against m173_run.txt
    expected_counts = {45: 291, 80: 824, 100: 1214, 120: 1672, 140: 2189, 160: 2811}
    count_strs = []
    for T_c, exp_n in expected_counts.items():
        got_n = int(np.sum(trs_160 <= T_c))
        assert got_n == exp_n, f"Trace count mismatch at tr<={T_c}: {got_n} != {exp_n}"
        count_strs.append(f"tr<={T_c}:{got_n}")
    n_60 = int(np.sum(trs_160 <= 60))
    print(f"  Verified ring counts: {', '.join(count_strs)} (note: exact tr<=60 count = {n_60})")

    rings_45 = [r for r in rings_160 if r[1] <= 45]
    words_45 = [r[0] for r in rings_45]
    targets = {'lr': 573, 'llr': 783, 'llrr': 1049, 'llllr': 1050}
    target_list = ['lr', 'llr', 'llrr', 'llllr']
    lk_targets_45 = build_linking_matrix(target_list, words_45, include_diag=True)

    # Spot-check merge-sweep vs explicit braid on 20 pairs from tr <= 45
    spot_mm = 0
    for ti, tw in enumerate(target_list):
        for sj in [0, 5, 25, 100, 290]:
            lk_b, _ = birman_williams_braid_linking(tw, words_45[sj])
            if lk_b != lk_targets_45[ti, sj]:
                spot_mm += 1
    print(f"  Spot-check explicit braid vs merge-sweep (tr<=45, 20 pairs): {spot_mm} mismatches")
    if spot_mm:
        violations.append("Q1 spot-check mismatch")

    print("  Exact B2107 s1 counts at tr <= 45 (N = 291, incl. template self-writhe):")
    for ti, tw in enumerate(target_list):
        s_lk = int(np.sum(lk_targets_45[ti]))
        exp = targets[tw]
        ok = (s_lk == exp)
        print(f"    {tw:6s} : sum(lk) = {s_lk:4d} (expected {exp:4d}) -> {'OK' if ok else 'MISMATCH'}")
        if not ok:
            violations.append(f"Q1 count mismatch for {tw}: {s_lk} != {exp}")

    # -------------------------------------------------------------------------
    # PART 2: Independent Q2 (Self-Consistent Fixed Point & 3/(2 pi^2) Density)
    # -------------------------------------------------------------------------
    print("\n--- PART 2 (Q2): Self-Consistent Fixed Point & 3/(2 pi^2) Density ---")
    density_theory = 3.0 / (2.0 * math.pi * math.pi)
    mask_60 = trs_160 <= 60
    words_60 = [w for w, m in zip(words_160, mask_60) if m]
    ells_60 = ells_160[mask_60]
    idx_60 = {w: i for i, w in enumerate(words_60)}
    inv_60 = np.array([idx_60[reverse_word(w)] for w in words_60], dtype=np.int64)

    W_link_60 = build_linking_matrix(words_60, words_60, include_diag=True).astype(np.float64)
    W_cross_60 = 2.0 * (W_link_60 + W_link_60[:, inv_60])

    # Method A: Pure asymptotic-density FP (ZERO hyperbolic length input!)
    #   L_u = (W @ e^{-L})_u / (c_dens * sum_v L_v e^{-L_v})
    def solve_fp_density(W, c_dens, L_init, tol=1e-13, max_iter=3000, damping=0.05):
        L = L_init.copy()
        for it in range(1, max_iter + 1):
            wb = np.exp(-L)
            L_new = (W @ wb) / (c_dens * np.dot(L, wb))
            diff = float(np.max(np.abs(L_new - L)))
            L = (1.0 - damping) * L + damping * L_new
            if diff < tol:
                return L, it, diff
        return L, max_iter, diff

    # Method B: Partition-matched FP (scale fixed by sum e^{-L} = Z_target = sum e^{-ell})
    #   L_u = kappa(L) * (W @ e^{-L})_u  with  sum_v exp(-L_v) == Z_target
    def solve_fp_partition(W, Z_target, L_init, tol=1e-13, max_iter=3000, damping=0.25):
        L = L_init.copy()
        for it in range(1, max_iter + 1):
            wb = np.exp(-L)
            raw = W @ wb
            # Solve sum_v exp(-s * raw_v) = Z_target for s > 0 via Newton
            s = float(np.dot(L, wb) / np.dot(raw, wb))
            for _ in range(30):
                er = np.exp(-s * raw)
                f = float(np.sum(er)) - Z_target
                fp = -float(np.dot(raw, er))
                s_next = s - f / fp
                if abs(s_next - s) < 1e-15 * max(1.0, s):
                    s = s_next
                    break
                s = max(1e-12, s_next)
            L_new = s * raw
            diff = float(np.max(np.abs(L_new - L)))
            L = (1.0 - damping) * L + damping * L_new
            if diff < tol:
                return L, it, diff
        return L, max_iter, diff

    # Fresh adversarial start: 'r' 20x dearer than 'l'
    L0_adv = np.array([1.0 * w.count('l') + 20.0 * w.count('r') for w in words_60], dtype=np.float64)
    L0_hyp = ells_60.copy()
    Z_60 = float(np.sum(np.exp(-ells_60)))

    L_dens_link_adv, it_dla, d_dla = solve_fp_density(W_link_60, density_theory, L0_adv)
    L_dens_link_hyp, it_dlh, d_dlh = solve_fp_density(W_link_60, density_theory, L0_hyp)
    L_dens_cross_adv, it_dca, d_dca = solve_fp_density(W_cross_60, 4.0 * density_theory, L0_adv)

    L_part_link_adv, it_pla, d_pla = solve_fp_partition(W_link_60, Z_60, L0_adv)
    L_part_link_hyp, it_plh, d_plh = solve_fp_partition(W_link_60, Z_60, L0_hyp)
    L_part_cross_adv, it_pca, d_pca = solve_fp_partition(W_cross_60, Z_60, L0_adv)

    i_lr, i_llrr, i_llllr = idx_60['lr'], idx_60['llrr'], idx_60['llllr']
    print(f"  tr <= 60 (N = {len(words_60)} exact rings), fresh adversarial start (r 20x dearer than l):")
    print(f"    [A: density-norm FP]   iters={it_dla:4d}, res={d_dla:.2e}, L(lr)={L_dens_link_adv[i_lr]:.6f}, "
          f"llrr/lr={L_dens_link_adv[i_llrr]/L_dens_link_adv[i_lr]:.6f}, "
          f"llllr/lr={L_dens_link_adv[i_llllr]/L_dens_link_adv[i_lr]:.6f}")
    print(f"      adv vs hyp diff = {np.max(np.abs(L_dens_link_adv - L_dens_link_hyp)):.3e} | "
          f"linking vs crossing FP diff = {np.max(np.abs(L_dens_link_adv - L_dens_cross_adv)):.3e}")
    print(f"    [B: partition-norm FP] iters={it_pla:4d}, res={d_pla:.2e}, L(lr)={L_part_link_adv[i_lr]:.6f}, "
          f"llrr/lr={L_part_link_adv[i_llrr]/L_part_link_adv[i_lr]:.6f}, "
          f"llllr/lr={L_part_link_adv[i_llllr]/L_part_link_adv[i_lr]:.6f}")
    print(f"      adv vs hyp diff = {np.max(np.abs(L_part_link_adv - L_part_link_hyp)):.3e} | "
          f"linking vs crossing FP diff = {np.max(np.abs(L_part_link_adv - L_part_cross_adv)):.3e}")
    print(f"    Exact hyperbolic ratio ell(llrr)/ell(lr) = {ells_60[i_llrr]/ells_60[i_lr]:.6f}")

    if (np.max(np.abs(L_dens_link_adv - L_dens_link_hyp)) > 1e-11
            or np.max(np.abs(L_dens_link_adv - L_dens_cross_adv)) > 1e-11
            or np.max(np.abs(L_part_link_adv - L_part_link_hyp)) > 1e-11
            or np.max(np.abs(L_part_link_adv - L_part_cross_adv)) > 1e-11):
        violations.append("Q2 FP convergence or linking-vs-crossing equivalence failed (> 1e-11)")

    print(f"  Linking density lk / (ell_u * sum ell_v) [theory 3/(2pi^2) = {density_theory:.6f}]:")
    probe_3 = ['lr', 'llrr', 'llllr']
    probe_3_ells = [hyperbolic_length(word_to_mat(w)[0] + word_to_mat(w)[3]) for w in probe_3]
    lk_p3_160 = build_linking_matrix(probe_3, words_160, include_diag=True).astype(np.float64)
    for T_cut in [45, 60, 80, 120, 160]:
        mask = trs_160 <= T_cut
        n_c = int(np.sum(mask))
        sum_ell = float(np.sum(ells_160[mask]))
        dens_unw = [float(np.sum(lk_p3_160[k, mask])) / (probe_3_ells[k] * sum_ell) for k in range(3)]
        print(f"    tr <= {T_cut:3d} (N={n_c:4d}): lr={dens_unw[0]:.5f}, llrr={dens_unw[1]:.5f}, llllr={dens_unw[2]:.5f}")

    # -------------------------------------------------------------------------
    # PART 3a: Independent Q3 (4-Sector Linear Response at tr <= 80, 824 rings)
    # -------------------------------------------------------------------------
    print("\n--- PART 3a (Q3): 4-Sector Linear Response at tr <= 80 (824 rings) ---")
    mask_80 = trs_160 <= 80
    words_80 = [w for w, m in zip(words_160, mask_80) if m]
    ells_80 = ells_160[mask_80]
    N80 = len(words_80)
    assert N80 == 824

    idx_80 = {w: i for i, w in enumerate(words_80)}
    inv_80 = np.array([idx_80[reverse_word(w)] for w in words_80], dtype=np.int64)
    swp_80 = np.array([idx_80[swap_word(w)] for w in words_80], dtype=np.int64)

    W_link_80 = build_linking_matrix(words_80, words_80, include_diag=True).astype(np.float64)
    W_cross_80 = 2.0 * (W_link_80 + W_link_80[:, inv_80])

    boltz_80 = np.exp(-ells_80)
    Z_link_80 = density_theory * float(np.dot(ells_80, boltz_80))
    Z_cross_80 = 4.0 * Z_link_80
    J_link_80 = -(W_link_80 * boltz_80[None, :]) / Z_link_80
    J_cross_80 = -(W_cross_80 * boltz_80[None, :]) / Z_cross_80

    T_mat = np.zeros((N80, N80), dtype=np.float64)
    R_mat = np.zeros((N80, N80), dtype=np.float64)
    T_mat[np.arange(N80), inv_80] = 1.0
    R_mat[np.arange(N80), swp_80] = 1.0

    comm_T = float(np.linalg.norm(T_mat @ J_link_80 - J_link_80 @ T_mat, ord=2))
    comm_R = float(np.linalg.norm(R_mat @ J_link_80 - J_link_80 @ R_mat, ord=2))
    print(f"  Commutators at tr <= 80 (N={N80}): ||[T, J_link]||_2 = {comm_T:.2e}, ||[R, J_link]||_2 = {comm_R:.2e}")

    I80 = np.eye(N80)
    for sT in (+1, -1):
        for sR in (+1, -1):
            P = 0.25 * (I80 + sT * T_mat) @ (I80 + sR * R_mat)
            evals, evecs = np.linalg.eigh(P)
            Q_sec = evecs[:, evals > 0.5]
            dim_sec = Q_sec.shape[1]
            Jl_sec = Q_sec.T @ J_link_80 @ Q_sec
            Jc_sec = Q_sec.T @ J_cross_80 @ Q_sec
            n_diff = float(np.linalg.norm(Jl_sec - Jc_sec, ord=2))
            n_cross = float(np.linalg.norm(Jc_sec, ord=2))
            n_link = float(np.linalg.norm(Jl_sec, ord=2))
            print(f"  Sector (T={sT:+d}, R={sR:+d}) [dim={dim_sec:3d}]: "
                  f"||J_link - J_cross|| = {n_diff:.3e} | ||J_cross|| = {n_cross:.3e} | ||J_link|| = {n_link:.3e}")
            if sT == +1 and n_diff > 1e-13:
                violations.append(f"Q3a ||J_link - J_cross||={n_diff:.2e} on (T=+1, R={sR:+d})")
            if sT == -1 and n_cross > 1e-13:
                violations.append(f"Q3a ||J_cross||={n_cross:.2e} on (T=-1, R={sR:+d})")
            if sT == -1 and n_link < 1e-4:
                violations.append(f"Q3a ||J_link|| unexpectedly tiny on (T=-1, R={sR:+d})")

    # -------------------------------------------------------------------------
    # PART 3b: Fourier Series of K_link(theta) & Telescoping Recurrence
    # -------------------------------------------------------------------------
    print("\n--- PART 3b (Q3): Directed Kernel K_link(theta) Fourier & Telescoping Proof ---")
    xi64, wi64 = leggauss(64)
    th_pos = 0.5 * math.pi * (xi64 + 1.0)
    w_pos = 0.5 * math.pi * wi64
    th_all = np.concatenate([-th_pos[::-1], th_pos])
    w_all = np.concatenate([w_pos[::-1], w_pos])
    K_vals = (1.0 - np.abs(th_all) / math.pi) * np.abs(np.sin(th_all))

    max_err_nonpm1 = 0.0
    max_err_pm1 = 0.0
    for m in range(-15, 16):
        khat_c = np.dot(w_all, K_vals * np.exp(-1.0j * m * th_all)) / (2.0 * math.pi)
        assert abs(khat_c.imag) < 1e-15
        khat = float(khat_c.real)
        if abs(m) == 1:
            max_err_pm1 = max(max_err_pm1, abs(khat - 1.0 / (4.0 * math.pi)))
        else:
            max_err_nonpm1 = max(max_err_nonpm1, abs(khat - 1.0 / (math.pi * (1.0 - m * m))))

    print(f"  Quadrature check K_hat(m) for m in [-15, 15]:")
    print(f"    Max |K_hat(m) - 1/(pi*(1-m^2))| for m != +-1 : {max_err_nonpm1:.3e}")
    print(f"    Max |K_hat(+-1) - 1/(4*pi)|                  : {max_err_pm1:.3e}")
    if max_err_nonpm1 > 1e-13 or max_err_pm1 > 1e-13:
        violations.append("Q3b Fourier quadrature error > 1e-13")

    print("  Telescoping recurrence T(m) - T(m-2) = 2*L*a(m)/(1-m^2) for even & odd k >= 3:")
    max_tele_res = 0.0
    max_asymp_err = 0.0
    N_tele = 50000
    for k in range(3, 14):
        L_cas = -float(k * (k - 1))
        a_cur = 2.0 * math.sqrt(math.pi) * math.gamma(k) / math.gamma(k + 0.5)
        T_prev = 0.0
        partial_sum = 0.0
        for r in range(N_tele):
            m = k + 2 * r
            if r > 0:
                a_cur = a_cur * (L_cas + (m - 2) * (m - 1)) / (L_cas + (m - 1) * m)
            T_cur = (L_cas + m * (m + 1)) / (m + 1) * a_cur
            rhs = 2.0 * L_cas * a_cur / (1.0 - m * m)
            max_tele_res = max(max_tele_res, abs((T_cur - T_prev) - rhs))
            partial_sum += a_cur / (1.0 - m * m)
            T_prev = T_cur
        mu_exact = 2.0 / (k * (k - 1))
        mu_tele_exact = (-partial_sum) + (4.0 - T_prev) / (-2.0 * L_cas)
        err_exact = abs(mu_tele_exact - mu_exact)
        max_asymp_err = max(max_asymp_err, err_exact)
        if k in (3, 6, 9, 11, 13):
            parity = "even" if k % 2 == 0 else "ODD "
            print(f"    k={k:2d} ({parity}): theory={mu_exact:.8f}, sum(N={N_tele})={-partial_sum:.8f}, "
                  f"T(end)={T_prev:.8f}, exact_err={err_exact:.2e}")

    print(f"    Max telescoping identity residual across k=3..13 : {max_tele_res:.3e}")
    print(f"    Max exact closed-form error across k=3..13       : {max_asymp_err:.3e}")
    if max_tele_res > 1e-13 or max_asymp_err > 1e-13:
        violations.append("Q3b telescoping recurrence failed")

    # -------------------------------------------------------------------------
    # PART 3c: Independent High-Shell Cusp Form Check (wt 12, 18, 22)
    # -------------------------------------------------------------------------
    print("\n--- PART 3c (Q3): Exact Cusp Forms (wt 12, 18, 22) on Shell (120, 160] ---")
    f12, f18, f22 = build_modular_form_coeffs(n_terms=35)
    coeffs_dict = {12: f12, 18: f18, 22: f22}

    # Verify SL_2(Z) modularity under S = [[0,-1],[1,0]] and g = [[2,1],[1,1]]
    z_test = np.array([0.17 + 0.41j, -0.33 + 0.59j, 0.42 + 0.75j, -0.21 + 0.93j])
    max_mod_err = 0.0
    for (ga, gb, gc, gd) in [(0, -1, 1, 0), (2, 1, 1, 1)]:
        z_tr = (ga * z_test + gb) / (gc * z_test + gd)
        for wt, cf in coeffs_dict.items():
            lhs = eval_cusp_form_vec(z_tr, cf, wt)
            rhs = ((gc * z_test + gd) ** wt) * eval_cusp_form_vec(z_test, cf, wt)
            max_mod_err = max(max_mod_err, float(np.max(np.abs(lhs - rhs) / np.abs(rhs))))
    print(f"  q-series check (1728*Delta == E4^3 - E6^2 exact; SL_2(Z) modularity rel err = {max_mod_err:.2e})")
    if max_mod_err > 1e-12:
        violations.append(f"Q3c modularity error {max_mod_err:.2e}")

    probe_rings = [r for r in rings_160 if r[1] <= 45]
    shell_rings = [r for r in rings_160 if 120 < r[1] <= 160]
    assert len(probe_rings) == 291 and len(shell_rings) == 1139

    # Quadrature convergence check: shifted trapezoidal (n_quad=40, shift=0.37) vs Gauss-Legendre (n_quad=120)
    sample_20 = probe_rings[:10] + shell_rings[:10]
    p_trap40_s = compute_cusp_periods(sample_20, coeffs_dict, rule="shifted_trap", n_quad=40, shift=0.37)
    p_gl120_s = compute_cusp_periods(sample_20, coeffs_dict, rule="gauss_legendre", n_quad=120)
    p_gl40_s = compute_cusp_periods(sample_20, coeffs_dict, rule="gauss_legendre", n_quad=40)
    for wt in (12, 18, 22):
        e_t40 = float(np.max(np.abs(p_trap40_s[wt] - p_gl120_s[wt])) / np.max(np.abs(p_gl120_s[wt])))
        e_g40 = float(np.max(np.abs(p_gl40_s[wt] - p_gl120_s[wt])) / np.max(np.abs(p_gl120_s[wt])))
        print(f"  Quadrature check wt={wt:2d} (vs 120-pt GL): shifted-trap(40) err={e_t40:.2e}, GL(40) err={e_g40:.2e}")
        if e_t40 > 1e-8:
            violations.append(f"Q3c shifted-trap(40) quadrature err={e_t40:.2e} at wt={wt}")

    # Evaluate on probe (291) and shell (1139) with BOTH shifted-trap(40) AND Gauss-Legendre(40)
    p_probe_t40 = compute_cusp_periods(probe_rings, coeffs_dict, rule="shifted_trap", n_quad=40, shift=0.37)
    p_shell_t40 = compute_cusp_periods(shell_rings, coeffs_dict, rule="shifted_trap", n_quad=40, shift=0.37)
    p_probe_g40 = compute_cusp_periods(probe_rings, coeffs_dict, rule="gauss_legendre", n_quad=40)
    p_shell_g40 = compute_cusp_periods(shell_rings, coeffs_dict, rule="gauss_legendre", n_quad=40)

    # Verify exact T-parity and R-parity on probe rings!
    # Under T: P_f(w^-1) = (-1)^k P_f(w). Under R: P_f(swap(w)) = (-1)^k conj(P_f(w)).
    # Thus Im(P_f) has (T=(-1)^k, R=-(-1)^k): pure discrete sectors (T=+1,R=-1) & (T=-1,R=+1),
    # completely free of continuous Eisenstein spectrum (T=+1,R=+1) and Rademacher Phi (T=-1,R=-1)!
    probe_words = [r[0] for r in probe_rings]
    probe_idx = {w: i for i, w in enumerate(probe_words)}
    probe_inv = np.array([probe_idx[reverse_word(w)] for w in probe_words], dtype=np.int64)
    probe_swp = np.array([probe_idx[swap_word(w)] for w in probe_words], dtype=np.int64)
    for wt in (12, 18, 22):
        k = wt // 2
        sgn = 1.0 if k % 2 == 0 else -1.0
        pv = p_probe_t40[wt]
        t_err = float(np.max(np.abs(pv[probe_inv] - sgn * pv)) / np.max(np.abs(pv)))
        r_err = float(np.max(np.abs(pv[probe_swp] - sgn * np.conj(pv))) / np.max(np.abs(pv)))
        print(f"  Symmetry check wt={wt:2d} (k={k:2d}): T-parity rel err={t_err:.2e}, R-conjugation rel err={r_err:.2e}")
        if t_err > 1e-9 or r_err > 1e-9:
            violations.append(f"Q3c symmetry failure for wt={wt}")

    shell_words = [r[0] for r in shell_rings]
    shell_ells = np.array([hyperbolic_length(r[1]) for r in shell_rings], dtype=np.float64)
    probe_ells = np.array([hyperbolic_length(r[1]) for r in probe_rings], dtype=np.float64)
    W_ps = build_linking_matrix(probe_words, shell_words, include_diag=True).astype(np.float64)

    boltz_s = np.exp(-shell_ells)
    Z_s_dens = density_theory * float(np.dot(shell_ells, boltz_s))
    row_sums = W_ps @ boltz_s

    print(f"  Pure-discrete cusp component Im(P_f) on Shell (120, 160] (n=1139, probe=291):")
    print(f"    {'Wt':>3s} {'k':>3s} {'(T,R)':>7s} | {'Theory':>9s} | {'trap40 mu':>10s} {'cos':>9s} {'err%':>6s} | {'GL40 mu':>10s} {'cos':>9s} {'err%':>6s}")
    for wt in (12, 18, 22):
        k = wt // 2
        T_sgn = +1 if k % 2 == 0 else -1
        R_sgn = -T_sgn
        theory = 2.0 / (k * (k - 1))

        # Shifted trapezoidal (n_quad = 40)
        xp_t, xs_t = p_probe_t40[wt].imag, p_shell_t40[wt].imag
        r_t = -probe_ells * (W_ps @ (boltz_s * xs_t)) / row_sums
        cos_t = float(np.dot(r_t, xp_t) / (np.linalg.norm(r_t) * np.linalg.norm(xp_t)))
        mu_t = float(np.dot(r_t, xp_t) / np.dot(xp_t, xp_t))
        err_t = 100.0 * abs(mu_t - theory) / theory

        # Gauss-Legendre (n_quad = 40)
        xp_g, xs_g = p_probe_g40[wt].imag, p_shell_g40[wt].imag
        r_g = -probe_ells * (W_ps @ (boltz_s * xs_g)) / row_sums
        cos_g = float(np.dot(r_g, xp_g) / (np.linalg.norm(r_g) * np.linalg.norm(xp_g)))
        mu_g = float(np.dot(r_g, xp_g) / np.dot(xp_g, xp_g))
        err_g = 100.0 * abs(mu_g - theory) / theory

        print(f"    {wt:3d} {k:3d} ({T_sgn:+d},{R_sgn:+d}) | {theory:9.6f} | "
              f"{mu_t:10.6f} {cos_t:+9.5f} {err_t:5.2f}% | {mu_g:10.6f} {cos_g:+9.5f} {err_g:5.2f}%")

        if cos_t <= 0.999 or err_t >= 3.0 or cos_g <= 0.999 or err_g >= 3.0:
            violations.append(f"Q3c wt={wt} failed: trap40=({mu_t:.6f}, {cos_t:.5f}), GL40=({mu_g:.6f}, {cos_g:.5f})")

    # Also verify density-normalized shell response on Im(P_f)
    print(f"  Cross-check density-normalized shell operator (using 3/(2pi^2)*sum ell*e^-ell):")
    for wt in (12, 18, 22):
        k = wt // 2
        theory = 2.0 / (k * (k - 1))
        xp_t, xs_t = p_probe_t40[wt].imag, p_shell_t40[wt].imag
        r_d = -(W_ps @ (boltz_s * xs_t)) / Z_s_dens
        cos_d = float(np.dot(r_d, xp_t) / (np.linalg.norm(r_d) * np.linalg.norm(xp_t)))
        mu_d = float(np.dot(r_d, xp_t) / np.dot(xp_t, xp_t))
        err_d = 100.0 * abs(mu_d - theory) / theory
        print(f"    wt={wt:2d}: mu_dens={mu_d:10.6f}, cos={cos_d:+9.5f}, err={err_d:5.2f}%")
        if cos_d <= 0.999 or err_d >= 3.0:
            violations.append(f"Q3c dens-norm wt={wt} failed: cos={cos_d:.5f}, err={err_d:.2f}%")

    # -------------------------------------------------------------------------
    # PART 4: Independent Q4 ('l' dearer / 'r' cheaper = Phi)
    # -------------------------------------------------------------------------
    print("\n--- PART 4 (Q4): Response to 'l' Dearer / 'r' Cheaper (delta_ell = Phi = #l - #r) ---")
    phi_80 = np.array([w.count('l') - w.count('r') for w in words_80], dtype=np.float64)
    norm_jcross_phi = float(np.linalg.norm(J_cross_80 @ phi_80))
    print(f"  Crossing check at tr <= 80 (N=824): ||J_cross @ Phi||_2 = {norm_jcross_phi:.3e}")
    if norm_jcross_phi > 1e-12:
        violations.append(f"Q4 ||J_cross @ Phi|| = {norm_jcross_phi:.3e} > 1e-12")

    phi_160 = np.array([w.count('l') - w.count('r') for w in words_160], dtype=np.float64)
    phi_probe = np.array([w.count('l') - w.count('r') for w in probe_words], dtype=np.float64)

    W_p_160 = build_linking_matrix(probe_words, words_160, include_diag=True).astype(np.float64)
    boltz_160 = np.exp(-ells_160)

    i_p_llr = probe_idx['llr']
    i_p_lllr = probe_idx['lllr']
    i_p_llllr = probe_idx['llllr']

    print("  (a) Cumulative response J_link(Phi) on probe rings (tr <= 45) vs crowd tr <= T_max:")
    print("      [Checking both density-normalized and row-normalized conventions]")
    prev_Lmax = None
    prev_rd_llr = None
    prev_rr_llr = None
    for T_max in [45, 80, 120, 160]:
        mask = trs_160 <= T_max
        n_c = int(np.sum(mask))
        L_max = hyperbolic_length(T_max)
        b_m = boltz_160[mask]
        W_m = W_p_160[:, mask]
        Z_m = density_theory * float(np.dot(ells_160[mask], b_m))
        row_m = W_m @ b_m

        # Density-normalized (matches m173_run.txt)
        r_dens = -(W_m @ (b_m * phi_160[mask])) / Z_m
        cos_d = float(np.dot(r_dens, phi_probe) / (np.linalg.norm(r_dens) * np.linalg.norm(phi_probe)))
        rd_llr = float(r_dens[i_p_llr] / phi_probe[i_p_llr])
        rd_lllr = float(r_dens[i_p_lllr] / phi_probe[i_p_lllr])

        # Row-normalized
        r_row = -probe_ells * (W_m @ (b_m * phi_160[mask])) / row_m
        cos_r = float(np.dot(r_row, phi_probe) / (np.linalg.norm(r_row) * np.linalg.norm(phi_probe)))
        rr_llr = float(r_row[i_p_llr] / phi_probe[i_p_llr])

        if prev_Lmax is not None:
            sl_d = (rd_llr - prev_rd_llr) / (L_max - prev_Lmax)
            sl_r = (rr_llr - prev_rr_llr) / (L_max - prev_Lmax)
            sl_str = f"d(dens)/dL={sl_d:+.3f}, d(row)/dL={sl_r:+.3f}"
            if abs(sl_d - (-0.50)) > 0.05:
                violations.append(f"Q4 slope {sl_d:+.3f} far from -0.50 at tr<={T_max}")
        else:
            sl_str = "n/a"

        print(f"    tr <= {T_max:3d} (n={n_c:4d}, L_max={L_max:5.2f}): "
              f"dens[cos={cos_d:+.5f}, llr={rd_llr:+.4f}, lllr={rd_lllr:+.4f}] | "
              f"row[cos={cos_r:+.5f}, llr={rr_llr:+.4f}] | {sl_str}")
        if T_max >= 80 and (cos_d >= -0.97 or cos_r >= -0.97):
            violations.append(f"Q4 cumulative cos >= -0.97 at tr<={T_max}")
        prev_Lmax = L_max
        prev_rd_llr = rd_llr
        prev_rr_llr = rr_llr

    print("  (b) Shell (120, 160] differential response R_shell(Phi) on probe rings (tr <= 45):")
    phi_shell = np.array([w.count('l') - w.count('r') for w in shell_words], dtype=np.float64)
    r_shell_d = -(W_ps @ (boltz_s * phi_shell)) / Z_s_dens
    r_shell_r = -probe_ells * (W_ps @ (boltz_s * phi_shell)) / row_sums
    cos_sd = float(np.dot(r_shell_d, phi_probe) / (np.linalg.norm(r_shell_d) * np.linalg.norm(phi_probe)))
    cos_sr = float(np.dot(r_shell_r, phi_probe) / (np.linalg.norm(r_shell_r) * np.linalg.norm(phi_probe)))
    print(f"    shell (120, 160] dens-norm: cos={cos_sd:+.5f}, "
          f"llr={r_shell_d[i_p_llr]/phi_probe[i_p_llr]:+.4f}, "
          f"lllr={r_shell_d[i_p_lllr]/phi_probe[i_p_lllr]:+.4f}, "
          f"llllr={r_shell_d[i_p_llllr]/phi_probe[i_p_llllr]:+.4f}")
    print(f"    shell (120, 160] row-norm : cos={cos_sr:+.5f}, "
          f"llr={r_shell_r[i_p_llr]/phi_probe[i_p_llr]:+.4f}, "
          f"lllr={r_shell_r[i_p_lllr]/phi_probe[i_p_lllr]:+.4f}, "
          f"llllr={r_shell_r[i_p_llllr]/phi_probe[i_p_llllr]:+.4f}")
    if cos_sd >= -0.995 or cos_sr >= -0.995:
        violations.append(f"Q4 shell(120,160] cos >= -0.995: dens={cos_sd:.5f}, row={cos_sr:.5f}")

    # -------------------------------------------------------------------------
    # SUMMARY
    # -------------------------------------------------------------------------
    elapsed = time.time() - t0
    print("\n" + "=" * 78)
    print(f"REFEREE AUDIT COMPLETE in {elapsed:.2f}s | VIOLATIONS: {len(violations)}")
    if violations:
        for v in violations:
            print(f"  [VIOLATION] {v}")
    else:
        print("  ALL CHECKS PASSED WITH 0 VIOLATIONS.")
    print("=" * 78)


if __name__ == "__main__":
    main()
