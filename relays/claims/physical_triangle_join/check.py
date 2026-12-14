"""Exact controls for reference changes, cyclic updates and their join."""
from collections import Counter
from itertools import product
import sys

I = (1, 0, 0, 1)
L = (1, 1, 0, 1)
R = (1, 0, 1, 1)


def need(ok, reason):
    if not ok:
        sys.exit("FAIL: " + reason)


def times(u, v, m):
    a, b, c, d = u
    e, f, g, h = v
    return ((a*e+b*g) % m, (a*f+b*h) % m, (c*e+d*g) % m, (c*f+d*h) % m)


def inv(u, m):
    a, b, c, d = u
    return d % m, -b % m, -c % m, a % m


def conjugate(h, g, m):
    return times(times(h, g, m), inv(h, m), m)


def pair_cycle(u, v, m):
    for _ in range(2):
        v = times(inv(u, m), v, m)
        u = times(v, u, m)
    return u, v


def loop(u, v, m):
    for _ in range(3):
        u, v = pair_cycle(u, v, m)
    return u, v


def witness(plant):
    periods = []
    for m in (5, 25, 125, 625):
        r5 = I
        for j in range(1, 6):
            r5 = times(R, r5, m)
            need((r5[2] % 5 == 0) == (j == 5), "first line return")
        u, v = L, r5
        c = times(inv(times(v, u, m), m), times(u, v, m), m)
        for step in range(1, m//5+1):
            a, b = loop(u, v, m)
            need((a, b) == (conjugate(c, u, m), conjugate(c, v, m)),
                 "loop is not the claimed inner action")
            if step == 1 and m >= 25:
                # The second occurrence of u is compared at the original base.
                carried = conjugate(c, u, m)
                need(a == carried, "transported comparison failed")
                reference = carried if plant else u
                need(a != reference, "no contrast with the second record")
            u, v = a, b
            if (u, v) == (L, r5):
                break
        need((u, v) == (L, r5) and step == m//5, "loop period")
        periods.append(step)
    return periods


def classes(n, active, passive):
    # Adjoin each pair C(t) ~ D(t) and its first two D images.
    # D^3 = 1, so their equivalence closure is already D-stable.
    parents = [-1]*n

    def root(x):
        while parents[x] >= 0:
            p = parents[x]
            if parents[p] >= 0:
                parents[x] = parents[p]
            x = p
        return x

    for x, y in zip(active, passive):
        for _ in range(3):
            a, b = root(x), root(y)
            if a != b:
                if parents[a] > parents[b]:
                    a, b = b, a
                parents[a] += parents[b]
                parents[b] = a
            x, y = passive[x], passive[y]
    return Counter(-a for a in parents if a < 0)


def census():
    m = 25
    group = [(a, b, c, (1+b*c)*pow(a, -1, m) % m)
             for a, b, c in product(range(1, m, 5), range(m), range(0, m, 5))]
    idx = {u: i for i, u in enumerate(group)}
    n = len(group)
    need(len(idx) == n == 625, "carrier")
    table = [[idx[times(u, v, m)] for v in group] for u in group]
    neg = [idx[inv(u, m)] for u in group]
    reached = {idx[I]}
    todo = list(reached)
    while todo:
        u = todo.pop()
        for v in (idx[L], idx[(1, 0, 5, 1)]):
            w = table[u][v]
            if w not in reached:
                reached.add(w)
                todo.append(w)
    need(len(reached) == n, "generators")

    def determinant(u, v):
        return (group[u][1]*(group[v][2]//5) - group[v][1]*(group[u][2]//5)) % 5

    def ad(h, t):
        return table[table[h][t]][neg[h]]

    active, passive, ranks = [], [], []
    exact = 0
    for u, v in product(range(n), repeat=2):
        delta = determinant(u, v)
        a, b = u, v
        for _ in range(2):
            b = table[neg[a]][b]
            a = table[b][a]
        r, s = table[v][neg[u]], neg[u]
        h = table[s][s]
        need((a, b) == (ad(h, r), ad(h, s)), "single-step conjugator")
        need(delta == determinant(a, b) == determinant(r, s), "digit determinant")
        need(((a, b) == (r, s)) == (table[u][v] == table[v][u]), "exact join")
        exact += (a, b) == (r, s)
        active.append(n*a+b)
        passive.append(n*r+s)
        ranks.append(delta != 0)

    moved = 0
    for t in range(n*n):
        need(passive[passive[passive[t]]] == t, "passive cycle")
        j = active[active[active[t]]]
        need((j != t) == ranks[t], "loop/determinant mismatch")
        if j != t:
            moved += 1
            for _ in range(4):
                j = active[active[active[j]]]
            need(j == t, "wrong return order")
    sizes = classes(n*n, active, passive)
    need(sizes == {1: 30625, 25: 2400, 125: 2400}, "equivalence sizes")
    need(exact == 30625 and moved == 300000, "counts")
    return exact, moved, sorted(sizes.items())


if __name__ == "__main__":
    need(sys.argv[1:] in ([], ["--move-both"]), "unknown argument")
    periods = witness(bool(sys.argv[1:]))
    exact, moved, sizes = census()
    print(f"DECISIVE: 625 elements, {exact}/390625 literal joins, 390625 conjugate joins")
    print(f"DECISIVE: D-stable closure (size,count) {sizes}")
    print(f"DECISIVE: mod 25 loop moves {moved} pairs, exactly the independent digit pairs")
    print(f"DECISIVE: (L,R^5) loop periods {periods}, relative comparison changes, carried does not")
