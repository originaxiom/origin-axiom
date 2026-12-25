"""K1, second computation: one more place searched at k = 9. EXPLORATION; it needs python-flint. Nothing in
decisive.py depends on it.

F(2,9), the kernel of G_9 -> Z/9, has the quotient Q8 x Z/19 of order 152 (GAP, search_9_11_out.txt: its second
derived subgroup N has index 152 and abelian invariants 5^18). So G_9 maps onto a group Q of order 1368, built here
by hand as a subgroup of (the 24 unit quaternions) x (the maps x -> u x + s of Z/19), and N is the kernel.

A subgroup of N of index 5 is the kernel of a character chi of N of order 5, and its first Betti number is the sum
of dim H^1(N; C_chi^j), j = 0 .. 4. Here: H^1(N; F_5) is computed (dimension 18, as GAP says), and for a sample of
characters chi the dimension of H^1(N; chi) is bounded above by a rank modulo a prime p = 1 mod 5: the rank of the
twisted relator matrix modulo p is at most its rank in characteristic 0, so if it is full, H^1(N; C_chi) = 0 and the
kernel of chi has finite abelianisation. The sample: characters taken by a fixed rule among all of them, among
those that T keeps and among those that T^3 keeps. A sample decides nothing about the characters not sampled.
"""
import itertools
import pathlib
import sys

from flint import nmod_mat

HERE = pathlib.Path(__file__).resolve().parent


def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    r = (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
         a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)
    return tuple(x // 2 for x in r)


ONE = (2, 0, 0, 0)
P19 = 19


def amul(f, g):
    return (f[0] * g[0] % P19, (f[0] * g[1] + f[1]) % P19)


def mul(x, y):
    return (qmul(x[0], y[0]), amul(x[1], y[1]))


class Lcg:
    """A fixed rule for the sample: the same numbers on every machine."""

    def __init__(self, seed):
        self.s = seed

    def below(self, n):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % 2 ** 64
        return (self.s >> 33) % n


def main():
    # images of B and T: B -> (i, x -> x + 1), T -> (-(1 + i + j + k)/2, x -> 5 x); T T B = B T B T, T^9 = 1
    gB, gT = ((0, 2, 0, 0), (1, 1)), ((-1, -1, -1, -1), (5, 0))
    e = (ONE, (1, 0))
    lhs, rhs = mul(mul(gT, gT), gB), mul(mul(mul(gB, gT), gB), gT)
    t9 = e
    for _ in range(9):
        t9 = mul(t9, gT)
    assert lhs == rhs and t9 == e
    index, order = {e: 0}, [e]
    for h in order:
        for g in (gB, gT):
            n = mul(h, g)
            if n not in index:
                index[n] = len(order)
                order.append(n)
    N = len(order)
    tab = {'B': [index[mul(h, gB)] for h in order], 'T': [index[mul(h, gT)] for h in order]}
    back = {g: [0] * N for g in 'BT'}
    for g in 'BT':
        for c in range(N):
            back[g][tab[g][c]] = c
    print('the image of G_9 has order', N, '= 9 x 152')
    # spanning tree; the other edges are the variables
    parent, q = {0: None}, [0]
    for c in q:
        for g in 'BT':
            d = tab[g][c]
            if d not in parent:
                parent[d] = (c, g)
                q.append(d)
    in_tree = {(c, g) for c, g in (parent[d] for d in q[1:])}
    edges = [(c, g) for g in 'BT' for c in range(N) if (c, g) not in in_tree]
    col = {ed: i for i, ed in enumerate(edges)}
    # relator loops: T T B t b t b from every point; T^9 once on each cycle of T
    loops = [(c, 'TTBtbtb') for c in range(N)]
    seen = set()
    for c in range(N):
        if c not in seen:
            loops.append((c, 'T' * 9))
            d = c
            for _ in range(9):
                seen.add(d)
                d = tab['T'][d]

    def rows(p, weight=None, zeta_pow=None):
        out = []
        for c, r in loops:
            d, acc, row = c, 0, {}
            for ch in r:
                if ch.isupper():
                    ed = (d, ch)
                    if ed in col:
                        row[col[ed]] = (row.get(col[ed], 0) + (zeta_pow[acc] if weight else 1)) % p
                        if weight:
                            acc = (acc + weight[col[ed]]) % 5
                    d = tab[ch][d]
                else:
                    d = back[ch.upper()][d]
                    ed = (d, ch.upper())
                    if ed in col:
                        if weight:
                            acc = (acc - weight[col[ed]]) % 5
                        row[col[ed]] = (row.get(col[ed], 0) - (zeta_pow[acc] if weight else 1)) % p
            assert not weight or acc == 0
            out.append(row)
        return out

    def matrix(rws, p):
        M = nmod_mat(len(rws), len(edges), p)
        for i, row in enumerate(rws):
            for j, v in row.items():
                M[i, j] = v
        return M
    # H^1(N; F_5): functions on the non-tree edges that sum to 0 round every relator loop
    X, nullity = matrix(rows(5), 5).nullspace()
    H = [[int(X[i, j]) for i in range(len(edges))] for j in range(nullity)]
    print('H^1(N; F_5) has dimension', nullity)
    print('so N maps onto (Z/5)^%d, F(2,9) has a quotient of order 152 x 5^%d = %d and G_9 one of order %d: '
          'F(2,9) is larger than its abelianisation (order 76), finite or not'
          % (nullity, nullity, 152 * 5 ** nullity, N * 5 ** nullity))
    # the action of an element g of Q on H^1: w -> w(g . ), made 0 on the tree again
    R = nmod_mat(nullity, len(edges), [x for h in H for x in h], 5)
    Rr, rank = R.rref()
    assert rank == nullity
    H = [[int(Rr[i, j]) for j in range(len(edges))] for i in range(nullity)]
    piv = [next(j for j, v in enumerate(h) if v) for h in H]

    def act(g):
        lm = [index[mul(g, h)] for h in order]
        M = []
        for w in H:
            full = {ed: w[i] for ed, i in col.items()}
            moved = {(c, x): full.get((lm[c], x), 0) for c in range(N) for x in 'BT'}
            f = [0] * N
            for d in q[1:]:
                c, x = parent[d]
                f[d] = (f[c] + moved[c, x]) % 5
            v = [(moved[ed] - f[tab[ed[1]][ed[0]]] + f[ed[0]]) % 5 for ed in edges]
            co = [v[j] for j in piv]
            assert [sum(a * h[i] for a, h in zip(co, H)) % 5 for i in range(len(edges))] == v
            M.append(co)
        return M

    def fixed(g):
        Mg = act(g)
        D = nmod_mat(nullity, nullity, [(Mg[j][i] - (i == j)) % 5 for i in range(nullity) for j in range(nullity)], 5)
        Xg, nul = D.nullspace()
        return [[int(Xg[i, j]) for i in range(nullity)] for j in range(nul)]
    t3 = mul(mul(gT, gT), gT)
    fixT, fixT3 = fixed(gT), fixed(t3)
    print('characters of order 5 that T keeps: a space of dimension %d; that T^3 keeps: dimension %d' % (len(fixT), len(fixT3)))
    p = 2147483171                      # a prime, = 1 mod 5
    assert p % 5 == 1 and all(p % d for d in range(2, 46342))
    g = 2
    while pow(g, (p - 1) // 5, p) == 1:
        g += 1
    zeta = pow(g, (p - 1) // 5, p)
    zeta_pow = [pow(zeta, i, p) for i in range(5)]

    def h1(co):
        w = [sum(c * h[i] for c, h in zip(co, H)) % 5 for i in range(len(edges))]
        return N - matrix(rows(p, w, zeta_pow), p).rank()
    rule = Lcg(20261225)
    samples = []
    for _ in range(24):
        co = [rule.below(5) for _ in range(nullity)]
        if any(co):
            samples.append(('any', co))
    # every line in the space T keeps (scalar multiples are conjugate characters)
    for a, b in [(1, x) for x in range(5)] + [(0, 1)]:
        samples.append(('kept by T', [(a * fixT[0][i] + b * fixT[1][i]) % 5 for i in range(nullity)]))
    for _ in range(12):
        cc = [rule.below(5) for _ in fixT3]
        co = [sum(c * v[i] for c, v in zip(cc, fixT3)) % 5 for i in range(nullity)]
        if any(co):
            samples.append(('kept by T^3', co))
    def line(co):                    # the character up to a factor: its kernel, a subgroup of index 5 of N
        f = pow(next(x for x in co if x), -1, 5)
        return tuple(f * x % 5 for x in co)
    print('the sample: %d characters, %d different subgroups of index 5 of N' % (len(samples), len({line(co) for kind, co in samples})))
    count = {}
    for kind, co in samples:
        d = h1(co)
        key = (kind, d)
        count[key] = count.get(key, 0) + 1
    for kind in ('any', 'kept by T', 'kept by T^3'):
        tried = sum(v for (k_, d), v in count.items() if k_ == kind)
        zero = count.get((kind, 0), 0)
        print('characters of order 5, %s: %d tried; H^1(N; chi) = 0 (full rank modulo %d) for %d of them' % (kind, tried, p, zero))
    total_nonzero = sum(v for (k_, d), v in count.items() if d != 0)
    print('characters in the sample with H^1 not shown to be 0:', total_nonzero)
    print('so no subgroup of index 5 of N in this sample has infinite abelianisation; the characters not sampled are not decided')
    return 0


if __name__ == '__main__':
    sys.exit(main())
