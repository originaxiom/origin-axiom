#!/usr/bin/env python3
"""Post hoc to PEER_Q0130's check (written after its run 1, outside its condition). The run's class sizes for the 240
(30, 30, 30, 30, 20, 20, 15, 15, 15, 15, 10, 10) are the sorted fibre sizes over J_12 that this seat's PEER_Q0141 found
(the fibre index j being a pair's canonical first coordinate, as here). PEER_Q0054 left open the identity of those
fibres with SM-C24's asymptotic tuples. The question, asked before this script's run: is the partition of the 240 by
the (40, 50) tuple exactly the partition by j, and does each act-line class lie in one fibre? Counts only; no frame
output value is printed.

    python3 relays/chat1_2026-12-02_peer_q0130/q0130_posthoc_fibres.py
"""
import mpmath as mp

import q0130_check as Q


def main():
    tab, minus, pairs, five, act_line = Q.cusp_table()
    mp.mp.dps = 60
    key = {p: Q.snap(Q.rates(tab, p, 40, 50))[0] for p in pairs}
    by_key, by_j = {}, {}
    for p in five:
        by_key.setdefault(key[p], set()).add(p)
        by_j.setdefault(p[0], set()).add(p)
    same = sorted(map(sorted, by_key.values())) == sorted(map(sorted, by_j.values()))
    act_in_one = all(len({p[0] for p in act_line if key[p] == k}) == 1 for k in {key[p] for p in act_line})
    print("the 240: %d classes by tuple, %d fibres by j; the two partitions identical: %s" % (len(by_key), len(by_j), same))
    print("each act-line class within one fibre: %s; act-line pairs per fibre: %s"
          % (act_in_one, sorted(sum(1 for p in act_line if p[0] == j) for j in by_j)))


if __name__ == "__main__":
    main()
