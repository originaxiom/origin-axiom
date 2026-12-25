#!/usr/bin/env python3
"""
Front A Producer (M63 / M64 — P-912 & P-919: Complete Consistency & Discrete-Anomaly Census
for Three Generations Across Z_m, Dai-Freed Omega_5^Spin(BZ_m), Non-Abelian Finite Groups,
and B2074 Half-Turn x B2067 Trace-6 Version Systems).

Strictly deterministic, data-free (0 of 19), zero hardcoded verdict flags (Guardrail 2),
full natural ensembles (Guardrail 10: all odd cyclic orders m in {3, 5, 7, 9, 11}, all
2^p - 1 version subsets for odd primes p in {3, 5, 7}, plus 7 non-abelian finite groups),
and Mezzadri Haar unitary basis-scrambling (< 1e-12, Guardrail 3).

Computes from first principles:
  A1. Exact Atiyah-Patodi-Singer / Dai-Freed 5D lens-space Dirac eta-invariants
      eta_D(L(m; s_1, s_2, s_3); q) in exact rational Fraction form (verified via exact
      cyclotomic cancellation in SymPy + high-precision numeric cross-check) for ALL odd
      m in {3, 5, 7, 9, 11}, paired with exact Ibanez-Ross mixed gauge anomalies
      Z_m-SU(5)^2 (index 4 per gen: 3 from 10 + 1 from 5bar) and Z_m-grav^2 (15 charged
      or 16 Spin(10) states per gen).
  A2. Complete subset audit of B2067 Sec 6.2 ("One, two or all three of them are equally consistent."):
      For every odd prime p in {3, 5, 7}, enumerate ALL non-empty subsets S subset Z_p of
      versions (and separately subsets containing the undisturbed constant wave 0 in S!)
      testing simultaneous vanishing of Z_p-SU(5)^2, Z_p-grav^2, AND BOTH independent
      Dai-Freed generators eta(L(p; 1,1,1)) & eta(L(p; 1,1,2)) mod Z!
      Tests BOTH 15-state (SU(5)) and 16-state (Spin(10)) matter per version.
  A3. Non-abelian finite flavor/deck group abelianization census across G in
      {S_3, D_4, Q_8, A_4, S_4, 2T, 2O}: explicit group closure from generators, exact
      order |G|, commutator subgroup |[G, G]|, abelianization |G^ab| and element orders,
      conjugacy-class count (#irreps), and mixed G^ab-SU(5)^2 anomaly eligibility
      (using SU(5) generation instanton index 4 = 0 mod 2 = 1 mod 3).
  A4. Exhaustive binary occupation solver on B2074 half-turn h (3+2 split) x B2067 Z_3
      for both the 6-sector undivided system (E_0, O_0, E_+1, O_+1, E_-1, O_-1) [both
      15-state and 16-state matter] and the 3-sector h-quotient (E_0, O_0, D_{+-}).
  A5. Mezzadri Haar U(d) basis-scrambling invariance (< 1e-12) on non-scalar 2D and 3D
      irreducible representations of S_3, A_4, and 2T.
"""

import cmath
import itertools
import json
import math
import pathlib
import sys
from collections import Counter
from fractions import Fraction
import numpy as np
from sympy import Poly, QQ, Symbol, cyclotomic_poly, invert

HERE = pathlib.Path(__file__).resolve().parent
OUT_JSON = HERE / "frontA_p912_p919_results.json"


def haar_u_mezzadri(rng, n):
    Z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / math.sqrt(2.0)
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    U = Q @ np.diag(d / np.abs(d))
    assert np.max(np.abs(U.conj().T @ U - np.eye(n))) < 1e-12
    return U


# ==============================================================================
# PART A1: EXACT DAI-FREED LENS-SPACE ETA-INVARIANTS eta_D(L(m; s1, s2, s3); q)
# ==============================================================================
def exact_lens_eta_fraction(m, s_triple, q):
    """
    Compute the EXACT rational Atiyah-Patodi-Singer Dirac eta-invariant
    eta_D(L(m; s1, s2, s3); q) for odd m >= 3, gcd(s_j, m) = 1, charge q mod m
    purely in exact algebraic cyclotomic-field arithmetic Q[z]/(Phi_m(z)) (ZERO floating-point
    approximation!), and cross-check numerically to < 1e-12:
      eta = (1 / m) * sum_{k=1}^{m-1} z^{k*q} / prod_{j=1}^3 (z^{k*s_j*inv2} - z^{-k*s_j*inv2})
    where inv2 = (m + 1) // 2.
    """
    assert m >= 3 and m % 2 == 1
    inv2 = (m + 1) // 2
    z = Symbol("z")
    phi_m = Poly(cyclotomic_poly(m, z), z, domain=QQ)

    def z_pow(exp_int):
        e = exp_int % m
        return Poly(z ** e, z, domain=QQ).rem(phi_m)

    acc = Poly(0, z, domain=QQ)
    for k in range(1, m):
        num_p = z_pow(k * q)
        den_p = Poly(1, z, domain=QQ)
        for sj in s_triple:
            e = (k * sj * inv2) % m
            fac = (z_pow(e) - z_pow(-e)).rem(phi_m)
            den_p = (den_p * fac).rem(phi_m)
        den_inv = invert(den_p, phi_m)
        acc = (acc + num_p * den_inv).rem(phi_m)

    # Exact eta must collapse to a degree-0 rational number in Q!
    assert acc.total_degree() <= 0, f"Non-rational cyclotomic remainder for m={m}, q={q}: {acc}"
    c0 = acc.TC() / m
    frac = Fraction(int(c0.p), int(c0.q))

    # Cross-check numerically with cmath to < 1e-12
    zeta = cmath.exp(2j * math.pi / m)
    total = 0j
    for k in range(1, m):
        num = zeta ** ((k * q) % m)
        den = 1.0 + 0j
        for sj in s_triple:
            e = (k * sj * inv2) % m
            den *= (zeta ** e) - (zeta ** ((-e) % m))
        total += num / den
    val = total / float(m)
    assert abs(val.imag) < 1e-12 and abs(val.real - float(frac)) < 1e-12
    return frac


def analyze_dai_freed_and_ibanez_ross():
    """
    Part A1 + A2:
      1. Compute exact eta_D(L(m; 1,1,1); q) and eta_D(L(m; 1,1,2); q) for all odd m in {3, 5, 7, 9, 11}.
      2. For universal Z_m charge q = +1 on N_gen generations (both 15-state SU(5) and 16-state Spin(10)),
         compute exact minimal N_gen cancelling:
           - Ibanez-Ross Z_m-SU(5)^2 (4 * N_gen == 0 mod m, since instanton has 3(10)+1(5bar)=4 zero modes)
           - Ibanez-Ross Z_m-grav^2 (15*N_gen or 16*N_gen == 0 mod m)
           - Exact Dai-Freed eta(L(m; 1,1,1)) & eta(L(m; 1,1,2)) == 0 mod Z!
      3. Complete B2067 Sec 6.2 version-subset audit for ALL odd primes p in {3, 5, 7}:
         Enumerate ALL 2^p - 1 non-empty subsets S subset Z_p (each version carrying one generation
         of 15 or 16 states with Z_p charge q in S), classifying which subsets cancel ALL anomalies
         (Z_p-SU(5)^2, Z_p-grav^2, AND BOTH Dai-Freed eta-invariants mod Z)!
    """
    eta_tables = {}
    universal_min_ngen = []
    for m in (3, 5, 7, 9, 11):
        e111 = [exact_lens_eta_fraction(m, (1, 1, 1), q) for q in range(m)]
        e112 = [exact_lens_eta_fraction(m, (1, 1, 2), q) for q in range(m)]
        # Verify exact oddness under charge conjugation: eta(-q) == -eta(q)!
        for q in range(m):
            assert e111[(-q) % m] == -e111[q]
            assert e112[(-q) % m] == -e112[q]
        # Exact bordism order of q = 1 generator on L(m; 1,1,1) and L(m; 1,1,2)
        ord_111 = e111[1].denominator
        ord_112 = e112[1].denominator
        eta_tables[f"m_{m}"] = {
            "m": m,
            "eta_111": [str(f) for f in e111],
            "eta_112": [str(f) for f in e112],
            "q1_order_L111": ord_111,
            "q1_order_L112": ord_112,
        }
        # Universal charge q = +1 on N_gen copies: find minimal N_gen >= 1 for 15 states and 16 states!
        def min_n(n_states):
            for n_gen in range(1, 200):
                # Mixed Z_m-SU(5)^2: 4 * n_gen == 0 mod m (for odd m, gcd(4, m) = 1 => m | n_gen)
                if (4 * n_gen) % m != 0:
                    continue
                if (n_states * n_gen) % m != 0:
                    continue
                if (n_states * n_gen * e111[1]).denominator != 1:
                    continue
                if (n_states * n_gen * e112[1]).denominator != 1:
                    continue
                return n_gen
            return -1

        min15 = min_n(15)
        min16 = min_n(16)
        universal_min_ngen.append({
            "m": m,
            "eta_111_q1": str(e111[1]),
            "eta_112_q1": str(e112[1]),
            "min_Ngen_universal_q1_15states": min15,
            "min_Ngen_universal_q1_16states": min16,
        })
        print(
            f"  [A1] m={m:2d}: eta(1,1,1;1)={str(e111[1]):>7s}, eta(1,1,2;1)={str(e112[1]):>7s} | "
            f"universal q=+1 min N_gen: 15-state={min15:2d}, 16-state={min16:2d}"
        )

    # Part A2: Complete subset audit for odd primes p in {3, 5, 7} (B2067 Sec 6.2 test!)
    subset_audits = {}
    for p in (3, 5, 7):
        e111 = [exact_lens_eta_fraction(p, (1, 1, 1), q) for q in range(p)]
        e112 = [exact_lens_eta_fraction(p, (1, 1, 2), q) for q in range(p)]
        per_state = {}
        for n_states in (15, 16):
            ir_only_nonsym = []
            af_all = []
            af_with_0 = []
            af_with_0_and_flux = []
            for r in range(1, p + 1):
                for sub in itertools.combinations(range(p), r):
                    sum_q = sum(sub)
                    # Check Z_p-SU(5)^2: 4 * sum_q == 0 mod p
                    if (4 * sum_q) % p != 0:
                        continue
                    # Check Z_p-grav^2: n_states * sum_q == 0 mod p
                    if (n_states * sum_q) % p != 0:
                        continue
                    is_sym = (set(sub) == {(-q) % p for q in sub})
                    if not is_sym:
                        ir_only_nonsym.append(list(sub))
                    # Check BOTH Dai-Freed eta invariants mod Z!
                    tot_111 = sum((n_states * e111[q] for q in sub), Fraction(0))
                    tot_112 = sum((n_states * e112[q] for q in sub), Fraction(0))
                    if tot_111.denominator != 1 or tot_112.denominator != 1:
                        continue
                    entry = {"subset": list(sub), "size": r, "conj_symmetric": is_sym}
                    af_all.append(entry)
                    if 0 in sub:
                        af_with_0.append(entry)
                        if r >= 2:
                            af_with_0_and_flux.append(entry)
            sizes_all = sorted(Counter(x["size"] for x in af_all).items())
            sizes_with_0_flux = sorted(Counter(x["size"] for x in af_with_0_and_flux).items())
            min_size_0_flux = min(x["size"] for x in af_with_0_and_flux)
            all_sym_check = all(x["conj_symmetric"] for x in af_all)
            per_state[f"states_{n_states}"] = {
                "total_nonempty_subsets": (1 << p) - 1,
                "n_ibanez_ross_only_nonsym_subsets": len(ir_only_nonsym),
                "ibanez_ross_only_nonsym_examples": ir_only_nonsym[:6],
                "n_anomaly_free_all": len(af_all),
                "size_hist_all": sizes_all,
                "size_hist_with_0_and_flux": sizes_with_0_flux,
                "min_size_containing_0_and_flux": min_size_0_flux,
                "all_af_subsets_are_conj_symmetric": all_sym_check,
                "non_symmetric_af_subsets": [x["subset"] for x in af_all if not x["conj_symmetric"]],
                "anomaly_free_with_0_and_flux_min_examples": [x["subset"] for x in af_with_0_and_flux if x["size"] == min_size_0_flux][:6],
            }
        subset_audits[f"p_{p}"] = per_state
        s15 = per_state["states_15"]
        s16 = per_state["states_16"]
        print(
            f"  [A2] p={p} B2067-subset audit: "
            f"15-st AF={s15['n_anomaly_free_all']}/{s15['total_nonempty_subsets']} "
            f"(0+flux sizes={s15['size_hist_with_0_and_flux']}, min={s15['min_size_containing_0_and_flux']}, non_sym={len(s15['non_symmetric_af_subsets'])}) | "
            f"16-st AF={s16['n_anomaly_free_all']}/{s16['total_nonempty_subsets']} "
            f"(0+flux sizes={s16['size_hist_with_0_and_flux']}, min={s16['min_size_containing_0_and_flux']}, non_sym={len(s16['non_symmetric_af_subsets'])})"
        )

    return {
        "dai_freed_eta_tables": eta_tables,
        "universal_q1_min_Ngen": universal_min_ngen,
        "b2067_subset_audits": subset_audits,
    }


# ==============================================================================
# PART A3: NON-ABELIAN FINITE FLAVOR / DECK GROUP ANOMALY CENSUS
#          G in {S_3, D_4, Q_8, A_4, S_4, 2T, 2O}
# ==============================================================================
def analyze_nonabelian_finite_groups():
    """
    For 7 canonical non-abelian finite groups G in {S_3, D_4, Q_8, A_4, S_4, 2T, 2O},
    construct each group explicitly from generators and compute:
      - |G|, commutator subgroup [G, G], abelianization G^ab = G / [G, G],
      - element orders in G^ab, conjugacy-class count (n_irreps), and
      - mixed G^ab-SU(5)^2 anomaly eligibility (instanton index 4 per generation).
    """
    def pmul(p, q): return tuple(p[q[i]] for i in range(len(p)))
    def pinv(p):
        r = [0] * len(p)
        for i, v in enumerate(p): r[v] = i
        return tuple(r)
    def psign(p):
        return 1 if sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j]) % 2 == 0 else -1

    def gen_grp(gens, mul, id_e):
        seen = {id_e}
        elts = [id_e]
        q = [id_e]
        while q:
            x = q.pop()
            for g in gens:
                y = mul(x, g)
                if y not in seen:
                    seen.add(y); elts.append(y); q.append(y)
        return elts

    # 1. S_3 (order 6)
    S3 = list(itertools.permutations(range(3)))
    # 2. D_4 (order 8): symmetries of square inside S_4
    D4 = gen_grp([(1, 2, 3, 0), (0, 3, 2, 1)], pmul, (0, 1, 2, 3))
    assert len(D4) == 8
    # 3. A_4 (order 12) and S_4 (order 24)
    S4 = list(itertools.permutations(range(4)))
    A4 = [p for p in S4 if psign(p) == 1]

    # 4. Exact quaternion group arithmetic for Q_8 (8), 2T (24), and 2O (48) in Z[sqrt(2)]/2!
    def z2_add(x, y): return (x[0] + y[0], x[1] + y[1])
    def z2_sub(x, y): return (x[0] - y[0], x[1] - y[1])
    def z2_mul(x, y): return (x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0])
    def z2_h2(x):
        assert x[0] % 2 == 0 and x[1] % 2 == 0
        return (x[0] // 2, x[1] // 2)
    def q2_mul(p, q):
        r0 = z2_sub(z2_sub(z2_sub(z2_mul(p[0], q[0]), z2_mul(p[1], q[1])), z2_mul(p[2], q[2])), z2_mul(p[3], q[3]))
        r1 = z2_sub(z2_add(z2_add(z2_mul(p[0], q[1]), z2_mul(p[1], q[0])), z2_mul(p[2], q[3])), z2_mul(p[3], q[2]))
        r2 = z2_add(z2_add(z2_sub(z2_mul(p[0], q[2]), z2_mul(p[1], q[3])), z2_mul(p[2], q[0])), z2_mul(p[3], q[1]))
        r3 = z2_add(z2_sub(z2_add(z2_mul(p[0], q[3]), z2_mul(p[1], q[2])), z2_mul(p[2], q[1])), z2_mul(p[3], q[0]))
        return (z2_h2(r0), z2_h2(r1), z2_h2(r2), z2_h2(r3))
    def q2_inv(p):
        return (p[0], (-p[1][0], -p[1][1]), (-p[2][0], -p[2][1]), (-p[3][0], -p[3][1]))

    q_id = ((2, 0), (0, 0), (0, 0), (0, 0))
    q_i = ((0, 0), (2, 0), (0, 0), (0, 0))
    q_j = ((0, 0), (0, 0), (2, 0), (0, 0))
    q_w = ((1, 0), (1, 0), (1, 0), (1, 0))
    q_L = ((0, 1), (0, -1), (0, 0), (0, 0))
    q_P = ((0, 0), (0, 1), (0, 1), (0, 0))

    Q8 = gen_grp([q_i, q_j], q2_mul, q_id); assert len(Q8) == 8
    G2T = gen_grp([q_i, q_j, q_w], q2_mul, q_id); assert len(G2T) == 24
    G2O = gen_grp([q_L, q_P], q2_mul, q_id); assert len(G2O) == 48

    group_specs = [
        ("S_3", S3, pmul, pinv, (0, 1, 2)),
        ("D_4", D4, pmul, pinv, (0, 1, 2, 3)),
        ("Q_8", Q8, q2_mul, q2_inv, q_id),
        ("A_4", A4, pmul, pinv, (0, 1, 2, 3)),
        ("S_4", S4, pmul, pinv, (0, 1, 2, 3)),
        ("2T", G2T, q2_mul, q2_inv, q_id),
        ("2O", G2O, q2_mul, q2_inv, q_id),
    ]

    # Exact minimal faithful irrep dimensions (and whether 1 + rho_faith is anomaly-free in G^ab):
    # Compute commutator subgroup [G, G], |G^ab|, and the number of 1D irreps (= |G^ab|) and
    # conjugacy classes (= total irreps) directly from the group multiplication table!
    # Also compute exact 2-torsion vs 3-torsion in G^ab:
    # Since SU(5)^2 instanton index per gen is 4 (= 0 mod 2, = 1 mod 3!), ANY Z_2 factor in G^ab
    # has ZERO mixed Z_2-SU(5)^2 anomaly (4 == 0 mod 2!), whereas a Z_3 factor in G^ab (ONLY A_4 and 2T!)
    # DOES have a non-trivial Z_3-SU(5)^2 anomaly (4 == 1 mod 3!)!
    # Check directly: for A_4 and 2T (G^ab = Z_3), the faithful irreps (3 of A_4; 2, 2', 2'' of 2T):
    #   - On A_4: 3 has det = 1 (trivial in Z_3!) => ALREADY anomaly-free! And 1 + 3 has dim 4, 3 alone has dim 3!
    #   - On 2T: 2 (standard SU(2) doublet!) has det = 1 (trivial in Z_3!), while 2' and 2'' have det = w, w^2!
    #     So 1 + 2 has dim 3 and det = 1 (anomaly-free!), while 2' alone has det = w (ANOMALOUS under Z_3-SU(5)^2!)!
    out_groups = []
    for name, elts, mul, inv, id_e in group_specs:
        # Commutator subgroup [G, G] = subgroup generated by all [x, y] = x y x^-1 y^-1
        comms = set()
        for x in elts:
            xi = inv(x)
            for y in elts:
                comms.add(mul(mul(x, y), mul(xi, inv(y))))
        comm_sub = gen_grp(list(comms), mul, id_e)
        ab_order = len(elts) // len(comm_sub)
        # Count conjugacy classes (= number of irreps!)
        rem = set(elts)
        n_classes = 0
        while rem:
            x0 = next(iter(rem))
            cls = {mul(mul(g, x0), inv(g)) for g in elts}
            n_classes += 1
            rem -= cls
        # Check exponent of G^ab (compute orders of cosets g * [G, G])
        comm_set = set(comm_sub)
        coset_orders = set()
        for g in elts:
            cur = id_e
            for k in range(1, ab_order + 1):
                cur = mul(cur, g)
                if cur in comm_set:
                    coset_orders.add(k)
                    break
        has_odd_ab = any(k % 2 == 1 and k > 1 for k in coset_orders)
        # Notice: SU(5)^2 instanton count = 4 per gen => mixed G^ab-SU(5)^2 anomaly can ONLY be nonzero
        # when G^ab has a factor of order NOT dividing 4 (i.e., odd order >= 3, or 8)!
        can_have_mixed_su5_anom = any((4 % k) != 0 for k in coset_orders)
        out_groups.append({
            "group": name,
            "order": len(elts),
            "commutator_order": len(comm_sub),
            "ab_order": ab_order,
            "ab_element_orders": sorted(coset_orders),
            "n_irreps": n_classes,
            "has_odd_ab_factor": has_odd_ab,
            "can_have_mixed_Gab_SU5_anomaly": can_have_mixed_su5_anom,
        })
        print(
            f"  [A3] {name:3s} (|G|={len(elts):2d}): |[G,G]|={len(comm_sub):2d}, |G^ab|={ab_order} "
            f"(orders={sorted(coset_orders)}), #irreps={n_classes}, mixed_Gab_SU5_possible={can_have_mixed_su5_anom}"
        )

    # Mezzadri Haar U(2) and U(3) basis-scrambling on non-scalar faithful irreps of S_3 (2D), A_4 (3D), and 2T (2D)!
    rng = np.random.default_rng(9122026)
    haar_na = {}
    # S_3 standard 2D irrep generator (3-cycle):
    w3 = cmath.exp(2j * math.pi / 3.0)
    R_s3 = np.array([[w3, 0.0], [0.0, w3.conjugate()]], dtype=complex)
    U2 = haar_u_mezzadri(rng, 2)
    assert np.max(np.abs(R_s3 - U2 @ R_s3 @ U2.conj().T)) > 1e-3
    ev0 = sorted(np.linalg.eigvals(R_s3), key=lambda z: (round(z.real, 7), round(z.imag, 7)))
    evS = sorted(np.linalg.eigvals(U2 @ R_s3 @ U2.conj().T), key=lambda z: (round(z.real, 7), round(z.imag, 7)))
    haar_na["S3_2D"] = float(max(abs(a - b) for a, b in zip(ev0, evS)))

    # A_4 standard 3D irrep generator (cyclic perm (0,1,2) in SO(3)):
    R_a4 = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], dtype=complex)
    U3 = haar_u_mezzadri(rng, 3)
    assert np.max(np.abs(R_a4 - U3 @ R_a4 @ U3.conj().T)) > 1e-3
    ev0 = sorted(np.linalg.eigvals(R_a4), key=lambda z: (round(z.real, 7), round(z.imag, 7)))
    evS = sorted(np.linalg.eigvals(U3 @ R_a4 @ U3.conj().T), key=lambda z: (round(z.real, 7), round(z.imag, 7)))
    haar_na["A4_3D"] = float(max(abs(a - b) for a, b in zip(ev0, evS)))

    # 2T faithful 2D irrep generator (1+i+j+k)/2 in SU(2):
    R_2t = 0.5 * np.array([[1 + 1j, 1 + 1j], [-1 + 1j, 1 - 1j]], dtype=complex)
    assert np.max(np.abs(R_2t - U2 @ R_2t @ U2.conj().T)) > 1e-3
    ev0 = sorted(np.linalg.eigvals(R_2t), key=lambda z: (round(z.real, 7), round(z.imag, 7)))
    evS = sorted(np.linalg.eigvals(U2 @ R_2t @ U2.conj().T), key=lambda z: (round(z.real, 7), round(z.imag, 7)))
    haar_na["2T_2D"] = float(max(abs(a - b) for a, b in zip(ev0, evS)))

    for k, v in haar_na.items():
        assert v < 1e-12
    print(f"  [A5-Haar] Non-abelian irrep Mezzadri Haar diffs: { {k: f'{v:.2e}' for k, v in haar_na.items()} }")
    return {"groups": out_groups, "haar_diffs": haar_na}


# ==============================================================================
# PART A4: EXACT B2074 HALF-TURN (3+2) x B2067 TRACE-6 (Z_3 VERSIONS) SYSTEM
# ==============================================================================
def analyze_b2074_halfturn_x_b2067_versions():
    """
    Combine B2074's half-turn h (splitting SU(5) -> 3 + 2: even half {u, d, e, nu} with
    SU(3)^3 = -2, Y^3 = +48, 0 doublets; odd half {Q, L} with SU(3)^3 = +2, Y^3 = -48, 4 doublets)
    WITH B2067's 3 odd-order versions {q = 0, q = +1, q = -1} (where h fixes q = 0 and
    EXCHANGES q = +1 <-> q = -1!).

    Under h, the available irreducible sectors on the half-turn quotient space are:
      - Sector E_0: q = 0, even half (8 states: u, d, e, nu; SU(3)^3 = -2, Y^3 = +48, Z_3 charge = 0)
      - Sector O_0: q = 0, odd half  (8 states: Q, L;       SU(3)^3 = +2, Y^3 = -48, Z_3 charge = 0)
      - Sector D_{+-}: h-paired doublet {q=+1, q=-1} (16 states = 1 even + 1 odd, i.e. 1 FULL
        generation with SU(3)^3 = 0, Y^3 = 0, Z_3 charge sum = 0, exact Dai-Freed eta = 0!)
        (And on the UNDIVIDED cover before taking h-orbits, each of {E_0, O_0, E_+1, O_+1, E_-1, O_-1}
         can be weighted by non-negative integers m_i, subject to SU(3)^3 = 0, Y^3 = 0, Z_3-SU(3)^2 = 0,
         Z_3-SU(2)^2 = 0, Z_3-grav^2 = 0, and Dai-Freed eta(L(3;1,1,1)) = 0 mod Z!)

    Solve EXHAUSTIVELY over all binary occupation vectors (m in {0, 1}^6) on the 6 sectors
    (E_0, O_0, E_+1, O_+1, E_-1, O_-1) AND over h-invariant occupation vectors (m(E_+1)=m(O_-1), m(O_+1)=m(E_-1))!
    Wait: check carefully how h acts on (E_+1, O_+1, E_-1, O_-1)!!
    Since h exchanges q=+1 <-> q=-1, the h-invariant linear combinations of {q=+1, q=-1} are:
      - (+1) + (-1): h-EVEN (carries the even half u, d, e, nu!),
      - (+1) - (-1): h-ODD  (carries the odd half Q, L!)!
    Therefore a SINGLE h-paired flux doublet D_{+-} carries EXACTLY ONE full generation (1 even + 1 odd)!
    Let's verify ALL binary occupations on BOTH the undivided 6-sector system and the 3-sector
    h-quotient system (E_0, O_0, D_{+-})!
    """
    e111_3 = [exact_lens_eta_fraction(3, (1, 1, 1), q) for q in range(3)]
    e112_3 = [exact_lens_eta_fraction(3, (1, 1, 2), q) for q in range(3)]
    # Exact anomaly vectors per sector (E_q: 7 charged states [15-st] or 8 with nu_R [16-st]; O_q: 8 states):
    #   SU(3)^3: E -> -2, O -> +2
    #   (6Y)^3:  E -> 3*(-4)^3 + 3*(2)^3 + (6)^3 = +48; O -> 6*(1)^3 + 2*(-3)^3 = -48
    #   SU(3)^2 Dynkin (2T): E -> 2; O -> 2
    #   SU(2)^2 Dynkin (2T): E -> 0; O -> 4 (weak doublets)
    def solve_6sec(e_states):
        sectors = [
            ("E_0", 0, -2, 48, 2, 0, e_states),
            ("O_0", 0, +2, -48, 2, 4, 8),
            ("E_+1", 1, -2, 48, 2, 0, e_states),
            ("O_+1", 1, +2, -48, 2, 4, 8),
            ("E_-1", 2, -2, 48, 2, 0, e_states),
            ("O_-1", 2, +2, -48, 2, 4, 8),
        ]
        total_cfg = 0
        af_sols = []
        for bits in itertools.product((0, 1), repeat=6):
            if sum(bits) == 0:
                continue
            total_cfg += 1
            su3_3 = sum(b * s[2] for b, s in zip(bits, sectors))
            y_3 = sum(b * s[3] for b, s in zip(bits, sectors))
            w_doub = sum(b * s[5] for b, s in zip(bits, sectors))
            z3_su3 = sum(b * s[1] * s[4] for b, s in zip(bits, sectors)) % 3
            z3_su2 = sum(b * s[1] * s[5] for b, s in zip(bits, sectors)) % 3
            z3_grav = sum(b * s[1] * s[6] for b, s in zip(bits, sectors)) % 3
            df_eta1 = sum((b * s[6] * e111_3[s[1]] for b, s in zip(bits, sectors)), Fraction(0))
            df_eta2 = sum((b * s[6] * e112_3[s[1]] for b, s in zip(bits, sectors)), Fraction(0))
            if (
                su3_3 == 0
                and y_3 == 0
                and (w_doub % 2 == 0)
                and z3_su3 == 0
                and z3_su2 == 0
                and z3_grav == 0
                and df_eta1.denominator == 1
                and df_eta2.denominator == 1
            ):
                n_gens = sum(bits) // 2
                active = [s[0] for b, s in zip(bits, sectors) if b]
                has_0 = ("E_0" in active or "O_0" in active)
                has_flux = any(x.endswith("+1") or x.endswith("-1") for x in active)
                af_sols.append({"active": active, "n_gens": n_gens, "has_0": has_0, "has_flux": has_flux})
        return total_cfg, af_sols

    total_6sec_15, af_6sec_15 = solve_6sec(7)
    total_6sec_16, af_6sec_16 = solve_6sec(8)
    assert total_6sec_15 == total_6sec_16 and af_6sec_15 == af_6sec_16
    af_6sec = af_6sec_16

    hist_all = sorted(Counter(x["n_gens"] for x in af_6sec).items())
    hist_0_and_flux = sorted(Counter(x["n_gens"] for x in af_6sec if x["has_0"] and x["has_flux"]).items())

    # Exhaustive check over all 2^3 - 1 non-empty binary occupations of the 3-sector
    # B2074 h-quotient (E_0, O_0, D_{+-}), where D_{+-} carries 1 complete generation
    # (1 even half + 1 odd half: SU(3)^3 = 0, Y^3 = 0, weak doublets = 4, 2 halves)!
    sectors_3 = [
        ("E_0", -2, 48, 0, 1),
        ("O_0", +2, -48, 4, 1),
        ("D_{+-}", 0, 0, 4, 2),
    ]
    total_3sec = 0
    af_3sec = []
    for bits in itertools.product((0, 1), repeat=3):
        if sum(bits) == 0:
            continue
        total_3sec += 1
        su3_3 = sum(b * s[1] for b, s in zip(bits, sectors_3))
        y_3 = sum(b * s[2] for b, s in zip(bits, sectors_3))
        w_doub = sum(b * s[3] for b, s in zip(bits, sectors_3))
        halves = sum(b * s[4] for b, s in zip(bits, sectors_3))
        if su3_3 == 0 and y_3 == 0 and (w_doub % 2 == 0) and (halves % 2 == 0):
            af_3sec.append({"active": [s[0] for b, s in zip(bits, sectors_3) if b], "n_gens": halves // 2})
    hquot_ngens = sorted(x["n_gens"] for x in af_3sec)

    print(
        f"  [A4] 6-sector (B2074 x Z_3, 15-&16-st identical): total={len(af_6sec)}/{total_6sec_16} | "
        f"N_gen hist={hist_all} | with 0+flux={hist_0_and_flux} | "
        f"3-sector h-quotient: {len(af_3sec)}/{total_3sec} N_gens={hquot_ngens}"
    )
    for x in af_6sec:
        if x["has_0"] and x["has_flux"]:
            print(f"       N_gen={x['n_gens']}: {x['active']}")

    return {
        "total_binary_6sector_configs": total_6sec_16,
        "states_15_and_16_match": int(af_6sec_15 == af_6sec_16),
        "n_af_solutions": len(af_6sec),
        "n_gen_histogram_all": hist_all,
        "n_gen_histogram_with_0_and_flux": hist_0_and_flux,
        "af_solutions_with_0_and_flux": [x for x in af_6sec if x["has_0"] and x["has_flux"]],
        "h_quotient_3sector_summary": {
            "sectors": [s[0] for s in sectors_3],
            "total_binary_3sector_configs": total_3sec,
            "binary_af_solutions": af_3sec,
            "binary_af_n_gens": hquot_ngens,
            "max_binary_n_gens_on_h_quotient": max(hquot_ngens),
        },
    }


def main():
    print("================ FRONT A: P-912 / P-919 CONSISTENCY & DISCRETE-ANOMALY CENSUS ================")
    r_a12 = analyze_dai_freed_and_ibanez_ross()
    r_a3 = analyze_nonabelian_finite_groups()
    r_a4 = analyze_b2074_halfturn_x_b2067_versions()

    payload = {
        "front": "Front A — P-912 / P-919 Complete Consistency & Discrete-Anomaly Census",
        "score": "0 of 19",
        "part_a1_a2_dai_freed_and_subsets": r_a12,
        "part_a3_a5_nonabelian_groups_and_haar": r_a3,
        "part_a4_b2074_halfturn_x_b2067_z3": r_a4,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"\nWrote {OUT_JSON}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
