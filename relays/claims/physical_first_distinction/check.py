"""Model audit. Unlabelled finite nesting, with and without multiplicity."""
from itertools import product
from collections import Counter
import sys


def check(ok, msg):
    if not ok:
        sys.exit('FAIL: ' + msg)


def rows(n):
    return [tuple(i for i in range(n) if mask >> i & 1) for mask in range(1 << n)]


def colors(graph, count=False):
    # Initial view has no names, colors, degree, objects of reference or roots.
    out = [0]*len(graph)
    for _ in range(len(graph)):
        signatures = []
        for row in graph:
            v = [out[i] for i in row]
            signatures.append(tuple(sorted(v)) if count else frozenset(v))
        code = {}
        out = [code.setdefault(v, len(code)) for v in signatures]
        if len(code) in (1, len(graph)):
            break
    return len(set(out))


def finite_check():
    total = no_empty = 0
    survivors = []
    for n in range(5):
        subsets = rows(n)
        for graph in product(subsets, repeat=n):
            total += 1
            if n >= 2 and () not in graph:
                no_empty += 1
                check(colors(graph) == 1, 'unseeded split')
            if set(subsets[1:]).issubset(graph) and colors(graph) == n:
                survivors.append(graph)
    check(total == 66067 and no_empty == 50977, 'coverage')
    check(survivors == [(), ((0,),)], 'finite models')
    print('DECISIVE: 66067 graphs, 50977 nontrivial leafless graphs collapse, empty and singleton survive')


def count_control():
    graph = [(1,), (2,), (0, 1)]
    for n in (3, 7, 127):
        check(len(graph) == n and colors(graph) == 1 and colors(graph, True) == n,
              'counting comparison')
        if n < 127:
            graph.extend(s for s in rows(n)[1:] if s not in graph)
    print('DECISIVE: counting separates 3, 7 and 127 records without an empty-content record')


def finite_rank():
    # Natural number i encodes the set of positions of its 1 bits.
    patterns = [0]*65536
    coverage = []
    for _ in range(5):
        coverage.append(len(set(patterns)))
        patterns = [sum(1 << j for j in {patterns[k] for k in range(i.bit_length())
                                         if (i >> k) & 1}) for i in range(65536)]
    check(coverage == [1, 2, 4, 16, 65536], 'all finite shapes')
    print('DECISIVE: realized finite views at depths 0 through 4 = 1, 2, 4, 16, 65536')


def profile_control(require_unique):
    # a_i is the i-fold singleton of the empty record.
    # b_i registers a_i and b_(i+1). At truncation depth zero nothing is read.
    # Compare each b_i with a genuine finite tree, cut at exactly depth n.
    def a(i, n):
        return 0 if not n else frozenset() if not i else frozenset([a(i-1, n-1)])

    def b(i, n):
        return 0 if not n else frozenset([a(i, n-1), b(i+1, n-1)])

    def finite_copy(i, n):
        if n == 0:
            return frozenset()
        marker = frozenset()
        for _ in range(i):
            marker = frozenset([marker])
        return frozenset([marker, finite_copy(i+1, n-1)])

    def view(node, n):
        return frozenset(view(v, n-1) for v in node) if n else 0

    totals = Counter()
    for i, n in product(range(8), range(1, 17)):
        finite = finite_copy(i, n)
        check(view(finite, n) == b(i, n), 'finite mimic failed')
        if require_unique:
            check(view(finite, n) != b(i, n), 'a finite view admits a different continuation')
        check(view(finite, n+1) != b(i, n+1), 'next depth did not separate')
        totals[i] += 1
    check(sum(totals.values()) == 128, 'coverage')
    check(len({b(i, 12) for i in range(8)}) == 8, 'different tails merged')
    print('DECISIVE: 128 finite mimics match their stated depths and separate one level later')


if __name__ == '__main__':
    check(sys.argv[1:] in ([], ['--assume-unique']), 'arguments')
    if sys.argv[1:]:
        profile_control(True)
    else:
        finite_check()
        count_control()
        finite_rank()
        profile_control(False)
