"""Post-observation cross-check by lifting columns and inverse middle recovery."""
from collections import Counter
from itertools import product


def check(m):
    # Generate middle words by right, not left, multiplication.
    start = (1, 0, 0, 1)
    middle, todo = {start}, [start]
    while todo:
        a, b, c, d = todo.pop()
        for g in (((a+b) % m, b, (c+d) % m, d),
                  (a, (5*a+b) % m, c, (5*c+d) % m)):
            if g not in middle:
                todo.append(g)
                middle.add(g)
    bins = Counter()
    for a, c in product(range(1, m, 5), range(0, m, 5)):
        for b in range(m):
            d = pow(a, -1, m)*(1+b*c) % m
            # E inverse times g times D inverse, E=(1,1;4,5), D=(5,4;1,1).
            i, j, k, l = 5*a-c, 5*b-d, c-4*a, d-4*b
            pre = ((i-j) % m, (5*j-4*i) % m, (k-l) % m, (5*l-4*k) % m)
            if pre not in middle or (a*d-b*c) % m != 1:
                raise SystemExit("unreachable determinant-one completion")
            bins[b % 5] += 1
    expected = {25: 125, 125: 15625}[m]
    if bins != {i: expected for i in range(5)} or len(middle) != 5*expected:
        raise SystemExit("wrong fibre count")
    print(m, sorted(bins.items()), len(middle))


def congruence():
    points = list(product(range(5), repeat=2))
    rows = {(i, j): tuple(bool((i*y-j*x) % 5) for x, y in points) for i, j in points}
    periods = [(a, b) for a, b in points if all(
        rows[(x, y)] == rows[((x+a) % 5, (y+b) % 5)] for x, y in points)]
    if periods != [(0, 0)] or len(set(rows.values())) != 7:
        raise SystemExit("unexpected continuation symmetry")
    print("binary rows", len(set(rows.values())), "translation periods", periods)


if __name__ == "__main__":
    check(25)
    check(125)
    congruence()
