"""Exact rooted incidence test, including the lossy rival."""
import sys
from collections import Counter
from itertools import product


def require(ok, msg):
    if not ok:
        sys.exit("FAIL: " + msg)


def build(bits, n):
    source = iter(bits)
    vertices = [frozenset()]
    for i in range(1, n+1):
        row = {vertices[-1]}
        row.update(v for v in vertices[:-1] if next(source))
        vertices.append(frozenset(row))
    require(next(source, None) is None, 'trailing bits')
    return vertices[-1]


def decode(tip):
    # The mandatory parent chain makes all reachable vertices comparable.
    found = set()
    todo = [tip]
    while todo:
        node = todo.pop()
        if node not in found:
            found.add(node)
            todo.extend(node)
    order = []
    while found:
        ready = [v for v in found if v.isdisjoint(found)]
        require(len(ready) == 1, 'ambiguous past')
        order.extend(ready)
        found.remove(ready[0])
    bits, projection = [], []
    for i in range(1, len(order)):
        require(order[i-1] in order[i], 'missing parent')
        row = [int(v in order[i]) for v in order[:i-1]]
        bits.extend(row)
        if row:
            projection.append(row[-1])
    return tuple(bits), tuple(projection), len(order)-1


def matrix(bits):
    a, b, c, d = 1, 0, 0, 1
    for bit in bits:
        if bit:
            c, d = c+a, d+b
        else:
            a, b = a+c, b+d
    return a, b, c, d


def main():
    require(sys.argv[1:] in ([], ['--one-bit']), 'arguments')
    total = 0
    for n in range(1, 7):
        tips, products, counts = set(), set(), Counter()
        size = n*(n-1)//2
        for bits in product((0, 1), repeat=size):
            tip = build(bits, n)
            actual, projected, depth = decode(tip)
            require((actual, depth) == (bits, n), 'round trip')
            tips.add(tip)
            products.add(matrix(actual))
            counts[projected] += 1
        require(len(tips) == len(products) == 2**size, 'collision')
        require(len(counts) == 2**(n-1) and set(counts.values()) == {2**(size-n+1)},
                'incorrect fibers')
        total += len(tips)
    if sys.argv[1:]:
        require(len(counts) == len(tips), 'one bit merges distinct histories')
    print(f'DECISIVE: {total} paths, depth six has {len(tips)} tips, '
          f'{len(products)} products and {len(counts)} projections of {max(counts.values())} each')


if __name__ == '__main__':
    main()
