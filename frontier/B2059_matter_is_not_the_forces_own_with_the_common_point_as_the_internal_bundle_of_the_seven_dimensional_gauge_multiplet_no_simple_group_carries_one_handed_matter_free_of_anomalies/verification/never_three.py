"""P-954: does the force's own matter in E8 ever leave three whole families, if the force may be parted, and the turn may do one thing at the one special point and another at the other? Main's own count, from the phases alone. Pure numbers.
A turn that leaves the three known forces alone is a phase y along the hypercharge and five phases f_a, adding up to nothing. With u_a = f_a - y and s = 5 y = - sum u (whole turns): Q has the phases u_a, u^c u_a + s, e^c u_a - s, d^c u_a + u_b, L u_a + u_b + s. What has a quarter is matter, what has three quarters its opposite.
The force on five letters is whole at that point if s is nothing."""
import itertools
from collections import defaultdict


def net(phases, n): return sum((p % n == n // 4) - (p % n == 3 * n // 4) for p in phases)


def at_a_point(n):                                                  # n: the order of the phases, a multiple of four
    out = defaultdict(set)
    for u in itertools.combinations_with_replacement(range(n), 5):
        s = -sum(u) % n; pairs = [a + b for a, b in itertools.combinations(u, 2)]
        out[(net(u, n), net([a + s for a in u], n), net([a - s for a in u], n), net(pairs, n), net([p + s for p in pairs], n))].add((s == 0, tuple(sorted(2 * a % n for a in u))))
    return out


if __name__ == "__main__":
    for n in (4, 8, 12, 16, 20, 24):
        P = at_a_point(n); one = sorted({v[0] for v in P if len(set(v)) == 1}); keys = list(P)
        two = sorted({(a[0] + b[0]) / 2 for a in keys for b in keys if len({x + y for x, y in zip(a, b)}) == 1 and {q for _, q in P[a]} & {q for _, q in P[b]}})
        tens = sorted({(a[3] + b[3]) / 2 for a in keys for b in keys if a[0] + b[0] == a[1] + b[1] == a[2] + b[2] == 6 and {q for _, q in P[a]} & {q for _, q in P[b]}})
        loose = sorted({(a[0] + b[0]) / 2 for a in keys for b in keys if len({x + y for x, y in zip(a, b)}) == 1})
        print("phases of order %2d, %6d kinds: whole families at two like points %s; at two points with the same square %s; with any square %s; if the tens are three the fivebars d^c are %s" % (n, len(P), one, two, loose, tens), flush=True)
