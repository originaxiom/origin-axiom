"""One-step reconstruction on unordered inputs. Exact set operations."""
import sys
from functools import lru_cache
from itertools import combinations, product


def need(ok, msg):
    if not ok:
        sys.exit("FAIL: " + msg)


@lru_cache(None)
def hf(i):
    return frozenset(hf(j) for j in range(i.bit_length()) if i >> j & 1)


@lru_cache(None)
def level(v):
    return max((level(a)+1 for a in v), default=0)


@lru_cache(None)
def down(v):
    return v.union(*(down(a) for a in v))


@lru_cache(None)
def menu(x, y):
    current = {x ^ {y}}
    for a in down(y):
        current.update([v ^ {a} for v in current])
    return frozenset(current)


box = list(map(hf, range(16)))
e = box[0]
fork = frozenset(box[2:4])


def mate(x):
    return x ^ {e}


def outcomes(pair, rival):
    x, y = pair
    if rival and mate(x) == y:
        return {frozenset((z, mate(z))) for z in menu(x, y) | menu(y, x)}
    return {frozenset(t) for t in product(menu(x, y), menu(y, x))}


def recover(out):
    parents = frozenset(max(v, key=level) for v in out)
    if len(parents) == 2:
        return parents
    return parents | frozenset(map(mate, parents))


def twin_flip(x):
    @lru_cache(None)
    def f(v):
        if v in (x, mate(x)):
            return mate(v)
        return frozenset(map(f, v))
    return f


def main():
    need(sys.argv[1:] in ([], ['--equate']), 'arguments')
    if sys.argv[1:]:
        for out in outcomes(fork, True):
            need(recover(out) == fork, 'failed decoding')
            need(fork <= frozenset.union(*(down(v) for v in out)),
                 'recovery does not require both ancestors')
    inputs = [frozenset((x, y)) for x, y in combinations(box, 2) if level(x) == level(y)]
    special = [p for p in inputs if mate(next(iter(p))) in p]
    need((len(inputs), len(special)) == (67, 7), 'input coverage')
    count = 0
    for pair in inputs:
        for rival in [False, True]:
            possible = outcomes(pair, rival)
            need(possible, 'empty family')
            for out in possible:
                count += 1
                need(len(out) == 2 and recover(out) == pair, 'wrong input')
                registered = pair <= frozenset.union(*(down(v) for v in out))
                need(registered == (not rival or pair not in special), 'ancestry contrast')
    print(f'DECISIVE: {count} recoveries over 67 pairs, 7 partner inputs distinguish the laws')
    flips = 0
    for x, y in product(box, repeat=2):
        if level(x) != level(y) or x == y or x == mate(y):
            continue
        f = twin_flip(x)
        need(f(x) != x and f(y) == y and all(f(v) == v for v in menu(x, y)), 'lost actor')
        for a, b in product(box, repeat=2):
            need(frozenset(map(f, menu(a, b))) == menu(f(a), f(b)), 'relation transport')
        flips += 1
        f.cache_clear()
    need(flips == 120, 'order coverage')
    print('DECISIVE: 120 nonpartner orders, swapped missing name and fixed every same-side output')
    for rival, arities in [(False, (4, 8, 32)), (True, (4, 8, 16))]:
        frontier = {fork}
        for i, b in enumerate(arities):
            need({len(menu(e, v)) for pair in frontier for v in pair} == {b}, 'arity')
            if i != 2:
                frontier = {out for pair in frontier for out in outcomes(pair, rival)}
    print('DECISIVE: successive response counts 4,8,32 versus 4,8,16')


if __name__ == '__main__':
    main()
