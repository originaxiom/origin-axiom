"""Exact producer check. Only finite sets and integer arithmetic."""
from collections import Counter, defaultdict
from itertools import product
import sys

I = (1, 0, 0, 1)
L = (1, 1, 0, 1)
R = (1, 0, 1, 1)
ZERO = (0, 0, 0, 0)


def require(ok, msg):
    if not ok:
        sys.exit("FAIL: " + msg)


def red(x, m=5):
    return tuple(a % m for a in x)


def mul(x, y, m=25):
    a, b, c, d = x
    e, f, g, h = y
    return ((a*e+b*g) % m, (a*f+b*h) % m,
            (c*e+d*g) % m, (c*f+d*h) % m)


def act(g, x, m=25):
    a, b, c, d = g
    return mul(mul(g, x, m), (d, -b, -c, a), m)


def move(g, q):
    return frozenset(act(g, x) for x in q)


def parent(q):
    return frozenset(map(red, q))


def group():
    seen, todo = {I}, [I]
    while todo:
        g = todo.pop()
        for h in (L, R):
            x = mul(h, g)
            if x not in seen:
                seen.add(x)
                todo.append(x)
    return seen


def bracket(x, a):
    return tuple((u-v) % 5 for u, v in zip(mul(x, a, 5), mul(a, x, 5)))


def additive_span(orbit):
    span = {ZERO}
    for v in orbit:
        span = {tuple((a + t*b) % 5 for a, b in zip(x, v))
                for x in span for t in range(5)}
    return span


def check_fibre(p, children, stab, translations, reset, plant):
    observed = {parent(q) if plant else q for q in children}
    require(len(observed) == 125, f"expected 125 distinct children, saw {len(observed)}")
    require(len(p) == 6 and len(stab) == 24, "parent or stabilizer")
    vectors = set(translations.values())
    orbits = {frozenset(act(h, x, 5) for h in stab) for x in vectors}
    require(len(orbits) == 15 and set().union(*orbits) == vectors, "relative orbits")
    for orbit in orbits:
        if orbit != {ZERO}:
            require(additive_span(orbit) == vectors, "proper invariant span")

    # Decode without a chosen lift of any root. A root is matched by reduction.
    order = sorted(p)
    decode = {tuple(bracket(x, a) for a in order): x for x in vectors}
    require(len(decode) == 125, "ambiguous displacement")
    roots = {q: {red(a): a for a in q} for q in children}
    for q, before in roots.items():
        images = set()
        for g, x in translations.items():
            target = move(g, q)
            images.add(target)
            require(target in children, "translation leaves parent")
            after = roots[target]
            delta = tuple(tuple(((v-u)//5) % 5 for u, v in zip(before[a], after[a]))
                          for a in order)
            require(decode.get(delta) == x, "wrong relative displacement")
        require(images == children, "translation not regular")

    for g, paired in ((I, 125), (reset, 0)):
        after = {q: move(g, q) for q in children}
        require(Counter(after.values()) == Counter(children), "changed marginal")
        require(sum(t == q for q, t in after.items()) == paired, "paired contrast")
        require(sum(t == r for t in after.values() for r in children) == 125,
                "independent contrast")


def main():
    require(sys.argv[1:] in ([], ["--keep-coarse"]), "unknown argument")
    group25 = group()
    lifts = defaultdict(set)
    for g in group25:
        a, b, c, d = g
        require((a*d-b*c) % 25 == 1, "determinant")
        lifts[red(g)].add(g)
    require(len(lifts) == 120 and all(len(s) == 125 for s in lifts.values()), "lifts")
    reset = (1, 5, 0, 1)
    for g in lifts[L]:
        x = I
        for _ in range(5):
            x = mul(g, x)
        require(x == reset, "lift of shear has wrong fifth power")
    translations = {g: tuple(((a-b)//5) % 5 for a, b in zip(g, I)) for g in lifts[I]}
    require(set(translations.values()) ==
            {(a, b, c, -a % 5) for a, b, c in product(range(5), repeat=3)}, "kernel")

    i, j = (7, 0, 0, 18), (0, 1, 24, 0)
    q0 = frozenset(red(tuple(s*v for v in x), 25)
                   for x in (i, j, mul(i, j)) for s in (-1, 1))
    minus = (24, 0, 0, 24)
    require(len(q0) == 6 and all(mul(x, x) == minus for x in q0)
            and {mul(x, y) for x in q0 for y in q0} == q0 | {I, minus}, "quaternion")
    fibres = defaultdict(set)
    counts = Counter(move(g, q0) for g in group25)
    require(len(counts) == 625 and set(counts.values()) == {24}, "orbit or stabilizer")
    for q in counts:
        fibres[parent(q)].add(q)
    require(len(fibres) == 5, "parent count")
    for p, children in fibres.items():
        stab = {g for g in lifts if frozenset(act(g, a, 5) for a in p) == p}
        check_fibre(p, children, stab, translations, reset, bool(sys.argv[1:]))
    print("DECISIVE: G25=15000 supports=625 stabilizer=24 parents=5 children=125")
    print("DECISIVE: shear lifts=125 same fifth power, translations decoded=78125/78125")
    print("DECISIVE: each parent has 15 displacement orbits, all 14 nonzero orbits span")
    print("DECISIVE: uniform marginals, paired matches 125->0/125, independent 125->125/15625")


if __name__ == "__main__":
    main()
