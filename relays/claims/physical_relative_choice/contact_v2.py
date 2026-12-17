"""Record interning and literal response counts for the contact test."""
import sys
from collections import Counter
from itertools import product


def require(ok, reason):
    if not ok:
        sys.exit("FAIL: " + reason)


index, rows, ancestry, height = {}, [], [], []


def intern(row):
    key = frozenset(row)
    if key not in index:
        index[key] = len(rows)
        rows.append(key)
        ancestry.append(key.union(*(ancestry[i] for i in key)))
        height.append(1 + max((height[i] for i in key), default=-1))
    return index[key]


e = intern([])
u = intern([e])


def output_rows(x, y):
    choices = [rows[x] ^ {y}]
    for a in ancestry[y]:
        choices.extend([row ^ {a} for row in choices])
    return choices


def outputs(x, y):
    return {intern(s) for s in output_rows(x, y)}


def children(y):
    # Independent construction of the ascending forest.
    past = sorted(ancestry[y])
    for bits in product([False, True], repeat=len(past)):
        yield intern([y] + [v for v, bit in zip(past, bits) if bit])


def levels():
    paths = {u: (u,)}
    for size in [2, 8, 64]:
        new = {}
        for parent, history in paths.items():
            for v in children(parent):
                require(v not in new, 'two parents')
                new[v] = history + (v,)
        paths = new
        require(len(paths) == size, 'level size')
        yield paths


def compare(paths):
    counts, distinct, actual = Counter(), set(), {}
    for x, y in product(paths, repeat=2):
        depth = len(paths[y])-1
        common = next(k for k in range(depth, -1, -1) if paths[x][k] == paths[y][k])
        t = depth - common
        normal = outputs(paths[y][-2], y)
        crossed = outputs(x, y)
        require(normal == crossed if t <= 1 else normal.isdisjoint(crossed), 'contact sets')
        distinct.update(crossed)
        gain = 1 << max(0, t-1)
        counts[gain] += 1
        baseline = len(set(output_rows(y, next(iter(normal)))))
        for z in crossed:
            require(ancestry[z] == ancestry[x] | ancestry[y] | {y}, 'union')
            if z not in actual:
                actual[z] = len(set(output_rows(y, z)))
            require(actual[z] == baseline*gain, 'response count')
    # Independently partition inputs by private direct links.
    cosets = 0
    for y in paths:
        keys = {rows[x] - ancestry[y] for x in paths}
        cosets += len(keys)
        if len(paths) == 64:
            require(Counter(map(len, keys)) == {0: 1, 1: 7, 2: 4}, 'private links')
    predicted = cosets * (1 << (depth+1))
    if predicted != len(distinct):
        print(f'COSET CHECK: {len(paths)} endpoints, {cosets} classes, '
          f'{predicted} predicted and {len(distinct)} actual', file=sys.stderr)
    require(len(distinct) == predicted, 'private link count')
    return counts, len(distinct)


def reciprocal(x, y):
    for z, w in product(outputs(x, y), outputs(y, x)):
        require(z != w and height[z] == height[w] == height[y]+1, 'reciprocal height')
        shared = ancestry[x] | ancestry[y]
        require(ancestry[z] == shared | {y} and ancestry[w] == shared | {x}, 'reciprocal past')
        require(ancestry[z] - ancestry[w] == {y} and ancestry[w] - ancestry[z] == {x},
                'lost private ancestors')
        yield z, w


def main():
    require(sys.argv[1:] in ([], ['--erase']), 'arguments')
    if sys.argv[1:]:
        a, b = sorted(children(u))
        y = next(children(a))
        x = next(children(b))
        baseline = {len(set(output_rows(y, z))) for z in outputs(a, y)}
        crossed = {len(set(output_rows(y, z))) for z in outputs(x, y)}
        require(baseline == crossed, 'different earlier branches change the response count')
    tiers = list(levels())
    results = [compare(paths) for paths in tiers]
    counts, distinct = results[-1]
    require(counts == {1: 512, 2: 1536, 4: 2048} and distinct == 12288, 'census')
    print(f'DECISIVE: 2,8,64 endpoints, depth three gains {sorted(counts.items())}, {distinct} outputs')
    pairs, repeats = 0, 0
    for tier in tiers[:2]:
        for x, y in product(tier, repeat=2):
            if x == y:
                continue
            for z, w in reciprocal(x, y):
                pairs += 1
                if tier is tiers[0]:
                    prior = len(set(output_rows(w, z)))
                    for v, q in reciprocal(z, w):
                        require(len(set(output_rows(q, v))) == 4*prior and
                                len(set(output_rows(v, q))) == 4*prior, 'fourfold growth')
                        repeats += 1
    require(pairs == 3616 and repeats == 2048, 'pair coverage')
    print(f'DECISIVE: {pairs} ordered reciprocal outcomes, {repeats} second outcomes with gain four')
    require(outputs(u, e) == {e} and ancestry[e] != ancestry[u] | ancestry[e] | {e},
            'missing height control')
    print('DECISIVE: unequal-height reversal can erase the actor from the past')


if __name__ == '__main__':
    main()
