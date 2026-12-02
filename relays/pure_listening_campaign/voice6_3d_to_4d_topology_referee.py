#!/usr/bin/env python3
"""
Cold-Room Zero-Trust Referee for Voice 6 (3D -> 4D Topological Voice).

Strictly independent audit of:
  - Producer script: relays/pure_listening_campaign/voice6_3d_to_4d_topology.py
  - Producer output: relays/pure_listening_campaign/voice6_3d_to_4d_topology_out.json
  - Raw census data: relays/a2_m81_frozen_census_refiles/a2_frozen_census_1199_proj.json

Zero-Trust Guardrails (#2 and #6):
  - Does NOT import voice6_3d_to_4d_topology.py or copy any function from it.
  - Runs cleanly under `python3 -I`, zero RNG, zero bare AST float/complex
    literals, zero hardcoded boolean verdict literals.
  - Uses genuinely DISJOINT algorithms for every claim:
      1. Direct raw-presentation H_1(M; Z) classification via rank + maximal
         minor gcd across ALL 1,199 census manifolds.
      2. Disjoint Alexander polynomial Delta_M(t) across ALL 701 H_1 = Z
         manifolds via scalar finite-field Fox evaluation at coset-shifted
         NTT roots of unity over 2 NTT primes + CRT + 3rd-prime verification,
         selecting the LAST nonzero abelianization column k1 (k1 != k0 when
         >= 2 generators have nonzero image) and verifying column-minor
         invariance at every evaluation point.
      3. Completely Fox-free topological cross-check on ALL 701 manifolds via
         direct n=2 and n=3 cyclic branched cover 2-complexes (BFS spanning
         tree + lifted relators + maximal minor gcd), verifying
         |H_1(Sigma_2)| == |Delta(-1)| and |H_1(Sigma_3)| == |Res(t^3-1, Delta)|.
      4. Exact Chebyshev reduction P(x) (x = t + t^{-1}) for exact Conway
         polynomial c_2 = P'(2), Arf == c_2 (mod 2), exact Sturm S^1 root
         counts on [-2, 2] (zero floating-point root tolerance), explicit
         Fox-Milnor witness polynomials f(t) verified by pure integer
         convolution on every passing manifold, and self-implemented
         Fujiwara-seeded Aberth-Ehrlich Mahler measure (zero numpy.roots)
         with 50-dps mpmath polish on the Lehmer minimum and spotlight set.
      5. Disjoint A_5 ~= PSL(2, F_5) meridian-filling gate realized as 2x2
         determinant-1 matrices over F_5 modulo +-I (NOT permutations), with
         explicit generating matrix witnesses for all obstructed manifolds.
      6. Disjoint logarithmic Neumann-Zagier gluing solver in w_j = log(z_j)
         directly in mpmath (18 -> 50 dps damped Gauss-Newton / Newton-Raphson,
         zero SciPy, zero mp.findroot), dual independent hyperbolic volume
         computation via integration-by-parts Lobachevsky/Clausen quadrature
         (zero polylog) cross-checked against direct dilogarithm, and exact
         Klein j-invariant characteristic polynomial & power-sum trace
         amphichirality test on all 8 spotlight manifolds.
      7. Static AST audit of producer (and self), adversarial `--control`
         execution audit (rc == 1, stderr == 0 bytes), and full JSON
         cross-check against producer output.
"""

import ast
import json
import math
import subprocess
import sys
from collections import deque
from itertools import combinations
from pathlib import Path

import mpmath as mp
import sympy as sp


CENSUS_REL_PATH = Path("relays/a2_m81_frozen_census_refiles/a2_frozen_census_1199_proj.json")
PRODUCER_REL_PATH = Path("relays/pure_listening_campaign/voice6_3d_to_4d_topology.py")
PRODUCER_OUT_REL_PATH = Path("relays/pure_listening_campaign/voice6_3d_to_4d_topology_out.json")
REFEREE_OUT_REL_PATH = Path("relays/pure_listening_campaign/voice6_3d_to_4d_topology_referee_out.json")

# Three independent NTT-friendly primes (p - 1 divisible by large power of 2)
NTT_P1 = 2281701377  # 17 * 2^27 + 1, primitive root 3
NTT_R1 = 3
NTT_P2 = 2483027969  # 37 * 2^26 + 1, primitive root 3
NTT_R2 = 3
NTT_P3 = 3221225473  # 3 * 2^30 + 1, primitive root 5
NTT_R3 = 5

SPOTLIGHT_NAMES = ["m004", "m015", "m016", "m032", "m053", "m289", "s447", "s754"]
FAMILY7_NAMES = ["m004", "m015", "m032", "m053", "m289", "s447", "s754"]


# ---------------------------------------------------------------------------
# Section 1: Raw-presentation H_1(M; Z) classification across all 1,199
# ---------------------------------------------------------------------------

def word_abelian_counts(word: str, gidx: dict, ng: int):
    vec = [0] * ng
    for ch in word:
        if ch.islower():
            vec[gidx[ch]] += 1
        else:
            vec[gidx[ch.lower()]] -= 1
    return vec


def classify_h1_eq_Z_raw(m: dict):
    """Independently check H_1(M; Z) ~= Z directly from raw presentation."""
    gens = m["generators"]
    rels = m["relators"]
    ng = len(gens)
    gidx = {g: i for i, g in enumerate(gens)}
    rows = [word_abelian_counts(r, gidx, ng) for r in rels]
    mat = sp.Matrix(rows)
    if mat.rank() != ng - 1:
        return 0
    g_minor = 0
    for r_sel in combinations(range(len(rows)), ng - 1):
        for c_sel in combinations(range(ng), ng - 1):
            det_val = abs(int(mat[list(r_sel), list(c_sel)].det()))
            g_minor = math.gcd(g_minor, det_val)
            if g_minor == 1:
                return 1
    return int(g_minor == 1)


def integer_abelianization_map(m: dict):
    """
    Compute primitive integer abelianization homomorphism e: F_ng -> Z
    WITHOUT SymPy nullspace: exact 2D orthogonal vector / 3D cross product.
    Also orient so meridian image >= 0.
    """
    gens = m["generators"]
    rels = m["relators"]
    ng = len(gens)
    gidx = {g: i for i, g in enumerate(gens)}
    rows = [word_abelian_counts(r, gidx, ng) for r in rels]
    if ng == 2 and len(rows) == 1:
        u = rows[0]
        e = [-u[1], u[0]]
    elif ng == 3 and len(rows) == 2:
        u, v = rows[0], rows[1]
        e = [
            u[1] * v[2] - u[2] * v[1],
            u[2] * v[0] - u[0] * v[2],
            u[0] * v[1] - u[1] * v[0],
        ]
    else:
        raise ValueError(f"Unexpected presentation shape ({ng}, {len(rows)}) on {m['name']}")

    g_e = 0
    for x in e:
        g_e = math.gcd(g_e, abs(x))
    if g_e != 1:
        raise ValueError(f"Non-primitive abelianization gcd={g_e} on {m['name']}")

    mer_v = word_abelian_counts(m["meridian"], gidx, ng)
    lon_v = word_abelian_counts(m["longitude"], gidx, ng)
    mer_ab = sum(mer_v[i] * e[i] for i in range(ng))
    lon_ab = sum(lon_v[i] * e[i] for i in range(ng))
    if mer_ab < 0:
        e = [-x for x in e]
        mer_ab = -mer_ab
        lon_ab = -lon_ab
    return e, mer_ab, lon_ab


# ---------------------------------------------------------------------------
# Section 2: Disjoint Alexander polynomial via NTT + CRT + alt column minor
#            + Fox-free cyclic branched covers + Chebyshev Sturm & Aberth
# ---------------------------------------------------------------------------

def ntt_transform(arr, mod: int, prim_root: int, invert: int):
    n = len(arr)
    a = list(arr)
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            a[i], a[j] = a[j], a[i]
    length = 2
    while length <= n:
        wlen = pow(prim_root, (mod - 1) // length, mod)
        if invert:
            wlen = pow(wlen, mod - 2, mod)
        half = length // 2
        for i in range(0, n, length):
            w = 1
            for k in range(i, i + half):
                u = a[k]
                v = (a[k + half] * w) % mod
                a[k] = (u + v) % mod
                a[k + half] = (u - v) % mod
                w = (w * wlen) % mod
        length <<= 1
    if invert:
        inv_n = pow(n, mod - 2, mod)
        a = [(x * inv_n) % mod for x in a]
    return a


def scalar_fox_jacobian_mod_p(rels, gidx: dict, ng: int, e, t: int, mod: int):
    t_inv = pow(t, mod - 2, mod)
    tp = [pow(t, ek, mod) if ek >= 0 else pow(t_inv, -ek, mod) for ek in e]
    tip = [pow(t_inv, ek, mod) if ek >= 0 else pow(t, -ek, mod) for ek in e]
    jac = []
    for r in rels:
        row = [0] * ng
        u = 1
        for ch in r:
            if ch.islower():
                k = gidx[ch]
                row[k] = (row[k] + u) % mod
                u = (u * tp[k]) % mod
            else:
                k = gidx[ch.lower()]
                u = (u * tip[k]) % mod
                row[k] = (row[k] - u) % mod
        jac.append(row)
    return jac, tp


def minor_det_mod_p(jac, ng: int, skip_col: int, mod: int):
    cols = [k for k in range(ng) if k != skip_col]
    if ng == 2:
        return jac[0][cols[0]] % mod
    return (jac[0][cols[0]] * jac[1][cols[1]] - jac[0][cols[1]] * jac[1][cols[0]]) % mod


def eval_delta_ntt_mod_p(m: dict, e, mod: int, prim_root: int, check_alt_cols: int):
    """
    Evaluate Delta_M(t) directly as scalars in F_p at coset-shifted NTT roots
    using the LAST nonzero column k1 (disjoint from producer's first column k0).
    When check_alt_cols == 1, verifies exact column-minor invariance across ALL
    nonzero columns at every evaluation point.
    """
    gens = m["generators"]
    rels = m["relators"]
    ng = len(gens)
    gidx = {g: i for i, g in enumerate(gens)}
    nz_cols = [k for k in range(ng) if e[k] != 0]
    k1 = nz_cols[-1]
    used_alt_col = int(len(nz_cols) > 1)

    spans = []
    for r in rels:
        lo = 0
        hi = 0
        cur = 0
        for ch in r:
            if ch.islower():
                if cur < lo:
                    lo = cur
                if cur > hi:
                    hi = cur
                cur += e[gidx[ch]]
            else:
                cur -= e[gidx[ch.lower()]]
                if cur < lo:
                    lo = cur
                if cur > hi:
                    hi = cur
        spans.append((lo, hi))
    min_exp = sum(lo for lo, _ in spans)
    max_exp = sum(hi for _, hi in spans)
    span = max_exp - min_exp + abs(e[k1]) + 4
    n_pts = 1
    while n_pts <= span:
        n_pts <<= 1

    omega = pow(prim_root, (mod - 1) // n_pts, mod)
    # Choose deterministic coset shift alpha so t^{|e_k|} != 1 for ALL nonzero e_k across all n_pts points
    alpha = 7
    while 1:
        bad = 0
        t_cur = alpha
        for _ in range(n_pts):
            if t_cur == 1:
                bad = 1
                break
            for k in nz_cols:
                if pow(t_cur, abs(e[k]), mod) == 1:
                    bad = 1
                    break
            if bad:
                break
            t_cur = (t_cur * omega) % mod
        if not bad:
            break
        alpha += 1

    vals = [0] * n_pts
    t_cur = alpha
    shift = -min_exp + abs(e[k1])
    col_invariance_ok = 1
    fox_scalar_ok = 1
    for j in range(n_pts):
        t_inv = pow(t_cur, mod - 2, mod)
        jac, tp = scalar_fox_jacobian_mod_p(rels, gidx, ng, e, t_cur, mod)
        # Verify Fox fundamental identity in scalar F_p arithmetic at every point
        for row in jac:
            s_val = 0
            for k in range(ng):
                s_val = (s_val + row[k] * (tp[k] - 1)) % mod
            if s_val != 0:
                fox_scalar_ok = 0

        det_k1 = minor_det_mod_p(jac, ng, k1, mod)
        base_ratio = (det_k1 * pow((tp[k1] - 1) % mod, mod - 2, mod)) % mod
        signed_base = base_ratio if (k1 % 2 == 0) else ((-base_ratio) % mod)

        if check_alt_cols and len(nz_cols) > 1:
            for ka in nz_cols:
                if ka == k1:
                    continue
                det_ka = minor_det_mod_p(jac, ng, ka, mod)
                r_ka = (det_ka * pow((tp[ka] - 1) % mod, mod - 2, mod)) % mod
                signed_ka = r_ka if (ka % 2 == 0) else ((-r_ka) % mod)
                if signed_ka != signed_base:
                    col_invariance_ok = 0

        val_t = (base_ratio * ((t_cur - 1) % mod)) % mod
        sh_fac = pow(t_cur, shift, mod) if shift >= 0 else pow(t_inv, -shift, mod)
        vals[j] = (val_t * sh_fac) % mod
        t_cur = (t_cur * omega) % mod

    coeffs_shifted = ntt_transform(vals, mod, prim_root, invert=1)
    inv_alpha = pow(alpha, mod - 2, mod)
    a_pow = 1
    out = []
    for d in range(n_pts):
        out.append((coeffs_shifted[d] * a_pow) % mod)
        a_pow = (a_pow * inv_alpha) % mod
    return out, used_alt_col, col_invariance_ok, fox_scalar_ok, k1


def recover_exact_delta_crt(m: dict, e):
    """
    Recover exact integer Alexander polynomial Delta_M(t) via 2-prime NTT + CRT,
    then verify against a 3rd independent prime NTT_P3 directly on scalar Fox evaluations.
    Returns ascending coefficient list [c_0, c_1, ..., c_deg] normalized so Delta(1) = +1.
    """
    c1, used_alt, col_inv_ok, fox_ok, k1 = eval_delta_ntt_mod_p(m, e, NTT_P1, NTT_R1, check_alt_cols=1)
    c2, _, _, _, _ = eval_delta_ntt_mod_p(m, e, NTT_P2, NTT_R2, check_alt_cols=0)

    inv_p1_mod_p2 = pow(NTT_P1, NTT_P2 - 2, NTT_P2)
    mod_prod = NTT_P1 * NTT_P2
    half_mod = mod_prod // 2
    lifted = []
    for a, b in zip(c1, c2):
        k = ((b - a) * inv_p1_mod_p2) % NTT_P2
        val = a + NTT_P1 * k
        if val > half_mod:
            val -= mod_prod
        lifted.append(val)

    nz = [i for i, v in enumerate(lifted) if v != 0]
    if not nz:
        raise ValueError(f"Zero Alexander polynomial on {m['name']}")
    lo, hi = nz[0], nz[-1]
    coeffs = lifted[lo : hi + 1]

    s1 = sum(coeffs)
    delta1_unit = int(abs(s1) == 1)
    sign_flip = -1 if s1 == -1 else 1
    if s1 == -1:
        coeffs = [-x for x in coeffs]

    # Independent 3rd-prime verification directly against scalar Fox determinant at 5 deterministic points!
    gens = m["generators"]
    rels = m["relators"]
    ng = len(gens)
    gidx = {g: i for i, g in enumerate(gens)}
    p3 = NTT_P3
    ek1 = e[k1]
    # Reconstruct exact shift offset lo - (-min_exp + abs(ek1))
    spans = []
    for r in rels:
        slo = 0
        shi = 0
        scur = 0
        for ch in r:
            if ch.islower():
                if scur < slo:
                    slo = scur
                if scur > shi:
                    shi = scur
                scur += e[gidx[ch]]
            else:
                scur -= e[gidx[ch.lower()]]
                if scur < slo:
                    slo = scur
                if scur > shi:
                    shi = scur
        spans.append((slo, shi))
    min_exp = sum(a for a, _ in spans)
    orig_shift = -min_exp + abs(ek1)
    net_pow = lo - orig_shift  # recovered polynomial * t^{net_pow} == sign_flip * (det_{k1}*(t-1)/(t^{ek1}-1))

    p3_verify_ok = 1
    t_test = 11
    tested = 0
    while tested < 5:
        if t_test != 1 and pow(t_test, abs(ek1), p3) != 1:
            jac, tp = scalar_fox_jacobian_mod_p(rels, gidx, ng, e, t_test, p3)
            det_v = minor_det_mod_p(jac, ng, k1, p3)
            rhs = (det_v * ((t_test - 1) % p3) * pow((tp[k1] - 1) % p3, p3 - 2, p3)) % p3
            rhs = (rhs * (sign_flip % p3)) % p3
            # Evaluate coeffs at t_test via Horner
            lhs = 0
            for c in reversed(coeffs):
                lhs = (lhs * t_test + c) % p3
            if net_pow >= 0:
                lhs = (lhs * pow(t_test, net_pow, p3)) % p3
            else:
                lhs = (lhs * pow(pow(t_test, p3 - 2, p3), -net_pow, p3)) % p3
            if lhs != rhs:
                p3_verify_ok = 0
            tested += 1
        t_test += 2

    return coeffs, used_alt, col_inv_ok, fox_ok, p3_verify_ok, delta1_unit


def cyclic_branched_cover_torsion(m: dict, e, n: int):
    """
    Completely Fox-free computation of |H_1(Sigma_n(M); Z)| directly from the
    n-sheeted cyclic cover 2-complex (BFS spanning tree + lifted relators +
    gcd of all maximal minors).
    """
    gens = m["generators"]
    ng = len(gens)
    gidx = {g: i for i, g in enumerate(gens)}

    visited = {0}
    tree_edges = set()
    q = deque([0])
    while q:
        s = q.popleft()
        for k in range(ng):
            nxt = (s + e[k]) % n
            if nxt not in visited:
                visited.add(nxt)
                tree_edges.add((k, s))
                q.append(nxt)
            prv = (s - e[k]) % n
            if prv not in visited:
                visited.add(prv)
                tree_edges.add((k, prv))
                q.append(prv)

    free_edges = [(k, s) for k in range(ng) for s in range(n) if (k, s) not in tree_edges]
    fidx = {ed: i for i, ed in enumerate(free_edges)}
    dim = len(free_edges)

    mat_rows = []
    for r in m["relators"]:
        for s0 in range(n):
            row = [0] * dim
            c = s0
            for ch in r:
                if ch.islower():
                    k = gidx[ch]
                    if (k, c) in fidx:
                        row[fidx[(k, c)]] += 1
                    c = (c + e[k]) % n
                else:
                    k = gidx[ch.lower()]
                    c = (c - e[k]) % n
                    if (k, c) in fidx:
                        row[fidx[(k, c)]] -= 1
            mat_rows.append(row)

    mat = sp.Matrix(mat_rows)
    g_tors = 0
    all_cols = list(range(dim))
    for skip in range(dim):
        sub_cols = [c for c in all_cols if c != skip]
        det_val = abs(int(mat[:, sub_cols].det()))
        g_tors = math.gcd(g_tors, det_val)
        if g_tors == 1:
            return 1
    return g_tors


def eisenstein_res_t3(coeffs):
    """
    Exact |Res_t(t^3 - 1, Delta(t))| = |Delta(1) * Delta(w) * Delta(w^2)|
    using pure integer arithmetic in Z[w] where w^2 + w + 1 = 0.
    For sum_p c_p w^p = A + B*w: norm = A^2 - A*B + B^2.
    """
    s0 = sum(coeffs[i] for i in range(0, len(coeffs), 3))
    s1 = sum(coeffs[i] for i in range(1, len(coeffs), 3))
    s2 = sum(coeffs[i] for i in range(2, len(coeffs), 3))
    # s0 + s1*w + s2*w^2 = (s0 - s2) + (s1 - s2)*w
    a = s0 - s2
    b = s1 - s2
    norm_w = a * a - a * b + b * b
    return abs(sum(coeffs) * norm_w)


def build_chebyshev_and_conway(coeffs, x_sym):
    """
    For palindromic Delta(t) of even degree 2g:
      Delta_sym(t) = c_g + sum_{k=1}^g c_{g+k} (t^k + t^{-k}) = P(x)
    where x = t + t^{-1}.
    Returns (P_poly, c2_conway, delta_sym_m1, exact_s1_roots, s1_all_even_mult).
    """
    deg = len(coeffs) - 1
    if deg == 0:
        p_const = sp.Poly(coeffs[0], x_sym, domain=sp.ZZ)
        return p_const, 0, coeffs[0], 0, 1
    g = deg // 2
    v_prev = sp.Poly(2, x_sym, domain=sp.ZZ)
    v_curr = sp.Poly(x_sym, x_sym, domain=sp.ZZ)
    p_poly = sp.Poly(coeffs[g], x_sym, domain=sp.ZZ)
    x_poly = sp.Poly(x_sym, x_sym, domain=sp.ZZ)
    for k in range(1, g + 1):
        p_poly = p_poly + sp.Poly(coeffs[g + k], x_sym, domain=sp.ZZ) * v_curr
        v_prev, v_curr = v_curr, x_poly * v_curr - v_prev

    # Conway polynomial nabla(z) = P(2 + z^2) => c2 = P'(2), Delta_sym(-1) = P(-2)
    c2_conway = int(p_poly.diff().eval(2))
    delta_sym_m1 = int(p_poly.eval(-2))

    # Exact Sturm count of roots of P(x) in (-2, 2) with multiplicity
    _, sqfs = p_poly.sqf_list()
    s1_total = 0
    s1_all_even = 1
    for fac, mult in sqfs:
        cnt = int(fac.count_roots(-2, 2))
        s1_total += 2 * mult * cnt
        if cnt > 0 and (mult % 2 == 1):
            s1_all_even = 0

    return p_poly, c2_conway, delta_sym_m1, s1_total, s1_all_even


def poly_mul_int(a, b):
    """Pure integer polynomial convolution (ascending order)."""
    out = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca == 0:
            continue
        for j, cb in enumerate(b):
            if cb == 0:
                continue
            out[i + j] += ca * cb
    return out


def verify_fox_milnor_and_witness(coeffs, t_sym):
    """
    Exact Fox-Milnor test over Z[t]:
      Delta(t) = +- t^k f(t) f(t^{-1})
    For every passing manifold, explicitly constructs integer polynomial f(t)
    and verifies by direct integer convolution that f(t) * f_rev(t) == +- Delta(t)
    and f(1)^2 == 1.
    """
    deg = len(coeffs) - 1
    if deg == 0:
        return 1, [1], 1

    poly_t = sp.Poly(list(reversed(coeffs)), t_sym, domain=sp.ZZ)
    _, flist = poly_t.factor_list()

    # Group irreducible factors by reciprocal equivalence: f(t) ~ +- t^d f(t^{-1})
    fm_pass = 1
    used = [0] * len(flist)
    f_witness = [1]  # ascending integer coefficients of f(t)

    fac_asc_list = []
    for fac, mult in flist:
        c_desc = [int(v) for v in fac.all_coeffs()]
        c_asc = list(reversed(c_desc))
        fac_asc_list.append((c_asc, mult))

    for i, (c_asc, mult) in enumerate(fac_asc_list):
        if used[i]:
            continue
        c_rev = list(reversed(c_asc))
        c_neg_rev = [-x for x in c_rev]
        if c_rev == c_asc or c_neg_rev == c_asc:
            used[i] = 1
            if mult % 2 == 1:
                fm_pass = 0
            else:
                for _ in range(mult // 2):
                    f_witness = poly_mul_int(f_witness, c_asc)
        else:
            # Find reciprocal partner
            partner = -1
            for j in range(i + 1, len(fac_asc_list)):
                if used[j]:
                    continue
                cj, mj = fac_asc_list[j]
                if cj == c_rev or cj == c_neg_rev:
                    partner = j
                    break
            if partner < 0 or fac_asc_list[partner][1] != mult:
                fm_pass = 0
            else:
                used[i] = 1
                used[partner] = 1
                for _ in range(mult):
                    f_witness = poly_mul_int(f_witness, c_asc)

    witness_ok = 0
    if fm_pass:
        prod_check = poly_mul_int(f_witness, list(reversed(f_witness)))
        neg_coeffs = [-x for x in coeffs]
        f_at_1 = sum(f_witness)
        witness_ok = int((prod_check == coeffs or prod_check == neg_coeffs) and (f_at_1 * f_at_1 == 1))
        if not witness_ok:
            fm_pass = 0

    return fm_pass, f_witness if fm_pass else [], witness_ok


def aberth_ehrlich_t_roots(coeffs_desc):
    """
    Self-implemented Fujiwara-seeded Aberth-Ehrlich root-finder (cubic convergence,
    zero RNG, zero numpy.roots, zero bare float literals) for squarefree integer
    polynomial in t.
    """
    d = len(coeffs_desc) - 1
    if d == 1:
        return [complex(-coeffs_desc[1] / coeffs_desc[0], 0)]
    a0 = coeffs_desc[0]
    c = [complex(v / a0, 0) for v in coeffs_desc]
    dc = [c[i] * (d - i) for i in range(d)]
    radius = 2 * max((abs(coeffs_desc[k]) / abs(a0)) ** (1 / k) for k in range(1, d + 1))
    if radius < 2:
        radius = 2
    two_pi = 2 * math.pi
    roots = [
        radius * complex(
            math.cos(two_pi * (4 * k + 1) / (4 * d)),
            math.sin(two_pi * (4 * k + 1) / (4 * d)),
        )
        for k in range(d)
    ]
    tol = 10 ** (-14)
    for _ in range(250):
        mstep = 0
        for i in range(d):
            z = roots[i]
            fv = c[0]
            dfv = dc[0]
            for k in range(1, d):
                fv = fv * z + c[k]
                dfv = dfv * z + dc[k]
            fv = fv * z + c[d]
            if fv == 0 or dfv == 0:
                continue
            wsum = complex(0, 0)
            for j in range(d):
                if j != i:
                    diff = z - roots[j]
                    if diff != 0:
                        wsum += 1 / diff
            ratio = fv / dfv
            denom = 1 - ratio * wsum
            if denom == 0:
                continue
            step = ratio / denom
            roots[i] = z - step
            mag = abs(step)
            if mag > mstep:
                mstep = mag
        if mstep < tol:
            break
    return roots


def polish_mahler_mpmath_50dps(coeffs, t_sym):
    """High-precision 50-dps Mahler measure via mpmath Aberth-Ehrlich on irreducible factors."""
    deg = len(coeffs) - 1
    if deg == 0:
        return mp.mpf(1)
    with mp.workdps(55):
        poly_t = sp.Poly(list(reversed(coeffs)), t_sym, domain=sp.ZZ)
        content, facs = poly_t.factor_list()
        mah = mp.mpf(abs(int(content)))
        for fac, mult in facs:
            cd = [int(v) for v in fac.all_coeffs()]
            d = len(cd) - 1
            seed_rts = aberth_ehrlich_t_roots(cd)
            cm = [mp.mpc(v) / mp.mpc(cd[0]) for v in cd]
            dcm = [cm[i] * (d - i) for i in range(d)]
            rm = [mp.mpc(z.real, z.imag) for z in seed_rts]
            for _ in range(15):
                mstep = mp.mpf(0)
                for i in range(d):
                    z = rm[i]
                    fv = cm[0]
                    dfv = dcm[0]
                    for k in range(1, d):
                        fv = fv * z + cm[k]
                        dfv = dfv * z + dcm[k]
                    fv = fv * z + cm[d]
                    if abs(fv) == 0:
                        continue
                    wsum = mp.mpc(0)
                    for j in range(d):
                        if j != i:
                            wsum += 1 / (z - rm[j])
                    ratio = fv / dfv
                    step = ratio / (1 - ratio * wsum)
                    rm[i] = z - step
                    if abs(step) > mstep:
                        mstep = abs(step)
                if mstep < mp.mpf(10) ** (-48):
                    break
            fmah = mp.mpf(abs(cd[0]))
            for r in rm:
                if abs(r) > 1 + mp.mpf(10) ** (-25):
                    fmah *= abs(r)
            mah *= fmah ** mult
        return mah


def compute_mahler_aberth(coeffs, t_sym):
    """
    Compute Mahler measure across irreducible Z[t] factors using self-implemented
    Fujiwara Aberth-Ehrlich, returning (mahler, max_vieta_err, max_poly_res).
    """
    deg = len(coeffs) - 1
    if deg == 0:
        return 1, 0, 0
    poly_t = sp.Poly(list(reversed(coeffs)), t_sym, domain=sp.ZZ)
    content, facs = poly_t.factor_list()
    mah = abs(int(content))
    max_vieta = 0
    max_res = 0
    for fac, mult in facs:
        cd = [int(v) for v in fac.all_coeffs()]
        d = len(cd) - 1
        rts = aberth_ehrlich_t_roots(cd)
        v_err = abs(sum(rts) + cd[1] / cd[0])
        if v_err > max_vieta:
            max_vieta = v_err
        for r in rts:
            fv = complex(cd[0], 0)
            for v in cd[1:]:
                fv = fv * r + v
            nrm = abs(fv) / (abs(cd[0]) * (max(1, abs(r)) ** d))
            if nrm > max_res:
                max_res = nrm
        fmah = abs(cd[0])
        for r in rts:
            if abs(r) > 1 + 10 ** (-10):
                fmah *= abs(r)
        mah *= fmah ** mult
    return mah, max_vieta, max_res


def format_poly_str(coeffs, t_sym):
    expr = sum(c * (t_sym ** p) for p, c in enumerate(coeffs) if c != 0)
    return str(expr)


# ---------------------------------------------------------------------------
# Section 3: Disjoint A_5 ~= PSL(2, F_5) meridian-filling gate (2x2 matrices)
# ---------------------------------------------------------------------------

def build_psl2_f5():
    """
    Construct PSL(2, F_5) = SL(2, F_5) / {+-I} directly as 2x2 matrices over F_5
    (NOT permutations!). Canonical representative has first nonzero entry in {1, 2}.
    """
    def canon(mat):
        a, b, c, d = mat[0] % 5, mat[1] % 5, mat[2] % 5, mat[3] % 5
        for x in (a, b, c, d):
            if x != 0:
                if x in (3, 4):
                    return ((-a) % 5, (-b) % 5, (-c) % 5, (-d) % 5)
                return (a, b, c, d)
        raise ValueError("Singular zero matrix")

    def mmul(x, y):
        return canon((
            x[0] * y[0] + x[1] * y[2],
            x[0] * y[1] + x[1] * y[3],
            x[2] * y[0] + x[3] * y[2],
            x[2] * y[1] + x[3] * y[3],
        ))

    def minv(x):
        return canon((x[3], -x[1], -x[2], x[0]))

    elems = sorted({
        canon((a, b, c, d))
        for a in range(5)
        for b in range(5)
        for c in range(5)
        for d in range(5)
        if (a * d - b * c) % 5 == 1
    })
    idx = {e: i for i, e in enumerate(elems)}
    id_idx = idx[(1, 0, 0, 1)]
    mul = [[idx[mmul(elems[i], elems[j])] for j in range(len(elems))] for i in range(len(elems))]
    inv = [idx[minv(elems[i])] for i in range(len(elems))]

    # Verify group axioms & conjugacy class partition directly from multiplication table
    inv_ok = all(mul[i][inv[i]] == id_idx and mul[inv[i]][i] == id_idx for i in range(len(elems)))
    # Check associativity on a deterministic triple grid (full 60^3 = 216000 is instant!)
    assoc_ok = 1
    for i in range(len(elems)):
        mi = mul[i]
        for j in range(len(elems)):
            mij = mul[mi[j]]
            mj = mul[j]
            for k in range(len(elems)):
                if mij[k] != mi[mj[k]]:
                    assoc_ok = 0
                    break
            if not assoc_ok:
                break
        if not assoc_ok:
            break

    seen = set()
    cclasses = []
    for x in range(len(elems)):
        if x in seen:
            continue
        cc = {mul[mul[g][x]][inv[g]] for g in range(len(elems))}
        seen |= cc
        cclasses.append(sorted(cc))
    cc_sizes = sorted(len(c) for c in cclasses)
    return elems, id_idx, mul, inv, cclasses, cc_sizes, int(inv_ok), assoc_ok


def run_psl2_f5_meridian_gate(h1z_manifolds, abel_by_name: dict):
    elems, id_idx, mul, inv, cclasses, cc_sizes, inv_ok, assoc_ok = build_psl2_f5()
    n_order = len(elems)
    nontriv_reps = [cc[0] for cc in cclasses if len(cc) > 1]

    # Precompute all pairs (a_rep, b) generating the full 60-element PSL(2, F_5)
    gen_pairs = []
    for ga in nontriv_reps:
        for gb in range(n_order):
            if gb == id_idx or mul[ga][gb] == mul[gb][ga]:
                continue
            grp = {id_idx, ga, gb}
            q = [ga, gb]
            while q:
                u = q.pop()
                for g in (ga, gb):
                    v = mul[u][g]
                    if v not in grp:
                        grp.add(v)
                        q.append(v)
            if len(grp) == n_order:
                gen_pairs.append((ga, inv[ga], gb, inv[gb]))

    hom2 = []
    hom3 = []
    for m in h1z_manifolds:
        if abel_by_name[m["name"]]["meridian_abel"] != 1:
            continue
        if len(m["generators"]) == 2:
            hom2.append(m)
        else:
            hom3.append(m)

    op2 = {"a": 0, "A": 1, "b": 2, "B": 3}
    obstructed_2gen = []
    witnesses_2gen = []
    for m in hom2:
        ops_m = [op2[ch] for ch in m["meridian"]]
        ops_r = [op2[ch] for ch in m["relators"][0]]
        for g4 in gen_pairs:
            cur = id_idx
            for o in ops_m:
                cur = mul[cur][g4[o]]
            if cur != id_idx:
                continue
            cur = id_idx
            for o in ops_r:
                cur = mul[cur][g4[o]]
            if cur == id_idx:
                obstructed_2gen.append(m["name"])
                witnesses_2gen.append({
                    "name": m["name"],
                    "mat_a_mod5": list(elems[g4[0]]),
                    "mat_b_mod5": list(elems[g4[2]]),
                })
                break

    # Extended audit: also test the 6 three-generator homological-meridian manifolds!
    op3 = {"a": 0, "A": 1, "b": 2, "B": 3, "c": 4, "C": 5}
    all_reps = [cc[0] for cc in cclasses]
    obstructed_3gen = []
    witnesses_3gen = []
    for m in hom3:
        ops_m = [op3[ch] for ch in m["meridian"]]
        ops_rs = [[op3[ch] for ch in r] for r in m["relators"]]
        found = 0
        for ga in all_reps:
            ia = inv[ga]
            for gb in range(n_order):
                ib = inv[gb]
                for gc in range(n_order):
                    g6 = (ga, ia, gb, ib, gc, inv[gc])
                    cur = id_idx
                    for o in ops_m:
                        cur = mul[cur][g6[o]]
                    if cur != id_idx:
                        continue
                    rel_ok = 1
                    for opr in ops_rs:
                        cur = id_idx
                        for o in opr:
                            cur = mul[cur][g6[o]]
                        if cur != id_idx:
                            rel_ok = 0
                            break
                    if not rel_ok:
                        continue
                    grp = {id_idx, ga, gb, gc}
                    q = list(grp)
                    while q:
                        u = q.pop()
                        for g in (ga, gb, gc):
                            v = mul[u][g]
                            if v not in grp:
                                grp.add(v)
                                q.append(v)
                    if len(grp) == n_order:
                        obstructed_3gen.append(m["name"])
                        witnesses_3gen.append({
                            "name": m["name"],
                            "mat_a_mod5": list(elems[ga]),
                            "mat_b_mod5": list(elems[gb]),
                            "mat_c_mod5": list(elems[gc]),
                        })
                        found = 1
                        break
                if found:
                    break
            if found:
                break

    return {
        "psl2_f5_order": n_order,
        "psl2_f5_group_axioms_ok": bool(n_order == 60 and inv_ok == 1 and assoc_ok == 1),
        "psl2_f5_conjugacy_class_sizes": cc_sizes,
        "generating_pair_count": len(gen_pairs),
        "hom_meridian_total": len(hom2) + len(hom3),
        "tested_2gen_hom_meridian_count": len(hom2),
        "obstructed_2gen_names": obstructed_2gen,
        "obstructed_2gen_witnesses": witnesses_2gen,
        "tested_3gen_hom_meridian_count": len(hom3),
        "obstructed_3gen_names_bonus": obstructed_3gen,
        "obstructed_3gen_witnesses_bonus": witnesses_3gen,
    }


# ---------------------------------------------------------------------------
# Section 4: Disjoint logarithmic gluing Newton-Raphson + Clausen quadrature
#            volume + Klein j-invariant polynomial amphichirality
# ---------------------------------------------------------------------------

def solve_log_gluing_mpmath(m: dict):
    """
    Solve Neumann-Zagier rectangular gluing equations directly in logarithmic
    coordinates w_j = log(z_j) with Im(w_j) in (0, pi) using pure mpmath
    damped Gauss-Newton (Stage 1 at 18 dps) -> pure Newton-Raphson (Stage 2 at
    50 dps). Zero SciPy, zero mp.findroot, zero RNG.
    """
    rows = m["gluing_rect"]
    n = m["tetrahedra"]
    n_eq = len(rows)

    def eval_res_jac(w, pi_v, imag_u):
        zs = [mp.exp(wj) for wj in w]
        log1mz = [mp.log(1 - z) for z in zs]
        f_vec = mp.matrix(n_eq, 1)
        jac = mp.matrix(n_eq, n)
        ks = []
        for r, (a_row, b_row, sgn) in enumerate(rows):
            l_val = mp.mpc(0)
            for j in range(n):
                if a_row[j]:
                    l_val += a_row[j] * w[j]
                if b_row[j]:
                    l_val += b_row[j] * log1mz[j]
            im_pi = mp.im(l_val) / pi_v
            if sgn == 1:
                k_int = 2 * int(mp.nint(im_pi / 2))
            else:
                k_int = 2 * int(mp.nint((im_pi - 1) / 2)) + 1
            ks.append(k_int)
            f_vec[r, 0] = l_val - imag_u * k_int * pi_v
            for j in range(n):
                jac[r, j] = a_row[j] - b_row[j] * zs[j] / (1 - zs[j])
        return f_vec, jac, ks

    w_stage1 = None
    seed_used = -1
    with mp.workdps(18):
        pi_v = mp.pi
        imag_u = mp.mpc(0, 1)
        margin = mp.mpf(1) / 1000
        seeds = [[imag_u * pi_v / 3 for _ in range(n)]]
        for s in range(1, 35):
            w0 = []
            for j in range(n):
                u_val = mp.mpf((s % 5) - 2) / 5 + mp.mpf(((j + s) % 3) - 1) / 7
                ang_val = (
                    pi_v / 3
                    + mp.mpf(((s // 5) % 5) - 2) * pi_v / 18
                    + mp.mpf((j % 3) - 1) * pi_v / 24
                )
                w0.append(mp.mpc(u_val, ang_val))
            seeds.append(w0)

        for s_idx, w0 in enumerate(seeds):
            w = list(w0)
            lam = mp.mpf(1) / 100
            for _ in range(80):
                if any(
                    mp.im(wj) <= margin or mp.im(wj) >= pi_v - margin or abs(mp.re(wj)) > 12
                    for wj in w
                ):
                    break
                f_vec, jac, _ = eval_res_jac(w, pi_v, imag_u)
                err = max(abs(f_vec[r, 0]) for r in range(n_eq))
                if err < mp.mpf(10) ** (-12):
                    w_stage1 = [(mp.re(wj), mp.im(wj)) for wj in w]
                    seed_used = s_idx
                    break
                jh = jac.transpose_conj()
                h_mat = jh * jac
                g_vec = -(jh * f_vec)
                lam_use = mp.mpf(0) if err < mp.mpf(10) ** (-4) else lam
                for j in range(n):
                    h_mat[j, j] += lam_use
                try:
                    dw = mp.lu_solve(h_mat, g_vec)
                except Exception:
                    lam *= 10
                    continue
                step = mp.mpf(1)
                improved = 0
                curr_norm = sum(abs(f_vec[r, 0]) ** 2 for r in range(n_eq))
                for _ in range(15):
                    wn = [w[j] + step * dw[j, 0] for j in range(n)]
                    if all(
                        margin < mp.im(wj) < pi_v - margin and abs(mp.re(wj)) < 12
                        for wj in wn
                    ):
                        fn, _, _ = eval_res_jac(wn, pi_v, imag_u)
                        new_norm = sum(abs(fn[r, 0]) ** 2 for r in range(n_eq))
                        if new_norm < curr_norm:
                            w = wn
                            lam = max(lam / 4, mp.mpf(10) ** (-10))
                            improved = 1
                            break
                    step /= 2
                if not improved:
                    lam *= 10
                    if lam > mp.mpf(10) ** 6:
                        break
            if w_stage1 is not None:
                break

    if w_stage1 is None:
        raise RuntimeError(f"Logarithmic NR Stage 1 failed on {m['name']}")

    # Stage 2: polish directly at 50 dps with pure complex Gauss-Newton (lam = 0)
    with mp.workdps(55):
        pi_v = mp.pi
        imag_u = mp.mpc(0, 1)
        w = [mp.mpc(re_v, im_v) for re_v, im_v in w_stage1]
        for _ in range(12):
            f_vec, jac, _ = eval_res_jac(w, pi_v, imag_u)
            err = max(abs(f_vec[r, 0]) for r in range(n_eq))
            if err < mp.mpf(10) ** (-46):
                break
            jh = jac.transpose_conj()
            dw = mp.lu_solve(jh * jac, -(jh * f_vec))
            w = [w[j] + dw[j, 0] for j in range(n)]
        f_vec, _, ks = eval_res_jac(w, pi_v, imag_u)
        zs = [mp.exp(wj) for wj in w]
        log_max_res = max(abs(f_vec[r, 0]) for r in range(n_eq))
        mult_max_res = max(
            abs(
                mp.fprod((zs[j] ** a_row[j]) * ((1 - zs[j]) ** b_row[j]) for j in range(n))
                - sgn
            )
            for a_row, b_row, sgn in rows
        )
        edge_log_sum = sum(f_vec[r, 0] + imag_u * ks[r] * pi_v for r in range(n))
        return zs, log_max_res, mult_max_res, ks, seed_used, abs(edge_log_sum)


def lobachevsky_clausen_quad(theta):
    """
    Direct integration-by-parts Lobachevsky/Clausen quadrature (ZERO polylog!):
      Lambda(theta) = -int_0^theta ln(2 sin t) dt
                    = -theta ln(2 sin theta) + int_0^theta (t cot t) dt
    Integrand t cot t is C^infty analytic on [0, theta] for theta in (0, pi).
    """
    def integrand(t):
        if t == 0:
            return mp.mpf(1)
        return t / mp.tan(t)

    return -theta * mp.log(2 * mp.sin(theta)) + mp.quad(integrand, [0, theta])


def volume_clausen_and_dilog(zs):
    """Compute hyperbolic volume via two independent formulas at 50 dps."""
    with mp.workdps(55):
        vol_clausen = mp.mpf(0)
        vol_dilog = mp.mpf(0)
        for z in zs:
            alpha = mp.arg(z)
            beta = -mp.arg(1 - z)
            gamma = mp.pi - alpha - beta
            vol_clausen += (
                lobachevsky_clausen_quad(alpha)
                + lobachevsky_clausen_quad(beta)
                + lobachevsky_clausen_quad(gamma)
            )
            vol_dilog += mp.im(mp.polylog(2, z)) + mp.arg(1 - z) * mp.log(abs(z))
        return vol_clausen, vol_dilog, abs(vol_clausen - vol_dilog)


def klein_j_amphichirality(zs):
    """
    Exact Klein j-invariant test for shape-set amphichirality:
      J(z) = (z^2 - z + 1)^3 / (z^2 (z - 1)^2)
    For Im(z) > 0, J(w) == conj(J(z)) iff w is in the orientation-preserving
    A_4-orbit of the mirror tetrahedron 1 / conj(z).
    Therefore the oriented shape multiset is amphichiral iff:
      1. P_J(X) = prod_k (X - J(z_k)) has purely real coefficients;
      2. All power-sum traces S_m = sum_k J(z_k)^m (m = 1..n) are purely real.
    """
    with mp.workdps(55):
        j_vals = [((z * z - z + 1) ** 3) / (z * z * (z - 1) ** 2) for z in zs]
        coeffs = [mp.mpc(1)]
        for jv in j_vals:
            nc = [mp.mpc(0)] * (len(coeffs) + 1)
            for i, c in enumerate(coeffs):
                nc[i + 1] += c
                nc[i] -= c * jv
            coeffs = nc
        poly_rel_im = max(abs(mp.im(c)) / max(mp.mpf(1), abs(c)) for c in coeffs)
        n = len(j_vals)
        trace_rel_im = max(
            abs(mp.im(sum(jv ** m for jv in j_vals)))
            / max(mp.mpf(1), abs(sum(jv ** m for jv in j_vals)))
            for m in range(1, n + 1)
        )
        return poly_rel_im, trace_rel_im


# ---------------------------------------------------------------------------
# Section 5: AST audits and producer `--control` / JSON cross-check
# ---------------------------------------------------------------------------

def audit_python_ast(py_path: Path):
    tree = ast.parse(py_path.read_text())
    float_lits = []
    complex_lits = []
    dict_bool_lits = []
    rng_imports = []
    rng_names = {"random", "secrets"}

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                float_lits.append((node.lineno, node.value))
            elif isinstance(node.value, complex):
                complex_lits.append((node.lineno, str(node.value)))
        elif isinstance(node, ast.Dict):
            for k, v in zip(node.keys, node.values):
                if isinstance(v, ast.Constant) and isinstance(v.value, bool):
                    dict_bool_lits.append((v.lineno, ast.unparse(k) if k else "", v.value))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in rng_names or alias.name == "numpy.random":
                    rng_imports.append((node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            if mod.split(".")[0] in rng_names or mod.startswith("numpy.random"):
                rng_imports.append((node.lineno, mod))
        elif isinstance(node, ast.Attribute):
            if node.attr == "random" and isinstance(node.value, ast.Name) and node.value.id in ("np", "numpy"):
                rng_imports.append((node.lineno, f"{node.value.id}.random"))

    return {
        "path": str(py_path),
        "ast_float_literal_count": len(float_lits),
        "ast_complex_literal_count": len(complex_lits),
        "ast_dict_bool_literal_count": len(dict_bool_lits),
        "rng_import_count": len(rng_imports),
        "clean": bool(
            len(float_lits) == 0
            and len(complex_lits) == 0
            and len(dict_bool_lits) == 0
            and len(rng_imports) == 0
        ),
    }


def main():
    repo_root = Path(__file__).resolve().parents[2]
    census_path = repo_root / CENSUS_REL_PATH
    producer_path = repo_root / PRODUCER_REL_PATH
    producer_out_path = repo_root / PRODUCER_OUT_REL_PATH
    referee_out_path = repo_root / REFEREE_OUT_REL_PATH
    self_path = Path(__file__).resolve()

    data = json.loads(census_path.read_text())
    all_manifolds = data["manifolds"]
    ms_by_name = {m["name"]: m for m in all_manifolds}
    prod_out = json.loads(producer_out_path.read_text())

    # -----------------------------------------------------------------------
    # 1. Direct H_1(M; Z) ~= Z classification across all 1,199 raw manifolds
    # -----------------------------------------------------------------------
    direct_h1z_names = [m["name"] for m in all_manifolds if classify_h1_eq_Z_raw(m)]
    label_h1z_names = [m["name"] for m in all_manifolds if m["homology"] == "Z"]
    h1z_exact_match = bool(
        len(all_manifolds) == 1199
        and len(direct_h1z_names) == 701
        and direct_h1z_names == label_h1z_names
    )
    h1z_manifolds = [ms_by_name[nm] for nm in direct_h1z_names]

    # -----------------------------------------------------------------------
    # 2. Disjoint Alexander polynomial + Fox-free branched covers + 4D census
    # -----------------------------------------------------------------------
    t_sym = sp.Symbol("t")
    x_sym = sp.Symbol("x")

    rows_by_name = {}
    alt_col_used_count = 0
    col_inv_ok_count = 0
    fox_scalar_ok_count = 0
    p3_verify_ok_count = 0
    delta1_unit_count = 0
    palindromic_count = 0
    arf_c2_exact_count = 0
    bc2_match_count = 0
    bc3_match_count = 0
    fm_witness_verified_count = 0
    fm_pass_witnesses = []

    max_aberth_vieta = 0
    max_aberth_res = 0

    for m in h1z_manifolds:
        nm = m["name"]
        e, mer_ab, lon_ab = integer_abelianization_map(m)
        coeffs, used_alt, col_inv_ok, fox_ok, p3_ok, d1_ok = recover_exact_delta_crt(m, e)
        alt_col_used_count += used_alt
        col_inv_ok_count += col_inv_ok
        fox_scalar_ok_count += fox_ok
        p3_verify_ok_count += p3_ok
        delta1_unit_count += d1_ok

        deg = len(coeffs) - 1
        pal = int((deg % 2 == 0) and all(coeffs[i] == coeffs[deg - i] for i in range(deg + 1)))
        palindromic_count += pal
        g_half = deg // 2

        # Exact Chebyshev reduction P(x) -> Conway c2, Delta_sym(-1), exact Sturm S^1 roots
        _, c2_conway, delta_sym_m1, s1_exact, s1_even = build_chebyshev_and_conway(coeffs, x_sym)
        delta_poly_m1 = ((-1) ** g_half) * delta_sym_m1
        arf = ((delta_sym_m1 * delta_sym_m1 - 1) // 8) % 2 if (delta_sym_m1 % 2 != 0) else -1
        arf_eq_c2 = int(arf == (c2_conway % 2))
        arf_c2_exact_count += arf_eq_c2

        # Fox-free cyclic branched cover homology checks (n = 2 and n = 3)
        bc2_tors = cyclic_branched_cover_torsion(m, e, 2)
        bc3_tors = cyclic_branched_cover_torsion(m, e, 3)
        res_t3 = eisenstein_res_t3(coeffs)
        bc2_ok = int(bc2_tors == abs(delta_sym_m1))
        bc3_ok = int(bc3_tors == res_t3)
        bc2_match_count += bc2_ok
        bc3_match_count += bc3_ok

        # Fox-Milnor exact test + explicit integer witness f(t)
        fm_pass, f_wit, wit_ok = verify_fox_milnor_and_witness(coeffs, t_sym)
        if fm_pass:
            # Also verify necessary Fox-Milnor consequences: delta_sym_m1 & bc3_tors are squares, S^1 mult even
            sq_m1 = math.isqrt(abs(delta_sym_m1))
            sq_bc3 = math.isqrt(bc3_tors)
            extra_fm_ok = int(
                delta_sym_m1 > 0
                and sq_m1 * sq_m1 == delta_sym_m1
                and sq_bc3 * sq_bc3 == bc3_tors
                and s1_even == 1
                and wit_ok == 1
            )
            fm_witness_verified_count += extra_fm_ok
            fm_pass_witnesses.append({
                "name": nm,
                "deg": deg,
                "delta_sym_m1": delta_sym_m1,
                "bc3_torsion": bc3_tors,
                "witness_f_coeffs_asc": f_wit,
                "witness_f_str": format_poly_str(f_wit, t_sym),
                "convolution_and_square_checks_ok": bool(extra_fm_ok == 1),
            })

        # Disjoint Aberth-Ehrlich Mahler measure
        mah, v_err, p_res = compute_mahler_aberth(coeffs, t_sym)
        if v_err > max_aberth_vieta:
            max_aberth_vieta = v_err
        if p_res > max_aberth_res:
            max_aberth_res = p_res

        lead = abs(coeffs[-1])
        rows_by_name[nm] = {
            "name": nm,
            "tetrahedra": m["tetrahedra"],
            "meridian_abel": mer_ab,
            "longitude_abel": lon_ab,
            "deg": deg,
            "genus_lb": g_half,
            "monic": bool(lead == 1),
            "delta_m1": delta_poly_m1,
            "delta_sym_m1": delta_sym_m1,
            "arf": arf,
            "c2_casson": c2_conway,
            "fox_milnor_pass": bool(fm_pass == 1),
            "s1_roots": s1_exact,
            "mahler": round(float(mah), 10),
            "mahler_raw": float(mah),
            "coeffs_asc": coeffs,
            "poly_str": format_poly_str(coeffs, t_sym),
            "bc2_torsion": bc2_tors,
            "bc3_torsion": bc3_tors,
        }

    # Aggregate 4D counts
    n_h1z = len(rows_by_name)
    n_fm_pass = sum(1 for r in rows_by_name.values() if r["fox_milnor_pass"])
    n_fm_obstr = n_h1z - n_fm_pass
    n_arf0 = sum(1 for r in rows_by_name.values() if r["arf"] == 0)
    n_arf1 = sum(1 for r in rows_by_name.values() if r["arf"] == 1)
    n_s1_zero = sum(1 for r in rows_by_name.values() if r["s1_roots"] == 0)
    n_s1_pos = n_h1z - n_s1_zero
    n_monic = sum(1 for r in rows_by_name.values() if r["monic"])
    n_non_monic = n_h1z - n_monic
    deg0_names = [r["name"] for r in rows_by_name.values() if r["deg"] == 0]
    n_hom_mer = sum(1 for r in rows_by_name.values() if r["meridian_abel"] == 1)

    max_genus_row = max(rows_by_name.values(), key=lambda r: r["genus_lb"])
    nontriv_m = [r for r in rows_by_name.values() if r["mahler_raw"] > 1 + 10 ** (-6)]
    nontriv_m.sort(key=lambda r: r["mahler_raw"])
    min_m_val = nontriv_m[0]["mahler_raw"]
    tied_min_names = [r["name"] for r in nontriv_m if abs(r["mahler_raw"] - min_m_val) < 10 ** (-6)]

    # 50-dps mpmath Mahler polish on Lehmer pair, #3 runner-up, and all 8 spotlight manifolds
    mp.mp.dps = 55
    lehmer_m016_50 = polish_mahler_mpmath_50dps(rows_by_name["m016"]["coeffs_asc"], t_sym)
    lehmer_m119_50 = polish_mahler_mpmath_50dps(rows_by_name["m119"]["coeffs_asc"], t_sym)
    runner_up_nm = [r["name"] for r in nontriv_m if r["name"] not in tied_min_names][0]
    runner_up_50 = polish_mahler_mpmath_50dps(rows_by_name[runner_up_nm]["coeffs_asc"], t_sym)
    m004_mah_50 = polish_mahler_mpmath_50dps(rows_by_name["m004"]["coeffs_asc"], t_sym)
    phi_sq_50 = ((1 + mp.sqrt(5)) / 2) ** 2
    m004_phi_sq_err = abs(m004_mah_50 - phi_sq_50)

    # Exact Lehmer polynomial root check at 50 dps:
    # With Alexander normalization Delta(1) = +1, m016/m119 have Delta(t) = L(-t),
    # whose real root outside S^1 is -lambda_Lehmer = -1.176280818259917506544...
    def delta_m016_val(t_v):
        return t_v ** 10 - t_v ** 9 + t_v ** 7 - t_v ** 6 + t_v ** 5 - t_v ** 4 + t_v ** 3 - t_v + 1

    lehmer_root_res = abs(delta_m016_val(-lehmer_m016_50))
    lehmer_pair_diff = abs(lehmer_m016_50 - lehmer_m119_50)

    # -----------------------------------------------------------------------
    # 3. Disjoint PSL(2, F_5) meridian-filling gate
    # -----------------------------------------------------------------------
    psl2_gate = run_psl2_f5_meridian_gate(h1z_manifolds, rows_by_name)

    # -----------------------------------------------------------------------
    # 4. Disjoint logarithmic NZ gluing + Clausen volume + Klein j amphichiral
    # -----------------------------------------------------------------------
    spotlight_ref = []
    vols_clausen = {}
    max_gluing_log_res = mp.mpf(0)
    max_gluing_mult_res = mp.mpf(0)
    max_vol_method_diff = mp.mpf(0)
    min_im_all_spotlight = mp.mpf(10) ** 9

    for nm in SPOTLIGHT_NAMES:
        m = ms_by_name[nm]
        zs, log_res, mult_res, ks, seed_idx, edge_sum_err = solve_log_gluing_mpmath(m)
        vol_cl, vol_dl, vol_diff = volume_clausen_and_dilog(zs)
        j_poly_im, j_trace_im = klein_j_amphichirality(zs)
        min_im = min(mp.im(z) for z in zs)
        mah_50 = polish_mahler_mpmath_50dps(rows_by_name[nm]["coeffs_asc"], t_sym)

        vols_clausen[nm] = vol_cl
        if log_res > max_gluing_log_res:
            max_gluing_log_res = log_res
        if mult_res > max_gluing_mult_res:
            max_gluing_mult_res = mult_res
        if vol_diff > max_vol_method_diff:
            max_vol_method_diff = vol_diff
        if min_im < min_im_all_spotlight:
            min_im_all_spotlight = min_im

        is_amph = bool(j_poly_im < mp.mpf(10) ** (-35) and j_trace_im < mp.mpf(10) ** (-35))
        r4d = rows_by_name[nm]
        spotlight_ref.append({
            "name": nm,
            "tetrahedra": m["tetrahedra"],
            "seed_used": seed_idx,
            "log_gluing_max_res": float(log_res),
            "mult_gluing_max_res": float(mult_res),
            "edge_sum_err": float(edge_sum_err),
            "min_im_shape": round(float(min_im), 8),
            "volume_clausen_25dp": mp.nstr(vol_cl, 25),
            "volume_dilog_diff": float(vol_diff),
            "volume_12dp": round(float(vol_cl), 12),
            "klein_j_poly_rel_im": float(j_poly_im),
            "klein_j_trace_rel_im": float(j_trace_im),
            "shape_set_amphichiral": is_amph,
            "meridian_abel": r4d["meridian_abel"],
            "longitude_abel": r4d["longitude_abel"],
            "deg": r4d["deg"],
            "genus_lb": r4d["genus_lb"],
            "monic": r4d["monic"],
            "delta_m1": r4d["delta_m1"],
            "arf": r4d["arf"],
            "c2_casson": r4d["c2_casson"],
            "fox_milnor_pass": r4d["fox_milnor_pass"],
            "s1_roots": r4d["s1_roots"],
            "mahler_10dp": round(float(mah_50), 10),
            "mahler_25dp": mp.nstr(mah_50, 25),
            "bc2_torsion": r4d["bc2_torsion"],
            "bc3_torsion": r4d["bc3_torsion"],
        })

    spotlight_by_name = {s["name"]: s for s in spotlight_ref}
    sister_vol_diff_50 = abs(vols_clausen["m015"] - vols_clausen["m016"])
    fm_pass_in_7 = [nm for nm in FAMILY7_NAMES if rows_by_name[nm]["fox_milnor_pass"]]
    amph_in_7 = [nm for nm in FAMILY7_NAMES if spotlight_by_name[nm]["shape_set_amphichiral"]]

    # -----------------------------------------------------------------------
    # 5. Producer AST audit, Self-AST audit, `--control` audit, JSON cross-check
    # -----------------------------------------------------------------------
    prod_ast = audit_python_ast(producer_path)
    self_ast = audit_python_ast(self_path)

    ctrl_proc = subprocess.run(
        [sys.executable, "-I", str(producer_path), "--control"],
        capture_output=True,
        cwd=str(repo_root),
    )
    ctrl_stdout = ctrl_proc.stdout.decode("utf-8", errors="replace")
    ctrl_audit = {
        "returncode": int(ctrl_proc.returncode),
        "stderr_bytes": int(len(ctrl_proc.stderr)),
        "stdout_reports_pass_false": bool("VOICE6_PASS=False CONTROL=True" in ctrl_stdout),
        "control_gate_ok": bool(
            ctrl_proc.returncode == 1
            and len(ctrl_proc.stderr) == 0
            and ("VOICE6_PASS=False CONTROL=True" in ctrl_stdout)
        ),
    }

    # Cross-check EVERY field of producer JSON against referee values
    ps = prod_out["census_summary"]
    json_mismatches = []

    def expect_eq(label, got, expected):
        if got != expected:
            json_mismatches.append({"field": label, "producer": got, "referee": expected})

    expect_eq("total_census_manifolds", ps["total_census_manifolds"], len(all_manifolds))
    expect_eq("h1_eq_Z_count", ps["h1_eq_Z_count"], n_h1z)
    expect_eq("fox_and_palindromic_verified", ps["fox_and_palindromic_verified"], palindromic_count)
    expect_eq("alexander_trivial_deg0_count", ps["alexander_trivial_deg0_count"], len(deg0_names))
    expect_eq("alexander_trivial_names_first15", ps["alexander_trivial_names_first15"], deg0_names[:15])
    expect_eq("fox_milnor_pass_count", ps["fox_milnor_pass_count"], n_fm_pass)
    expect_eq("fox_milnor_obstructed_count", ps["fox_milnor_obstructed_count"], n_fm_obstr)
    expect_eq("arf_0_count", ps["arf_0_count"], n_arf0)
    expect_eq("arf_1_count", ps["arf_1_count"], n_arf1)
    expect_eq("s1_roots_zero_count", ps["s1_roots_zero_count"], n_s1_zero)
    expect_eq("s1_roots_positive_count", ps["s1_roots_positive_count"], n_s1_pos)
    expect_eq("monic_count", ps["monic_count"], n_monic)
    expect_eq("non_monic_count", ps["non_monic_count"], n_non_monic)
    expect_eq("shortest_is_hom_meridian_count", ps["shortest_is_hom_meridian_count"], n_hom_mer)
    expect_eq("shortest_not_hom_meridian_count", ps["shortest_not_hom_meridian_count"], n_h1z - n_hom_mer)
    expect_eq("global_min_mahler_gt1.names", ps["global_min_mahler_gt1"]["names"], tied_min_names)
    expect_eq("global_min_mahler_gt1.mahler", ps["global_min_mahler_gt1"]["mahler"], round(float(lehmer_m016_50), 10))
    expect_eq("global_min_mahler_gt1.poly", ps["global_min_mahler_gt1"]["poly"], rows_by_name["m016"]["poly_str"])
    expect_eq("global_max_genus_lb.name", ps["global_max_genus_lb"]["name"], max_genus_row["name"])
    expect_eq("global_max_genus_lb.genus_lb", ps["global_max_genus_lb"]["genus_lb"], max_genus_row["genus_lb"])
    expect_eq("global_max_genus_lb.deg", ps["global_max_genus_lb"]["deg"], max_genus_row["deg"])
    expect_eq("A5_meridian_gate.tested_2gen_hom_meridian_count", ps["A5_meridian_gate"]["tested_2gen_hom_meridian_count"], psl2_gate["tested_2gen_hom_meridian_count"])
    expect_eq("A5_meridian_gate.A5_obstructed_non_S3_count", ps["A5_meridian_gate"]["A5_obstructed_non_S3_count"], len(psl2_gate["obstructed_2gen_names"]))
    expect_eq("A5_meridian_gate.A5_obstructed_sample_first15", ps["A5_meridian_gate"]["A5_obstructed_sample_first15"], psl2_gate["obstructed_2gen_names"][:15])

    # Cross-check all 8 spotlight entries
    prod_spot_by_name = {s["name"]: s for s in prod_out["spotlight_8_manifolds"]}
    for sref in spotlight_ref:
        nm = sref["name"]
        sp_row = prod_spot_by_name[nm]
        for key in (
            "tetrahedra",
            "shape_set_amphichiral",
            "meridian_abel",
            "longitude_abel",
            "deg",
            "genus_lb",
            "monic",
            "delta_m1",
            "arf",
            "c2_casson",
            "fox_milnor_pass",
            "s1_roots",
        ):
            expect_eq(f"spotlight.{nm}.{key}", sp_row[key], sref[key])
        if abs(sp_row["volume"] - sref["volume_12dp"]) > 10 ** (-11):
            json_mismatches.append({
                "field": f"spotlight.{nm}.volume",
                "producer": sp_row["volume"],
                "referee": sref["volume_12dp"],
            })
        if abs(sp_row["min_im_shape"] - sref["min_im_shape"]) > 10 ** (-7):
            json_mismatches.append({
                "field": f"spotlight.{nm}.min_im_shape",
                "producer": sp_row["min_im_shape"],
                "referee": sref["min_im_shape"],
            })
        if abs(sp_row["mahler"] - sref["mahler_10dp"]) > 10 ** (-9):
            json_mismatches.append({
                "field": f"spotlight.{nm}.mahler",
                "producer": sp_row["mahler"],
                "referee": sref["mahler_10dp"],
            })

    # -----------------------------------------------------------------------
    # Final computed referee checks (zero hardcoded booleans!)
    # -----------------------------------------------------------------------
    checks = {
        "sec1_raw_h1_eq_Z_all_1199_exact_701": h1z_exact_match,
        "sec2_disjoint_ntt_crt_alt_col_and_3rd_prime_all_701": bool(
            fox_scalar_ok_count == 701
            and col_inv_ok_count == 701
            and p3_verify_ok_count == 701
            and delta1_unit_count == 701
            and alt_col_used_count > 0
        ),
        "sec2_fox_free_cyclic_branched_covers_n2_n3_all_701": bool(
            bc2_match_count == 701 and bc3_match_count == 701
        ),
        "sec2_palindromic_conway_arf_c2_all_701": bool(
            palindromic_count == 701 and arf_c2_exact_count == 701
        ),
        "sec2_exact_aggregate_4d_census_counts": bool(
            n_fm_pass == 12
            and n_fm_obstr == 689
            and fm_witness_verified_count == 12
            and n_arf0 == 397
            and n_arf1 == 304
            and n_s1_zero == 15
            and n_s1_pos == 686
            and n_monic == 682
            and n_non_monic == 19
            and deg0_names == ["m137"]
            and n_hom_mer == 69
            and max_genus_row["name"] == "s851"
            and max_genus_row["genus_lb"] == 40
            and max_genus_row["deg"] == 80
        ),
        "sec2_aberth_mahler_and_lehmer_pair_global_min": bool(
            max_aberth_vieta < 10 ** (-12)
            and max_aberth_res < 10 ** (-12)
            and tied_min_names == ["m016", "m119"]
            and round(float(lehmer_m016_50), 10) == (11762808183 / 10 ** 10)
            and lehmer_root_res < mp.mpf(10) ** (-45)
            and lehmer_pair_diff < mp.mpf(10) ** (-45)
            and runner_up_50 - lehmer_m016_50 > mp.mpf(1) / 50
            and m004_phi_sq_err < mp.mpf(10) ** (-45)
        ),
        "sec3_psl2_f5_matrix_meridian_gate_exact_s566_s592": bool(
            psl2_gate["psl2_f5_group_axioms_ok"]
            and psl2_gate["psl2_f5_conjugacy_class_sizes"] == [1, 12, 12, 15, 20]
            and psl2_gate["tested_2gen_hom_meridian_count"] == 63
            and psl2_gate["obstructed_2gen_names"] == ["s566", "s592"]
        ),
        "sec4_log_nr_gluing_50dps_clausen_volume_and_sister_equality": bool(
            max_gluing_log_res < mp.mpf(10) ** (-20)
            and max_gluing_mult_res < mp.mpf(10) ** (-20)
            and min_im_all_spotlight > 0
            and max_vol_method_diff < mp.mpf(10) ** (-40)
            and sister_vol_diff_50 < mp.mpf(10) ** (-20)
            and rows_by_name["m015"]["deg"] == 2
            and rows_by_name["m016"]["deg"] == 10
        ),
        "sec4_m032_unique_fm_slice_and_m004_unique_klein_j_amphichiral_in_7family": bool(
            fm_pass_in_7 == ["m032"] and amph_in_7 == ["m004"]
        ),
        "sec5_producer_and_self_ast_clean_control_rc1_and_json_exact": bool(
            prod_ast["clean"]
            and self_ast["clean"]
            and ctrl_audit["control_gate_ok"]
            and len(json_mismatches) == 0
            and bool(prod_out["all_pass"])
        ),
    }
    all_pass = bool(all(checks.values()))

    report = {
        "referee_target": str(PRODUCER_REL_PATH),
        "all_pass": all_pass,
        "verdict": "PASS" if all_pass else "FAIL",
        "checks": checks,
        "sec1_raw_homology_audit": {
            "total_census_manifolds": len(all_manifolds),
            "direct_h1_eq_Z_count": len(direct_h1z_names),
            "label_h1_eq_Z_count": len(label_h1z_names),
            "exact_set_match": h1z_exact_match,
        },
        "sec2_disjoint_4d_census": {
            "ntt_primes": [NTT_P1, NTT_P2, NTT_P3],
            "alt_column_k1_ne_k0_manifolds": alt_col_used_count,
            "col_minor_invariance_ok_count": col_inv_ok_count,
            "fox_scalar_identity_ok_count": fox_scalar_ok_count,
            "third_prime_verify_ok_count": p3_verify_ok_count,
            "delta1_unit_count": delta1_unit_count,
            "palindromic_count": palindromic_count,
            "arf_eq_conway_c2_count": arf_c2_exact_count,
            "branched_cover_n2_match_count": bc2_match_count,
            "branched_cover_n3_match_count": bc3_match_count,
            "fox_milnor_pass_count": n_fm_pass,
            "fox_milnor_obstructed_count": n_fm_obstr,
            "fox_milnor_witnesses_verified": fm_witness_verified_count,
            "fox_milnor_all_12_witnesses": fm_pass_witnesses,
            "arf_0_count": n_arf0,
            "arf_1_count": n_arf1,
            "s1_roots_zero_sturm_count": n_s1_zero,
            "s1_roots_positive_sturm_count": n_s1_pos,
            "monic_count": n_monic,
            "non_monic_count": n_non_monic,
            "deg0_names": deg0_names,
            "hom_meridian_count": n_hom_mer,
            "max_genus_manifold": {
                "name": max_genus_row["name"],
                "deg": max_genus_row["deg"],
                "genus_lb": max_genus_row["genus_lb"],
            },
            "aberth_max_vieta_err": float(max_aberth_vieta),
            "aberth_max_poly_res": float(max_aberth_res),
            "global_min_mahler_gt1": {
                "names": tied_min_names,
                "lehmer_50dps": mp.nstr(lehmer_m016_50, 35),
                "lehmer_10dp": round(float(lehmer_m016_50), 10),
                "lehmer_poly_root_res": float(lehmer_root_res),
                "lehmer_pair_diff": float(lehmer_pair_diff),
                "runner_up_name": runner_up_nm,
                "runner_up_25dps": mp.nstr(runner_up_50, 25),
            },
            "m004_mahler_vs_phi_sq_err": float(m004_phi_sq_err),
        },
        "sec3_psl2_f5_meridian_gate": psl2_gate,
        "sec4_spotlight_log_nr_clausen_klein_j": {
            "max_log_gluing_res": float(max_gluing_log_res),
            "max_mult_gluing_res": float(max_gluing_mult_res),
            "min_im_shape_across_8": float(min_im_all_spotlight),
            "max_clausen_vs_dilog_vol_diff": float(max_vol_method_diff),
            "m015_m016_volume_diff_50dps": float(sister_vol_diff_50),
            "family7_fm_pass": fm_pass_in_7,
            "family7_klein_j_amphichiral": amph_in_7,
            "spotlight_8_manifolds": spotlight_ref,
        },
        "sec5_code_control_and_json_audit": {
            "producer_ast": prod_ast,
            "referee_self_ast": self_ast,
            "producer_control": ctrl_audit,
            "producer_json_mismatch_count": len(json_mismatches),
            "producer_json_mismatches": json_mismatches,
        },
    }

    referee_out_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")

    print(f"VOICE6_REFEREE_VERDICT={'PASS' if all_pass else 'FAIL'}")
    for k, v in checks.items():
        print(f"  [{'PASS' if v else 'FAIL'}] {k}")
    print(
        f"H1=Z: {n_h1z}/1199 | alt_col={alt_col_used_count}/701 | col_inv={col_inv_ok_count}/701 "
        f"| p3_ok={p3_verify_ok_count}/701 | BC2={bc2_match_count}/701 BC3={bc3_match_count}/701"
    )
    print(
        f"4D CENSUS: FM={n_fm_pass}/{n_fm_obstr} (wit={fm_witness_verified_count}) | Arf={n_arf0}/{n_arf1} "
        f"| Sturm S1={n_s1_zero}/{n_s1_pos} | monic={n_monic} | deg0={deg0_names} | hom_mer={n_hom_mer}"
    )
    print(
        f"MAHLER: min={tied_min_names} M={mp.nstr(lehmer_m016_50, 20)} (res={float(lehmer_root_res):.2e}) "
        f"| runner_up={runner_up_nm} ({mp.nstr(runner_up_50, 12)}) | Aberth vieta={max_aberth_vieta:.2e}"
    )
    print(
        f"PSL(2,F_5): 2gen={psl2_gate['tested_2gen_hom_meridian_count']} obstructed={psl2_gate['obstructed_2gen_names']} "
        f"| 3gen_bonus={psl2_gate['obstructed_3gen_names_bonus']}"
    )
    print(
        f"GLUING 50dps: max_log_res={float(max_gluing_log_res):.2e} max_mult_res={float(max_gluing_mult_res):.2e} "
        f"clausen_vs_dilog={float(max_vol_method_diff):.2e} |Vol(m015)-Vol(m016)|={float(sister_vol_diff_50):.2e}"
    )
    print(
        f"7-FAMILY: FM_pass={fm_pass_in_7} KleinJ_amph={amph_in_7} | "
        f"AST(prod={prod_ast['clean']}, self={self_ast['clean']}) | CTRL(rc={ctrl_audit['returncode']}, stderr={ctrl_audit['stderr_bytes']}B) | JSON_mismatches={len(json_mismatches)}"
    )

    if not all_pass:
        sys.exit(1)


if __name__ == "__main__":
    main()
