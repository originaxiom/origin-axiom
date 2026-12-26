"""B2078: matter made of five things on a closed odd history with no axis (T T = 1), a field T of SU(5) along the run, D further dimensions, D even.
A state on which T is z has hand z (B2071). Three fields close: none, 3 + 2 and 4 + 1 (two or four minus signs). The anomaly is the part of degree
D/2 + 1 of  sum over the states of hand * e^charge * A-roof(R).  What is free, what is a product of two invariants (so that one field of forms can take it
away), and for how many copies.  Exact. No data."""
import itertools
import sympy as sp
x = sp.symbols('x1:6'); p1, p2, p3 = sp.symbols('p1 p2 p3')                # a charge has degree 1, p1 degree 2, p2 degree 4, p3 degree 6
A = {0: sp.Integer(1), 2: -p1/24, 4: (7*p1**2 - 4*p2)/5760, 6: (-31*p1**3 + 44*p1*p2 - 16*p3)/967680}
states = [()] + list(itertools.combinations(range(5), 2)) + [tuple(k for k in range(5) if k != i) for i in range(5)]
gone = {x[4]: -x[0] - x[1] - x[2] - x[3]}
signs = {'none': (1, 1, 1, 1, 1), '3 + 2': (1, 1, 1, -1, -1), '4 + 1': (1, -1, -1, -1, -1)}

def character(t, d):
    s = sp.Integer(0)
    for c in states:
        h = 1
        for i in c: h *= t[i]
        s += h*(sum(x[i] for i in c)**d if c else (1 if d == 0 else 0))
    return sp.expand((s/sp.factorial(d)).subs(gone))
def anomaly(t, D): n = D//2 + 1; return sp.expand(sum(A[n - d]*character(t, d) for d in range(n % 2, n + 1, 2) if n - d in A))
def orbits(t, I):
    """the irreducible factors of I, those that the exchanges of like things turn into one another taken together: each such bunch is an invariant"""
    fs = [(sp.expand(f), k) for f, k in sp.factor_list(I)[1]]; like = [[i for i in range(5) if t[i] == s] for s in (1, -1)]; swaps = [(a, b) for g in like for a, b in zip(g, g[1:])]
    norm = lambda f: sp.Poly(f, *x[:4], p1, p2, p3).monic().as_expr(); left, out = [norm(f) for f, k in fs for _ in range(k)], []
    while left:
        bunch, todo = [], [left[0]]
        while todo:
            f = todo.pop()
            if f in bunch: continue
            bunch.append(f)
            for a, b in swaps: todo.append(norm(sp.expand(sp.expand(f.subs({x[a]: x[b], x[b]: x[a]}, simultaneous=True)).subs(gone))))
        for f in bunch:
            if f in left: left.remove(f)
        out.append(bunch)
    return out

print('further dimensions, and what each field along the run leaves')
for D in (2, 4, 6, 8, 10):
    line = []
    for name, t in signs.items():
        I = anomaly(t, D)
        if I == 0: line.append('%s: free' % name); continue
        o = orbits(t, I); deg = [sum(sp.Poly(f, *x[:4]).total_degree() if not f.has(p1, p2, p3) else 99 for f in b) for b in o]
        line.append('%s: %s' % (name, 'a product of %d invariants' % len(o) if len(o) > 1 else 'no product'))
    print('  D = %2d   ' % D + ' | '.join(line))

E2, E3, c = x[3]*x[4], x[0]*x[1] + x[0]*x[2] + x[1]*x[2], x[3] + x[4]          # the second classes of the two and of the three, the first class of the two
I8 = anomaly(signs['3 + 2'], 6)
print('six dimensions, 3 + 2, one copy: 1/3 c2(E2) [2 c1^2 - 3 c2(E3) - c2(E2) - p1/2]:', sp.expand((E2*(2*c**2 - 3*E3 - E2 - p1/2)/3).subs(gone) - I8) == 0, '; net number of hands:', character(signs['3 + 2'], 0))
print('six dimensions, 4 + 1: the fourth class of the four alone, x2 x3 x4 x5:', sp.expand(anomaly(signs['4 + 1'], 6) - (x[1]*x[2]*x[3]*x[4]).subs(gone)) == 0)
from fractions import Fraction as Q
whole = lambda n: any(all((Q(n, 3*a)*k).denominator == 1 for k in (2, -3, -1, -1)) for a in range(1, 3*n + 1))
print('n copies: n/3 times a product of two whole classes, none of them a multiple; it can be split into two whole ones for n =', [n for n in range(1, 13) if whole(n)])
print('the same from the doublets, 4 in a copy, all of one hand; a multiple of six is asked:', [n for n in range(1, 13) if 4*n % 6 == 0])

# any odd number N of things with two minus signs: sum = 2^(N-1) prod cosh(x/2) prod sinh(x/2), even part; the coefficient of p1/2 is -2^(N-3)/12
for N in (3, 5, 7, 9, 11, 13): print('  %2d things, two of them turned: copies a multiple of %d' % (N, Q(2**(N - 3), 12).denominator), end=';' if N < 13 else '\n')
t = signs['3 + 2']; h = lambda c: sp.prod([t[i] for i in c]) if c else 1
print('hands: Q', h((0, 3)), ', L', h((0, 1, 2, 4)), '| u', h((0, 1)), ', d', h((0, 1, 3, 4)), ', e', h((3, 4)), ', the neutral one', h(()))
