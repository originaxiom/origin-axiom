"""Simultaneous transport of two co-evolving records, no external libraries."""
import sys
from functools import lru_cache
from itertools import product


def need(ok, msg):
    if not ok:
        sys.exit("FAIL: " + msg)


@lru_cache(None)
def past(x):
    return x.union(*(past(v) for v in x))


@lru_cache(None)
def height(x):
    return 1+max((height(v) for v in x), default=-1)


@lru_cache(None)
def outputs(x, y):
    rows = {x ^ {y}}
    for a in past(y):
        rows |= {v ^ {a} for v in rows}
    return frozenset(rows)


def simultaneous(pair):
    x, y = pair
    return product(outputs(x, y), outputs(y, x))


def map_pair(f, pair):
    return tuple(map(f, pair))


def relabel(actor, mask):
    need(mask <= past(actor), 'not below actor')

    @lru_cache(None)
    def auto(v):
        result = frozenset(map(auto, v))
        return result ^ mask if actor in v else result
    return auto


def align(source, target):
    current = list(source)
    # The first two alternatives are children of the same actor.
    lower = next(iter(past(source[0][0]) - {e}))
    for depth, wanted in enumerate(target):
        for i in [0, 1]:
            actor = lower if depth == 0 else wanted_parent[1-i]
            mask = current[depth][i] ^ wanted[i]
            if not mask:
                continue
            f = relabel(actor, mask)
            before = current[-1]
            current = [map_pair(f, pair) for pair in current]
            for a, b in [before, before[::-1]]:
                need(frozenset(map(f, outputs(a, b))) == outputs(f(a), f(b)), 'lost future')
            need(tuple(current[:depth]) == target[:depth], 'prefix changed')
            f.cache_clear()
        need(current[depth] == wanted, 'simultaneous alignment')
        wanted_parent = wanted


def individual():
    a, b = tuple(fork)
    branches = [outputs(u, a), outputs(u, b)]
    level = branches[0] | branches[1]
    need(len(level) == 8, 'size')
    source = next(iter(branches[0]))
    for parent, children in zip([a, b], branches):
        moved = relabel(u, a ^ parent)(source)
        for z in children:
            need(relabel(parent, moved ^ z)(moved) == z, 'individual orbit')
    counts = {len(outputs(y, z)) for x, y in product(level, repeat=2) if x != y
              for z in outputs(x, y)}
    need(counts == {16, 32}, 'contact counts')
    return counts


def main():
    need(sys.argv[1:] in ([], ['--independent']), 'arguments')
    counts = individual()
    if sys.argv[1:]:
        need(len(counts) == 1, 'independent orbit labels lose contact')
    need(len(outputs(e, e)) == 1 and len(fork) == 2, 'start')
    paths = [(pair,) for pair in product(fork, repeat=2) if pair[0] != pair[1]]
    for depth, (total, arity, common) in enumerate([(2, 4, 2), (32, 8, 2), (2048, 32, 4)]):
        need(len(set(paths)) == len(paths) == total, 'path count')
        omitted = 0
        for path in paths:
            a, b = path[-1]
            need(a != b and height(a) == height(b) == 2+depth, 'height')
            need(len(outputs(a, b)) == len(outputs(b, a)) == arity, 'arity')
            need(len(past(a) & past(b)) == common, 'intersection')
            for i, v in enumerate((a, b)):
                parent = max(v, key=height)
                x = e if not depth else path[-2][i]
                need(parent == (u if not depth else path[-2][1-i]), 'actor')
                actual = outputs(x, parent)
                ordinary = outputs(e, parent)
                if v not in ordinary:
                    omitted += 1
                    need(len(v - past(parent) - {parent}) == 1 and ordinary.isdisjoint(actual),
                         'expected private link')
                orbit = {relabel(parent, z - {parent})(v) for z in ordinary}
                need(v in orbit and orbit == actual and len(orbit) >= 2**(height(v)-1), 'width')
            align(paths[0], path)
        need(omitted == (0, 0, 4096)[depth], 'ordinary omitted count')
        if depth < 2:
            paths = [p + (next_pair,) for p in paths for next_pair in simultaneous(p[-1])]
    print('DECISIVE: 2,32,2048 histories all aligned including both futures, arities 4,8,32')
    x = y = e
    for k in range(1, 10):
        z = x ^ {y}
        need(height(z) == k and z in outputs(x, y), 'membership selector')
        x, y = y, z
    print('DECISIVE: width passed, 4096 outside ordinary menu, direct membership selects through height 9')
    print('DECISIVE: one orbit of 8 individual records, different joint counts 16 and 32')


if __name__ == '__main__':
    e = frozenset()
    u = frozenset([e])
    fork = outputs(e, u)
    main()
