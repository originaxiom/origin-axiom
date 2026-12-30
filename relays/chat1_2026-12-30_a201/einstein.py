#!/usr/bin/env python3
"""Einstein's law in empty space, three directions of unlike lengths a, b, c on a closed even space (Bianchi IX), solved by number toward the beginning:
2 (ln a)'' = (b^2 - c^2)^2 - a^4 and so on, in the time d tau = dt/(abc) (Landau and Lifshitz). Nothing of the dictionary is put into the law.
Started with rates of two amounts r, s; after each bounce the rates are read, and r, s from them. Expected: r, s follow r -> r - s and the exchange;
the direction that goes against is the one with the sign that the dictionary names. Then the same with a scalar without weight beside: does it end?"""
import numpy as np
from scipy.integrate import solve_ivp
from fractions import Fraction
def rhs(t, y):
    a, b, c = [np.exp(2*q) if q < 200 else np.inf for q in y[:3]]
    return [y[3], y[4], y[5], ((b-c)**2 - a*a)/2, ((c-a)**2 - b*b)/2, ((a-b)**2 - c*c)/2]
def run(r, s, k, n, start=(-14., -17., -9.)):
    v = np.array([r*(r+s), s*(r+s), -r*s])/(r*r+r*s+s*s); q = 0.0
    y = np.concatenate([start, -v]); out = []; t = 0.0
    if k: # a scalar takes a share k of the whole: rates p with sum 1 and sum of squares 1 - k
        m = np.ones(3)/3; d = v - m; d *= np.sqrt((1 - k - 1/3)/(d@d)); y[3:] = -(m + d)
    for _ in range(n):
        out.append(-y[3:].copy()); g = [i for i in range(3) if y[3+i] > 1e-9]
        if not g: out.append("ends"); break
        i = g[0]; wait = (-y[i])/y[3+i]                      # until its wall
        sol = solve_ivp(rhs, (0, wait + 9/abs(y[3+i])), y, method='DOP853', rtol=1e-13, atol=1e-15); y = sol.y[:, -1]
    return out
cf = lambda q: (lambda f: f(f, q))(lambda f, q: Fraction(q[0]) if len(q) == 1 else q[0] + 1/f(f, q[1:]))
word = [2, 1, 3, 1, 1, 2, 7]; u = cf(word); r, s = float(u), 1.0
print("word", word, " r/s at the start", round(r, 6))
amounts = (Fraction(u), Fraction(1)); e = [(1, 0), (0, 1), (-1, -1)]
for k, v in enumerate(run(r, s, 0, 9)):
    P = v/v.sum(); i = int(np.argmin(P)); x, y = sorted([P[j] for j in range(3) if j != i], reverse=True); ratio = x/y           # r(r+s) : s(r+s) = r : s
    big, small = max(amounts), min(amounts); print(f"  epoch {k}: against: direction {i+1}, sign {tuple(q % 2 for q in e[i])}; r/s from the law {ratio:.6f}, by the dictionary {float(big/small):.6f}")
    j, l = [q for q in range(3) if q != i]; new = [None]*3; new[j] = e[j]; new[l] = tuple(-q for q in e[l]); new[i] = tuple(a - b for a, b in zip(e[l], e[j])); e = new; amounts = (big - small, small)
for share in (0.02, 0.2, 0.45):
    o = run(r, s, share, 40); print(f"  with a scalar that has {share} of the whole at the start: bounces until it ends:", len(o) - 2 if isinstance(o[-1], str) else "none within 40")
