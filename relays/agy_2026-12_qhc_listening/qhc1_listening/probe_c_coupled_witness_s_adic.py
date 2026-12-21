#!/usr/bin/env python3
"""QHC-1 Probe C: Exhaustive Census of Active Coupled (Substitution Pool S, Internal Witness T) Loops.

Notebook-room pure-listening script (Guardrails 7-11):
- Zero experimental assertions (asserts ONLY on foundational exact 4x4 pair-matrix & local-window identities).
- Zero physics or expectation-proxy vocabulary.
- Enumerates:
  C1: All 6 distinct 2-rule switches x all 256 2-state transition tables = 1,536 local-contrast coupled
      witness loops per pool (S1 invertible chiral, S2 mixed preserving+cancelling), across BOTH cursor
      advance rules (origin-stay vs +1 causal-step), running exact 200-step local-window tracking!
  C2: Complete global contrast-imbalance feedback maps (reading sign(#ab - #ba) & sign(#same - #diff)
      and 4-way pair argmax via exact 4x4 arbitrary-precision integer pair-transition matrices to T=200),
      plus 2-state memory extensions.
- Strictly separates eventually periodic directive cycles (baseline!) from genuinely APERIODIC self-driven
  directive sequences, and computes exact word complexity p(n), reversal asymmetry, and Yoneda/Myhill-Nerode
  minimal state quotients.
"""

import itertools
import json
import pathlib
from collections import Counter
from typing import Dict, List, Tuple

OUT_DIR = pathlib.Path(__file__).resolve().parent

PAIRS = ("aa", "ab", "ba", "bb")
PAIR_IDX = {p: i for i, p in enumerate(PAIRS)}

POOLS = {
    "S1_invertible_chiral": [
        ("ab", "a"),
        ("ba", "a"),
        ("b", "ba"),
        ("b", "ab"),
    ],
    "S2_mixed_cancelling": [
        ("ab", "a"),
        ("ba", "a"),
        ("ab", "ba"),
        ("ab", "aa"),
    ],
}


def apply_sub(w: str, rule: Tuple[str, str]) -> str:
    ra, rb = rule
    return "".join(ra if ch == "a" else rb for ch in w)


def pair_matrix_4x4(rule: Tuple[str, str]) -> List[List[int]]:
    """Exact 4x4 integer transition matrix M[new_pair][old_pair] on cyclic 2-letter counts."""
    M = [[0] * 4 for _ in range(4)]
    for j, old_p in enumerate(PAIRS):
        img_x = rule[0] if old_p[0] == "a" else rule[1]
        img_y = rule[0] if old_p[1] == "a" else rule[1]
        # Internal pairs of img_x:
        for k in range(len(img_x) - 1):
            p_int = img_x[k : k + 2]
            M[PAIR_IDX[p_int]][j] += 1
        # Boundary junction pair (last of img_x, first of img_y):
        p_junc = img_x[-1] + img_y[0]
        M[PAIR_IDX[p_junc]][j] += 1
    return M


def mat_vec4(M: List[List[int]], v: List[int]) -> List[int]:
    return [sum(M[i][j] * v[j] for j in range(4)) for i in range(4)]


def cyclic_pair_counts(w: str) -> List[int]:
    n = len(w)
    cnt = [0, 0, 0, 0]
    for i in range(n):
        p = w[i] + (w[i + 1] if i + 1 < n else w[0])
        cnt[PAIR_IDX[p]] += 1
    return cnt


def verify_foundational_sanity() -> None:
    """Assert exact 4x4 pair-matrix agreement and exact local-window tracking against full-string expansion."""
    for pool_name, pool in POOLS.items():
        w = "abbaababa"
        v = cyclic_pair_counts(w)
        for rule in pool:
            M = pair_matrix_4x4(rule)
            w2 = apply_sub(w, rule)
            v2 = mat_vec4(M, v)
            assert v2 == cyclic_pair_counts(w2), f"4x4 matrix mismatch on {pool_name} {rule}"
            w, v = w2, v2

    # Verify local-window tracker matches full string bit-for-bit over 10 steps for both cursor modes:
    pool = POOLS["S1_invertible_chiral"]
    seq = [0, 1, 2, 3, 0, 2, 1, 3, 0, 1]
    for step_shift in (0, 1):
        # Full cyclic string seeded with wide palindrome (abba)*8 so interior never hits wrap boundary in 10 steps:
        w_full = "abba" * 8
        pos_full = len(w_full) // 2
        radius = 8
        win = w_full[pos_full - radius : pos_full + radius + 1]
        c_idx = radius
        for r_idx in seq:
            rule = pool[r_idx]
            # Full update:
            new_parts = [rule[0] if ch == "a" else rule[1] for ch in w_full]
            new_pos_full = sum(len(new_parts[k]) for k in range(pos_full)) + step_shift
            w_full = "".join(new_parts)
            pos_full = new_pos_full
            # Local window update:
            w_parts = [rule[0] if ch == "a" else rule[1] for ch in win]
            new_c = sum(len(w_parts[k]) for k in range(c_idx)) + step_shift
            w_exp = "".join(w_parts)
            win = w_exp[new_c - radius : new_c + radius + 1]
            c_idx = radius
            assert win[c_idx : c_idx + 2] == w_full[pos_full : pos_full + 2], "Local window mismatch!"


def detect_eventual_period(seq: List[int], max_per: int = 40, tail_len: int = 80) -> int:
    """Strict full-tail period check: smallest p >= 1 matching over ALL tail_len trailing indices, else 0."""
    n = len(seq)
    for p in range(1, max_per + 1):
        if tail_len + p > n:
            break
        if all(seq[n - 1 - j] == seq[n - 1 - j - p] for j in range(tail_len)):
            return p
    return 0


def factor_complexity(w: str, max_n: int = 8) -> List[int]:
    n = len(w)
    if n < max_n:
        return [0] * max_n
    ww = w + w[:max_n]
    return [len({ww[i : i + k] for i in range(n)}) for k in range(1, max_n + 1)]


def reversal_asymmetry(w: str, k: int = 4) -> float:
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


def myhill_nerode_states(delta_rows: List[Tuple[int, ...]], pi_out: Tuple[int, ...], visited_syms: set) -> int:
    """Exact minimal relational equivalence classes of witness states over actually visited contrast symbols."""
    k = len(delta_rows)
    # Initial partition by emitted output pi(q):
    part = [pi_out[q] for q in range(k)]
    syms = sorted(visited_syms)
    for _ in range(k + 1):
        sigs = []
        for q in range(k):
            sigs.append((part[q], tuple(part[delta_rows[q][s]] for s in syms)))
        uniq = sorted(set(sigs))
        new_part = [uniq.index(s) for s in sigs]
        if new_part == part:
            break
        part = new_part
    return len(set(part))


def run_c1_local_witness(pool_name: str, pool: List[Tuple[str, str]], step_shift: int, T: int = 200) -> Dict:
    """Exhaustive 2-state local-contrast witness census: 6 rule pairs x 256 delta tables = 1,536 loops."""
    rule_pairs = list(itertools.combinations(range(len(pool)), 2))
    # Seed exact local causal horizon from symmetric bi-infinite palindrome '...abbaabba...'
    # Keep a generous right horizon (right_cap >= T + 20) so step_shift = 1 NEVER exhausts the exact buffer!
    base_str = "abba" * 120
    left_rad = 8
    right_rad = T + 24
    c0 = 40  # 'a' followed by 'b' -> local contrast 'ab'

    period_hist = Counter()
    yoneda_hist = Counter()
    aperiodic_hits = []
    high_period_hits = []

    for r0, r1 in rule_pairs:
        pi_out = (r0, r1)
        for mask in range(256):
            # 8 bits encode delta(q=0, sym=0..3) in bits 0..3 and delta(q=1, sym=0..3) in bits 4..7:
            d0 = tuple((mask >> s) & 1 for s in range(4))
            d1 = tuple((mask >> (4 + s)) & 1 for s in range(4))
            delta = [d0, d1]

            win = base_str[c0 - left_rad : c0 + right_rad]
            cur_c = left_rad
            q = 0
            emitted = []
            visited_syms = set()
            for step_t in range(T):
                sym = PAIR_IDX[win[cur_c : cur_c + 2]]
                visited_syms.add(sym)
                q = delta[q][sym]
                r_idx = pi_out[q]
                emitted.append(r_idx)
                rule = pool[r_idx]
                ra, rb = rule
                # Only need to expand up to remaining steps + margin on right:
                need_r = (T - step_t) + 8
                sub_win = win[max(0, cur_c - left_rad) : cur_c + need_r]
                local_c = cur_c - max(0, cur_c - left_rad)
                left_exp = "".join(ra if ch == "a" else rb for ch in sub_win[:local_c])
                right_exp = "".join(ra if ch == "a" else rb for ch in sub_win[local_c:])
                new_c_raw = len(left_exp) + step_shift
                w_exp = left_exp + right_exp
                trim_l = max(0, new_c_raw - left_rad)
                trim_r = min(len(w_exp), new_c_raw + need_r)
                win = w_exp[trim_l:trim_r]
                cur_c = new_c_raw - trim_l

            per = detect_eventual_period(emitted, max_per=40, tail_len=80)
            period_hist[per] += 1
            mn = myhill_nerode_states(delta, pi_out, visited_syms)
            yoneda_hist[(per == 0, mn)] += 1

            # Check if emitted directive sequence actually uses BOTH rules in tail (non-constant switching!):
            tail_rules = set(emitted[-80:])
            if per == 0 and len(tail_rules) >= 2:
                # Reconstruct actual word up to length ~2000 from emitted directive prefix:
                w_sim = "abba"
                for r_idx in emitted:
                    w_sim = apply_sub(w_sim, pool[r_idx])
                    if len(w_sim) >= 1500:
                        break
                # Also compute directive sequence factor complexity p_dir(1..6)!
                p_dir = factor_complexity("".join("a" if x == r0 else "b" for x in emitted[-120:]), 6)
                aperiodic_hits.append(
                    {
                        "pair": [r0, r1],
                        "rules": [list(pool[r0]), list(pool[r1])],
                        "mask": mask,
                        "delta": [list(d0), list(d1)],
                        "yoneda_states": mn,
                        "visited_syms": sorted(visited_syms),
                        "dir_tail_40": emitted[-40:],
                        "dir_p_1_to_6": p_dir,
                        "word_p_1_to_8": factor_complexity(w_sim, 8),
                        "word_rev4": reversal_asymmetry(w_sim, 4),
                    }
                )
            elif per >= 5 and len(tail_rules) >= 2 and len(high_period_hits) < 15:
                high_period_hits.append(
                    {
                        "pair": [r0, r1],
                        "mask": mask,
                        "period": per,
                        "yoneda_states": mn,
                        "dir_tail_24": emitted[-24:],
                    }
                )

    return {
        "pool": pool_name,
        "step_shift": step_shift,
        "total_loops": len(rule_pairs) * 256,
        "period_histogram": {str(k): v for k, v in sorted(period_hist.items())},
        "yoneda_summary": {f"aper={k[0]}_mn={k[1]}": v for k, v in sorted(yoneda_hist.items())},
        "aperiodic_count": len(aperiodic_hits),
        "aperiodic_sample": aperiodic_hits[:20],
        "high_period_sample": high_period_hits[:10],
    }


def run_c2_global_imbalance(pool_name: str, pool: List[Tuple[str, str]], T: int = 200) -> Dict:
    """Exhaustive census of global contrast-imbalance feedback maps via exact 4x4 pair matrices."""
    mats = [pair_matrix_4x4(r) for r in pool]
    seeds = [
        ("abba", cyclic_pair_counts("abba")),
        ("aba", cyclic_pair_counts("aba")),
        ("aabba", cyclic_pair_counts("aabba")),
    ]

    # Mode 1: Memoryless readout of sign(#ab - #ba) in {-1, 0, +1} -> rule in {0..3} (4^3 = 64 maps)
    # Mode 2: Memoryless readout of sign(#same - #diff) in {-1, 0, +1} -> rule in {0..3} (4^3 = 64 maps)
    # Mode 3: Memoryless readout of argmax(#aa, #ab, #ba, #bb) in {0..3} -> rule in {0..3} (4^4 = 256 maps)
    # Mode 4: 2-state memory readout of sign(#ab - #ba) (or #same - #diff): 6 pairs x 64 tables = 384 maps
    summary = {}
    for mode_name in ("sign_chiral_ab_minus_ba", "sign_contrast_same_minus_diff", "argmax_4pair"):
        per_hist = Counter()
        aper_hits = []
        n_inputs = 4 if mode_name == "argmax_4pair" else 3
        for table in itertools.product(range(len(pool)), repeat=n_inputs):
            if len(set(table)) < 2:
                continue
            v = list(seeds[2][1])  # slightly asymmetric seed 'aabba' so chiral & contrast both activate!
            emitted = []
            for _ in range(T):
                if mode_name == "sign_chiral_ab_minus_ba":
                    diff = v[1] - v[2]
                    inp = 0 if diff < 0 else (1 if diff == 0 else 2)
                elif mode_name == "sign_contrast_same_minus_diff":
                    diff = (v[0] + v[3]) - (v[1] + v[2])
                    inp = 0 if diff < 0 else (1 if diff == 0 else 2)
                else:
                    # Deterministic argmax with fixed tie-break:
                    best_i = 0
                    for i in range(1, 4):
                        if v[i] > v[best_i]:
                            best_i = i
                    inp = best_i
                r_idx = table[inp]
                emitted.append(r_idx)
                v = mat_vec4(mats[r_idx], v)
            per = detect_eventual_period(emitted, max_per=40, tail_len=80)
            per_hist[per] += 1
            if per == 0 and len(set(emitted[-80:])) >= 2:
                aper_hits.append(
                    {
                        "table": list(table),
                        "dir_tail_40": emitted[-40:],
                        "final_ratios": [round(x / sum(v), 5) for x in v],
                    }
                )
        summary[mode_name] = {
            "period_histogram": {str(k): v for k, v in sorted(per_hist.items())},
            "aperiodic_count": len(aper_hits),
            "aperiodic_sample": aper_hits[:10],
        }

    # Mode 4: 2-state memory extensions reading 3-valued sign(#same - #diff) (6 rule pairs x 64 tables = 384 maps):
    per_hist_m4 = Counter()
    aper_hits_m4 = []
    for r0, r1 in itertools.combinations(range(len(pool)), 2):
        pi_out = (r0, r1)
        for mask in range(64):
            d0 = tuple((mask >> s) & 1 for s in range(3))
            d1 = tuple((mask >> (3 + s)) & 1 for s in range(3))
            delta = (d0, d1)
            v = list(seeds[2][1])
            q = 0
            emitted = []
            for _ in range(T):
                diff = (v[0] + v[3]) - (v[1] + v[2])
                inp = 0 if diff < 0 else (1 if diff == 0 else 2)
                q = delta[q][inp]
                r_idx = pi_out[q]
                emitted.append(r_idx)
                v = mat_vec4(mats[r_idx], v)
            per = detect_eventual_period(emitted, max_per=40, tail_len=80)
            per_hist_m4[per] += 1
            if per == 0 and len(set(emitted[-80:])) >= 2:
                aper_hits_m4.append({"pair": [r0, r1], "mask": mask, "dir_tail_40": emitted[-40:]})
    summary["mem2_sign_contrast_same_minus_diff"] = {
        "total_maps": 384,
        "period_histogram": {str(k): v for k, v in sorted(per_hist_m4.items())},
        "aperiodic_count": len(aper_hits_m4),
        "aperiodic_sample": aper_hits_m4[:10],
    }
    return {"pool": pool_name, "modes": summary}


def main() -> None:
    verify_foundational_sanity()
    all_out = {"probe": "QHC1-C", "C1_local_witness": [], "C2_global_imbalance": []}

    print("=== PROBE C1: EXHAUSTIVE 2-STATE LOCAL-CONTRAST WITNESS LOOPS (T=200) ===")
    for pool_name, pool in POOLS.items():
        for shift in (0, 1):
            res = run_c1_local_witness(pool_name, pool, step_shift=shift, T=200)
            all_out["C1_local_witness"].append(res)
            print(
                f"  {pool_name:22s} shift={shift} total={res['total_loops']} "
                f"APERIODIC={res['aperiodic_count']:4d} | periods={res['period_histogram']} "
                f"| yoneda={res['yoneda_summary']}"
            )
            for hit in res["aperiodic_sample"][:4]:
                print(
                    f"    APER pair={hit['rules']} mask={hit['mask']} mn={hit['yoneda_states']} "
                    f"dir_p={hit['dir_p_1_to_6']} word_p={hit['word_p_1_to_8']} rev4={hit['word_rev4']} "
                    f"tail={hit['dir_tail_40'][-20:]}"
                )

    print("\n=== PROBE C2: GLOBAL CONTRAST-IMBALANCE FEEDBACK MAPS (EXACT 4x4, T=200) ===")
    for pool_name, pool in POOLS.items():
        res2 = run_c2_global_imbalance(pool_name, pool, T=200)
        all_out["C2_global_imbalance"].append(res2)
        for mname, mres in res2["modes"].items():
            print(
                f"  {pool_name:22s} {mname:30s} APERIODIC={mres['aperiodic_count']:3d} "
                f"| periods={mres['period_histogram']}"
            )
            for hit in mres["aperiodic_sample"][:3]:
                print(f"    APER table={hit['table']} ratios={hit['final_ratios']} tail={hit['dir_tail_40'][-20:]}")

    (OUT_DIR / "probe_c_raw.json").write_text(json.dumps(all_out, indent=2) + "\n", encoding="utf-8")
    print("\nWrote probe_c_raw.json cleanly.")


if __name__ == "__main__":
    main()
