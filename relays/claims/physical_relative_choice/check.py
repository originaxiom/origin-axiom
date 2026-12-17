"""Producer controls for choice under transport. All arithmetic exact."""
import sys
from functools import lru_cache
from itertools import product


def require(ok, reason):
    if not ok:
        sys.exit("FAIL: " + reason)


@lru_cache(None)
def record(n):
    return frozenset(record(i) for i in range(n.bit_length()) if n >> i & 1)


@lru_cache(None)
def past(v):
    return v.union(*(past(w) for w in v))


def subsets(s):
    items = list(s)
    for flags in product([False, True], repeat=len(items)):
        yield frozenset(v for v, flag in zip(items, flags) if flag)


e = record(0)
sample = tuple(map(record, range(16)))


@lru_cache(None)
def options(x, y, mixed=False):
    result = frozenset(x ^ (s | {y}) for s in subsets(past(y)))
    return result | {x} if mixed and not y else result


def relation(x, a, z, mixed):
    d = x ^ z
    return (a in d and d - {a} <= past(a)) or (mixed and not a and not d)


def flip(y, t, pattern=None):
    # For targeted swaps t is the least element. Test the untouched input.
    others = past(y) - {t}

    @lru_cache(None)
    def perm(v):
        image = frozenset(map(perm, v))
        if y in v and (pattern is None or v & others == pattern):
            image = image ^ {t}
        return image
    return perm


def generators(y):
    for a in past(y):
        yield flip(y, a)
    for s in subsets(past(y) - {e}):
        yield flip(y, e, s)


def transport():
    count = 0
    for y in sample[1:]:
        for p in generators(y):
            require(all(p(v) == v for v in past(y) | {y}), 'past moved')
            for x, a in product(sample, repeat=2):
                for mixed in [False, True]:
                    before = options(x, a, mixed)
                    after = options(p(x), p(a), mixed)
                    require(frozenset(map(p, before)) == after, 'response transport')
                    require(all(p(p(z)) == z for z in before), 'extension not involutive')
                    count += 1
            p.cache_clear()
    print(f'DECISIVE: {count} full response-set transports including outputs beyond the input box')


def mate(z, choices, actors, mixed):
    # Only the incidence of the relation is read. Extra actor candidates
    # are present. No test of an actor against a named empty record.
    pairs = []
    for a in actors:
        seen = [w for w in choices if w != z and relation(z, a, w, mixed)]
        if len(seen) == 1:
            pairs.append(seen[0])
    require(len(pairs) == 1, 'ambiguous call')
    return pairs[0]


def compare():
    count = 0
    for y in sample[1:]:
        choices = options(e, y)
        for z in choices:
            p = flip(y, e, z & (past(y) - {e}))
            for mixed in [False, True]:
                w = mate(z, choices, sample, mixed)
                require(w == z ^ {e} and p(z) == w, 'incorrect partner')
                left = options(y, z, mixed)
                right = options(y, w, mixed)
                require(left.isdisjoint(right), 'merged children')
                require(frozenset(map(p, left)) == right, 'missing continuation')
                count += 1
    print(f'DECISIVE: {count} comparisons, disjoint labelled next sets, equal after transport')


def perms(y):
    leaves = list(options(e, y))
    ps = [tuple(leaves.index(p(z)) for z in leaves) for p in generators(y)]
    require(all(sorted(p) == list(range(len(leaves))) for p in ps), 'not a permutation')
    return leaves, ps


def equivariance():
    tested = 0
    for y in sample[1:8]:
        leaves, ps = perms(y)
        if len(leaves) > 4:
            continue
        ids = range(len(leaves))
        allowed = [f for f in product(ids, repeat=len(leaves))
                   if all(f[p[i]] == p[f[i]] for p in ps for i in ids)]
        expected = {tuple(ids), tuple(leaves.index(v ^ {e}) for v in leaves)}
        require(set(allowed) == expected, 'equivariant maps')
        tested += 1
    leaves, ps = perms(record(4))
    pairs = {frozenset(i for i, j in enumerate(p) if i != j) for p in ps}
    swaps = [s for s in pairs if len(s) == 2]
    require(len(leaves) == 8 and len(swaps) == 4 and
            len(set.union(set(), *swaps)) == 8, 'tower')
    require(not any(all(p[i] == i for p in ps) for i in range(8)), 'fixed leaf')
    print(f'DECISIVE: {tested} small actors with two equivariant maps, tower has 8 choices and 4 swaps')


def rank(rows):
    # Integer elimination without division.
    b = [list(row) for row in rows]
    i = 0
    for j in range(len(b[0])):
        pivot = next((k for k in range(i, len(b)) if b[k][j]), None)
        if pivot is None:
            continue
        b[i], b[pivot] = b[pivot], b[i]
        for k in range(i+1, len(b)):
            if b[k][j]:
                b[k] = [b[i][j]*v - b[k][j]*w for v, w in zip(b[k], b[i])]
        i += 1
    return i


def linear():
    dims = []
    for y in sample[1:]:
        leaves, ps = perms(y)
        plus = [i for i, v in enumerate(leaves) if e not in v]
        minus = [leaves.index(leaves[i] ^ {e}) for i in plus]
        basis = [tuple(int(i == j) for j in plus) for i in plus]
        neg = lambda row: tuple(-v for v in row)
        vec = dict(zip(plus + minus, basis + list(map(neg, basis))))
        support = {frozenset(k for k, v in enumerate(p) if k != v) for p in ps}
        for i, j in zip(plus, minus):
            require(frozenset([i, j]) in support, 'missing independent swap')
        for p in ps:
            columns = [vec[p[i]] for i in plus]
            require(len({tuple(map(abs, v)) for v in columns}) == len(plus), 'singular')
            require(all(vec[p[j]] == neg(col) for j, col in zip(minus, columns)),
                    'incorrect sign transport')
        diffs = [[a-b for a, b in zip(vec[i], vec[j])] for i, j in zip(plus, minus)]
        dims.append(rank(diffs))
        require(dims[-1] == len(leaves)//2, 'dependent differences')
    require(max(dims) == 8, 'maximum')
    print(f'DECISIVE: {len(dims)} signed-coordinate tests, largest difference rank {max(dims)}')


if __name__ == '__main__':
    require(sys.argv[1:] in ([], ['--prefer-direct']), 'arguments')
    if sys.argv[1:]:
        y = record(4)
        p = flip(y, e)
        x = record(2)
        require(x in y and p(x) == x and all(p(v) == v for v in past(y) | {y}), 'bad control')
        require(p(x ^ {y}) == p(x) ^ {p(y)}, 'direct choice moves while the whole past stays fixed')
    else:
        transport()
        compare()
        equivariance()
        linear()
