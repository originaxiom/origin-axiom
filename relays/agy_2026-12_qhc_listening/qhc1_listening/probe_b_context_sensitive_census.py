#!/usr/bin/env python3
"""QHC-1 Probe B: Exhaustive Census of Minimal Context-Sensitive (1L & Sym-2L) Rewriting Rules.

Notebook-room pure-listening script (Guardrails 7-11):
- Zero experimental assertions (asserts ONLY on foundational 0L Fibonacci/Thue-Morse sanity benchmarks).
- Zero physics or expectation-proxy vocabulary.
- Exhaustively tabulates ALL 1,296 binary 1L parallel rewriting rules (containing the 36-rule 0L baseline
  and 36-rule contrast-symmetric 1L subfamily) and ALL 1,296 contrast-symmetric 2L parallel rewriting rules.
"""

import json
import math
import pathlib
from collections import Counter
from typing import Dict, List, Tuple

OUT_DIR = pathlib.Path(__file__).resolve().parent
WORDS_LE2 = ["a", "b", "aa", "ab", "ba", "bb"]
SWAP_TAB = str.maketrans("ab", "ba")
PHI = (1.0 + math.sqrt(5.0)) / 2.0


def swap_str(s: str) -> str:
    return s.translate(SWAP_TAB)


def step_1l_cyclic(w: str, rule: Tuple[str, str, str, str]) -> str:
    """Apply 1L rule (r_aa, r_ab, r_ba, r_bb) synchronously on cyclic word w."""
    r_aa, r_ab, r_ba, r_bb = rule
    lut = {("a", "a"): r_aa, ("a", "b"): r_ab, ("b", "a"): r_ba, ("b", "b"): r_bb}
    w_shift = w[1:] + w[0]
    return "".join(lut[pair] for pair in zip(w, w_shift))


def step_2l_sym_cyclic(w: str, rule_a: Tuple[str, str, str, str]) -> str:
    """Apply a<->b-symmetric 2L rule (r_SS, r_SD, r_DS, r_DD) for letter 'a' (letter-swapped for 'b')."""
    r_ss, r_sd, r_ds, r_dd = rule_a
    s_ss, s_sd, s_ds, s_dd = swap_str(r_ss), swap_str(r_sd), swap_str(r_ds), swap_str(r_dd)
    lut = {
        ("a", "a", "a"): r_ss,
        ("a", "a", "b"): r_sd,
        ("b", "a", "a"): r_ds,
        ("b", "a", "b"): r_dd,
        ("b", "b", "b"): s_ss,
        ("b", "b", "a"): s_sd,
        ("a", "b", "b"): s_ds,
        ("a", "b", "a"): s_dd,
    }
    w_l = w[-1] + w[:-1]
    w_r = w[1:] + w[0]
    return "".join(lut[tri] for tri in zip(w_l, w, w_r))


def factor_complexity(w: str, max_n: int = 8) -> List[int]:
    """Exact cyclic factor complexity p(1)..p(max_n)."""
    n = len(w)
    ww = w + w[:max_n]
    return [len({ww[i : i + k] for i in range(n)}) for k in range(1, max_n + 1)]


def reversal_asymmetry(w: str, k: int = 4) -> float:
    """Exact L1/2 reversal asymmetry 0.5 * sum_{|u|=k} |f(u) - f(u^rev)| on cyclic word w."""
    n = len(w)
    if n < k:
        return 0.0
    ww = w + w[: k - 1]
    cnt = Counter(ww[i : i + k] for i in range(n))
    inv_n = 1.0 / n
    seen = set()
    acc = 0.0
    for u, c_u in cnt.items():
        if u in seen:
            continue
        ur = u[::-1]
        seen.add(u)
        seen.add(ur)
        if u != ur:
            acc += abs(c_u - cnt.get(ur, 0)) * inv_n
    return round(acc, 6)


def classify_rule(step_fn, rule, seed: str = "aabbabbaa", max_steps: int = 24, len_cap: int = 1024) -> Dict:
    w = seed
    lengths = [len(w)]
    seen_const = {}
    cycle_period = 0
    for t in range(1, max_steps + 1):
        nw = step_fn(w, rule)
        lengths.append(len(nw))
        w = nw
        if len(w) >= len_cap:
            break
        if len(w) == len(seed) and t <= 20:
            if w in seen_const:
                cycle_period = t - seen_const[w]
                break
            seen_const[w] = t

    # Estimate growth law cleanly from tail of lengths:
    if len(lengths) >= 4 and lengths[-1] == lengths[-2] == lengths[-3]:
        g_class = "const_len"
        ratio = 1.0
    else:
        r_last = lengths[-1] / lengths[-2]
        r_prev = lengths[-2] / lengths[-3] if len(lengths) >= 3 else r_last
        ratio = round(r_last, 5)
        if abs(r_last - 1.0) < 0.03 and r_last <= r_prev + 0.005:
            g_class = "subexp_linear"
        elif abs(r_last - 2.0) < 0.015:
            g_class = "exp_int2"
        elif abs(r_last - PHI) < 0.015:
            g_class = "exp_golden"
        else:
            g_class = "exp_other"

    # For const_len rules, run a standard length-64 symmetric palindrome seed to inspect CA complexity (capped at len_cap):
    if g_class == "const_len":
        w_eval = ("ab" * 16) + ("ba" * 16)  # length 64 palindrome
        for _ in range(32):
            w_eval = step_fn(w_eval, rule)
            if len(w_eval) >= len_cap:
                break
        p_vec = factor_complexity(w_eval, 8)
        rev4 = reversal_asymmetry(w_eval, 4)
        a_dens = round(w_eval.count("a") / len(w_eval), 5)
    else:
        p_vec = factor_complexity(w, 8) if len(w) >= 16 else [0] * 8
        rev4 = reversal_asymmetry(w, 4) if len(w) >= 16 else 0.0
        a_dens = round(w.count("a") / len(w), 5)

    # Complexity class:
    if p_vec[0] <= 1:
        c_class = "trivial_const"
    elif p_vec[7] <= 8 and p_vec[7] <= p_vec[6]:
        c_class = "periodic"
    elif p_vec == [2, 3, 4, 5, 6, 7, 8, 9]:
        c_class = "sturmian_n_plus_1"
    elif p_vec[7] <= 24:
        c_class = "low_aperiodic"
    elif p_vec[7] <= 80:
        c_class = "mid_complex"
    else:
        c_class = "high_complex"

    # Measure single-flip damage spread on growing non-trivial rules:
    damage_frac = 0.0
    damage_len_diff = 0
    if g_class != "const_len" and c_class not in ("trivial_const", "periodic"):
        # Build a base word of length ~100..400:
        wb = seed
        for _ in range(10):
            if len(wb) >= 96:
                break
            wb = step_fn(wb, rule)
        mid = len(wb) // 2
        wp = wb[:mid] + ("b" if wb[mid] == "a" else "a") + wb[mid + 1 :]
        for _ in range(4):
            if max(len(wb), len(wp)) > 1200:
                break
            wb = step_fn(wb, rule)
            wp = step_fn(wp, rule)
        # Compute untouched common prefix & common suffix (aligned from ends away from middle flip):
        m_len = min(len(wb), len(wp))
        pref = 0
        while pref < m_len and wb[pref] == wp[pref]:
            pref += 1
        suff = 0
        while suff < m_len - pref and wb[-1 - suff] == wp[-1 - suff]:
            suff += 1
        damaged = max(len(wb), len(wp)) - pref - suff
        damage_frac = round(damaged / max(len(wb), len(wp)), 4)
        damage_len_diff = len(wp) - len(wb)

    return {
        "rule": list(rule),
        "growth_class": g_class,
        "growth_ratio": ratio,
        "final_len": len(w),
        "lengths_tail": lengths[-5:],
        "p_1_to_8": p_vec,
        "complex_class": c_class,
        "rev_asym_4": rev4,
        "a_density": a_dens,
        "damage_frac_4step": damage_frac,
        "damage_len_diff": damage_len_diff,
    }


def verify_0l_sanity() -> None:
    """Foundational sanity benchmarks on embedded 0L Fibonacci and Thue-Morse rules."""
    fib_rule = ("ab", "ab", "a", "a")
    w = "aba"
    lens = [len(w)]
    for _ in range(14):
        w = step_1l_cyclic(w, fib_rule)
        lens.append(len(w))
    assert lens[:8] == [3, 5, 8, 13, 21, 34, 55, 89]
    assert factor_complexity(w, 8) == [2, 3, 4, 5, 6, 7, 8, 9]
    assert reversal_asymmetry(w, 4) == 0.0

    tm_rule = ("ab", "ab", "ba", "ba")
    wt = "abba"
    for _ in range(9):
        wt = step_1l_cyclic(wt, tm_rule)
    assert len(wt) == 4 * (2**9)
    assert reversal_asymmetry(wt, 4) == 0.0


def main() -> None:
    verify_0l_sanity()

    # B1: Exhaustive 1,296 1L rules
    b1_all = []
    for r_aa in WORDS_LE2:
        for r_ab in WORDS_LE2:
            for r_ba in WORDS_LE2:
                for r_bb in WORDS_LE2:
                    rule = (r_aa, r_ab, r_ba, r_bb)
                    rec = classify_rule(step_1l_cyclic, rule)
                    rec["is_0L"] = (r_aa == r_ab) and (r_ba == r_bb)
                    rec["is_contrast_sym"] = (r_bb == swap_str(r_aa)) and (r_ba == swap_str(r_ab))
                    b1_all.append(rec)

    # B2: Exhaustive 1,296 contrast-symmetric 2L rules
    b2_all = []
    for r_ss in WORDS_LE2:
        for r_sd in WORDS_LE2:
            for r_ds in WORDS_LE2:
                for r_dd in WORDS_LE2:
                    rule = (r_ss, r_sd, r_ds, r_dd)
                    rec = classify_rule(step_2l_sym_cyclic, rule)
                    rec["is_0L_sym"] = (r_ss == r_sd == r_ds == r_dd)
                    rec["is_1L_sym"] = (r_ss == r_ds) and (r_sd == r_dd)
                    b2_all.append(rec)

    def summarize(tag: str, rows: List[Dict]) -> None:
        print(f"\n=== {tag} (N={len(rows)}) ===")
        gc = Counter((r["growth_class"], r["complex_class"]) for r in rows)
        for k, v in sorted(gc.items(), key=lambda kv: -kv[1]):
            print(f"  {k[0]:15s} | {k[1]:18s} : {v:4d}")

        # Highlight growing non-periodic rules with (a) non-0L irrational growth, (b) spontaneous reversal asymmetry > 0,
        # or (c) localized/sharp causal damage cone (0 < damage_frac < 0.35):
        growing_np = [r for r in rows if r["growth_class"] != "const_len" and r["complex_class"] not in ("trivial_const", "periodic")]
        chiral_grow = [r for r in growing_np if r["rev_asym_4"] > 0.01]
        exp_other = [r for r in growing_np if r["growth_class"] == "exp_other"]
        subexp_grow = [r for r in growing_np if r["growth_class"] == "subexp_linear"]
        sturm_like = [r for r in growing_np if r["complex_class"] == "sturmian_n_plus_1"]
        low_aper = [r for r in growing_np if r["complex_class"] == "low_aperiodic"]
        sharp_cone = [r for r in growing_np if 0.0 < r["damage_frac_4step"] < 0.25]
        print(
            f"  Growing non-periodic={len(growing_np)} | Sturmian={len(sturm_like)} | low_aper={len(low_aper)} | "
            f"exp_other={len(exp_other)} | subexp={len(subexp_grow)} | spontaneous_chiral={len(chiral_grow)} | sharp_cone={len(sharp_cone)}"
        )

        # Print distinct growth ratios among exp_other:
        if exp_other:
            ratio_bins = Counter(round(r["growth_ratio"], 3) for r in exp_other)
            print("  Distinct exp_other growth ratios (top 12):", ratio_bins.most_common(12))
            for ex in sorted(exp_other, key=lambda d: (-d["rev_asym_4"], d["p_1_to_8"][7]))[:10]:
                print(
                    f"    EXP_OTHER {ex['rule']} lam={ex['growth_ratio']:.4f} p={ex['p_1_to_8']} "
                    f"rev4={ex['rev_asym_4']:.4f} a_dens={ex['a_density']:.4f} dmg={ex['damage_frac_4step']:.4f}"
                )
        if chiral_grow:
            print("  Top spontaneous reversal-breaking growing non-periodic rules (from palindrome 'abba'):")
            for ex in sorted(chiral_grow, key=lambda d: (-d["rev_asym_4"], d["p_1_to_8"][7]))[:12]:
                print(
                    f"    CHIRAL    {ex['rule']} g={ex['growth_class']:10s} lam={ex['growth_ratio']:.4f} "
                    f"p={ex['p_1_to_8']} rev4={ex['rev_asym_4']:.4f} a_dens={ex['a_density']:.4f} dmg={ex['damage_frac_4step']:.4f}"
                )
        if subexp_grow:
            print("  Sub-exponential growing non-periodic rules (top 8):")
            for ex in subexp_grow[:8]:
                print(
                    f"    SUBEXP    {ex['rule']} lens_tail={ex['lengths_tail']} p={ex['p_1_to_8']} "
                    f"rev4={ex['rev_asym_4']:.4f} dmg={ex['damage_frac_4step']:.4f}"
                )

    summarize("B1a: EMBEDDED 0L BASELINE", [r for r in b1_all if r["is_0L"]])
    summarize("B1b: CONTRAST-SYMMETRIC 1L SUBFAMILY", [r for r in b1_all if r["is_contrast_sym"] and not r["is_0L"]])
    summarize("B1c: ALL GENUINELY CONTEXT-SENSITIVE 1L RULES", [r for r in b1_all if not r["is_0L"]])
    summarize("B2: ALL CONTRAST-SYMMETRIC 2L RULES", [r for r in b2_all if not r["is_0L_sym"]])

    out = {
        "probe": "QHC1-B",
        "b1_count": len(b1_all),
        "b2_count": len(b2_all),
        "b1_all": b1_all,
        "b2_all": b2_all,
    }
    (OUT_DIR / "probe_b_raw.json").write_text(json.dumps(out) + "\n", encoding="utf-8")
    print("\nWrote probe_b_raw.json cleanly.")


if __name__ == "__main__":
    main()
