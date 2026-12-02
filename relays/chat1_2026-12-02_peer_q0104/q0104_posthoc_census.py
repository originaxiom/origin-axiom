#!/usr/bin/env python3
"""Post hoc to PEER_Q0104's check (written after its run 1, outside its condition): the mod-81 census.

Run 1 left the census's halving claims unjudged: 27 of the 489 orbits have d_1 > 1500 (the largest 11664 points), and
the rule written before the run skipped them. Among the other 462 it found 18 halving orbits, 6 of them (a). Asked
before this script's run: (i) on which cusp leaves k = F mod 81 do those 18 lie; (ii) can any of the 27 large orbits be
halving? For (ii) a screen, not a test: a halving orbit must satisfy tr(W_6^m | H_0) = 2^m tr(W_6^m | H_1) (a') or the
same plus 0^m + 6^m + (-6)^m (a), for every m; this script computes the traces for m = 1..4 by counting closed walks,
tr(W^m | H_q) = (1/3) sum_j omega^(-qj) tr(W^m C^j). An orbit failing both for some m is not halving; one passing is
left undecided. It reuses the check's functions unchanged (imported).

    python3 relays/chat1_2026-12-02_peer_q0104/q0104_posthoc_census.py
"""
from collections import Counter

import q0104_check as Q


def walk_traces(n, terms, C, mmax=4):
    """t[m][j] = tr(W^m C^j) for m = 1..mmax, j = 0, 1, 2"""
    C2 = Q.compose(C, C)
    shift = [list(range(n)), list(C), list(C2)]
    t = {m: [0, 0, 0] for m in range(1, mmax + 1)}
    for v in range(n):
        for j in range(3):
            start = shift[j][v]
            cur = Counter({start: 1})
            for m in range(1, mmax + 1):
                nxt = Counter()
                for x, c in cur.items():
                    for T in terms:
                        nxt[T[x]] += c
                cur = nxt
                t[m][j] += cur.get(v, 0)
    return t


def main():
    N = 81
    mv = Q.maps(N)
    seen, orbits = set(), []
    for x in range(N):
        for y in range(N):
            for z in range(N):
                u = (x, y, z)
                if u in seen:
                    continue
                orb, todo = {u}, [u]
                while todo:
                    a = todo.pop()
                    for k in ("L", "R"):
                        b = mv[k](a)
                        if b not in orb:
                            orb.add(b)
                            todo.append(b)
                seen |= orb
                orbits.append(sorted(orb))
    halving, screen = [], []
    for o in orbits:
        Po = Q.perms_on(o, N)
        fix = sum(1 for i in range(len(o)) if Po["C"][i] == i)
        d1 = (len(o) - fix) // 3
        u = o[0]
        k = (u[0] ** 2 + u[1] ** 2 + u[2] ** 2 - u[0] * u[1] * u[2]) % N
        terms = Q.w6_terms(Po)
        if d1 <= 1500:
            cat = Q.category_mod(len(o), terms, Po["C"])[0]
            if cat in ("a", "a'"):
                halving.append((k, cat, len(o)))
            continue
        t = walk_traces(len(o), terms, Po["C"])
        possible = {"a'": fix == 0, "a": fix == 3}
        for m in range(1, 5):
            t0, t1, t2 = t[m]
            # 3 tr(W^m | H_0) = t0 + t1 + t2; 3 tr(W^m | H_1) = t0 + w^2 t1 + w t2, real iff t1 = t2
            if t1 != t2:
                possible = {"a'": False, "a": False}
                break
            h0, h1 = t0 + 2 * t1, t0 - t1                       # 3 times the sector traces
            possible["a'"] = possible["a'"] and h0 == 2 ** m * h1
            possible["a"] = possible["a"] and h0 == 2 ** m * h1 + 3 * (6 ** m + (-6) ** m)
        screen.append((k, len(o), fix, possible["a'"] or possible["a"]))
    print("the 18 halving orbits among the 462 computed: k = F mod 81 with counts %s; (a) on %s; (a') on %s"
          % (sorted(Counter(k for k, _, _ in halving).items()), sorted(Counter(k for k, c, _ in halving if c == "a").items()),
             sorted(Counter(k for k, c, _ in halving if c == "a'").items())))
    print("off the cusp leaf k = 0: %d, on k %s" % (sum(1 for k, _, _ in halving if k != 0),
                                                  sorted({k for k, _, _ in halving if k != 0})))
    print("the %d large orbits: (k, size, |Fix(C)|) %s; not excluded by the trace screen (m <= 4): %d"
          % (len(screen), sorted((k, s, f) for k, s, f, _ in screen), sum(1 for *_, p in screen if p)))


if __name__ == "__main__":
    main()
