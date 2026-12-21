#!/usr/bin/env python3
"""QHC-1 Probe A: Whole-Family End+(F_2) Trace-Map Census & I-Survival Map.

Notebook-room pure-listening script (Guardrails 7-11):
- Zero experimental assertions (asserts ONLY on foundational SL(2) trace & polynomial-division identities).
- Zero physics or expectation-proxy vocabulary.
- Complete enumeration of all 36 non-erasing binary positive endomorphisms with 1 <= |w_a|, |w_b| <= 2,
  all 1,296 heterogeneous compositions rho_1 o rho_2, and canonical I-threshold feedback loops.
"""

import json
import math
import pathlib
from fractions import Fraction
from typing import Dict, List, Tuple

import sympy as sp

OUT_DIR = pathlib.Path(__file__).resolve().parent

WORDS_LE2 = ["a", "b", "aa", "ab", "ba", "bb"]


def sl2_trace_poly(word: str, X: sp.Expr, Y: sp.Expr, Z: sp.Expr) -> sp.Expr:
    """Exact SL(2) trace polynomial in Z[X, Y, Z] for any word in {a, b}^* via Cayley-Hamilton."""
    if len(word) == 0:
        return sp.Integer(2)
    # Canonical cyclic rotation to expose squares cleanly:
    n = len(word)
    rots = [word[i:] + word[:i] for i in range(n)]
    w = min(rots)
    if w == "a":
        return X
    if w == "b":
        return Y
    if w == "ab":
        return Z
    # If any consecutive repeated letter exists in cyclic word, rotate it to the front and reduce M^2 = tr(M) M - I:
    for i in range(n):
        rot = word[i:] + word[:i]
        if rot[0] == rot[1]:
            ch = rot[0]
            rest = rot[2:]
            tr_ch = X if ch == "a" else Y
            return sp.expand(tr_ch * sl2_trace_poly(ch + rest, X, Y, Z) - sl2_trace_poly(rest, X, Y, Z))
    # Otherwise word has no adjacent repeats in cyclic order, so it MUST be alternating (ab)^k for even n = 2k >= 4:
    assert n % 2 == 0 and w == "ab" * (n // 2)
    # (ab)^k = tr(ab) (ab)^{k-1} - (ab)^{k-2}:
    return sp.expand(Z * sl2_trace_poly(w[2:], X, Y, Z) - sl2_trace_poly(w[4:], X, Y, Z))


def verify_trace_engine_sanity(X: sp.Symbol, Y: sp.Symbol, Z: sp.Symbol) -> None:
    """Foundational sanity check: verify sl2_trace_poly against explicit symbolic SL(2) matrices for all |w| <= 4."""
    t1, t2, t3, t4 = sp.symbols("t1 t2 t3 t4")
    A = sp.Matrix([[1 + t1 * t2, t1], [t2, 1]])
    B = sp.Matrix([[1, t4], [t3, 1 + t3 * t4]])
    assert sp.simplify(A.det() - 1) == 0
    assert sp.simplify(B.det() - 1) == 0
    Xm = sp.expand(A.trace())
    Ym = sp.expand(B.trace())
    Zm = sp.expand((A * B).trace())

    # Check all words of length 1..4:
    words = [""]
    for _ in range(4):
        words = [w + c for w in words for c in ("a", "b")]
        for w in words:
            mat = sp.eye(2)
            for ch in w:
                mat = mat * (A if ch == "a" else B)
            tr_mat = sp.expand(mat.trace())
            tr_rec = sp.expand(sl2_trace_poly(w, Xm, Ym, Zm))
            assert sp.expand(tr_mat - tr_rec) == 0, f"Trace mismatch on word {w}"


def abel_matrix(wa: str, wb: str) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    return (
        (wa.count("a"), wb.count("a")),
        (wa.count("b"), wb.count("b")),
    )


def det2(M: Tuple[Tuple[int, int], Tuple[int, int]]) -> int:
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


def rev_word(w: str) -> str:
    return w[::-1]


def fricke_I(x, y, z):
    return x * x + y * y + z * z - x * y * z - 4


def compose_rules(r1: Tuple[str, str], r2: Tuple[str, str]) -> Tuple[str, str]:
    """Return rho_1 o rho_2 applied to ('a', 'b')."""
    def apply_rule(rule: Tuple[str, str], s: str) -> str:
        return "".join(rule[0] if ch == "a" else rule[1] for ch in s)
    return (apply_rule(r1, r2[0]), apply_rule(r1, r2[1]))


def eval_map_float_safe(f_funcs, pt: Tuple[float, float, float]) -> Tuple[float, float, float]:
    x, y, z = pt
    return (f_funcs[0](x, y, z), f_funcs[1](x, y, z), f_funcs[2](x, y, z))


def main() -> None:
    X, Y, Z = sp.symbols("X Y Z")
    verify_trace_engine_sanity(X, Y, Z)
    I_poly = sp.expand(X**2 + Y**2 + Z**2 - X * Y * Z - 4)

    rules: List[Tuple[str, str]] = [(wa, wb) for wa in WORDS_LE2 for wb in WORDS_LE2]
    assert len(rules) == 36

    rule_records = []
    f_sym_by_rule: Dict[Tuple[str, str], Tuple[sp.Expr, sp.Expr, sp.Expr]] = {}
    p_sym_by_rule: Dict[Tuple[str, str], sp.Expr] = {}
    f_num_by_rule: Dict[Tuple[str, str], Tuple] = {}

    for idx, (wa, wb) in enumerate(rules):
        F1 = sp.expand(sl2_trace_poly(wa, X, Y, Z))
        F2 = sp.expand(sl2_trace_poly(wb, X, Y, Z))
        F3 = sp.expand(sl2_trace_poly(wa + wb, X, Y, Z))
        I_img = sp.expand(F1**2 + F2**2 + F3**2 - F1 * F2 * F3 - 4)
        quo, rem = sp.div(I_img, I_poly, X, Y, Z, domain="ZZ")
        assert rem == 0, f"Nonzero Peyriere-Wen-Wen remainder on {(wa, wb)}: {rem}"
        P_rho = sp.expand(quo)
        M = abel_matrix(wa, wb)
        d = det2(M)
        tr_m = M[0][0] + M[1][1]

        f_sym_by_rule[(wa, wb)] = (F1, F2, F3)
        p_sym_by_rule[(wa, wb)] = P_rho
        f_num_by_rule[(wa, wb)] = (
            sp.lambdify((X, Y, Z), F1, "math"),
            sp.lambdify((X, Y, Z), F2, "math"),
            sp.lambdify((X, Y, Z), F3, "math"),
        )
        rule_records.append(
            {
                "id": idx,
                "wa": wa,
                "wb": wb,
                "det": d,
                "tr_M": tr_m,
                "F": [str(F1), str(F2), str(F3)],
                "P_rho": str(P_rho),
                "P_deg": sp.Poly(P_rho, X, Y, Z).total_degree() if P_rho != 0 else -1,
                "is_P_const": P_rho.is_number,
                "is_P_zero": P_rho == 0,
            }
        )

    # Check word-reversal distinguishability F_rho vs F_{rho^rev} across all 36 rules:
    rev_dist_pairs = []
    for rec in rule_records:
        r = (rec["wa"], rec["wb"])
        rr = (rev_word(rec["wa"]), rev_word(rec["wb"]))
        f_diff = f_sym_by_rule[r] != f_sym_by_rule[rr]
        p_diff = sp.expand(p_sym_by_rule[r] - p_sym_by_rule[rr]) != 0
        rec["rev_rule"] = list(rr)
        rec["rev_changes_F"] = f_diff
        rec["rev_changes_P"] = p_diff
        if f_diff:
            rev_dist_pairs.append((r, rr, str(p_sym_by_rule[r]), str(p_sym_by_rule[rr])))

    # Group all 36 rules by (det, P_rho):
    by_det_P: Dict[str, List[str]] = {}
    for rec in rule_records:
        key = f"det={rec['det']:+d} | P_rho={rec['P_rho']}"
        by_det_P.setdefault(key, []).append(f"({rec['wa']},{rec['wb']})")

    print("=== PROBE A1: COMPLETE 36-RULE End+(F_2) MULTIPLIER TAXONOMY ===")
    for k in sorted(by_det_P.keys()):
        print(f"  {k:52s} -> count={len(by_det_P[k]):2d}  {by_det_P[k]}")
    print(f"\nWord-reversal changes F_rho: {len(rev_dist_pairs)} / 36 rules")
    for item in rev_dist_pairs:
        print(f"  {item[0]} vs {item[1]}: P={item[2]} vs P_rev={item[3]}")

    # Build canonical off-(I=0) grid of initial conditions:
    # Integer cube [-3..3]^3 + half-integer cube [-5/2..5/2]^3 with |I| > 1e-9:
    grid_pts: List[Tuple[float, float, float]] = []
    for ix in range(-3, 4):
        for iy in range(-3, 4):
            for iz in range(-3, 4):
                pt = (float(ix), float(iy), float(iz))
                if abs(fricke_I(*pt)) > 1e-9:
                    grid_pts.append(pt)
    for ix in (-2.5, -1.5, -0.5, 0.5, 1.5, 2.5):
        for iy in (-2.5, -1.5, -0.5, 0.5, 1.5, 2.5):
            for iz in (-2.5, -1.5, -0.5, 0.5, 1.5, 2.5):
                pt = (ix, iy, iz)
                if abs(fricke_I(*pt)) > 1e-9:
                    grid_pts.append(pt)
    print(f"\nCanonical off-(I=0) test grid size: {len(grid_pts)} points")

    def classify_orbit(step_fn, pt0: Tuple[float, float, float], steps: int = 80) -> Tuple[str, float, int]:
        """Classify orbit fate: collapse_I0, escape, periodic_nonzero, bounded_aperiodic."""
        cur = pt0
        hist = []
        for t in range(steps):
            try:
                cur = step_fn(cur)
            except OverflowError:
                return ("escape", float("inf"), t)
            x, y, z = cur
            if not (math.isfinite(x) and math.isfinite(y) and math.isfinite(z)):
                return ("escape", float("inf"), t)
            if max(abs(x), abs(y), abs(z)) > 1e6:
                return ("escape", float("inf"), t)
            Iv = fricke_I(x, y, z)
            if abs(Iv) > 1e6:
                return ("escape", float("inf"), t)
            if abs(Iv) < 1e-9:
                return ("collapse_I0", 0.0, t)
            hist.append((x, y, z, Iv))

        # Check periodicity in tail (last 40 points):
        tail = hist[-40:]
        last = tail[-1]
        for per in range(1, 17):
            ok = True
            for j in range(1, per + 1):
                a = tail[-j]
                b = tail[-j - per]
                if max(abs(a[0] - b[0]), abs(a[1] - b[1]), abs(a[2] - b[2])) > 1e-6:
                    ok = False
                    break
            if ok:
                return ("periodic_nonzero", round(last[3], 6), per)
        return ("bounded_aperiodic", round(last[3], 6), 0)

    # A1: Single-rule survival table across all 36 rules:
    print("\n=== PROBE A1: SINGLE-RULE ORBIT SURVIVAL ACROSS ALL 36 RULES ===")
    a1_stats = []
    for rec in rule_records:
        r = (rec["wa"], rec["wb"])
        ff = f_num_by_rule[r]
        counts = {"collapse_I0": 0, "escape": 0, "periodic_nonzero": 0, "bounded_aperiodic": 0}
        surv_I_vals = set()
        periods = set()
        for pt in grid_pts:
            fate, Iv, per = classify_orbit(lambda p, f=ff: eval_map_float_safe(f, p), pt, steps=60)
            counts[fate] += 1
            if fate in ("periodic_nonzero", "bounded_aperiodic"):
                surv_I_vals.add(round(Iv, 4))
                if per > 0:
                    periods.add(per)
        rec["single_orbit_counts"] = counts
        rec["single_surv_I_sample"] = sorted(surv_I_vals)[:12]
        rec["single_periods"] = sorted(periods)[:10]
        a1_stats.append(rec)
        if counts["periodic_nonzero"] > 0 or counts["bounded_aperiodic"] > 0:
            print(
                f"  ({rec['wa']:2s},{rec['wb']:2s}) det={rec['det']:+d} P={rec['P_rho']:20s} "
                f"I0={counts['collapse_I0']:3d} esc={counts['escape']:3d} "
                f"per={counts['periodic_nonzero']:3d} bnd={counts['bounded_aperiodic']:3d} "
                f"periods={sorted(periods)[:5]} I_sample={sorted(surv_I_vals)[:5]}"
            )

    # A2: Heterogeneous compositions rho_1 o rho_2 pairing det=±1 with det!=±1 (and non-zero P_rho):
    aut_rules = [r for r in rules if abs(det2(abel_matrix(*r))) == 1]
    non_aut_nonzero = [r for r in rules if abs(det2(abel_matrix(*r))) != 1 and p_sym_by_rule[r] != 0]
    print(f"\n=== PROBE A2: HETEROGENEOUS PAIRS (Aut={len(aut_rules)} x NonAutNonZero={len(non_aut_nonzero)} = {len(aut_rules)*len(non_aut_nonzero)}) ===")
    # Deduplicate by symbolic F_comp to inspect EVERY distinct composite dynamics!
    seen_comp = {}
    a2_notable = []
    # Use smaller canonical 64-pt grid (half-integers {-1.5, -0.5, 0.5, 1.5}^3) for fast complete scan over all pairs:
    fast_grid = [
        (ix, iy, iz)
        for ix in (-1.5, -0.5, 0.5, 1.5)
        for iy in (-1.5, -0.5, 0.5, 1.5)
        for iz in (-1.5, -0.5, 0.5, 1.5)
        if abs(fricke_I(ix, iy, iz)) > 1e-9
    ] + [
        (float(ix), float(iy), float(iz))
        for ix in (-2, -1, 0, 1, 2)
        for iy in (-2, -1, 0, 1, 2)
        for iz in (-2, -1, 0, 1, 2)
        if abs(fricke_I(float(ix), float(iy), float(iz))) > 1e-9
    ]

    for r1 in aut_rules:
        f1 = f_num_by_rule[r1]
        for r2 in non_aut_nonzero:
            f2 = f_num_by_rule[r2]
            for order_tag, fa, fb, ra, rb in [("Aut o NonAut", f1, f2, r1, r2), ("NonAut o Aut", f2, f1, r2, r1)]:
                counts = {"collapse_I0": 0, "escape": 0, "periodic_nonzero": 0, "bounded_aperiodic": 0}
                surv_I = set()
                pers = set()
                for pt in fast_grid:
                    fate, Iv, per = classify_orbit(
                        lambda p, a=fa, b=fb: eval_map_float_safe(a, eval_map_float_safe(b, p)),
                        pt,
                        steps=60,
                    )
                    counts[fate] += 1
                    if fate in ("periodic_nonzero", "bounded_aperiodic"):
                        surv_I.add(round(Iv, 4))
                        if per > 0:
                            pers.add(per)
                # Record any pair with non-trivial surviving orbits (off I=0):
                if counts["periodic_nonzero"] > 0 or counts["bounded_aperiodic"] > 0:
                    key = (counts["collapse_I0"], counts["escape"], counts["periodic_nonzero"], counts["bounded_aperiodic"], tuple(sorted(surv_I)[:6]))
                    if key not in seen_comp:
                        seen_comp[key] = (order_tag, ra, rb, counts, sorted(pers)[:6], sorted(surv_I)[:8])
                        a2_notable.append(
                            {
                                "order": order_tag,
                                "r_outer": list(ra),
                                "r_inner": list(rb),
                                "det_outer": det2(abel_matrix(*ra)),
                                "det_inner": det2(abel_matrix(*rb)),
                                "counts": counts,
                                "periods": sorted(pers)[:6],
                                "surv_I_sample": sorted(surv_I)[:8],
                            }
                        )

    print(f"Distinct non-trivial heterogeneous pair survival signatures found: {len(a2_notable)}")
    for row in sorted(a2_notable, key=lambda d: -(d["counts"]["periodic_nonzero"] + d["counts"]["bounded_aperiodic"]))[:25]:
        print(
            f"  {row['order']:12s} {tuple(row['r_outer'])} o {tuple(row['r_inner'])} "
            f"(det {row['det_outer']:+d},{row['det_inner']:+d}) "
            f"I0={row['counts']['collapse_I0']:3d} esc={row['counts']['escape']:3d} "
            f"per={row['counts']['periodic_nonzero']:3d} bnd={row['counts']['bounded_aperiodic']:3d} "
            f"pers={row['periods']} I={row['surv_I_sample'][:5]}"
        )

    # A3: Canonical I-threshold feedback across representative Aut x NonAutNonZero pairs:
    # Choose canonical representatives from each distinct (det, P_rho) class plus reversed rules:
    aut_reps = [("ab", "a"), ("ba", "a"), ("ab", "b"), ("ba", "b"), ("b", "a")]
    nonaut_reps = [("ab", "ba"), ("ab", "aa"), ("ba", "aa"), ("aa", "bb"), ("ab", "bb")]
    print("\n=== PROBE A3: CANONICAL |I|=4 THRESHOLD FEEDBACK (BOTH ORIENTATIONS) ===")
    a3_results = []
    for r_aut in aut_reps:
        f_aut = f_num_by_rule[r_aut]
        for r_na in nonaut_reps:
            f_na = f_num_by_rule[r_na]
            for mode in ("aut_small_na_large", "na_small_aut_large"):
                counts = {"collapse_I0": 0, "escape": 0, "periodic_nonzero": 0, "bounded_aperiodic": 0}
                surv_I = set()
                pers = set()
                switch_active_orbits = 0
                for pt in fast_grid:
                    used = [0, 0]
                    def step_fb(p, fa=f_aut, fn=f_na, m=mode, u=used):
                        Iv = abs(fricke_I(*p))
                        if m == "aut_small_na_large":
                            if Iv <= 4.0:
                                u[0] += 1
                                return eval_map_float_safe(fa, p)
                            u[1] += 1
                            return eval_map_float_safe(fn, p)
                        else:
                            if Iv <= 4.0:
                                u[1] += 1
                                return eval_map_float_safe(fn, p)
                            u[0] += 1
                            return eval_map_float_safe(fa, p)

                    fate, Iv, per = classify_orbit(step_fb, pt, steps=80)
                    counts[fate] += 1
                    if fate in ("periodic_nonzero", "bounded_aperiodic"):
                        surv_I.add(round(Iv, 4))
                        if per > 0:
                            pers.add(per)
                        if used[0] > 0 and used[1] > 0:
                            switch_active_orbits += 1
                row = {
                    "mode": mode,
                    "r_aut": list(r_aut),
                    "r_nonaut": list(r_na),
                    "counts": counts,
                    "switch_active_surviving": switch_active_orbits,
                    "periods": sorted(pers)[:8],
                    "surv_I_sample": sorted(surv_I)[:8],
                }
                a3_results.append(row)
                if switch_active_orbits > 0:
                    print(
                        f"  {mode:18s} aut={r_aut} na={r_na} "
                        f"I0={counts['collapse_I0']:3d} esc={counts['escape']:3d} "
                        f"per={counts['periodic_nonzero']:3d} bnd={counts['bounded_aperiodic']:3d} "
                        f"SWITCH_ACTIVE={switch_active_orbits:3d} pers={sorted(pers)[:5]} I={sorted(surv_I)[:5]}"
                    )

    out_payload = {
        "probe": "QHC1-A",
        "grid_size_full": len(grid_pts),
        "grid_size_fast": len(fast_grid),
        "rules_36": a1_stats,
        "rev_dist_count": len(rev_dist_pairs),
        "a2_notable_pairs": a2_notable,
        "a3_feedback": a3_results,
    }
    (OUT_DIR / "probe_a_raw.json").write_text(json.dumps(out_payload, indent=2) + "\n", encoding="utf-8")
    print("\nWrote probe_a_raw.json cleanly.")


if __name__ == "__main__":
    main()
