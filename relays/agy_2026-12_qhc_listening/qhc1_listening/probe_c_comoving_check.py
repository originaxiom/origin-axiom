#!/usr/bin/env python3
"""QHC-1 Probe C Addendum: Strict Full-Tail O(T) Comoving Midpoint Witness Census (T = 260).

Reproducibly checks ALL 6 rule pairs x 256 2-state transition tables = 1,536 loops per pool (S1, S2)
at exact comoving midpoint p_t = len(w_t) // 2 with ZERO early exit and STRICT full-tail period
verification over the trailing 100 steps (T = 260, max_per = 50, word lengths up to ~10^54).
Saves probe_c_comoving_raw.json (zero JSON floats).
"""

import itertools
import json
import pathlib
from collections import Counter
from typing import Dict, List, Tuple

OUT_DIR = pathlib.Path(__file__).resolve().parent

POOLS = {
    "S1_invertible_chiral": [("ab", "a"), ("ba", "a"), ("b", "ba"), ("b", "ab")],
    "S2_mixed_cancelling": [("ab", "a"), ("ba", "a"), ("ab", "ba"), ("ab", "aa")],
}
PAIRS = ("aa", "ab", "ba", "bb")
PAIR_IDX = {p: i for i, p in enumerate(PAIRS)}


def build_length_tables(seq: List[int], pool: List[Tuple[str, str]]) -> Tuple[List[int], List[int]]:
    T = len(seq)
    la = [0] * (T + 1)
    lb = [0] * (T + 1)
    la[T] = 1
    lb[T] = 1
    for k in range(T - 1, -1, -1):
        ra, rb = pool[seq[k]]
        la[k] = sum(la[k + 1] if ch == "a" else lb[k + 1] for ch in ra)
        lb[k] = sum(la[k + 1] if ch == "a" else lb[k + 1] for ch in rb)
    return la, lb


def char_at(seed: str, seq: List[int], pool: List[Tuple[str, str]], la: List[int], lb: List[int], idx: int) -> str:
    cur_ch = ""
    for ch in seed:
        L = la[0] if ch == "a" else lb[0]
        if idx < L:
            cur_ch = ch
            break
        idx -= L
    assert cur_ch != ""
    for k, r_idx in enumerate(seq):
        ra, rb = pool[r_idx]
        img = ra if cur_ch == "a" else rb
        for ch in img:
            L = la[k + 1] if ch == "a" else lb[k + 1]
            if idx < L:
                cur_ch = ch
                break
            idx -= L
    return cur_ch


def verify_tree_descent_sanity() -> None:
    seed_s = "aababb"
    seq_s = [0, 1, 2, 3, 0, 1, 3, 2, 0]
    w_chk = seed_s
    for r in seq_s:
        ra, rb = POOLS["S1_invertible_chiral"][r]
        w_chk = "".join(ra if c == "a" else rb for c in w_chk)
    la, lb = build_length_tables(seq_s, POOLS["S1_invertible_chiral"])
    tot = sum(la[0] if c == "a" else lb[0] for c in seed_s)
    assert tot == len(w_chk)
    for idx_t in (0, 1, len(w_chk) // 2, len(w_chk) // 2 + 1, len(w_chk) - 1):
        assert char_at(seed_s, seq_s, POOLS["S1_invertible_chiral"], la, lb, idx_t) == w_chk[idx_t]


def detect_per_strict(seq: List[int], max_per: int = 50, tail_len: int = 100) -> int:
    """Strict full-tail check: smallest p >= 1 matching over ALL tail_len trailing indices, else 0."""
    n = len(seq)
    for p in range(1, max_per + 1):
        if tail_len + p > n:
            break
        if all(seq[n - 1 - j] == seq[n - 1 - j - p] for j in range(tail_len)):
            return p
    return 0


def main() -> None:
    verify_tree_descent_sanity()
    seed = "aababb"
    T_FULL = 260
    results = {}
    for pname, pool in POOLS.items():
        per_hist = Counter()
        aper_cnt = 0
        max_per = 0
        # Deduplicate identical evolving trajectories cleanly via prefix memo?
        # Even better: simulate all 1,536 directly with fast incremental length-matrix!
        # Notice: for rule r = (ra, rb), la_next = count('a', ra)*la + count('b', ra)*lb?
        # Wait: seq appends at the LEAVES (rightmost), so each new step right-multiplies by M(r_new)!
        # Let v_k = [L_a(k), L_b(k)] = [1, 1] * M(seq[T-1]) * ... * M(seq[k])!
        # So to evaluate char_at at step t, build_length_tables(seq, pool) takes O(t) ops.
        # Even faster: memoize exact midpoint pair (c0, c1) for each prefix tuple(seq) -> huge sharing across the 256 masks!
        pair_cache: Dict[Tuple[int, ...], int] = {}
        for r0, r1 in itertools.combinations(range(4), 2):
            pi_out = (r0, r1)
            for mask in range(256):
                d0 = tuple((mask >> s) & 1 for s in range(4))
                d1 = tuple((mask >> (4 + s)) & 1 for s in range(4))
                delta = (d0, d1)
                seq: List[int] = []
                q = 0
                for _ in range(T_FULL):
                    key = tuple(seq)
                    sym = pair_cache.get(key)
                    if sym is None:
                        la, lb = build_length_tables(seq, pool)
                        tot = sum(la[0] if c == "a" else lb[0] for c in seed)
                        mid = tot // 2
                        c0 = char_at(seed, seq, pool, la, lb, mid)
                        c1 = char_at(seed, seq, pool, la, lb, mid + 1)
                        sym = PAIR_IDX[c0 + c1]
                        pair_cache[key] = sym
                    q = delta[q][sym]
                    seq.append(pi_out[q])
                per = detect_per_strict(seq, max_per=50, tail_len=100)
                per_hist[per] += 1
                if per > max_per:
                    max_per = per
                if per == 0 and len(set(seq[-100:])) >= 2:
                    aper_cnt += 1
        results[pname] = {
            "total_loops": 1536,
            "steps_T": T_FULL,
            "strict_tail_len": 100,
            "unique_prefixes_evaluated": len(pair_cache),
            "aperiodic_at_T260": aper_cnt,
            "max_period_observed": max_per,
            "period_histogram": {str(k): v for k, v in sorted(per_hist.items())},
        }
        print(
            f"{pname}: total=1536 unique_prefixes={len(pair_cache)} aper={aper_cnt} "
            f"max_per={max_per} hist={results[pname]['period_histogram']}"
        )

    (OUT_DIR / "probe_c_comoving_raw.json").write_text(json.dumps(results, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("Wrote probe_c_comoving_raw.json cleanly.")


if __name__ == "__main__":
    main()
