#!/usr/bin/env python3
"""M52: two entries of the column 'without it'. sympy. python3 lines.py"""
import itertools, sympy as sp
t = sp.symbols("t")
def dims(N, A, Bs, top=14):                                 # letters turned at the first point A, at the second B; charges x_i t, sum 0; numbers of dimensions with no anomaly
    ok = None
    for tr in range(3):
        x = [sp.Integer(v) for v in ([3, -5, 7, 11, -13, 17, 19, -23, 29][:N - 1] if tr == 0 else [2, 9, -4, 15, 6, -21, 10, 33, -8][:N - 1] if tr == 1 else [-1, 8, 12, -7, 25, 3, -16, 5, 14][:N - 1])]; x.append(-sum(x)); ser = lambda f: sp.Poly(sp.series(f, t, 0, top // 2 + 2).removeO(), t)
        def P(C): 
            o = sp.Poly(1, t)
            for i, q in enumerate(x): o = sp.Poly(sum(c * t ** m[0] for m, c in (o * sp.Poly(sum((q * t) ** n / sp.factorial(n) for n in range(top // 2 + 2)) * (-1 if i in C else 1) + (0 if False else 0), t) + o).terms() if m[0] < top // 2 + 2), t) if True else o
            return o
        # sum over products of letters with the sign of the turn: prod (1 + s_i e^x_i); all minus: prod (1 - e^x_i)
        tot = 2 * P(set(range(N))) * 0 + P(A) + P(Bs); co = [tot.coeff_monomial(t ** n) for n in range(top // 2 + 2)]; D = {d for d in range(2, top + 1, 2) if all(co[n] == 0 for n in range(d // 2 + 1, -1, -2))}; ok = D if ok is None else ok & D
    return sorted(ok)
print("A. a field with all products, its own opposite (an odd number of letters turned at each point); letters, turned at both, first alone, second alone: dimensions that are multiples of four and free, to 14")
for N in (3, 5, 7):
    r = {}
    for both in range(N + 1):
        for a in range(N + 1 - both):
            for b in range(a, N + 1 - both - a):
                if (both + a) % 2 == 1 and (both + b) % 2 == 1 and (a + b) % 2 == 0:
                    A = set(range(both + a)); Bs = set(range(both)) | set(range(both + a, both + a + b)); d = [x for x in dims(N, A, Bs) if x % 4 == 0]
                    if d: r[both, a, b] = d
    print("  ", N, r)
print("B. with all five letters turned, letters' changes that stand: forms of degree 0 with an odd number of letters, of degree 3 with an even number. Traces among them (the parts with a divergence): sizes", {("degree 0", k): sp.binomial(5, k - 1) for k in (1, 3, 5)}, {("degree 3", k): sp.binomial(5, k - 1) for k in (2, 4)}, ": all of them even, forces or scalars; none is matter")
