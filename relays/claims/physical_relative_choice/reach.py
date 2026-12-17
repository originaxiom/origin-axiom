"""Construct signed routes and check them against a literal edge oracle."""
import sys
from functools import lru_cache
from itertools import product, combinations


def require(ok, msg):
    if not ok:
        sys.exit("FAIL: " + msg)


@lru_cache(None)
def hf(i):
    return frozenset(hf(j) for j in range(i.bit_length()) if (i >> j) & 1)


e, u, p, q = map(hf, range(4))
start = (e, e)


@lru_cache(None)
def past(t):
    return t.union(*(past(a) for a in t))


@lru_cache(None)
def height(t):
    return 1 + max((height(a) for a in t), default=-1)


def names(pair):
    return past(pair[0]) | past(pair[1])


def reduce_pair(pair):
    route = [pair]
    while names(route[-1]):
        x, y = route[-1]
        old = names((x, y))
        c = x | y
        a = max(c, key=height)
        # Change the first entry through y. Retain C as the store.
        if c != x:
            route.extend([(y, x ^ {y}), (c, y)])
        if y != a:
            route.extend([(y ^ {c}, c), (c, a)])
        route.append((a, c - {a}))
        require(names(route[-1]) == old - {a}, 'failed descent')
    require(route[-1] == start, 'nonempty root')
    return route


def forward(pair):
    x, y = pair
    # Enumerate every allowed output, using a separate iterative traversal.
    found = set()
    todo = list(y)
    while todo:
        v = todo.pop()
        if v not in found:
            found.add(v)
            todo.extend(v)
    return {(y, (x ^ {y}).symmetric_difference(s))
            for k in range(len(found)+1) for s in combinations(found, k)}


def adjacent(pair):
    return forward(pair) | {v[::-1] for v in forward(pair[::-1])}


def validate(route):
    for left, right in zip(route, route[1:]):
        require(right in adjacent(left) and left in adjacent(right), 'invalid edge')
        require(len(names(left) ^ names(right)) <= 1, 'edge changes too much')


def breadth(signed):
    visited = frontier = {start}
    for depth in range(1, 5):
        move = adjacent if signed else forward
        following = {v for state in frontier for v in move(state)}
        if not signed:
            require(all((height(x), height(y)) == (depth-1, depth) for x, y in following),
                    'forward rise')
        frontier = following - visited
        require(all(len(names(v)) <= depth for v in frontier), 'lower bound')
        visited = visited | following
        if depth == 3:
            require((q, p) not in visited, 'early siblings')
    return visited


def main():
    require(sys.argv[1:] in ([], ['--forward-only']), 'arguments')
    directed = breadth(False)
    if sys.argv[1:]:
        require((q, p) in directed, 'siblings require a reverse step')
    steps = 0
    for pair in product(map(hf, range(16)), repeat=2):
        route = reduce_pair(pair)
        n = len(names(pair))
        require(n <= len(route)-1 <= 5*n, 'length')
        validate(route)
        steps += len(route)-1
    print(f'DECISIVE: 256 signed routes, {steps} edges checked in both directions')
    signed = breadth(True)
    require((q, p) in signed and (q, p) not in directed, 'four-step siblings')
    print(f'DECISIVE: {len(signed)} signed states through depth four, siblings first at four')
    x, y = frozenset([p]), frozenset([q])
    validate(reduce_pair((x, y))[::-1])
    ordinary = {len(forward(pair)) for pair in forward((q, y))}
    crossed = {len(forward(pair)) for pair in forward((x, y))}
    require(ordinary == {16} and crossed == {32}, 'contact gain')
    print('DECISIVE: reached the private-parent contact, next counts 16 and 32')


if __name__ == '__main__':
    main()
