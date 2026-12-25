"""K9.5, a side look: a closed odd history with no axis, one further circle, the turn T turning the circle round as well. (N x circle)/T has 2 x 2 = 4 places
where four-space is taken with x and -x as one; repaired, four spheres of self-crossing -2, not meeting, and nothing else (the first homology of N is finite).
Which whole-number lattices can hold them, and which groups' roots have room? Whole numbers only; no data."""
import itertools
import sympy as sp
# the lattice of a closed four-space is its own dual: it lies over the four spheres' own by a set C of halves (words of 0 and 1), closed, of 4 words, integral
words = list(itertools.product((0, 1), repeat=4)); add = lambda a, b: tuple((x + y) % 2 for x, y in zip(a, b))
def integral(C): return all(sum(x * y for x, y in zip(a, b)) % 2 == 0 for a in C for b in C)      # (a/2).(b/2) with squares -2: -(a.b)/2
codes = {frozenset({(0,) * 4, a, b, add(a, b)}) for a in words for b in words if any(a) and any(b) and a != b}; codes = [C for C in codes if integral(C)]
print('ways to fill up the four spheres to a lattice that is its own dual: %d; each has words of two halves, of square -1: %s' % (len(codes), all(any(sum(c) == 2 for c in C) for C in codes)))
def gram(C):
    gens = [sp.Matrix([sp.Rational(2 * (i == j)) / 2 for j in range(4)]).T for i in range(4)] + [sp.Matrix([sp.Rational(x, 2) for x in c]).T for c in C if any(c)]
    vec = set()
    for co in itertools.product((-2, -1, 0, 1, 2), repeat=4):
        for c in C:
            v = tuple(sp.Rational(a) + sp.Rational(x, 2) for a, x in zip(co, c)); s = 2 * sum(x * x for x in v)
            if s == 1: vec.add(v)
    return vec
print('vectors of square -1 in each: %s (the lattice of four plain axes has 8)' % sorted({len(gram(C)) for C in codes}))
roots = [v for v in itertools.product((-1, 0, 1), repeat=4) if sum(x * x for x in v) == 2]; dot = lambda a, b: sum(x * y for x, y in zip(a, b))
print('vectors of square -2 over four plain axes: %d, the roots of SO(8)' % len(roots))
def chains(n):                                            # simple roots of SU(n + 1): a chain
    out = [(r,) for r in roots]
    for _ in range(n - 1): out = [c + (r,) for c in out for r in roots if dot(c[-1], r) == -1 and all(dot(q, r) == 0 for q in c[:-1])]
    return [c for c in out if sp.Matrix(c).rank() == n]
c2 = chains(2); print('SU(3) has room: %s; SU(4): %s; SU(5): %s' % (bool(c2), bool(chains(3)), bool(chains(4))))
print('SU(3) and beside it SU(2), with no crossing: %s' % any(all(dot(r, q) == 0 for q in c) for c in c2 for r in roots))
print('SU(5) would need a lattice of volume 5, which is no square: 5 = index x index is impossible in a lattice that is its own dual')
