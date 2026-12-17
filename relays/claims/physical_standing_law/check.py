"""Timeless triple relation. Exact finite controls, no empirical inputs."""
import sys
from collections import Counter
from itertools import product


def require(ok, msg):
    if not ok:
        sys.exit("FAIL: " + msg)


def subsets(s):
    items = tuple(s)
    for selected in product((False, True), repeat=len(items)):
        yield frozenset(i for i, keep in zip(items, selected) if keep)


def local():
    # An integer mask indexes a family, whose elements are themselves masks.
    count = 0
    for n in range(4):
        for cyclic in (False, True):
            size = 1 << (n + (not cyclic))
            survivors = []
            for family in range(1, 1 << size):
                count += 1
                if family & 1:
                    continue
                if all((family >> (s ^ (1 << i))) & 1
                       for s in range(size) if (family >> s) & 1 for i in range(n)):
                    survivors.append(family)
            expected = [] if cyclic else [sum(1 << s for s in range(1 << n, size))]
            require(survivors == expected, 'local response orbit')
    print(f'DECISIVE: {count} nonempty families, unique live orbit for fresh actor, none for cyclic actor')


def boundary():
    # Actors here are the first four hereditarily finite sets in binary coding.
    inside = [set(), {0}, {0, 1}, {0, 1}]
    menus = []
    for y, nested in enumerate(inside):
        without = set(subsets(nested))
        with_actor = {s | {y} for s in without}
        menus.append([without, with_actor, without | with_actor])
    possible = []
    for selectors in product(range(3), repeat=4):
        families = [menus[y][j] for y, j in enumerate(selectors)]
        if sum(map(len, families)) == len(set.union(*families)):
            possible.append(selectors)
    require(possible == [(0, 1, 1, 1), (1, 1, 1, 1), (2, 1, 1, 1)], 'silent boundary')
    print('DECISIVE: actor recovery alone leaves three menus at the empty record and one elsewhere')


def past(y):
    known = set()
    stack = list(y)
    while stack:
        v = stack.pop()
        if v not in known:
            known.add(v)
            stack.extend(v)
    return frozenset(known)


def rank(y):
    return 1+max(map(rank, y), default=-1)


def responses(x, y):
    for s in subsets(past(y)):
        yield x ^ (s | {y})


def triples(silent):
    e = frozenset()
    if silent:
        # Replace only e's response family by the singleton empty change.
        x = y = e
        z = x ^ frozenset()
        require(z != x, 'silent empty actor permits a static history')
    nodes = frozenset()
    for _ in range(4):
        nodes = frozenset(subsets(nodes))
    count = 0
    for x, y in product(nodes, repeat=2):
        for z in responses(x, y):
            count += 1
            require(x in responses(z, y), 'lost reversal')
            require(z != x and max(rank(x), rank(z)) > rank(y), 'local peak')
            footprints = x ^ z
            require([v for v in footprints if footprints - {v} <= past(v)] == [y],
                    'lost actor')
            if rank(x) <= rank(y):
                require(rank(z) == rank(y)+1, 'wrong increment')
    print(f'DECISIVE: {count} triples over 256 ordered inputs, reversal and no local peak')


def paths():
    e = frozenset()
    x = frozenset([e])
    y = frozenset([x])
    frontier = [(x, y, ())]
    for t in range(1, 5):
        children = []
        seen = set()
        for a, b, word in frontier:
            for c in responses(a, b):
                require(c not in seen, 'merged branches')
                seen.add(c)
                require(past(c) == past(b) | {b}, 'lost or imported contents')
                require([u for u in c if rank(u) == rank(c)-1] == [b], 'lost parent')
                children.append((b, c, word + (int(a in c),)))
        frontier = children
        expected = 1 << (2*t+t*(t-1)//2)
        counts = Counter(word for _, _, word in frontier)
        require(len(frontier) == expected and len(counts) == 2**t and
                set(counts.values()) == {expected//2**t}, 'binary projection')
    print('DECISIVE: 16384 distinct four-step endpoints, 16 binary words with 1024 lifts apiece')


if __name__ == '__main__':
    require(sys.argv[1:] in ([], ['--silent']), 'arguments')
    if sys.argv[1:]:
        triples(True)
    else:
        local()
        boundary()
        triples(False)
        paths()
