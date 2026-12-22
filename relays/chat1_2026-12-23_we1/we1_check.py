#!/usr/bin/env python3
"""W-E1: finite evidence for the first distinction (Q0241) and for its results with counting views. Standard library only.
Data-free. The conditions, the expectations (Q1 to Q7, C1 to C5, S1 to S6) and the plant are on the card
relays/cards/CHAT1_W-E1_the_first_distinction_checked_and_with_counting.md, committed before this script.
This seat's own code; the physical seat's scripts and outputs were not opened.

    python3 -I we1_check.py
"""
import itertools
from collections import Counter


def refine(rows, counting, colour=None):
    """rows: list of tuples of targets. Returns the stable partition (labels) and the list of partitions by depth."""
    n = len(rows)
    c = list(colour) if colour else [0] * n
    hist = [tuple(c)]
    while True:
        key = {}
        d = []
        for i in range(n):
            v = tuple(sorted(c[j] for j in rows[i])) if counting else tuple(sorted({c[j] for j in rows[i]}))
            d.append(key.setdefault((colour[i] if colour else 0, v), len(key)))
        hist.append(tuple(d))
        if len(set(d)) == len(set(c)) and len(hist) > 2:
            return d, hist
        c = d


def graphs(n):
    subs = [tuple(j for j in range(n) if m >> j & 1) for m in range(1 << n)]
    return itertools.product(subs, repeat=n)


def s1():
    print("S1, S2. all directed graphs on 1 to 4 records")
    for counting in (False, True):
        for n in range(1, 5):
            tot = dist = noe = sep = sep_noe = sep_bad = 0
            for rows in graphs(n):
                tot += 1
                k = len(set(refine(rows, counting)[0]))
                e = sum(1 for r in rows if not r)
                if k > 1:
                    dist += 1
                    noe += e == 0
                if k == n and n > 1:
                    sep += 1
                    sep_noe += e == 0
                    sep_bad += e > 1
            print("  %-8s views, %d records: %6d graphs; with a distinction %6d, of those with no empty record %6d; fully separated "
                  "%5d, of those with no empty record %4d, with two or more %d" % (
                      "counting" if counting else "plain", n, tot, dist, noe, sep, sep_noe, sep_bad))
    plant = sum(1 for rows in itertools.product([t for t in graphs(1)] and [tuple(j for j in range(3) if m >> j & 1) for m in range(1, 8)], repeat=3)
                if len(set(refine(rows, False, [1, 0, 0])[0])) > 1)
    print("  plant: 3 records, none empty, one coloured by hand: a plain distinction in %d of %d" % (plant, 7 ** 3))


def views(rows, depth, counting):
    v = [()] * len(rows)
    tab = {}
    out = []
    for d in range(depth):
        w = []
        for r in rows:
            k = tuple(sorted(v[j] for j in r)) if counting else tuple(sorted({v[j] for j in r}))
            w.append(k)
        v = w
        out.append(list(v))
    return out


def s3():
    print("S3. A = {B}, B = {C}, C = {A, B}, closed in stages (counting views)")
    rows = [(1,), (2,), (0, 1)]
    print("  plain views separate it into %d class(es), counting views into %d" % (
        len(set(refine(rows, False)[0])), len(set(refine(rows, True)[0]))))
    for stage in range(3):
        n = len(rows)
        have = {tuple(sorted(r)) for r in rows}
        lab = refine(rows, True)[0] if n < 4000 else None
        vs = views(rows, 2, True)
        c1, c2 = Counter(vs[0]), Counter(vs[1])
        print("  stage %d: %5d records, empty records %d, separated %s; records sharing a depth-1 view: least %d; a depth-2 view: least %d, most %d"
              % (stage, n, sum(1 for r in rows if not r), len(set(lab)) == n if lab else "not run", min(c1.values()), min(c2.values()), max(c2.values())))
        shared = {k: c1[k] for k in sorted(c1, key=len)[:4]}
        print("     records by size, sizes 1 to 4:", [shared.get(k) for k in sorted(shared, key=len)],
              "| the three first records share their depth-2 view with", [c2[vs[1][i]] for i in range(3)])
        if stage == 2:
            break
        small = 3 if stage == 1 else n
        rows = rows + [t for k in range(1, small + 1) for t in itertools.combinations(range(n), k) if t not in have]
    print("  (stage 2 adds only the sets of at most 3 of stage 1's records, a sample of the full stage)")


def s4():
    print("S4. the hereditarily finite sets of rank up to 4: the depth at which each is identified against the rest")
    levels = [frozenset()]
    allsets = [frozenset()]
    for _ in range(3):
        allsets = [frozenset(c) for k in range(len(allsets) + 1) for c in itertools.combinations(allsets, k)]
    rank = {}

    def rk(x):
        if x not in rank:
            rank[x] = 1 + max((rk(y) for y in x), default=-1)
        return rank[x]
    order = sorted(allsets, key=rk)
    fifth = order + [frozenset(c) for k in range(0, 4) for c in itertools.combinations(order, k) if frozenset(c) not in set(order)]
    ix = {x: i for i, x in enumerate(fifth)}
    rows = [tuple(ix[y] for y in x) for x in fifth]
    for counting in (False, True):
        vs = views(rows, 6, counting)
        ok = True
        for i, x in enumerate(fifth):
            d = next((k + 1 for k in range(6) if sum(1 for u in vs[k] if u == vs[k][i]) == 1), None)
            ok &= d is not None and d <= rk(x) + 1
        print("  %-8s views, %d sets (all of rank up to 3, and those of rank 4 with at most 3 members): each identified by depth rank + 1: %s" % (
            "counting" if counting else "plain", len(fifth), ok))
    plain = views(rows, 3, False)
    print("  plain view types present at depths 1, 2, 3:", [len(set(p)) for p in plain])


def s5():
    print("S5. leafless records, distinct by counting and equal by plain views")
    pool = []
    for n in range(2, 5):
        good = 0
        for rows in graphs(n):
            if all(rows) and len(set(refine(rows, True)[0])) == n:
                good += 1
                assert len(set(refine(rows, False)[0])) == 1
        pool.append((n, good))
    print("  separated, leafless graphs by number of records (each has one plain class):", pool)
    a = [(1,), (2,), (0, 1)]
    ex = None
    for n in (3, 4):
        for rows in graphs(n):
            if all(rows):
                j = a + [tuple(x + 3 for x in r) for r in rows]
                if len(set(refine(j, True)[0])) == len(j):
                    ex = rows
                    break
        if ex:
            break
    print("  a second such graph sharing no record with the first: %s; together: %d counting classes, %d plain class" % (
        ex, len(set(refine(a + [tuple(x + 3 for x in r) for r in ex], True)[0])), len(set(refine(a + [tuple(x + 3 for x in r) for r in ex], False)[0]))))


def s6():
    print("S6. two laws on H, and the toggle")
    sets = [frozenset()]
    for _ in range(3):
        sets = [frozenset(c) for k in range(len(sets) + 1) for c in itertools.combinations(sets, k)]
    f = {0: lambda y: frozenset([y]), 1: lambda y: frozenset([y]) | y}
    F = lambda k, x, y: (y, x ^ f[k](y))
    G = lambda k, u, v: (v ^ f[k](u), u)
    diff = [(x, y) for x in sets for y in sets if F(0, x, y) != F(1, x, y)]
    print("  on the %d pairs of sets of rank up to 3 the laws differ on %d; exactly those with a non-empty second entry: %s; both inverses hold: %s" % (
        len(sets) ** 2, len(diff), set(diff) == {(x, y) for x in sets for y in sets if y}, all(G(k, *F(k, x, y)) == (x, y) for k in (0, 1) for x in sets for y in sets)))
    # all responses R(S, y) on subsets of an m-token set commuting with every permutation are fixed by |S| and whether y is in S:
    # keep or drop S minus y, keep or drop y, and keep or drop the outside (the last cannot stay finite on an infinite set)
    m = 5
    toks = range(m)
    subs = [frozenset(c) for k in range(m + 1) for c in itertools.combinations(toks, k)]
    types = [(k, i) for k in range(m) for i in (0, 1)]                          # |S minus y|, y in S
    good = []
    for ch in itertools.product(range(4), repeat=len(types)):                   # bit 0: keep S minus y; bit 1: y in the output
        R = dict(zip(types, ch))
        out = {}
        okay = True
        for S in subs:
            r, i = len(S - {0}), int(0 in S)
            if r > m - 2:                                                       # leave outside tokens, as on an infinite set
                continue
            c = R[r, i]
            o = (S - {0} if c & 1 else frozenset()) | ({0} if c & 2 else frozenset())
            if o == S or o in out:
                okay = False
                break
            out[o] = S
        if okay:
            good.append(all(o == S ^ {0} for o, S in out.items()))
        if len(good) > 100000:
            break
    print("  equivariant, injective, always-changing responses that add no outside token (%d tokens): %d found, all equal to the toggle: %s" % (
        m, len(good), all(good)))


if __name__ == "__main__":
    s1()
    s3()
    s4()
    s5()
    s6()
