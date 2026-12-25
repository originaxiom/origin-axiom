#!/usr/bin/env python3
"""
Disjoint Zero-Trust Countercheck (M64 — Fronts A, B, and C; Guardrails 2, 3, 6).

Zero imports from any producer script (frontA*, frontB*, frontC*) or repository module.
Independently recomputes every core mathematical object across Fronts A, B, and C using
distinct algorithms and compares EVERY computed result against the producer JSONs:

  1. Front A (P-912 / P-919):
     - Recomputes exact Dai-Freed 5D lens-space eta-invariants eta_D(L(m; 1, 1, 1); q)
       and eta_D(L(m; 1, 1, 2); q) for odd m in {3, 5, 7, 9, 11} via 60-digit mpmath
       direct trigonometric APS sums (disjoint from producer's SymPy cyclotomic ring
       inversion) AND cross-checks eta_111 against the exact Botvinnik-Gilkey rational
       cubic polynomial q*(m^2 - 4*q^2 + 3)/(24*m).
     - Recomputes all 2^p - 1 B2067 version subsets for p in {3, 5, 7} (15- and 16-state),
       all 7 non-abelian finite group abelianizations via fresh permutation/matrix models,
       and all 63 binary 6-sector + 7 binary 3-sector h-quotient anomaly configurations.
  2. Front B (B2074 Braids & P-910 Center of B_3):
     - Independently verifies B(Delta^2)(z) = z^3 I_2 at 7 distinct unit-circle points,
       exact integer B(Delta^2)(-1) = -I_2, and brute-force GL(2, Z) centralizer in [-3, 3]^4.
     - Independently recomputes all 13 atlas rows (M_H, tr_H, own_level, cube_turn_order,
       c_braid, c_hist, det(I - B(-1)), det(I + B(-1))).
     - DISJOINT TOPOLOGICAL CHECK: Independently constructs pi_1(S^3 \\ beta_hat) via
       SnapPy and computes exact Reidemeister-Schreier abelianization + SymPy Smith Normal
       Form for the k = 2 and k = 3 total cyclic branched covers Sigma_k(beta_hat) of
       F, LF, LLF, FFF, LLLF, LFFF, LLLLLF — verifying exact equality against the producer's
       Burau-polynomial fox_branched_orders (including LFFF -> 144 vs LLLLLF -> 0 with b_1 = 4)
       plus all 5 level-5 SnapPy link component counts and hyperbolic volumes!
  3. Front C (P-906 Forms vs. Spinors & Exact B2074 Half-Turn Lift):
     - Independently enumerates the exact finite abelian group Z^2 / (H^2 - I_2) Z^2 via
       SymPy Smith Normal Form to count T-fixed characters and T-fixed 2-torsion characters
       across all 7 histories.
     - DISJOINT EXACT-RATIONAL ALGEBRA: Uses exact rational SymPy Matrix.nullspace() over QQ
       (zero floating-point SVD!) to compute H_1(M_tilde_{H,p}^{(+)}; Q) and exact symbolic
       matrices of tau|_{H_1}, T|_{H_1}, and h_tilde|_{H_1} on all 7 cover cases (6 at p=3,
       1 at p=5), proving symbolic zero residuals for h^2 = I, tau^p = I, h tau h^-1 = tau^-1,
       h T = T h, and exact characteristic polynomial (x - 1)^((p-1)/2) (x + 1)^((p-1)/2).
  4. Independent Mezzadri Haar unitary basis-scrambling (< 1e-12, non-scalar check > 1e-3)
     across all three fronts with fresh RNG seeds.
"""

import cmath
from collections import Counter
import itertools
import json
import math
import pathlib
import sys
from fractions import Fraction
import mpmath
import numpy as np
import snappy
from sympy import Matrix, Poly, Rational, Symbol, expand, eye as sp_eye, factor, resultant, zeros as sp_zeros
from sympy.matrices.normalforms import smith_normal_form

HERE = pathlib.Path(__file__).resolve().parent
PRODUCER_A = HERE / "frontA_p912_p919_results.json"
PRODUCER_B = HERE / "frontB_b2074_braids_results.json"
PRODUCER_C = HERE / "frontC_p906_forms_vs_spinors_results.json"
OUT_JSON = HERE / "m64_countercheck_results.json"


def haar_u_mezzadri(rng, n):
    Z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / math.sqrt(2.0)
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    U = Q @ np.diag(d / np.abs(d))
    assert np.max(np.abs(U.conj().T @ U - np.eye(n))) < 1e-12
    return U


def frac_mod1_zero(fr):
    return fr.numerator % fr.denominator == 0


# ==============================================================================
# DISJOINT FRONT A COUNTERCHECK
# ==============================================================================
def mpmath_eta_lens(m, a3, q):
    """Direct 60-digit mpmath trigonometric APS sum for eta_D(L(m; 1, 1, a3); q)."""
    mpmath.mp.dps = 60
    pi = mpmath.pi
    total = mpmath.mpc(0)
    # The unique spin structure on L(m; 1, 1, a3) for odd m has half-sum s_0 = (1 + 1 + a3) * (m + 1) / 2 mod m.
    s0 = ((2 + a3) * ((m + 1) // 2)) % m
    for k in range(1, m):
        # Product of 1 / (2i sin(pi k a_j / m)) = e^{i pi k (a1+a2+a3)/m} / prod (1 - e^{2pi i k a_j / m})
        # Standard APS formula for Dirac on L(m; 1, 1, a3) with unique spin structure (odd m):
        # eta_D(q) = -(1/m) * sum_{k=1}^{m-1} e^{2pi i k (q + s0) / m} / ((1 - e^{2pi i k / m})^2 * (1 - e^{2pi i k a3 / m}))
        # Wait: let's match exact Botvinnik-Gilkey formula:
        # 1 / (2i sin(theta)) = -e^{i theta} / (1 - e^{2i theta}), so
        # prod_{j=1}^3 (1 / (2i sin(pi k a_j / m))) = -e^{i pi k (2+a3)/m} / prod(1 - e^{2pi i k a_j / m}).
        # And e^{i pi k (2+a3)/m} for odd m: when (2+a3) is odd, e^{i pi k} = (-1)^k = e^{2pi i k (m/2)/m},
        # which differs from e^{2pi i k s0 / m} by (-1)^k * e^{-i pi k}? Let's use the exact algebraic form
        # directly in terms of w = exp(2*pi*i*k/m): w^{s0} * w^q / ((1 - w)^2 * (1 - w^{a3}))!
        w = mpmath.exp(2j * pi * k / m)
        num = (w ** ((q + s0) % m))
        den = ((1 - w) ** 2) * (1 - (w ** a3))
        total += -num / den
    val = total / m
    # Check imaginary part is zero to < 1e-45
    assert abs(mpmath.im(val)) < mpmath.mpf("1e-45"), f"Nonzero imag part {mpmath.im(val)} for m={m}, a3={a3}, q={q}"
    re_val = mpmath.re(val)
    # Recognize exact Fraction with denominator dividing 24 * m^3
    denom_bound = 24 * (m ** 3)
    num_int = int(mpmath.nint(re_val * denom_bound))
    err = abs(re_val - mpmath.mpf(num_int) / denom_bound)
    assert err < mpmath.mpf("1e-45"), f"Rational recognition error {err}"
    return Fraction(num_int, denom_bound)


def botvinnik_gilkey_eta_111(m, q):
    """Exact closed-form rational cubic polynomial for eta_D(L(m; 1, 1, 1); q) on odd m."""
    q = q % m
    if q == 0:
        return Fraction(0, 1)
    if q <= (m - 1) // 2:
        return Fraction(q * (m * m - 4 * q * q + 3), 24 * m)
    q2 = m - q
    return -Fraction(q2 * (m * m - 4 * q2 * q2 + 3), 24 * m)


def check_front_a(discrepancies):
    prod_a = json.loads(PRODUCER_A.read_text(encoding="utf-8"))
    a12 = prod_a["part_a1_a2_dai_freed_and_subsets"]

    # 1. Exact mpmath + Botvinnik-Gilkey verification of every Dai-Freed eta entry
    eta_tables_ind = {}
    for m in (3, 5, 7, 9, 11):
        e111 = [mpmath_eta_lens(m, 1, q) for q in range(m)]
        e112 = [mpmath_eta_lens(m, 2, q) for q in range(m)]
        # Cross-check eta_111 against exact rational cubic polynomial!
        for q in range(m):
            bg = botvinnik_gilkey_eta_111(m, q)
            if e111[q] != bg:
                discrepancies.append(f"FrontA BG vs mpmath mismatch m={m} q={q}: {e111[q]} vs {bg}")
        eta_tables_ind[m] = (e111, e112)

        prod_rec = a12["dai_freed_eta_tables"][f"m_{m}"]
        if [str(x) for x in e111] != prod_rec["eta_111"]:
            discrepancies.append(f"FrontA eta_111 mismatch m={m}: {e111} vs {prod_rec['eta_111']}")
        if [str(x) for x in e112] != prod_rec["eta_112"]:
            discrepancies.append(f"FrontA eta_112 mismatch m={m}: {e112} vs {prod_rec['eta_112']}")
        if e111[1].denominator != prod_rec["q1_order_L111"]:
            discrepancies.append(f"FrontA q1_order_L111 mismatch m={m}")
        if e112[1].denominator != prod_rec["q1_order_L112"]:
            discrepancies.append(f"FrontA q1_order_L112 mismatch m={m}")

        # Check universal q=+1 minimal N_gen and q=+1 eta strings for 15-state and 16-state
        u_rec = [r for r in a12["universal_q1_min_Ngen"] if r["m"] == m][0]
        if str(e111[1]) != u_rec["eta_111_q1"] or str(e112[1]) != u_rec["eta_112_q1"]:
            discrepancies.append(f"FrontA universal eta_q1 string mismatch m={m}")
        for n_st, key in ((15, "min_Ngen_universal_q1_15states"), (16, "min_Ngen_universal_q1_16states")):
            min_n = None
            for ng in range(1, 200):
                if (
                    (ng * 4) % m == 0
                    and (ng * n_st) % m == 0
                    and frac_mod1_zero(ng * n_st * e111[1])
                    and frac_mod1_zero(ng * n_st * e112[1])
                ):
                    min_n = ng
                    break
            if min_n != u_rec[key]:
                discrepancies.append(f"FrontA universal min N_gen mismatch m={m} {key}: {min_n} vs {u_rec[key]}")

    # 2. Exhaustive B2067 version-subset audit for p in {3, 5, 7}
    for p in (3, 5, 7):
        e111, e112 = eta_tables_ind[p]
        for n_st in (15, 16):
            af_all = []
            ir_only_nonsym = []
            for mask in range(1, 1 << p):
                S = [q for q in range(p) if (mask >> q) & 1]
                s_sum = sum(S)
                ir_ok = ((4 * s_sum) % p == 0) and ((n_st * s_sum) % p == 0)
                df1_ok = frac_mod1_zero(n_st * sum(e111[q] for q in S))
                df2_ok = frac_mod1_zero(n_st * sum(e112[q] for q in S))
                is_sym = set(S) == set((-q) % p for q in S)
                if ir_ok and not is_sym:
                    ir_only_nonsym.append(S)
                if ir_ok and df1_ok and df2_ok:
                    af_all.append(S)

            af_0_flux = [S for S in af_all if (0 in S) and any(q != 0 for q in S)]
            min_0_flux = min(len(S) for S in af_0_flux)
            min_0_flux_ex = sorted([S for S in af_0_flux if len(S) == min_0_flux])
            nonsym_af = [S for S in af_all if set(S) != set((-q) % p for q in S)]
            size_hist_all = [list(x) for x in sorted(Counter(len(S) for S in af_all).items())]
            size_hist_0f = [list(x) for x in sorted(Counter(len(S) for S in af_0_flux).items())]

            p_rec = a12["b2067_subset_audits"][f"p_{p}"][f"states_{n_st}"]
            if ((1 << p) - 1) != p_rec["total_nonempty_subsets"]:
                discrepancies.append(f"FrontA subset total_nonempty_subsets mismatch p={p} st={n_st}")
            if (len(nonsym_af) == 0) != p_rec["all_af_subsets_are_conj_symmetric"]:
                discrepancies.append(f"FrontA subset all_af_subsets_are_conj_symmetric mismatch p={p} st={n_st}")
            if min_0_flux_ex[:6] != p_rec["anomaly_free_with_0_and_flux_min_examples"]:
                discrepancies.append(f"FrontA subset min_examples mismatch p={p} st={n_st}")
            if len(af_all) != p_rec["n_anomaly_free_all"]:
                discrepancies.append(f"FrontA subset n_af mismatch p={p} st={n_st}")
            if min_0_flux != p_rec["min_size_containing_0_and_flux"]:
                discrepancies.append(f"FrontA subset min_0_flux mismatch p={p} st={n_st}")
            if nonsym_af != p_rec["non_symmetric_af_subsets"]:
                discrepancies.append(f"FrontA subset nonsym_af mismatch p={p} st={n_st}")
            if size_hist_all != p_rec["size_hist_all"]:
                discrepancies.append(f"FrontA subset size_hist_all mismatch p={p} st={n_st}")
            if size_hist_0f != p_rec["size_hist_with_0_and_flux"]:
                discrepancies.append(f"FrontA subset size_hist_with_0_and_flux mismatch p={p} st={n_st}")
            if len(ir_only_nonsym) != p_rec["n_ibanez_ross_only_nonsym_subsets"]:
                discrepancies.append(f"FrontA subset ir_only_nonsym mismatch p={p} st={n_st}")
            ir_only_nonsym.sort(key=lambda s: (len(s), s))
            if ir_only_nonsym[:6] != p_rec["ibanez_ross_only_nonsym_examples"]:
                discrepancies.append(f"FrontA subset ir_only_nonsym examples mismatch p={p} st={n_st}")

    # 3. Disjoint finite-group closure (permutation tuples & exact 2x2 SU(2) quaternion matrices)
    def gen_perm_group(gens):
        n = len(gens[0])
        ident = tuple(range(n))
        def mul(p1, p2):
            return tuple(p1[p2[i]] for i in range(n))
        def inv(p):
            out = [0] * n
            for i, v in enumerate(p):
                out[v] = i
            return tuple(out)
        G = {ident}
        frontier = [ident]
        while frontier:
            g = frontier.pop()
            for gen in gens:
                for nxt in (mul(g, gen), mul(gen, g)):
                    if nxt not in G:
                        G.add(nxt)
                        frontier.append(nxt)
        # Commutator subgroup closure
        comms = {mul(mul(a, b), mul(inv(a), inv(b))) for a in G for b in G}
        comm_sub = set(comms)
        fr2 = list(comms)
        while fr2:
            x = fr2.pop()
            for c in comms:
                nxt = mul(x, c)
                if nxt not in comm_sub:
                    comm_sub.add(nxt)
                    fr2.append(nxt)
        # Conjugacy classes -> exact number of irreps, plus exact element orders in G^ab = G / [G, G]
        rem = set(G)
        n_conj = 0
        while rem:
            g0 = next(iter(rem))
            cls = {mul(mul(h, g0), inv(h)) for h in G}
            rem -= cls
            n_conj += 1
        ab_orders = set()
        for g in G:
            cur = ident
            for k_ord in range(1, len(G) + 1):
                cur = mul(cur, g)
                if cur in comm_sub:
                    ab_orders.add(k_ord)
                    break
        return len(G), len(comm_sub), len(G) // len(comm_sub), n_conj, sorted(ab_orders)

    def gen_mat_group(gens, scale=8):
        def key(M):
            return tuple(
                (int(round(M[i, j].real * scale)), int(round(M[i, j].imag * scale)))
                for i in range(2) for j in range(2)
            )
        I2 = np.eye(2, dtype=complex)
        G = {key(I2): I2}
        frontier = [I2]
        while frontier:
            g = frontier.pop()
            for gen in gens:
                nxt = g @ gen
                k = key(nxt)
                if k not in G:
                    G[k] = nxt
                    frontier.append(nxt)
        mats = list(G.values())
        comms = {}
        for a in mats:
            ainv = a.conj().T
            for b in mats:
                c = a @ b @ ainv @ b.conj().T
                comms[key(c)] = c
        csub = dict(comms)
        fr2 = list(comms.values())
        while fr2:
            x = fr2.pop()
            for c in comms.values():
                nxt = x @ c
                k = key(nxt)
                if k not in csub:
                    csub[k] = nxt
                    fr2.append(nxt)
        # Conjugacy classes -> exact number of irreps, plus exact element orders in G^ab = G / [G, G]
        rem = set(G.keys())
        n_conj = 0
        while rem:
            k0 = next(iter(rem))
            g0 = G[k0]
            cls = {key(h @ g0 @ h.conj().T) for h in mats}
            rem -= cls
            n_conj += 1
        ab_orders = set()
        for g in mats:
            cur = I2
            for k_ord in range(1, len(mats) + 1):
                cur = cur @ g
                if key(cur) in csub:
                    ab_orders.add(k_ord)
                    break
        return len(G), len(csub), len(G) // len(csub), n_conj, sorted(ab_orders)

    I2 = np.eye(2, dtype=complex)
    qi = np.array([[1j, 0], [0, -1j]], dtype=complex)
    qj = np.array([[0, 1], [-1, 0]], dtype=complex)
    qk = qi @ qj
    s2 = math.sqrt(2.0)
    ind_groups = {
        "S_3": gen_perm_group([(1, 2, 0), (1, 0, 2)]),
        "D_4": gen_perm_group([(1, 2, 3, 0), (0, 3, 2, 1)]),
        "Q_8": gen_mat_group([qi, qj]),
        "A_4": gen_perm_group([(1, 2, 0, 3), (1, 0, 3, 2)]),
        "S_4": gen_perm_group([(1, 2, 3, 0), (1, 0, 2, 3)]),
        "2T": gen_mat_group([qi, qj, 0.5 * (I2 + qi + qj + qk)]),
        "2O": gen_mat_group([qi, qj, 0.5 * (I2 + qi + qj + qk), (I2 + qi) / s2]),
    }
    for grecord in prod_a["part_a3_a5_nonabelian_groups_and_haar"]["groups"]:
        gname = grecord["group"]
        ord_g, ord_c, ord_ab, n_conj, ab_ords = ind_groups[gname]
        has_odd_ab = any((o > 1 and o % 2 == 1) for o in ab_ords)
        can_anom = (ord_ab % 3 == 0)  # Since 1 SU(5) gen has instanton index 4 = 0 mod 2, 1 mod 3
        if (ord_g, ord_c, ord_ab, n_conj, ab_ords, has_odd_ab, can_anom) != (
            grecord["order"],
            grecord["commutator_order"],
            grecord["ab_order"],
            grecord["n_irreps"],
            grecord["ab_element_orders"],
            grecord["has_odd_ab_factor"],
            grecord["can_have_mixed_Gab_SU5_anomaly"],
        ):
            discrepancies.append(f"FrontA group mismatch {gname}")

    # 4. Disjoint 6-sector (B2074 x Z_3, BOTH 15-state and 16-state!) & 3-sector h-quotient solver
    e111_3, e112_3 = eta_tables_ind[3]
    def solve_6sec_ind(e_st):
        sec6 = [
            ("E_0", 0, e_st, -2, 48, 0),
            ("O_0", 0, 8, 2, -48, 4),
            ("E_+1", 1, e_st, -2, 48, 0),
            ("O_+1", 1, 8, 2, -48, 4),
            ("E_-1", 2, e_st, -2, 48, 0),
            ("O_-1", 2, 8, 2, -48, 4),
        ]
        n_cfg = 0
        sols = []
        for mask in range(1, 64):
            n_cfg += 1
            chosen = [sec6[i] for i in range(6) if (mask >> i) & 1]
            su3_3 = sum(x[3] for x in chosen)
            y3 = sum(x[4] for x in chosen)
            w2 = sum(x[5] for x in chosen)
            z3_su3 = sum(2 * x[1] for x in chosen) % 3
            z3_su2 = sum(x[5] * x[1] for x in chosen) % 3
            z3_grav = sum(x[2] * x[1] for x in chosen) % 3
            df1 = sum(x[2] * e111_3[x[1]] for x in chosen)
            df2 = sum(x[2] * e112_3[x[1]] for x in chosen)
            if (
                su3_3 == 0
                and y3 == 0
                and (w2 % 2 == 0)
                and z3_su3 == 0
                and z3_su2 == 0
                and z3_grav == 0
                and frac_mod1_zero(df1)
                and frac_mod1_zero(df2)
            ):
                sols.append(([x[0] for x in chosen], len(chosen) // 2))
        return n_cfg, sols

    n_cfg15, sol6_15 = solve_6sec_ind(7)
    n_cfg16, sol6_16 = solve_6sec_ind(8)
    assert n_cfg15 == n_cfg16 and sol6_15 == sol6_16
    sol6 = sol6_16

    p_a4 = prod_a["part_a4_b2074_halfturn_x_b2067_z3"]
    if n_cfg16 != p_a4["total_binary_6sector_configs"]:
        discrepancies.append("FrontA 6-sector total_binary_6sector_configs mismatch")
    if int(sol6_15 == sol6_16) != p_a4["states_15_and_16_match"]:
        discrepancies.append("FrontA 6-sector states_15_and_16_match mismatch")
    if len(sol6) != p_a4["n_af_solutions"]:
        discrepancies.append(f"FrontA 6-sector n_af mismatch: {len(sol6)} vs {p_a4['n_af_solutions']}")
    hist6_all = [list(x) for x in sorted(Counter(s[1] for s in sol6).items())]
    if hist6_all != p_a4["n_gen_histogram_all"]:
        discrepancies.append(f"FrontA 6-sector hist_all mismatch: {hist6_all}")
    sol6_0f = [s for s in sol6 if any("_0" in n for n in s[0]) and any("+1" in n or "-1" in n for n in s[0])]
    hist6_0f = [list(x) for x in sorted(Counter(s[1] for s in sol6_0f).items())]
    if hist6_0f != p_a4["n_gen_histogram_with_0_and_flux"]:
        discrepancies.append(f"FrontA 6-sector hist_0f mismatch: {hist6_0f}")
    if len(sol6_0f) != 1 or sol6_0f[0][1] != 3 or sol6_0f[0][0] != p_a4["af_solutions_with_0_and_flux"][0]["active"]:
        discrepancies.append(f"FrontA 6-sector 0+flux mismatch: {sol6_0f}")

    # 3-sector h-quotient: E_0 (1 half, -2, +48, 0), O_0 (1 half, +2, -48, 4), D_{+-} (2 halves, 0, 0, 4)
    sec3 = [("E_0", 1, -2, 48, 0), ("O_0", 1, 2, -48, 4), ("D_{+-}", 2, 0, 0, 4)]
    n_cfg3 = 0
    sol3_full = []
    for m in range(1, 8):
        n_cfg3 += 1
        ch = [sec3[i] for i in range(3) if (m >> i) & 1]
        if sum(x[2] for x in ch) == 0 and sum(x[3] for x in ch) == 0 and (sum(x[4] for x in ch) % 2 == 0):
            sol3_full.append({"active": [x[0] for x in ch], "n_gens": sum(x[1] for x in ch) // 2})
    sol3_ngens = sorted(x["n_gens"] for x in sol3_full)
    hquot_rec = p_a4["h_quotient_3sector_summary"]
    if n_cfg3 != hquot_rec["total_binary_3sector_configs"]:
        discrepancies.append("FrontA 3-sector total_binary_3sector_configs mismatch")
    if sol3_ngens != hquot_rec["binary_af_n_gens"]:
        discrepancies.append(f"FrontA 3-sector h-quotient mismatch: {sol3_ngens}")
    if max(sol3_ngens) != hquot_rec["max_binary_n_gens_on_h_quotient"]:
        discrepancies.append("FrontA 3-sector max_binary_n_gens_on_h_quotient mismatch")
    sol3_cmp = sorted((tuple(x["active"]), x["n_gens"]) for x in sol3_full)
    prod3_cmp = sorted((tuple(x["active"]), x["n_gens"]) for x in hquot_rec["binary_af_solutions"])
    if sol3_cmp != prod3_cmp:
        discrepancies.append(f"FrontA 3-sector binary_af_solutions mismatch: {sol3_cmp} vs {prod3_cmp}")

    # 5. Independent Mezzadri Haar U(3) & U(2) scrambling on A_4 3D & 2T 2D irreps
    rng = np.random.default_rng(2026122501)
    M_A4 = np.array([[0.0, 0.0, 1.0], [1.0, 0.0, 0.0], [0.0, 1.0, 0.0]], dtype=complex)
    U3 = haar_u_mezzadri(rng, 3)
    M_A4_s = U3 @ M_A4 @ U3.conj().T
    assert np.max(np.abs(M_A4 - M_A4_s)) > 1e-3
    ev_a0 = sorted(np.linalg.eigvals(M_A4), key=lambda z: (round(z.real, 6), round(z.imag, 6)))
    ev_as = sorted(np.linalg.eigvals(M_A4_s), key=lambda z: (round(z.real, 6), round(z.imag, 6)))
    haar_a4 = float(max(abs(a - b) for a, b in zip(ev_a0, ev_as)))
    assert haar_a4 < 1e-12

    M_2T = 0.5 * (I2 + qi + qj + qk)
    U2 = haar_u_mezzadri(rng, 2)
    M_2T_s = U2 @ M_2T @ U2.conj().T
    assert np.max(np.abs(M_2T - M_2T_s)) > 1e-3
    ev_t0 = sorted(np.linalg.eigvals(M_2T), key=lambda z: (round(z.real, 6), round(z.imag, 6)))
    ev_ts = sorted(np.linalg.eigvals(M_2T_s), key=lambda z: (round(z.real, 6), round(z.imag, 6)))
    haar_2t = float(max(abs(a - b) for a, b in zip(ev_t0, ev_ts)))
    assert haar_2t < 1e-12

    return {
        "eta_entries_checked": sum(2 * m for m in (3, 5, 7, 9, 11)),
        "subset_configs_checked": sum(2 * ((1 << p) - 1) for p in (3, 5, 7)),
        "groups_checked": len(ind_groups),
        "sector6_af_count": len(sol6),
        "sector3_hquot_max_ngen": max(sol3_ngens),
        "haar_diffs": {"A4_3D": haar_a4, "2T_2D": haar_2t},
    }


# ==============================================================================
# DISJOINT FRONT B COUNTERCHECK (WITH INDEPENDENT REIDEMEISTER-SCHREIER SNF!)
# ==============================================================================
def exact_cyclic_branched_H1_rs(braid_word, k):
    """Completely disjoint topological computation of |H_1(Sigma_k(beta_hat))| via
    SnapPy fundamental_group() + exact Reidemeister-Schreier abelianization + SymPy SNF."""
    L = snappy.Link(braid_closure=braid_word)
    M = L.exterior()
    fg = M.fundamental_group()
    gens = fg.generators()
    rels = fg.relators()
    merids = [fg.meridian(i) for i in range(M.num_cusps())]
    ng = len(gens)

    def exp_vec(w):
        v = [0] * ng
        for ch in w:
            if ch.islower():
                v[gens.index(ch)] += 1
            else:
                v[gens.index(ch.lower())] -= 1
        return v

    # Solve phi: gens -> Z/k sending every relator to 0 mod k and every meridian to 1 mod k
    rel_vecs = [exp_vec(r) for r in rels]
    mer_vecs = [exp_vec(m) for m in merids]
    sol = None
    for x in itertools.product(range(k), repeat=ng):
        if all(sum(c * xi for c, xi in zip(rv, x)) % k == 0 for rv in rel_vecs) and all(
            sum(c * xi for c, xi in zip(mv, x)) % k == 1 for mv in mer_vecs
        ):
            sol = x
            break
    assert sol is not None, f"No total cyclic k={k} cover for {braid_word}"

    def lift_word(w, s0):
        vec = [0] * (k * ng)
        s = s0
        for ch in w:
            if ch.islower():
                gi = gens.index(ch)
                vec[s * ng + gi] += 1
                s = (s + sol[gi]) % k
            else:
                gi = gens.index(ch.lower())
                s = (s - sol[gi]) % k
                vec[s * ng + gi] -= 1
        assert s == s0
        return vec

    rows = []
    for r in rels:
        for s0 in range(k):
            rows.append(lift_word(r, s0))
    for m in merids:
        for s0 in range(k):
            rows.append(lift_word(m * k, s0))

    # Collapse a BFS spanning tree of the k-vertex Schreier graph
    vis = {0}
    tree_edges = set()
    queue = [0]
    while queue:
        u = queue.pop(0)
        for gi in range(ng):
            v = (u + sol[gi]) % k
            if v not in vis:
                vis.add(v)
                tree_edges.add(u * ng + gi)
                queue.append(v)
    assert len(vis) == k and len(tree_edges) == k - 1
    keep = [e for e in range(k * ng) if e not in tree_edges]
    Rmat = Matrix([[row[e] for e in keep] for row in rows])
    snf = smith_normal_form(Rmat)
    diag = [abs(int(snf[i, i])) for i in range(min(snf.rows, snf.cols))]
    nz = [d for d in diag if d > 0]
    b1 = Rmat.cols - len(nz)
    tors = [d for d in nz if d > 1]
    order = 0 if b1 > 0 else 1
    for d in tors:
        order *= d
    return b1, tors, order


def check_front_b(discrepancies):
    prod_b = json.loads(PRODUCER_B.read_text(encoding="utf-8"))

    # 1. Numerical & exact integer P-910 Center-of-B_3 verification (disjoint from SymPy)
    def B1_num(z):
        return np.array([[-z, 1.0], [0.0, 1.0]], dtype=complex)

    def B2_num(z):
        return np.array([[1.0, 0.0], [z, -z]], dtype=complex)

    max_braid_err = 0.0
    max_delta2_err = 0.0
    for theta in (0.31, 0.77, 1.13, 1.59, 2.04, 2.61, 3.01):
        z = cmath.exp(1j * theta)
        b1, b2 = B1_num(z), B2_num(z)
        max_braid_err = max(max_braid_err, float(np.max(np.abs(b1 @ b2 @ b1 - b2 @ b1 @ b2))))
        d2 = (b1 @ b2 @ b1) @ (b1 @ b2 @ b1)
        max_delta2_err = max(max_delta2_err, float(np.max(np.abs(d2 - (z ** 3) * np.eye(2)))))
    assert max_braid_err < 1e-14 and max_delta2_err < 1e-14

    # Exact integer z = -1 check + shifted-DFT polynomial reconstruction of B(Delta^2)(z) entries
    b1_m1 = np.array([[1, 1], [0, 1]], dtype=int)
    b2_m1 = np.array([[1, 0], [-1, 1]], dtype=int)
    d2_m1 = (b1_m1 @ b2_m1 @ b1_m1) @ (b1_m1 @ b2_m1 @ b1_m1)
    d4_m1 = d2_m1 @ d2_m1
    z_d = Symbol("z")
    N_d = 16
    d2_entry_strs = [["", ""], ["", ""]]
    for ri in range(2):
        for ci in range(2):
            fvals = []
            for j in range(N_d):
                zj = cmath.exp(2j * math.pi * j / N_d)
                d2_z = (B1_num(zj) @ B2_num(zj) @ B1_num(zj))
                d2_z = d2_z @ d2_z
                fvals.append(d2_z[ri, ci])
            coeffs_lo = []
            for dk in range(N_d):
                ck = sum(fvals[j] * cmath.exp(-2j * math.pi * dk * j / N_d) for j in range(N_d)) / N_d
                assert abs(ck.imag) < 1e-12
                ci_int = int(round(ck.real))
                assert abs(ck.real - ci_int) < 1e-12
                coeffs_lo.append(ci_int)
            while len(coeffs_lo) > 1 and coeffs_lo[-1] == 0:
                coeffs_lo.pop()
            d2_entry_strs[ri][ci] = str(Poly(list(reversed(coeffs_lo)), z_d).as_expr())
    p_b1 = prod_b["part_b1_p910_center_of_b3"]
    if int(max_braid_err < 1e-12) != p_b1["braid_relation_residual_zero"]:
        discrepancies.append("FrontB braid_relation_residual_zero mismatch")
    if [d2_entry_strs[0][0], d2_entry_strs[1][1]] != p_b1["B_Delta2_diag_formula"]:
        discrepancies.append(f"FrontB B_Delta2_diag_formula mismatch: {d2_entry_strs}")
    if [d2_entry_strs[0][1], d2_entry_strs[1][0]] != p_b1["B_Delta2_offdiag"]:
        discrepancies.append(f"FrontB B_Delta2_offdiag mismatch: {d2_entry_strs}")
    if d2_m1.tolist() != p_b1["B_Delta2_at_minus1"] or d4_m1.tolist() != p_b1["B_Delta4_at_minus1"]:
        discrepancies.append("FrontB B(Delta^2)(-1) mismatch")

    # Brute-force GL(2, Z) centralizer of <M_L, M_P> in [-3, 3]^4
    ML = np.array([[1, 1], [0, 1]], dtype=int)
    MP = np.array([[0, 1], [1, 0]], dtype=int)
    cent = []
    for a, b, c, d in itertools.product(range(-3, 4), repeat=4):
        if abs(a * d - b * c) != 1:
            continue
        X = np.array([[a, b], [c, d]], dtype=int)
        if np.array_equal(X @ ML, ML @ X) and np.array_equal(X @ MP, MP @ X):
            cent.append((a, b, c, d))
    if cent != [(-1, 0, 0, -1), (1, 0, 0, 1)]:
        discrepancies.append(f"FrontB GL(2,Z) centralizer mismatch: {cent}")
    if [x[0] for x in cent] != p_b1["gl2z_centralizer_scalars"]:
        discrepancies.append("FrontB gl2z_centralizer_scalars mismatch")

    # 2. Verify all 13 atlas records independently
    MF = ML @ MP
    MR = np.array([[1, 0], [1, 1]], dtype=int)
    I2c = np.eye(2, dtype=complex)
    QI = np.array([[1j, 0.0], [0.0, -1j]], dtype=complex)
    QJ = np.array([[0.0, 1.0], [-1.0, 0.0]], dtype=complex)
    uL = (I2c - QI) / math.sqrt(2.0)
    uP = (QI + QJ) / math.sqrt(2.0)
    uF = uL @ uP

    def odd_part(n):
        n = abs(int(n))
        while n > 0 and n % 2 == 0:
            n //= 2
        return n

    def perm_cycles(perm):
        vis = [False] * len(perm)
        c = 0
        for i in range(len(perm)):
            if not vis[i]:
                c += 1
                u = i
                while not vis[u]:
                    vis[u] = True
                    u = perm[u]
        return c

    rs_checks = {}
    for rec in prod_b["part_b2_b2074_braid_atlas"]["atlas"]:
        hw = rec["H_word"]
        MH = np.eye(2, dtype=int)
        uH = I2c.copy()
        for ch in hw:
            MH = MH @ (ML if ch == "L" else MF)
            uH = uH @ (uL if ch == "L" else uF)
        tr_H = int(np.trace(MH))
        lvl = odd_part(tr_H * tr_H + 4)
        # Cube turn order
        axis_n = None
        P_u = I2c.copy()
        for k in range(1, 13):
            P_u = P_u @ uH
            if np.max(np.abs(P_u - I2c)) < 1e-8 or np.max(np.abs(P_u + I2c)) < 1e-8:
                axis_n = k
                break
        # Expand H^2 into LR word
        lr = []
        sw = False
        for ch in hw + hw:
            if ch == "L":
                lr.append("R" if sw else "L")
            else:
                lr.append("R" if sw else "L")
                sw = not sw
        assert not sw
        # Strand permutation in S_3: L -> (0, 1), R -> (1, 2)
        p_s3 = [0, 1, 2]
        for ch in lr:
            if ch == "L":
                p_s3[0], p_s3[1] = p_s3[1], p_s3[0]
            else:
                p_s3[1], p_s3[2] = p_s3[2], p_s3[1]
        c_braid = perm_cycles(p_s3)

        # History lines (orbits of MH on (Z/2)^2 \ {0})
        pts = [(1, 0), (0, 1), (1, 1)]
        p_h = [pts.index(((MH[0, 0] * x + MH[0, 1] * y) % 2, (MH[1, 0] * x + MH[1, 1] * y) % 2)) for x, y in pts]
        c_hist = perm_cycles(p_h)

        # Burau at z = -1: L -> ML, R -> MR
        Bm1 = np.eye(2, dtype=int)
        for ch in lr:
            Bm1 = Bm1 @ (ML if ch == "L" else MR)
        det_m = abs(int(round(np.linalg.det(np.eye(2, dtype=int) - Bm1))))
        det_p = abs(int(round(np.linalg.det(np.eye(2, dtype=int) + Bm1))))

        if (tr_H, lvl, axis_n, c_braid, c_hist, det_m, det_p) != (
            rec["tr_H"],
            rec["own_level"],
            rec["cube_turn_order_n"],
            rec["braid_components_c"],
            rec["history_lines_c_hist"],
            rec["det_I_minus_Bm1"],
            rec["det_I_plus_Bm1"],
        ):
            discrepancies.append(f"FrontB atlas scalar mismatch on {hw}")

        # Disjoint shifted-DFT reconstruction of P_beta(z) = det(I_2 - B_beta(z)) / (1 + z + z^2)
        # + exact integer SymPy resultant check for ALL k in {2, 3, 4, 5} on ALL 12 rows (len <= 14)!
        if len(lr) <= 14:
            N_dft = 32
            phi_shift = 0.25  # z_j^3 != 1 for all j
            n_R = lr.count("R")
            vals = []
            for j in range(N_dft):
                zj = cmath.exp(2j * math.pi * (j + phi_shift) / N_dft)
                b1 = B1_num(zj)
                b2i = np.linalg.inv(B2_num(zj))
                Bz = np.eye(2, dtype=complex)
                for ch in lr:
                    Bz = Bz @ (b1 if ch == "L" else b2i)
                # Multiply by z^n_R to clear negative powers of z in B2^{-1} -> pure polynomial in z!
                val_num = np.linalg.det(np.eye(2, dtype=complex) - Bz) * (zj ** n_R)
                vals.append(val_num / (1.0 + zj + zj * zj))
            # Recover exact polynomial coefficients c_k via shifted inverse DFT!
            raw_coeffs = []
            for deg_k in range(N_dft):
                ck = sum(
                    vals[j] * cmath.exp(-2j * math.pi * deg_k * (j + phi_shift) / N_dft)
                    for j in range(N_dft)
                ) / N_dft
                assert abs(ck.imag) < 1e-10, f"Imag coeff on {hw}: {ck}"
                c_int = int(round(ck.real))
                assert abs(ck.real - c_int) < 1e-10, f"Non-int coeff on {hw}: {ck.real}"
                raw_coeffs.append(c_int)
            # Strip trailing and leading zeros and normalize positive leading coeff (highest degree first)
            while len(raw_coeffs) > 1 and raw_coeffs[-1] == 0:
                raw_coeffs.pop()
            while len(raw_coeffs) > 1 and raw_coeffs[0] == 0:
                raw_coeffs.pop(0)
            cs_hi = list(reversed(raw_coeffs))
            if cs_hi[0] < 0:
                cs_hi = [-c for c in cs_hi]
            z_sym = Symbol("z")
            p_expr = Poly(cs_hi, z_sym).as_expr()
            p_str = str(p_expr)
            p_fac_str = str(factor(p_expr))
            if p_str != rec["reduced_burau_poly"]:
                discrepancies.append(f"FrontB reduced_burau_poly mismatch on {hw}: {p_str} vs {rec['reduced_burau_poly']}")
            if p_fac_str != rec["reduced_burau_poly_factored"]:
                discrepancies.append(f"FrontB reduced_burau_poly_factored mismatch on {hw}: {p_fac_str} vs {rec['reduced_burau_poly_factored']}")
            for k_br in (2, 3, 4, 5):
                qk = sum(z_sym ** j for j in range(k_br))
                res_k = abs(int(resultant(p_expr, qk, z_sym)))
                if res_k != rec["fox_branched_orders"][f"k_{k_br}"]:
                    discrepancies.append(f"FrontB exact resultant k={k_br} mismatch on {hw}: {res_k} vs {rec['fox_branched_orders'][f'k_{k_br}']}")

        # Independent topological Reidemeister-Schreier branched-cover verification!
        if hw in ("F", "LF", "LLF", "FFF", "LLLF", "LFFF", "LLLLLF"):
            bw = [1 if ch == "L" else -2 for ch in lr]
            b1_2, t_2, ord_2 = exact_cyclic_branched_H1_rs(bw, 2)
            b1_3, t_3, ord_3 = exact_cyclic_branched_H1_rs(bw, 3)
            rs_checks[hw] = {
                "k2": {"b1": b1_2, "tors": t_2, "order": ord_2},
                "k3": {"b1": b1_3, "tors": t_3, "order": ord_3},
            }
            if ord_2 != rec["fox_branched_orders"]["k_2"]:
                discrepancies.append(f"FrontB RS k=2 mismatch on {hw}: {ord_2} vs {rec['fox_branched_orders']['k_2']}")
            if ord_3 != rec["fox_branched_orders"]["k_3"]:
                discrepancies.append(f"FrontB RS k=3 mismatch on {hw}: {ord_3} vs {rec['fox_branched_orders']['k_3']}")

        # Independent SnapPy link exterior volume, homology, identification & component check on all 5 level-5 runs!
        if lvl == 5:
            bw = [1 if ch == "L" else -2 for ch in lr]
            Lsp = snappy.Link(braid_closure=bw)
            Msp = Lsp.exterior()
            sol_s = Msp.solution_type()
            vol_s = round(float(Msp.volume()), 6) if sol_s in ("all tetrahedra positively oriented", "contains negatively oriented tetrahedra") and float(Msp.volume()) > 0.1 else 0.0
            id_s = [str(x) for x in Msp.identify()[:3]] if vol_s > 0.1 else []
            if len(Lsp.link_components) != rec["snappy_level5_link"]["num_components"]:
                discrepancies.append(f"FrontB SnapPy num_components mismatch on {hw}")
            if abs(vol_s - rec["snappy_level5_link"]["exterior_vol"]) > 1e-5:
                discrepancies.append(f"FrontB SnapPy volume mismatch on {hw}: {vol_s} vs {rec['snappy_level5_link']['exterior_vol']}")
            if str(Msp.homology()) != rec["snappy_level5_link"]["exterior_H1"]:
                discrepancies.append(f"FrontB SnapPy exterior_H1 mismatch on {hw}")
            if id_s != rec["snappy_level5_link"]["exterior_identify"]:
                discrepancies.append(f"FrontB SnapPy exterior_identify mismatch on {hw}: {id_s}")

    p_b2 = prod_b["part_b2_b2074_braid_atlas"]
    if len(p_b2["atlas"]) != p_b2["n_runs_in_atlas"]:
        discrepancies.append("FrontB n_runs_in_atlas mismatch")
    lvl5_cnt = sum(1 for r in p_b2["atlas"] if r["own_level"] == 5)
    if lvl5_cnt != p_b2["level5_runs_count"]:
        discrepancies.append("FrontB level5_runs_count mismatch")

    # 3. Independent Mezzadri Haar U(2) scrambling on non-scalar Burau matrices at z = e^{1.1i}
    rng = np.random.default_rng(2026122502)
    U2 = haar_u_mezzadri(rng, 2)
    haar_b = {}
    for hw, lr_s in (("FFF", "LRLRLR"), ("LFFF", "LLRLRRLR")):
        z = cmath.exp(1.1j)
        b1 = B1_num(z)
        b2i = np.linalg.inv(B2_num(z))
        M = np.eye(2, dtype=complex)
        for ch in lr_s:
            M = M @ (b1 if ch == "L" else b2i)
        Ms = U2 @ M @ U2.conj().T
        assert np.max(np.abs(M - Ms)) > 1e-3
        ev0 = sorted(np.linalg.eigvals(M), key=lambda x: (round(x.real, 6), round(x.imag, 6)))
        evs = sorted(np.linalg.eigvals(Ms), key=lambda x: (round(x.real, 6), round(x.imag, 6)))
        diff = float(max(abs(a - b) for a, b in zip(ev0, evs)))
        assert diff < 1e-12
        haar_b[hw] = diff

    return {
        "max_braid_rel_err": max_braid_err,
        "max_delta2_center_err": max_delta2_err,
        "atlas_rows_checked": len(prod_b["part_b2_b2074_braid_atlas"]["atlas"]),
        "rs_branched_cover_checks": rs_checks,
        "haar_diffs": haar_b,
    }


# ==============================================================================
# DISJOINT FRONT C COUNTERCHECK (EXACT RATIONAL SYMPY NULLSPACE OVER QQ!)
# ==============================================================================
def exact_snf_torus_fixed_counts(MH):
    """Exact SymPy Smith Normal Form + direct dual-lattice enumeration of Z^2 / (H^2 - I_2) Z^2
    to count T-fixed characters A = ker(H^T - I_2), T-fixed 2-torsion A[2], and odd-order A_odd."""
    H2 = MH @ MH
    D = Matrix(H2.T - np.eye(2, dtype=int))
    det_D = abs(int(D.det()))
    assert det_D > 0
    # Cross-check invariant factors via SymPy Smith Normal Form of (H^2 - I)^T and (H^T - I):
    snf_H2 = smith_normal_form(D)
    assert abs(int(snf_H2[0, 0]) * int(snf_H2[1, 1])) == det_D
    snf_T = smith_normal_form(Matrix(MH.T - np.eye(2, dtype=int)))
    dT1, dT2 = abs(int(snf_T[0, 0])), abs(int(snf_T[1, 1]))
    snf_t_fixed = dT1 * dT2
    snf_t_fixed_2tors = math.gcd(dT1, 2) * math.gcd(dT2, 2)
    # Direct dual-lattice enumeration of all u = (p1/det_D, p2/det_D) in [0, 1)^2 with D * u in Z^2:
    HT = Matrix(MH.T)
    D_int = [[int(D[i, j]) for j in range(2)] for i in range(2)]
    HT_int = [[int(HT[i, j]) for j in range(2)] for i in range(2)]
    all_chars = []
    for p1 in range(det_D):
        for p2 in range(det_D):
            if (D_int[0][0] * p1 + D_int[0][1] * p2) % det_D == 0 and (
                D_int[1][0] * p1 + D_int[1][1] * p2
            ) % det_D == 0:
                all_chars.append((p1, p2))
    assert len(all_chars) == det_D
    # Count T-fixed characters: H^T u == u (mod Z^2) <=> (H^T - I) p == 0 (mod det_D)
    t_fixed = [
        (p1, p2)
        for (p1, p2) in all_chars
        if ((HT_int[0][0] - 1) * p1 + HT_int[0][1] * p2) % det_D == 0
        and (HT_int[1][0] * p1 + (HT_int[1][1] - 1) * p2) % det_D == 0
    ]
    t_fixed_2tors = [
        (p1, p2) for (p1, p2) in t_fixed if (2 * p1) % det_D == 0 and (2 * p2) % det_D == 0
    ]
    assert len(t_fixed) == snf_t_fixed and len(t_fixed_2tors) == snf_t_fixed_2tors
    t_fixed_odd = []
    for (p1, p2) in t_fixed:
        # Order of (p1/det_D, p2/det_D) in (Q/Z)^2:
        g1 = math.gcd(p1, det_D)
        g2 = math.gcd(p2, det_D)
        ord_c = math.lcm(det_D // g1, det_D // g2)
        if ord_c % 2 == 1:
            t_fixed_odd.append((p1, p2))
    return len(t_fixed), len(t_fixed_2tors), len(t_fixed_odd)


def exact_rational_pfold_halfturn(H_word, p):
    """Exact rational SymPy Matrix.nullspace() over QQ for H_1(M_tilde_{H,p}^{(+)}; Q)
    and exact symbolic matrices tau|_{H_1}, T|_{H_1}, h_tilde|_{H_1} (ZERO floating-point SVD!)."""
    ML = np.array([[1, 1], [0, 1]], dtype=int)
    MP = np.array([[0, 1], [1, 0]], dtype=int)
    MF = ML @ MP
    MH = np.eye(2, dtype=int)
    for ch in H_word:
        MH = MH @ (ML if ch == "L" else MF)

    # Free-group automorphisms on F_2 = <x=1, y=2>
    def w_inv(w):
        return tuple(-g for g in reversed(w))

    def w_red(w):
        st = []
        for g in w:
            if st and st[-1] == -g:
                st.pop()
            else:
                st.append(g)
        return tuple(st)

    def apply_end(end_xy, w):
        out = []
        for g in w:
            if g == 1:
                out.extend(end_xy[0])
            elif g == -1:
                out.extend(w_inv(end_xy[0]))
            elif g == 2:
                out.extend(end_xy[1])
            else:
                out.extend(w_inv(end_xy[1]))
        return w_red(out)

    def comp_end(e1, e2):
        return (apply_end(e1, e2[0]), apply_end(e1, e2[1]))

    eL = ((1,), (1, 2))
    eP = ((2,), (1,))
    eF = comp_end(eL, eP)
    aH = ((1,), (2,))
    for ch in H_word:
        aH = comp_end(aH, eL if ch == "L" else eF)
    aH2 = comp_end(aH, aH)

    # Find unique +1 eigenline chi: Z^2 -> Z/p of MH^T
    chi = None
    for a in range(p):
        for b in range(p):
            if a == 0 and b == 0:
                continue
            v = np.array([a, b], dtype=int)
            if np.all(((MH.T @ v) - v) % p == 0):
                chi = (a, b)
                break
        if chi is not None:
            break
    assert chi is not None

    # Exact rational boundary matrix B (p x 2p)
    B = sp_zeros(p, 2 * p)
    for s in range(p):
        for gi in (0, 1):
            t = (s + chi[gi]) % p
            B[s, 2 * s + gi] -= 1
            B[t, 2 * s + gi] += 1

    def lift_q(w, s0):
        vec = [0] * (2 * p)
        s = s0
        for g in w:
            if g > 0:
                vec[2 * s + (g - 1)] += 1
                s = (s + chi[g - 1]) % p
            else:
                s = (s - chi[-g - 1]) % p
                vec[2 * s + (-g - 1)] -= 1
        return vec, s

    # Exact rational relator matrix R_cols (2p x 2p): columns are lifted relators r1_s, r2_s
    r1 = w_red(aH2[0] + (-1,))
    r2 = w_red(aH2[1] + (-2,))
    rel_cols = []
    for r in (r1, r2):
        for s in range(p):
            v, sf = lift_q(r, s)
            assert sf == s
            rel_cols.append(v)

    # Exact rational basis of Z_1 = ker_Q(B)
    z1_vecs = B.nullspace()
    Z1 = Matrix.hstack(*z1_vecs)  # (2p) x (p+1)
    dim_z1 = Z1.cols
    assert dim_z1 == p + 1

    # Express every relator column in Z_1 coordinates: solve Z1 * c = col
    rel_in_z1 = []
    for col in rel_cols:
        # Solve Z1 * c = Matrix(col)
        c_vec = Z1.LUsolve(Matrix(col)) if Z1.rows == Z1.cols else (Z1.T * Z1).LUsolve(Z1.T * Matrix(col))
        assert Z1 * c_vec == Matrix(col)
        rel_in_z1.append(c_vec)
    R_z1 = Matrix.hstack(*rel_in_z1)  # (p+1) x (2p)

    # Exact rational basis of R_space = columnspace(R_z1) and complement H_1 in Z_1!
    r_basis = R_z1.columnspace()
    dim_r = len(r_basis)
    b1 = dim_z1 - dim_r
    assert b1 == p - 1

    # Build a basis of Z_1 = [H1_cols | R_cols] using exact rational orthogonal complement (nullspace of R_z1^T)!
    h1_basis = R_z1.T.nullspace()
    assert len(h1_basis) == b1
    # Full invertible change-of-basis matrix P_z1 = [H1_basis | R_basis] on Z_1 (exact over QQ!)
    P_z1 = Matrix.hstack(*(h1_basis + r_basis))
    assert P_z1.det() != 0
    P_z1_inv = P_z1.inv()

    # Exact rational chain maps on C_1 = Q^{2p}:
    # 1) Deck tau: (s, g) -> ((s+1)%p, g)
    Tau_c1 = sp_zeros(2 * p, 2 * p)
    for s in range(p):
        sn = (s + 1) % p
        for gi in (0, 1):
            Tau_c1[2 * sn + gi, 2 * s + gi] = 1

    # 2) Half-turn h_tilde: x -> x^-1, y -> y^-1, sheet s -> (-s) mod p (c0 = 0)
    H_c1 = sp_zeros(2 * p, 2 * p)
    for s in range(p):
        s_img = (-s) % p
        v0, _ = lift_q((-1,), s_img)
        v1, _ = lift_q((-2,), s_img)
        for row_i in range(2 * p):
            H_c1[row_i, 2 * s + 0] = v0[row_i]
            H_c1[row_i, 2 * s + 1] = v1[row_i]

    # 3) Time-step T: aH on each sheet s
    T_c1 = sp_zeros(2 * p, 2 * p)
    for s in range(p):
        for gi in (0, 1):
            v, _ = lift_q(aH[gi], s)
            for row_i in range(2 * p):
                T_c1[row_i, 2 * s + gi] = v[row_i]

    def induce_on_h1(M_c1):
        # Express M_c1 * Z1 in Z1 coordinates: Z1 * M_z1 = M_c1 * Z1
        M_z1 = (Z1.T * Z1).LUsolve(Z1.T * (M_c1 * Z1))
        assert Z1 * M_z1 == M_c1 * Z1
        # Conjugate by P_z1: [H1 | R] block form; MUST preserve R (top-right block == 0 EXACTLY!)
        M_blk = P_z1_inv * M_z1 * P_z1
        top_right = M_blk[:b1, b1:]
        assert top_right == sp_zeros(b1, dim_r), f"Relator submodule not preserved! {top_right}"
        return M_blk[:b1, :b1]

    Tau_H1 = induce_on_h1(Tau_c1)
    H_H1 = induce_on_h1(H_c1)
    T_H1 = induce_on_h1(T_c1)

    # EXACT SYMBOLIC MATRIX IDENTITIES OVER QQ (ZERO TOLERANCE!):
    I_h1 = sp_eye(b1)
    assert H_H1 * H_H1 == I_h1
    assert (Tau_H1 ** p) == I_h1
    assert H_H1 * Tau_H1 * H_H1 == Tau_H1.inv()
    assert H_H1 * T_H1 == T_H1 * H_H1

    # Exact characteristic polynomial of H_H1 over QQ: must be (x - 1)^((p-1)/2) * (x + 1)^((p-1)/2)!
    x = Symbol("x")
    cp = expand(H_H1.charpoly(x).as_expr())
    expected_cp = expand(((x - 1) ** ((p - 1) // 2)) * ((x + 1) ** ((p - 1) // 2)))
    assert cp == expected_cp, f"Charpoly mismatch: {cp} vs {expected_cp}"

    # On H^0 (+) H^2 (= 1 trivial + b1 via Poincare duality): (p+1)/2 even, (p-1)/2 odd!
    n_even = 1 + (p - 1) // 2
    n_odd = (p - 1) // 2
    h_eigs_h1 = [-1] * n_odd + [1] * ((p - 1) // 2)
    h_eigs_h02 = [-1] * n_odd + [1] * n_even
    su3_cubed = 2 * (n_odd - n_even)
    H_H1_num = np.array([[float(Rational(H_H1[i, j])) for j in range(b1)] for i in range(b1)], dtype=complex)
    return {
        "b1": b1,
        "chi_plus1": list(chi),
        "n_even": n_even,
        "n_odd": n_odd,
        "h_eigs_h1": h_eigs_h1,
        "h_eigs_h02": h_eigs_h02,
        "su3_cubed": su3_cubed,
        "charpoly": str(cp),
        "H_H1_num": H_H1_num,
    }


def check_front_c(discrepancies):
    prod_c = json.loads(PRODUCER_C.read_text(encoding="utf-8"))
    ML = np.array([[1, 1], [0, 1]], dtype=int)
    MP = np.array([[0, 1], [1, 0]], dtype=int)
    MF = ML @ MP
    I2c = np.eye(2, dtype=complex)
    QI = np.array([[1j, 0.0], [0.0, -1j]], dtype=complex)
    QJ = np.array([[0.0, 1.0], [-1.0, 0.0]], dtype=complex)
    uL = (I2c - QI) / math.sqrt(2.0)
    uP = (QI + QJ) / math.sqrt(2.0)
    uF = uL @ uP

    def odd_part(n):
        n = abs(int(n))
        while n > 0 and n % 2 == 0:
            n //= 2
        return n

    # 1. C1 exact SNF + finite abelian group enumeration check across all 7 runs
    for rec in prod_c["part_c1_forms_vs_spinors_audit"]:
        hw = rec["H_word"]
        MH = np.eye(2, dtype=int)
        uH = I2c.copy()
        for ch in hw:
            MH = MH @ (ML if ch == "L" else MF)
            uH = uH @ (uL if ch == "L" else uF)
        tr_H = int(np.trace(MH))
        lvl = odd_part(tr_H * tr_H + 4)
        ax_n = None
        P_u = I2c.copy()
        for k in range(1, 13):
            P_u = P_u @ uH
            if np.max(np.abs(P_u - I2c)) < 1e-8 or np.max(np.abs(P_u + I2c)) < 1e-8:
                ax_n = k
                break
        tf, tf2, tf_odd = exact_snf_torus_fixed_counts(MH)
        assert tf % tf2 == 0
        q8_quot = tf // tf2
        if (tr_H, lvl, ax_n, tf, tf2, q8_quot, tf_odd, q8_quot == tf_odd, tf == q8_quot) != (
            rec["tr_H"],
            rec["own_level"],
            rec["axis_n"],
            rec["curved_forms_T_fixed_waves"],
            rec["T_fixed_2torsion_signs_incl_triv"],
            rec["q8_sign_quotient_waves"],
            rec["odd_order_waves"],
            rec["quotient_equals_odd_order"],
            rec["forms_equals_q8_quotient"],
        ):
            discrepancies.append(f"FrontC C1 mismatch on {hw}: {(tr_H, lvl, ax_n, tf, tf2, q8_quot, tf_odd)}")

    # 2. C2 exact rational SymPy QQ verification across all 7 p-fold cover cases
    exact_h_mats = {}
    for rec in prod_c["part_c2_c3_halfturn_lifts_and_haar"]["pfold_halfturn_lifts"]:
        hw = rec["H_word"]
        p = rec["prime_p"]
        out = exact_rational_pfold_halfturn(hw, p)
        # Check chi_plus1 lies on the exact unique +1-eigenline mod p AND is nonzero!
        MH = np.eye(2, dtype=int)
        for ch in hw:
            MH = MH @ (ML if ch == "L" else MF)
        v_rec = rec["chi_plus1"]
        v_ok = (
            len(v_rec) == 2
            and not (v_rec[0] % p == 0 and v_rec[1] % p == 0)
            and np.all(((MH.T @ np.array(v_rec, dtype=int)) - np.array(v_rec, dtype=int)) % p == 0)
        )
        if not v_ok:
            discrepancies.append(f"FrontC C2 chi_plus1 invalid on {hw} p={p}: {v_rec}")
        if (out["b1"], out["n_even"], out["n_odd"], out["h_eigs_h1"], out["h_eigs_h02"], out["su3_cubed"]) != (
            rec["b1"],
            rec["n_h_even_modes"],
            rec["n_h_odd_modes"],
            rec["h_eigs_on_H1_and_H2"],
            rec["h_eigs_on_H0_plus_H2"],
            rec["single_h_version_SU3_cubed_anomaly"],
        ):
            discrepancies.append(f"FrontC C2 exact-QQ mismatch on {hw} p={p}")
        exact_h_mats[(hw, p)] = out["H_H1_num"]

    # 3. Independent Mezzadri Haar U(2) & U(4) scrambling on exact rational h_tilde|_{H_1}
    rng = np.random.default_rng(2026122503)
    haar_c = {}
    for label, key, dim in (("p3_2x2", ("LFFF", 3), 2), ("p5_4x4", ("LFFLFFFFF", 5), 4)):
        M = exact_h_mats[key]
        U = haar_u_mezzadri(rng, dim)
        Ms = U @ M @ U.conj().T
        assert np.max(np.abs(M - Ms)) > 1e-3
        ev0 = sorted(np.linalg.eigvals(M).real)
        evs = sorted(np.linalg.eigvals(Ms).real)
        diff = float(max(abs(a - b) for a, b in zip(ev0, evs)))
        assert diff < 1e-12
        haar_c[label] = diff

    return {
        "c1_runs_checked": len(prod_c["part_c1_forms_vs_spinors_audit"]),
        "c2_exact_qq_cases_checked": len(prod_c["part_c2_c3_halfturn_lifts_and_haar"]["pfold_halfturn_lifts"]),
        "haar_diffs": haar_c,
    }


def main():
    print("================ M64 DISJOINT ZERO-TRUST COUNTERCHECK ================")
    discrepancies = []

    res_a = check_front_a(discrepancies)
    print(
        f"  [Front A] Checked {res_a['eta_entries_checked']} mpmath/BG eta entries, "
        f"{res_a['subset_configs_checked']} subsets, {res_a['groups_checked']} groups, "
        f"6-sector ({res_a['sector6_af_count']}/63), 3-sector max={res_a['sector3_hquot_max_ngen']}"
    )

    res_b = check_front_b(discrepancies)
    print(
        f"  [Front B] Center err={res_b['max_delta2_center_err']:.2e}, "
        f"{res_b['atlas_rows_checked']} atlas rows, "
        f"RS branched-cover checks: LFFF k3={res_b['rs_branched_cover_checks']['LFFF']['k3']['order']}, "
        f"LLLLLF k3={res_b['rs_branched_cover_checks']['LLLLLF']['k3']['order']} (b1={res_b['rs_branched_cover_checks']['LLLLLF']['k3']['b1']})"
    )

    res_c = check_front_c(discrepancies)
    print(
        f"  [Front C] Checked {res_c['c1_runs_checked']} C1 finite-group enumerations & "
        f"{res_c['c2_exact_qq_cases_checked']} C2 EXACT-QQ symbolic lifts (0 floating-point SVD!)"
    )

    payload = {
        "countercheck": "M64 Disjoint Zero-Trust Countercheck (Fronts A, B, C)",
        "discrepancy_count": len(discrepancies),
        "discrepancies": discrepancies,
        "front_a_summary": res_a,
        "front_b_summary": res_b,
        "front_c_summary": res_c,
        "score": "0 of 19",
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Discrepancies: {len(discrepancies)} | Wrote {OUT_JSON}")
    if discrepancies:
        for d in discrepancies:
            print(f"  DISCREPANCY: {d}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
