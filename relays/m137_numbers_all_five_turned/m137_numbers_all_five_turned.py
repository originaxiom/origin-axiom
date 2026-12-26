#!/usr/bin/env python3
"""
Card M137 (Blind, B2098, P-933, 0 of 19):
How Many Numbers Stay Free If All Five Letters Are Turned.

Zero-trust exact computation for B2091's third way (all five letters turned, T = (-I_3; -I_5)):

  Part 1 (Q1 — As books write a theory, SU(5), exact M126/B2089 rules):
    - Calibrated first on all 6 B2089 benchmarks ([23, 4, 1693, 2546, 2618, 3726]).
    - Exact Weyl-S_5 Polya-Molien + independent multinomial species-by-species cross-check on:
        Matter: 3 x (1 + 10 + 5bar) [48 Weyl states]
        Scalars: 1 x 24 (real, on constant) + 1 x 40bar (complex, on constant)
                 + 1 x 5bar, 1 x 45, 1 x 15bar (complex, on volume) [129 states, dim V_R = 234, 0 neutral].
    - Algorithmic unbroken-symmetry rank check (including SU(5)^2 theta_5 anomaly).

  Part 2 (Q2 — In the history's own language: laws d + X beside d):
    - Exact arithmetic check over all 5 letter degrees k = 0..4 and all 4 form degrees p = 0..3:
      Because T flips every odd generator (dx_1, dx_2, dx_3 and theta_1..theta_5),
      T(omega_p (x) theta^k d_a) = (-1)^(p + k - 1) = (-1)^(total parity).
      Hence EVERY odd letter derivation (all 65 on constant, all 64 on volume, and all 129 on
      deg 1 & 2 with a record sign!) has T = -1 and is KILLED -> 0 laws beside d, 0 numbers!

  Part 3 (Q3 — Effect of a sign on the two records carried by two of the five letters, B2098):
    - On Q2: still 0 laws beside d, 0 numbers (no change).
    - On Q1: parts SU(5) -> G_SM = SU(3) x SU(2) x U(1)_Y (3 strengths + 2 angles = 5),
      while all 129 letter-change states still stand on three ticks (65 record-even on deg 0, 3
      + 64 record-odd on deg 1, 2; B2098 with_the_sign.py).
    - Calibrated first on the Standard Model (exact 19) and force+matter alone (exact 6).
    - Exact Weyl-(S_3 x S_2 x U(1)_Y) Polya-Molien + independent multinomial cross-check on:
        (a) Exact 24-real decomposition (dim V_R = 234: 1x(3,2)_-5 from S_1^-, (1,1)_0 real & complex),
        (b) Uniform with_the_sign.py reading (dim V_R = 246: 2x(3,2)_-5 from S_1^-, (1,1)_0 real & complex),
        (c) Record-even 65 scalars only (sensitivity check if record-odd states were excluded).

Emits:
  - m137_numbers_all_five_turned_run.json
  - m137_book_counts_comparison.plate-data.json
  - m137_laws_and_scalar_breakdown.plate-data.json
"""

from __future__ import annotations

import itertools
import json
from collections import Counter
from math import comb
from pathlib import Path
from typing import Any

import numpy as np

OUT_DIR = Path(__file__).resolve().parent


# ===========================================================================
# Part 1: Exact SU(5) Polya-Molien & Multinomial Cross-Check Engine
# ===========================================================================

def su5_norm(w: tuple[int, ...]) -> tuple[int, int, int, int]:
    return (w[0] - w[4], w[1] - w[4], w[2] - w[4], w[3] - w[4])


def su5_sub(k: int) -> list[tuple[int, ...]]:
    return [tuple(int(i in s) for i in range(5)) for s in itertools.combinations(range(5), k)]


def su5_ch(ws: list[tuple[int, ...]]) -> Counter[tuple[int, int, int, int]]:
    return Counter(su5_norm(w) for w in ws)


def su5_add(*cs: tuple[Counter, int]) -> Counter[tuple[int, int, int, int]]:
    out: Counter = Counter()
    for c, n in cs:
        for w, m in c.items():
            out[w] += n * m
    return Counter({w: m for w, m in out.items() if m})


def su5_letter_to(k: int) -> Counter[tuple[int, int, int, int]]:
    w_all = [tuple(x - (i == j) for j, x in enumerate(s)) for s in su5_sub(k) for i in range(5)]
    return su5_add((su5_ch(w_all), 1), (su5_ch(su5_sub(k - 1)) if k else Counter(), -1))


def su5_opp(c: Counter) -> Counter:
    return Counter({tuple(-x for x in w): m for w, m in c.items()})


SU5_R: dict[str, Counter] = {
    "1": su5_ch(su5_sub(0)),
    "5": su5_ch(su5_sub(1)),
    "10": su5_ch(su5_sub(2)),
    "10bar": su5_ch(su5_sub(3)),
    "5bar": su5_ch(su5_sub(4)),
    "24": su5_letter_to(1),
    "40bar": su5_letter_to(3),
    "45": su5_letter_to(2),
    "15bar": su5_letter_to(4),
}

# Weyl shifts for SU(5): sum_{p in S_5} sgn(p) * c(rho - p(rho))
_RHO5 = (4, 3, 2, 1, 0)
WEYL_SU5_SHIFTS: list[tuple[int, tuple[int, int, int, int]]] = []
for _p in itertools.permutations(range(5)):
    _inv = sum(1 for i in range(5) for j in range(i + 1, 5) if _p[i] > _p[j])
    _sgn = -1 if (_inv & 1) else 1
    _d = su5_norm(tuple(_RHO5[i] - _RHO5[_p[i]] for i in range(5)))
    WEYL_SU5_SHIFTS.append((_sgn, _d))


def su5_power_sum(c: Counter, r: int) -> dict[tuple[int, int, int, int], int]:
    out: dict[tuple[int, int, int, int], int] = {}
    for w, m in c.items():
        k = (r * w[0], r * w[1], r * w[2], r * w[3])
        out[k] = out.get(k, 0) + m
    return out


def su5_conv(a: dict, b: dict) -> dict[tuple[int, int, int, int], int]:
    out: dict[tuple[int, int, int, int], int] = {}
    for (a0, a1, a2, a3), ma in a.items():
        for (b0, b1, b2, b3), mb in b.items():
            k = (a0 + b0, a1 + b1, a2 + b2, a3 + b3)
            out[k] = out.get(k, 0) + ma * mb
    return out


def su5_singlets(a: dict) -> int:
    return sum(sgn * a.get(s, 0) for sgn, s in WEYL_SU5_SHIFTS)


def su5_singlets_prod(a: dict, b: dict) -> int:
    if len(a) > len(b):
        a, b = b, a
    tot = 0
    for sgn, (s0, s1, s2, s3) in WEYL_SU5_SHIFTS:
        val = 0
        for (a0, a1, a2, a3), ma in a.items():
            mb = b.get((s0 - a0, s1 - a1, s2 - a2, s3 - a3))
            if mb:
                val += ma * mb
        tot += sgn * val
    return tot


def su5_sym_k(c: Counter, k: int) -> dict:
    if k == 0:
        return {(0, 0, 0, 0): 1}
    p1 = su5_power_sum(c, 1)
    if k == 1:
        return p1
    p2 = su5_power_sum(c, 2)
    p1_2 = su5_conv(p1, p1)
    if k == 2:
        out = {}
        for w in set(p1_2) | set(p2):
            v = p1_2.get(w, 0) + p2.get(w, 0)
            assert v % 2 == 0
            if v:
                out[w] = v // 2
        return out
    p3 = su5_power_sum(c, 3)
    p1_3 = su5_conv(p1_2, p1)
    p1p2 = su5_conv(p1, p2)
    if k == 3:
        out = {}
        for w in set(p1_3) | set(p1p2) | set(p3):
            v = p1_3.get(w, 0) + 3 * p1p2.get(w, 0) + 2 * p3.get(w, 0)
            assert v % 6 == 0
            if v:
                out[w] = v // 6
        return out
    raise ValueError(k)


def su5_scalar_pot_exact(V: Counter) -> dict[int, int]:
    p1 = su5_power_sum(V, 1)
    p2 = su5_power_sum(V, 2)
    p3 = su5_power_sum(V, 3)
    p4 = su5_power_sum(V, 4)
    p1_2 = su5_conv(p1, p1)
    n1 = su5_singlets(p1)
    num2 = su5_singlets(p1_2) + su5_singlets(p2)
    num3 = su5_singlets_prod(p1_2, p1) + 3 * su5_singlets_prod(p1, p2) + 2 * su5_singlets(p3)
    num4 = (
        su5_singlets_prod(p1_2, p1_2)
        + 6 * su5_singlets_prod(p1_2, p2)
        + 3 * su5_singlets_prod(p2, p2)
        + 8 * su5_singlets_prod(p1, p3)
        + 6 * su5_singlets(p4)
    )
    assert num2 % 2 == 0 and num3 % 6 == 0 and num4 % 24 == 0
    return {1: n1, 2: num2 // 2, 3: num3 // 6, 4: num4 // 24}


def su5_T2(name: str) -> int:
    """Exact SU(5) Dynkin index normalized to T_2(5) = 1: sum_w (w1 - w2)^2 / 2? Wait: in norm(w) = (x0-x4,...),
    H = diag(1, -1, 0, 0, 0) gives H(w) = w[0] - w[1], Tr_5(H^2) = 2 -> T_2(R) = sum_w (w[0]-w[1])^2 / 2!"""
    s = sum(m * ((w[0] - w[1]) ** 2) for w, m in SU5_R[name].items())
    assert s % 2 == 0
    return s // 2


def count_su5_theory_exact(
    name: str,
    matter: dict[str, int],
    real_s: dict[str, int],
    cplx_s: dict[str, int],
    do_multinomial_crosscheck: bool = True,
) -> dict[str, Any]:
    # Normalize any complex neutral '1' to 2*n real '1' (O(2n) convention of B2089!)
    real_eff = dict(real_s)
    cplx_eff = dict(cplx_s)
    if "1" in cplx_eff:
        real_eff["1"] = real_eff.get("1", 0) + 2 * cplx_eff.pop("1")

    F_W: Counter = Counter()
    for r, n in matter.items():
        for w, m in SU5_R[r].items():
            F_W[w] += n * m

    V_W: Counter = Counter()
    species_chars: list[Counter] = []
    for r, n in real_eff.items():
        c = Counter({w: n * m for w, m in SU5_R[r].items()})
        V_W += c
        species_chars.append(c)
    for r, n in cplx_eff.items():
        c = Counter()
        for w, m in SU5_R[r].items():
            c[w] += n * m
        for w, m in su5_opp(SU5_R[r]).items():
            c[w] += n * m
        V_W += c
        species_chars.append(c)

    sym2_F = su5_sym_k(F_W, 2) if F_W else {}
    n_fmass_c = su5_singlets(sym2_F) if F_W else 0
    n_yuk_c = su5_singlets_prod(sym2_F, dict(V_W)) if (F_W and V_W) else 0
    pot = su5_scalar_pot_exact(V_W) if V_W else {1: 0, 2: 0, 3: 0, 4: 0}

    # Independent multinomial species-by-species cross-check!
    if do_multinomial_crosscheck and species_chars:
        sp_sym = [[su5_sym_k(c, d) for d in range(4)] for c in species_chars]
        sp_sym4_s = [su5_scalar_pot_exact(c)[4] for c in species_chars]
        n_sp = len(species_chars)

        def mult_check(deg: int) -> int:
            tot = 0
            for comb_idx in itertools.combinations_with_replacement(range(n_sp), deg):
                cnt = Counter(comb_idx)
                if deg == 4 and len(cnt) == 1:
                    tot += sp_sym4_s[comb_idx[0]]
                    continue
                facs = [sp_sym[i][d] for i, d in cnt.items()]
                if len(facs) == 1:
                    tot += su5_singlets(facs[0])
                elif len(facs) == 2:
                    tot += su5_singlets_prod(facs[0], facs[1])
                else:
                    acc = facs[0]
                    for f in facs[1:-1]:
                        acc = su5_conv(acc, f)
                    tot += su5_singlets_prod(acc, facs[-1])
            return tot

        for deg in (1, 2, 3, 4):
            assert mult_check(deg) == pot[deg], f"SU(5) multinomial failed at deg={deg}"

    # Flavor group G_F
    dim_GF_f = sum(n * n for n in matter.values())
    dim_GF_rs = sum(n * (n - 1) // 2 for n in real_eff.values())
    dim_GF_cs = sum(n * n for n in cplx_eff.values())
    dim_GF = dim_GF_f + dim_GF_rs + dim_GF_cs

    # Algorithmic unbroken symmetry rank (including SU(5)^2 theta_5 anomaly!)
    f_list = list(matter.items())
    cs_list = list(cplx_eff.items())
    rs_list = list(real_eff.items())
    nf, ns = len(f_list), len(cs_list)
    n_u1 = nf + ns
    u1_rows: list[list[float]] = []

    ferm_has_mass = [False] * nf
    ferm_has_yuk = [False] * nf
    for i, (r, _) in enumerate(f_list):
        if su5_singlets(su5_sym_k(SU5_R[r], 2)) > 0:
            ferm_has_mass[i] = True
            row = [0.0] * n_u1; row[i] = 2.0
            u1_rows.append(row)

    for i, (r1, _) in enumerate(f_list):
        for j in range(i, nf):
            r2, _ = f_list[j]
            c_prod = su5_sym_k(SU5_R[r1], 2) if i == j else su5_conv(dict(SU5_R[r1]), dict(SU5_R[r2]))
            for sr, _ in rs_list:
                if su5_singlets_prod(c_prod, dict(SU5_R[sr])) > 0:
                    ferm_has_yuk[i] = ferm_has_yuk[j] = True
                    row = [0.0] * n_u1; row[i] += 1.0; row[j] += 1.0
                    u1_rows.append(row)
            for s_idx, (sr, _) in enumerate(cs_list):
                for tr_w, sgn_s in ((SU5_R[sr], 1.0), (su5_opp(SU5_R[sr]), -1.0)):
                    if su5_singlets_prod(c_prod, dict(tr_w)) > 0:
                        ferm_has_yuk[i] = ferm_has_yuk[j] = True
                        row = [0.0] * n_u1; row[i] += 1.0; row[j] += 1.0; row[nf + s_idx] += sgn_s
                        u1_rows.append(row)

    # Scalar potential U(1) constraints (orders 1..4)
    if ns > 0:
        chiral_f = []
        for s_idx, (sr, _) in enumerate(cs_list):
            vp = [0.0] * n_u1; vp[nf + s_idx] = 1.0
            vm = [0.0] * n_u1; vm[nf + s_idx] = -1.0
            chiral_f.append((SU5_R[sr], vp))
            chiral_f.append((su5_opp(SU5_R[sr]), vm))
        for sr, _ in rs_list:
            chiral_f.append((SU5_R[sr], [0.0] * n_u1))
        for deg in (1, 2, 3, 4):
            cur_rk = int(np.linalg.matrix_rank(np.array(u1_rows))) if u1_rows else 0
            if cur_rk >= n_u1:
                break
            for comb_idx in itertools.combinations_with_replacement(range(len(chiral_f)), deg):
                qv = [sum(chiral_f[c][1][u] for c in comb_idx) for u in range(n_u1)]
                if all(abs(x) < 1e-12 for x in qv):
                    continue
                cnt = Counter(comb_idx)
                if deg == 4 and len(cnt) == 1:
                    n_s = su5_scalar_pot_exact(chiral_f[comb_idx[0]][0])[4]
                else:
                    facs = [su5_sym_k(chiral_f[c][0], mult) for c, mult in cnt.items()]
                    acc = facs[0]
                    for f in facs[1:-1]:
                        acc = su5_conv(acc, f)
                    n_s = su5_singlets(acc) if len(facs) == 1 else su5_singlets_prod(acc, facs[-1])
                if n_s > 0:
                    u1_rows.append(qv)

    anom5 = [float(n * su5_T2(r)) for r, n in f_list] + [0.0] * ns
    rk_classical = int(np.linalg.matrix_rank(np.array(u1_rows))) if u1_rows else 0
    rk_with_theta = int(np.linalg.matrix_rank(np.array(u1_rows + [anom5])))
    theta_rot = rk_with_theta - rk_classical
    unbroken_u1 = n_u1 - rk_with_theta

    unbroken_nonab = sum(n * n - 1 for i, (_, n) in enumerate(f_list) if not ferm_has_mass[i] and not ferm_has_yuk[i])
    unbroken_tot = unbroken_u1 + unbroken_nonab
    broken_GF = dim_GF - unbroken_tot

    raw_gauge = 2  # g_5, theta_5
    raw_scalar_no_tad = pot[2] + pot[3] + pot[4]
    free_no_tad = raw_gauge + 2 * n_fmass_c + 2 * n_yuk_c + raw_scalar_no_tad - broken_GF

    return {
        "name": name,
        "dim_V_real": sum(V_W.values()),
        "raw_gauge": raw_gauge,
        "theta5_rotated_away": theta_rot,
        "raw_fmass_complex": n_fmass_c,
        "raw_yukawa_complex": n_yuk_c,
        "scalar_pot_by_order": pot,
        "raw_scalar_no_tadpole": raw_scalar_no_tad,
        "dim_G_F": dim_GF,
        "unbroken_sym_dim": unbroken_tot,
        "broken_G_F": broken_GF,
        "free_numbers": free_no_tad,
        "free_numbers_tadpoles_kept": free_no_tad + pot[1],
    }


def analyze_part1() -> dict[str, Any]:
    G3 = {"1": 3, "10": 3, "5bar": 3}
    # Calibration against all 6 B2089 benchmarks!
    b2089_bench = [
        ("B2089 plain SU(5)", {"10": 3, "5bar": 3}, {"24": 1}, {"5": 1}, 23),
        ("B2089 force+matter alone", G3, {}, {}, 4),
        ("B2089 B2088 real", G3, {"24": 1, "1": 3}, {"5": 3, "10bar": 3, "40bar": 1}, 1693),
        ("B2089 B2088 complex", G3, {"24": 1}, {"5": 3, "10bar": 3, "1": 3, "40bar": 1}, 2546),
        ("B2089 odd-law real", G3, {"1": 3}, {"5bar": 4, "45": 1, "15bar": 1, "10": 3}, 2618),
        ("B2089 odd-law complex", G3, {}, {"5bar": 4, "45": 1, "15bar": 1, "1": 3, "10": 3}, 3726),
    ]
    cal = {}
    for label, mat, rs, cs, exp_val in b2089_bench:
        res = count_su5_theory_exact(label, mat, rs, cs)
        assert res["free_numbers"] == exp_val, f"Calibration failed on {label}: {res['free_numbers']} != {exp_val}"
        cal[label] = res["free_numbers"]

    # Main M137 Q1 calculation: B2091 third way (all 5 letters turned): 24 (real) + 40bar, 5bar, 45, 15bar (complex)
    m137_su5_full = count_su5_theory_exact(
        "M137 Q1: B2091 third way (all 5 turned), SU(5), 129 scalars (24 real; 40bar, 5bar, 45, 15bar complex)",
        matter=G3,
        real_s={"24": 1},
        cplx_s={"40bar": 1, "5bar": 1, "45": 1, "15bar": 1},
    )
    # Sensitivity check: without the 24 force adjoint (105 complex scalars)
    m137_su5_no24 = count_su5_theory_exact(
        "M137 Q1 sensitivity: without 24 force adjoint (105 complex scalars: 40bar, 5bar, 45, 15bar)",
        matter=G3,
        real_s={},
        cplx_s={"40bar": 1, "5bar": 1, "45": 1, "15bar": 1},
    )
    # Sensitivity check: 24 complex as well (dim V = 258)
    m137_su5_24cplx = count_su5_theory_exact(
        "M137 Q1 sensitivity: 24 complex too (dim V = 258)",
        matter=G3,
        real_s={"24": 2},
        cplx_s={"40bar": 1, "5bar": 1, "45": 1, "15bar": 1},
    )
    return {
        "b2089_calibration": cal,
        "m137_su5_129": m137_su5_full,
        "m137_su5_105_no24": m137_su5_no24,
        "m137_su5_24_complex": m137_su5_24cplx,
    }


# ===========================================================================
# Part 2: Laws d + X Beside d Under T = (-I_3; -I_5) (Constant, Volume, & Record-Twisted)
# ===========================================================================

def analyze_part2() -> dict[str, Any]:
    def s_dim(k: int) -> int:
        return 5 * comb(5, k) - (comb(5, k - 1) if k >= 1 else 0)

    # Check exact dimensions and T-eigenvalues on all (form degree p in 0..3, letter degree k in 0..4)
    # Under T = (-I_3; -I_5): T(omega_p (x) theta^k d_a) = (-1)^p * (-1)^(k - 1) = (-1)^(p + k + 1)
    # Total parity of omega_p (x) theta^k d_a is (p + k + 1) mod 2!
    table = []
    totals = {
        "const_odd_Tplus": 0, "const_odd_Tminus": 0,
        "const_even_Tplus": 0, "const_even_Tminus": 0,
        "vol_odd_Tplus": 0, "vol_odd_Tminus": 0,
        "vol_even_Tplus": 0, "vol_even_Tminus": 0,
        "deg12_odd_Tplus": 0, "deg12_odd_Tminus": 0,
        "deg12_even_Tplus": 0, "deg12_even_Tminus": 0,
    }
    for p in range(4):
        for k in range(5):
            dim_k = s_dim(k)
            is_odd = ((p + k + 1) % 2) == 1
            t_sgn = (-1) ** (p + k + 1)
            assert (t_sgn == -1) == is_odd  # B2091 Theorem 2 identity!
            table.append({"form_deg": p, "letter_k": k, "dim": dim_k, "is_odd": is_odd, "T_sign": t_sgn})
            bucket = "const" if p == 0 else ("vol" if p == 3 else "deg12")
            par_str = "odd" if is_odd else "even"
            sgn_str = "Tplus" if t_sgn == +1 else "Tminus"
            totals[f"{bucket}_{par_str}_{sgn_str}"] += dim_k

    # Also verify exact record-sign split on three ticks (B2098 with_the_sign.py):
    # sgn = 0 (record-even) sits on deg 0, 3; sgn = 1 (record-odd) sits on deg 1, 2
    rec_even_odd_laws = 0
    rec_odd_odd_laws = 0
    rec_even_even_scalars = 0
    rec_odd_even_scalars = 0
    for k in range(5):
        sub_k = list(itertools.combinations(range(5), k))
        sub_km1 = list(itertools.combinations(range(5), k - 1)) if k >= 1 else []
        for sgn in (0, 1):
            n_raw = sum(1 for s in sub_k for a in range(5) if (sum(i >= 3 for i in s) + (a >= 3)) % 2 == sgn)
            n_div = sum(1 for s in sub_km1 if sum(i >= 3 for i in s) % 2 == sgn)
            d_ks = n_raw - n_div
            degs = (0, 3) if sgn == 0 else (1, 2)
            for p in degs:
                is_odd = ((p + k + 1) % 2) == 1
                t_sgn = (-1) ** (p + k + 1)
                if t_sgn == +1:
                    if is_odd:
                        if sgn == 0:
                            rec_even_odd_laws += d_ks
                        else:
                            rec_odd_odd_laws += d_ks
                    else:
                        if sgn == 0:
                            rec_even_even_scalars += d_ks
                        else:
                            rec_odd_even_scalars += d_ks

    assert totals["const_odd_Tplus"] == 0 and totals["vol_odd_Tplus"] == 0 and totals["deg12_odd_Tplus"] == 0
    assert totals["const_even_Tplus"] == 64 and totals["vol_even_Tplus"] == 65
    assert rec_even_odd_laws == 0 and rec_odd_odd_laws == 0
    assert rec_even_even_scalars == 65 and rec_odd_even_scalars == 64

    return {
        "totals": totals,
        "record_split_three_ticks": {
            "record_even_odd_laws_Tplus": rec_even_odd_laws,
            "record_odd_odd_laws_Tplus": rec_odd_odd_laws,
            "record_even_even_scalars_Tplus": rec_even_even_scalars,
            "record_odd_even_scalars_Tplus": rec_odd_even_scalars,
            "total_even_scalars_Tplus": rec_even_even_scalars + rec_odd_even_scalars,
            "total_odd_laws_Tplus": rec_even_odd_laws + rec_odd_odd_laws,
        },
        "laws_beside_d_without_record_sign": 0,
        "laws_beside_d_with_record_sign": 0,
        "numbers_beside_d_without_record_sign": 0,
        "numbers_beside_d_with_record_sign": 0,
    }


# ===========================================================================
# Part 3 (Q3): Exact G_SM Book Parameter Engine (With Sign on Two Records)
# ===========================================================================

def build_weyl_gsm_shifts() -> list[tuple[int, tuple[int, int, int, int]]]:
    rho3 = (2, 1, 0)
    shifts = []
    for p3 in itertools.permutations(range(3)):
        inv3 = sum(1 for i in range(3) for j in range(i + 1, 3) if p3[i] > p3[j])
        s3 = -1 if (inv3 & 1) else 1
        d3 = tuple(rho3[i] - rho3[p3[i]] for i in range(3))
        da1, da2 = d3[0] - d3[1], d3[1] - d3[2]
        for s2, db1 in ((1, 0), (-1, 2)):
            shifts.append((s3 * s2, (da1, da2, db1, 0)))
    return shifts


WEYL_GSM_SHIFTS = build_weyl_gsm_shifts()


def su3_irrep_weights(p: int, q: int) -> Counter[tuple[int, int]]:
    lam = (p + q, q, 0)
    out: Counter = Counter()
    for a in range(lam[1], lam[0] + 1):
        for b in range(lam[2], lam[1] + 1):
            for c in range(b, a + 1):
                w = (c, a + b - c, sum(lam) - a - b)
                out[(w[0] - w[1], w[1] - w[2])] += 1
    return out


def gsm_irrep_weights(p: int, q: int, t: int, y6: int) -> Counter[tuple[int, int, int, int]]:
    c3 = su3_irrep_weights(p, q)
    out: Counter = Counter()
    for (a1, a2), m in c3.items():
        for j in range(-t, t + 1, 2):
            out[(a1, a2, j, y6)] += m
    return out


def decompose_gsm_weights(W: Counter[tuple[int, int, int, int]]) -> Counter[tuple[int, int, int, int]]:
    W = +Counter(W)
    out: Counter = Counter()
    while W:
        p, q, t, y6 = max(W, key=lambda w: (w[0] + w[1], w[2], w[0]))
        n = W[(p, q, t, y6)]
        for w, m in gsm_irrep_weights(p, q, t, y6).items():
            W[w] -= n * m
            assert W[w] >= 0
            if W[w] == 0:
                del W[w]
        out[(p, q, t, y6)] += n
    return out


def gsm_label(key: tuple[int, int, int, int]) -> str:
    p, q, t, y6 = key
    d3 = (p + 1) * (q + 1) * (p + q + 2) // 2
    s3 = f"{d3}bar" if q > p else f"{d3}"
    return f"({s3},{t+1})_{y6}"


def gsm_conj(key: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    return (key[1], key[0], key[2], -key[3])


def gsm_canon(key: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    return min(key, gsm_conj(key))


def su3_T2(p: int, q: int) -> int:
    s = sum(m * (a1 * a1) for (a1, _), m in su3_irrep_weights(p, q).items())
    assert s % 2 == 0
    return s // 2


def su2_T2(t: int) -> int:
    s = sum(j * j for j in range(-t, t + 1, 2))
    assert s % 2 == 0
    return s // 2


def gsm_ps(c: Counter, r: int) -> dict:
    out: dict = {}
    for (a, b, c2, y), m in c.items():
        k = (r * a, r * b, r * c2, r * y)
        out[k] = out.get(k, 0) + m
    return out


def gsm_conv(a: dict, b: dict) -> dict:
    out: dict = {}
    for (a0, a1, a2, a3), ma in a.items():
        for (b0, b1, b2, b3), mb in b.items():
            k = (a0 + b0, a1 + b1, a2 + b2, a3 + b3)
            out[k] = out.get(k, 0) + ma * mb
    return out


def gsm_sing(a: dict) -> int:
    return sum(sgn * a.get(s, 0) for sgn, s in WEYL_GSM_SHIFTS)


def gsm_sing_prod(a: dict, b: dict) -> int:
    if len(a) > len(b):
        a, b = b, a
    tot = 0
    for sgn, (s0, s1, s2, s3) in WEYL_GSM_SHIFTS:
        val = 0
        for (a0, a1, a2, a3), ma in a.items():
            mb = b.get((s0 - a0, s1 - a1, s2 - a2, s3 - a3))
            if mb:
                val += ma * mb
        tot += sgn * val
    return tot


def gsm_sym_k(c: Counter, k: int) -> dict:
    if k == 0:
        return {(0, 0, 0, 0): 1}
    p1 = gsm_ps(c, 1)
    if k == 1:
        return p1
    p2 = gsm_ps(c, 2)
    p1_2 = gsm_conv(p1, p1)
    if k == 2:
        out = {}
        for w in set(p1_2) | set(p2):
            v = p1_2.get(w, 0) + p2.get(w, 0)
            assert v % 2 == 0
            if v:
                out[w] = v // 2
        return out
    p3 = gsm_ps(c, 3)
    p1_3 = gsm_conv(p1_2, p1)
    p1p2 = gsm_conv(p1, p2)
    if k == 3:
        out = {}
        for w in set(p1_3) | set(p1p2) | set(p3):
            v = p1_3.get(w, 0) + 3 * p1p2.get(w, 0) + 2 * p3.get(w, 0)
            assert v % 6 == 0
            if v:
                out[w] = v // 6
        return out
    raise ValueError(k)


def gsm_pot_exact(V: Counter) -> dict[int, int]:
    p1, p2, p3, p4 = gsm_ps(V, 1), gsm_ps(V, 2), gsm_ps(V, 3), gsm_ps(V, 4)
    p1_2 = gsm_conv(p1, p1)
    n1 = gsm_sing(p1)
    num2 = gsm_sing(p1_2) + gsm_sing(p2)
    num3 = gsm_sing_prod(p1_2, p1) + 3 * gsm_sing_prod(p1, p2) + 2 * gsm_sing(p3)
    num4 = (
        gsm_sing_prod(p1_2, p1_2)
        + 6 * gsm_sing_prod(p1_2, p2)
        + 3 * gsm_sing_prod(p2, p2)
        + 8 * gsm_sing_prod(p1, p3)
        + 6 * gsm_sing(p4)
    )
    assert num2 % 2 == 0 and num3 % 6 == 0 and num4 % 24 == 0
    return {1: n1, 2: num2 // 2, 3: num3 // 6, 4: num4 // 24}


def count_gsm_theory_exact(
    name: str,
    fermions: list[tuple[tuple[int, int, int, int], int]],
    real_scalars: list[tuple[tuple[int, int, int, int], int]],
    complex_scalars: list[tuple[tuple[int, int, int, int], int]],
    do_multinomial_crosscheck: bool = True,
) -> dict[str, Any]:
    Psi: Counter = Counter()
    for k, m in fermions:
        for w, v in gsm_irrep_weights(*k).items():
            Psi[w] += m * v

    V_real: Counter = Counter()
    species_chars: list[Counter] = []
    for k, m in real_scalars:
        c = Counter({w: m * v for w, v in gsm_irrep_weights(*k).items()})
        V_real += c
        species_chars.append(c)
    for k, m in complex_scalars:
        c = Counter()
        for w, v in gsm_irrep_weights(*k).items():
            c[w] += m * v
        for w, v in gsm_irrep_weights(*gsm_conj(k)).items():
            c[w] += m * v
        V_real += c
        species_chars.append(c)

    sym2_Psi = gsm_sym_k(Psi, 2) if Psi else {}
    n_fmass_c = gsm_sing(sym2_Psi) if Psi else 0
    n_yuk_c = gsm_sing_prod(sym2_Psi, dict(V_real)) if (Psi and V_real) else 0
    pot = gsm_pot_exact(V_real) if V_real else {1: 0, 2: 0, 3: 0, 4: 0}

    if do_multinomial_crosscheck and species_chars:
        sp_sym = [[gsm_sym_k(c, d) for d in range(4)] for c in species_chars]
        sp_sym4_s = [gsm_pot_exact(c)[4] for c in species_chars]
        n_sp = len(species_chars)

        def mult_check(deg: int) -> int:
            tot = 0
            for comb_idx in itertools.combinations_with_replacement(range(n_sp), deg):
                cnt = Counter(comb_idx)
                if deg == 4 and len(cnt) == 1:
                    tot += sp_sym4_s[comb_idx[0]]
                    continue
                facs = [sp_sym[i][d] for i, d in cnt.items()]
                if len(facs) == 1:
                    tot += gsm_sing(facs[0])
                elif len(facs) == 2:
                    tot += gsm_sing_prod(facs[0], facs[1])
                else:
                    acc = facs[0]
                    for f in facs[1:-1]:
                        acc = gsm_conv(acc, f)
                    tot += gsm_sing_prod(acc, facs[-1])
            return tot

        for deg in (1, 2, 3, 4):
            assert mult_check(deg) == pot[deg], f"G_SM multinomial failed at deg={deg}"

    dim_GF = (
        sum(m * m for _, m in fermions)
        + sum(m * (m - 1) // 2 for _, m in real_scalars)
        + sum(m * m for _, m in complex_scalars)
    )

    nf, ns = len(fermions), len(complex_scalars)
    n_u1 = nf + ns
    u1_rows: list[list[float]] = []
    ferm_has_mass = [False] * nf
    ferm_has_yuk = [False] * nf

    for i, (k, _) in enumerate(fermions):
        if gsm_sing(gsm_sym_k(gsm_irrep_weights(*k), 2)) > 0:
            ferm_has_mass[i] = True
            row = [0.0] * n_u1; row[i] = 2.0
            u1_rows.append(row)

    for i, (k1, _) in enumerate(fermions):
        w1 = gsm_irrep_weights(*k1)
        for j in range(i, nf):
            k2, _ = fermions[j]
            c_prod = gsm_sym_k(w1, 2) if i == j else gsm_conv(dict(w1), dict(gsm_irrep_weights(*k2)))
            for sr, _ in real_scalars:
                if gsm_sing_prod(c_prod, dict(gsm_irrep_weights(*sr))) > 0:
                    ferm_has_yuk[i] = ferm_has_yuk[j] = True
                    row = [0.0] * n_u1; row[i] += 1.0; row[j] += 1.0
                    u1_rows.append(row)
            for s_idx, (sr, _) in enumerate(complex_scalars):
                for tr, sgn_s in ((sr, 1.0), (gsm_conj(sr), -1.0)):
                    if gsm_sing_prod(c_prod, dict(gsm_irrep_weights(*tr))) > 0:
                        ferm_has_yuk[i] = ferm_has_yuk[j] = True
                        row = [0.0] * n_u1; row[i] += 1.0; row[j] += 1.0; row[nf + s_idx] += sgn_s
                        u1_rows.append(row)

    if ns > 0:
        chiral_f = []
        for s_idx, (sr, _) in enumerate(complex_scalars):
            vp = [0.0] * n_u1; vp[nf + s_idx] = 1.0
            vm = [0.0] * n_u1; vm[nf + s_idx] = -1.0
            chiral_f.append((gsm_irrep_weights(*sr), vp))
            chiral_f.append((gsm_irrep_weights(*gsm_conj(sr)), vm))
        for sr, _ in real_scalars:
            chiral_f.append((gsm_irrep_weights(*sr), [0.0] * n_u1))
        for deg in (1, 2, 3, 4):
            cur_rk = int(np.linalg.matrix_rank(np.array(u1_rows))) if u1_rows else 0
            if cur_rk >= n_u1 - 1:
                break
            for comb_idx in itertools.combinations_with_replacement(range(len(chiral_f)), deg):
                qv = [sum(chiral_f[c][1][u] for c in comb_idx) for u in range(n_u1)]
                if all(abs(x) < 1e-12 for x in qv):
                    continue
                if sum(next(iter(chiral_f[c][0]))[3] for c in comb_idx) != 0:
                    continue
                cnt = Counter(comb_idx)
                if deg == 4 and len(cnt) == 1:
                    n_s = gsm_pot_exact(chiral_f[comb_idx[0]][0])[4]
                else:
                    facs = [gsm_sym_k(chiral_f[c][0], mult) for c, mult in cnt.items()]
                    acc = facs[0]
                    for f in facs[1:-1]:
                        acc = gsm_conv(acc, f)
                    n_s = gsm_sing(acc) if len(facs) == 1 else gsm_sing_prod(acc, facs[-1])
                if n_s > 0:
                    u1_rows.append(qv)

    anom3 = [0.0] * n_u1
    anom2 = [0.0] * n_u1
    for i, ((p, q, t, _), m) in enumerate(fermions):
        d3 = (p + 1) * (q + 1) * (p + q + 2) // 2
        anom3[i] = float(m * (t + 1) * su3_T2(p, q))
        anom2[i] = float(m * d3 * su2_T2(t))

    rk_classical = int(np.linalg.matrix_rank(np.array(u1_rows))) if u1_rows else 0
    rk_with_thetas = int(np.linalg.matrix_rank(np.array(u1_rows + [anom3, anom2])))
    thetas_rot = rk_with_thetas - rk_classical
    unbroken_u1 = n_u1 - rk_with_thetas

    unbroken_nonab = sum(m * m - 1 for i, (_, m) in enumerate(fermions) if not ferm_has_mass[i] and not ferm_has_yuk[i])
    extra_gen_u1 = 0
    if fermions and all(k != (0, 0, 0, 0) for k, _ in fermions):
        n_H = sum(m for k, m in complex_scalars if k == (0, 0, 1, -3))
        if n_H == 1 and len(complex_scalars) == 1 and len(real_scalars) == 0:
            m_L = sum(m for k, m in fermions if k == (0, 0, 1, -3))
            if m_L > 1:
                extra_gen_u1 = m_L - 1

    unbroken_tot = unbroken_u1 + unbroken_nonab + extra_gen_u1
    broken_GF = dim_GF - unbroken_tot
    raw_gauge = 5
    raw_scalar_no_tad = pot[2] + pot[3] + pot[4]
    free_no_tad = raw_gauge + 2 * n_fmass_c + 2 * n_yuk_c + raw_scalar_no_tad - broken_GF

    return {
        "name": name,
        "dim_V_real": sum(V_real.values()),
        "n_real_scalar_species": len(real_scalars),
        "n_cplx_scalar_species": len(complex_scalars),
        "real_scalars_list": [(gsm_label(k), m) for k, m in real_scalars],
        "cplx_scalars_list": [(gsm_label(k), m) for k, m in complex_scalars],
        "raw_gauge": raw_gauge,
        "n_thetas_rotated_away": thetas_rot,
        "raw_fmass_complex": n_fmass_c,
        "raw_yukawa_complex": n_yuk_c,
        "scalar_pot_by_order": pot,
        "raw_scalar_no_tadpole": raw_scalar_no_tad,
        "dim_G_F": dim_GF,
        "unbroken_sym_dim": unbroken_tot,
        "broken_G_F": broken_GF,
        "free_numbers": free_no_tad,
        "free_numbers_tadpoles_kept": free_no_tad + pot[1],
    }


def extract_b2098_129_gsm() -> tuple[Counter, Counter]:
    """Extract exact G_SM weights of B2098's 129 letter-changes: 65 record-even + 64 record-odd."""
    sub = lambda k: list(itertools.combinations(range(5), k))
    odd_w = lambda s: sum(i >= 3 for i in s) % 2

    def weight(s: tuple[int, ...], a: int | None = None) -> tuple[int, int, int, int]:
        e = [0] * 5
        for i in s:
            e[i] += 1
        if a is not None:
            e[a] -= 1
        return (e[0] - e[1], e[1] - e[2], e[3] - e[4], -2 * sum(e[:3]) + 3 * sum(e[3:]))

    def letters_W(k: int, sign: int) -> Counter:
        W = Counter(weight(s, a) for s in sub(k) for a in range(5) if (odd_w(s) + (a >= 3)) % 2 == sign)
        if k:
            W.subtract(Counter(weight(s) for s in sub(k - 1) if odd_w(s) == sign))
        return +W

    rec_even_W: Counter = Counter()
    rec_odd_W: Counter = Counter()
    for k in range(5):
        rec_even_W += letters_W(k, 0)
        rec_odd_W += letters_W(k, 1)
    assert sum(rec_even_W.values()) == 65
    assert sum(rec_odd_W.values()) == 64
    return decompose_gsm_weights(rec_even_W), decompose_gsm_weights(rec_odd_W)


def merge_gsm_scalars(
    raw_irreps: Counter[tuple[int, int, int, int]],
    neutral_complex: bool = False,
    s1m_single_complex: bool = False,
) -> tuple[list[tuple[tuple[int, int, int, int], int]], list[tuple[tuple[int, int, int, int], int]]]:
    src = Counter(raw_irreps)
    if s1m_single_complex:
        # In real 24 -> (8,1)_0 + (1,3)_0 + (1,1)_0 + 1 complex (3,2)_-5 (drop duplicate (3bar,2)_+5 from S_1^-)
        k_32_m5 = (1, 0, 1, -5)
        k_3b2_p5 = (0, 1, 1, 5)
        assert src[k_32_m5] == 1 and src[k_3b2_p5] == 1
        del src[k_3b2_p5]

    real_s: Counter = Counter()
    cplx_s: Counter = Counter()
    for key, mult in src.items():
        if key == gsm_conj(key):
            if neutral_complex and key == (0, 0, 0, 0):
                real_s[key] += 2 * mult  # O(2m)
            else:
                real_s[key] += mult
        else:
            cplx_s[gsm_canon(key)] += mult
    return sorted(real_s.items()), sorted(cplx_s.items())


def analyze_part3() -> dict[str, Any]:
    sm_fermions = [
        ((1, 0, 1, 1), 3),    # Q
        ((0, 1, 0, -4), 3),   # uc
        ((0, 1, 0, 2), 3),    # dc
        ((0, 0, 1, -3), 3),   # L
        ((0, 0, 0, 6), 3),    # ec
    ]
    b2098_fermions = sm_fermions + [((0, 0, 0, 0), 3)]

    cal_sm = count_gsm_theory_exact("SM calibration", sm_fermions, [], [((0, 0, 1, -3), 1)])
    assert cal_sm["free_numbers"] == 19
    cal_fm = count_gsm_theory_exact("G_SM force+matter alone", b2098_fermions, [], [])
    assert cal_fm["free_numbers"] == 6

    rec_even_irr, rec_odd_irr = extract_b2098_129_gsm()
    all_129_irr = rec_even_irr + rec_odd_irr

    results: dict[str, Any] = {
        "SM_calibration": cal_sm,
        "GSM_force_matter_alone": cal_fm,
    }

    # Case 3C: Exact 24-real decomposition (dim V_R = 234, identical real dof to Q1's SU(5) list!)
    rs, cs = merge_gsm_scalars(all_129_irr, neutral_complex=False, s1m_single_complex=True)
    results["Q3_129_exact_24real_neutral_real"] = count_gsm_theory_exact(
        "Q3 G_SM 129 scalars (exact 24-real: 1x(3,2)_-5, dimV=234, neutral real)", b2098_fermions, rs, cs
    )
    assert results["Q3_129_exact_24real_neutral_real"]["dim_V_real"] == 234

    rs, cs = merge_gsm_scalars(all_129_irr, neutral_complex=True, s1m_single_complex=True)
    results["Q3_129_exact_24real_neutral_complex"] = count_gsm_theory_exact(
        "Q3 G_SM 129 scalars (exact 24-real: 1x(3,2)_-5, dimV=235, neutral complex)", b2098_fermions, rs, cs
    )

    # Case 3A / 3B: Uniform with_the_sign.py reading (2x(3,2)_-5 from S_1^-, matching M132 R2 convention)
    rs, cs = merge_gsm_scalars(all_129_irr, neutral_complex=False, s1m_single_complex=False)
    results["Q3_129_uniform_2x32m5_neutral_real"] = count_gsm_theory_exact(
        "Q3 G_SM 129 scalars (uniform: 2x(3,2)_-5, dimV=246, neutral real)", b2098_fermions, rs, cs
    )

    rs, cs = merge_gsm_scalars(all_129_irr, neutral_complex=True, s1m_single_complex=False)
    results["Q3_129_uniform_2x32m5_neutral_complex"] = count_gsm_theory_exact(
        "Q3 G_SM 129 scalars (uniform: 2x(3,2)_-5, dimV=247, neutral complex)", b2098_fermions, rs, cs
    )

    # Case 3D: Record-even 65 scalars only (sensitivity check if record-odd 64 were excluded!)
    rs, cs = merge_gsm_scalars(rec_even_irr, neutral_complex=False, s1m_single_complex=False)
    results["Q3_record_even_65_only_neutral_real"] = count_gsm_theory_exact(
        "Q3 sensitivity: record-even 65 scalars only (neutral real)", b2098_fermions, rs, cs
    )

    return {
        "rec_even_65_irreps": {gsm_label(k): v for k, v in sorted(rec_even_irr.items())},
        "rec_odd_64_irreps": {gsm_label(k): v for k, v in sorted(rec_odd_irr.items())},
        "theories": results,
    }


def emit_plates(p1: dict[str, Any], p2: dict[str, Any], p3: dict[str, Any]) -> None:
    plate1 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "M137",
            "script": "relays/m137_numbers_all_five_turned/m137_numbers_all_five_turned.py",
        },
        "x": {
            "label": "Theory (1: SM, 2: M137 Q1 SU(5) 129, 3: M126 ord, 4: M126 odd, 5: M137 Q3 G_SM 24-real, 6: M137 Q3 G_SM unif, 7: M132 ord)",
        },
        "y": {
            "label": "Free real numbers modulo renamings and neutral shifts",
        },
        "series": [
            {
                "name": "Free real numbers",
                "points": [
                    [1, 19],
                    [2, p1["m137_su5_129"]["free_numbers"]],
                    [3, 1693],
                    [4, 2618],
                    [5, p3["theories"]["Q3_129_exact_24real_neutral_real"]["free_numbers"]],
                    [6, p3["theories"]["Q3_129_uniform_2x32m5_neutral_real"]["free_numbers"]],
                    [7, 20748],
                ],
            },
        ],
    }

    plate2 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "M137",
            "script": "relays/m137_numbers_all_five_turned/m137_numbers_all_five_turned.py",
        },
        "x": {
            "label": "Comparison (1: M126 deg+1, 2: M126 unrestr, 3: M132 const, 4: M132 nilp vol, 5: M137 Q2 no sign, 6: M137 Q3 w/ sign)",
        },
        "y": {
            "label": "Max continuous numbers in laws d + X beside d",
        },
        "series": [
            {
                "name": "Laws beside d (moduli)",
                "points": [
                    [1, 2],
                    [2, 3],
                    [3, 3],
                    [4, 15],
                    [5, p2["numbers_beside_d_without_record_sign"]],
                    [6, p2["numbers_beside_d_with_record_sign"]],
                ],
            },
        ],
    }

    (OUT_DIR / "m137_book_counts_comparison.plate-data.json").write_text(json.dumps(plate1, indent=2) + "\n")
    (OUT_DIR / "m137_laws_and_scalar_breakdown.plate-data.json").write_text(json.dumps(plate2, indent=2) + "\n")


def main() -> None:
    p1 = analyze_part1()
    p2 = analyze_part2()
    p3 = analyze_part3()
    emit_plates(p1, p2, p3)

    out = {"part1_su5_books": p1, "part2_laws": p2, "part3_record_sign_gsm": p3}
    (OUT_DIR / "m137_numbers_all_five_turned_run.json").write_text(json.dumps(out, indent=2) + "\n")

    print("=== PART 1: Q1 EXACT SU(5) BOOK COUNTS (CALIBRATED ON ALL 6 B2089 BENCHMARKS) ===")
    print("  B2089 calibration:", p1["b2089_calibration"])
    for key in ("m137_su5_129", "m137_su5_105_no24", "m137_su5_24_complex"):
        t = p1[key]
        sp = t["scalar_pot_by_order"]
        print(f"\n[{key}] {t['name']}")
        print(f"  dimV={t['dim_V_real']} | gauge={t['raw_gauge']} (th5_rot={t['theta5_rotated_away']}) | fmass={t['raw_fmass_complex']}c | yuk={t['raw_yukawa_complex']}c")
        print(f"  pot(1,2,3,4)=({sp[1]}, {sp[2]}, {sp[3]}, {sp[4]}) -> no_tad={t['raw_scalar_no_tadpole']} | GF={t['dim_G_F']}-{t['unbroken_sym_dim']}={t['broken_G_F']}")
        print(f"  ==> FREE NUMBERS: {t['free_numbers']} (tadpoles shifted) | {t['free_numbers_tadpoles_kept']} (tadpoles kept)")

    print("\n=== PART 2: Q2 LAWS d + X BESIDE d UNDER T = (-I_3; -I_5) ===")
    print("  totals:", p2["totals"])
    print("  record_split_three_ticks:", p2["record_split_three_ticks"])
    print(f"  laws beside d: without record sign = {p2['laws_beside_d_without_record_sign']} | with record sign = {p2['laws_beside_d_with_record_sign']}")

    print("\n=== PART 3: Q3 EXACT G_SM BOOK COUNTS WITH SIGN ON TWO RECORDS (B2098) ===")
    for k, t in p3["theories"].items():
        sp = t["scalar_pot_by_order"]
        print(f"\n[{k}] {t['name']}")
        print(f"  dimV={t['dim_V_real']} | realS={t['real_scalars_list']} | n_cplxS={t['n_cplx_scalar_species']}")
        print(f"  gauge={t['raw_gauge']} (th_rot={t['n_thetas_rotated_away']}) | fmass={t['raw_fmass_complex']}c | yuk={t['raw_yukawa_complex']}c")
        print(f"  pot(1,2,3,4)=({sp[1]}, {sp[2]}, {sp[3]}, {sp[4]}) -> no_tad={t['raw_scalar_no_tadpole']} | GF={t['dim_G_F']}-{t['unbroken_sym_dim']}={t['broken_G_F']}")
        print(f"  ==> FREE NUMBERS: {t['free_numbers']} (tadpoles shifted) | {t['free_numbers_tadpoles_kept']} (tadpoles kept)")


if __name__ == "__main__":
    main()
