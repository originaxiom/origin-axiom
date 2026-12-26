"""M117, section 3a: which odd changes of the places, with ordinary numbers, leave d standing, and which are only new names for d. Exact, polynomials in the places."""
import itertools
import numpy as np
import sympy as sp
x = sp.symbols("x1:4"); N = 5                                                                # letters 0, 1, 2: dx1, dx2, dx3; 3 and 4 stand for two of the five
def put(r, s, f): f = sp.expand(r.get(s, 0) + f); r.pop(s, None); (r.__setitem__(s, f) if f != 0 else None); return r
def add(u, v, c=1): r = dict(u); [put(r, s, c * f) for s, f in v.items()]; return r
def wedge(u, v):
    r = {}
    for s, f in u.items():
        for t, g in v.items():
            if set(s) & set(t): continue
            m = s + t; put(r, tuple(sorted(m)), (-1) ** sum(a > b for a, b in itertools.combinations(m, 2)) * f * g)
    return r
def d(u):
    r = {}
    for s, f in u.items():
        for i in range(3): r = add(r, wedge({(i,): sp.diff(f, x[i])}, {s: 1}))
    return r
def algebraic(K, p):
    """i_K: nothing on the places, dx_i to K[i]; parity p; the letters stay"""
    def D(u):
        r = {}
        for s, f in u.items():
            for n, i in enumerate(s):
                if i < 3: r = add(r, wedge(wedge({s[:n]: f}, K[i]), {s[n + 1:]: 1}), (-1) ** (p * n))
        return r
    return D
rng = np.random.default_rng(3); mon = [1, *x, *(a * b for a, b in itertools.combinations_with_replacement(x, 2))]; poly = lambda: sum(int(rng.integers(-2, 3)) * m for m in mon) + int(rng.integers(1, 3)) * x[0] * x[1]
def elem(par, n=4): S = [s for k in range(par, N + 1, 2) for s in itertools.combinations(range(N), k)]; return {S[int(i)]: poly() for i in rng.choice(len(S), n, replace=False)}
ok = stand = True; vary = 0
for t in range(3):
    K = [elem(1) for _ in range(3)]; i = algebraic(K, 0); X = lambda u: add(i(d(u)), d(i(u)), -1)          # K of odd parity: i_K is an ordinary change of names, X = i_K d - d i_K is odd and sends x_i to K_i, anything that varies as it likes
    for par in (0, 1):
        u, v = elem(par), elem(1); ok &= add(d(X(u)), X(d(u))) == {} and add(add(X(wedge(u, v)), wedge(X(u), v), -1), wedge(u, X(v)), -(-1) ** par) == {}
    stand &= all(add(X({(): x[j]}), K[j], -1) == {} for j in range(3)); vary += any(sp.diff(f, x[0]) != 0 for k in K for f in k.values())
print("1. three odd changes of the places taken at random, all of them varying along the history (%d of 3): each sends x_i to what it was given: %s; each leaves d standing, so costs nothing at first order: %s" % (vary, stand, ok))
e = sp.symbols("e"); K = [{(i,): sp.Integer(c), (i, 3, 4): sp.Integer(c + 1)} for i, c in enumerate((1, 2, -3))]; i = algebraic(K, 0)
def exp(u, s):
    r, t = dict(u), dict(u)
    for n in range(1, 5): t = {a: sp.expand(f * s * e / n) for a, f in i(t).items()}; r = add(r, t)
    return {a: sp.series(f, e, 0, 3).removeO() for a, f in r.items()}
u = add(elem(0), elem(1)); new = exp(d(exp(u, 1)), -1); first = {a: sp.expand(sp.diff(sp.expand(f), e).subs(e, 0)) for a, f in new.items()}; X = add(d(i(u)), i(d(u)), -1)
print("2. a wave that stands (dx_i to itself, times a number and times a number and two letters): d under the change of names exp(e i_K) is, at first order in e, d plus that change:", add({a: f for a, f in first.items() if f != 0}, X, -1) == {})
# 3. the law with everything in it that the second reading has: the places' scalars h_i (even letters) and a letters' scalar F
H = [{(): sp.Integer(2), (3, 4): sp.Integer(1)}, {(): sp.Integer(-1), (3, 4): sp.Integer(3)}, {(): sp.Integer(5)}]
def F(u):
    """a letter to nothing: takes letter 3 away"""
    r = {}
    for s, f in u.items():
        if 3 in s: n = s.index(3); put(r, s[:n] + s[n + 1:], (-1) ** n * f)
    return r
def part(j, u): r = {}; [r := add(r, wedge({(j,): sp.diff(f, x[j])}, {s: 1})) for s, f in u.items()]; return r
def P(u): r = d(u); [r := add(r, wedge(H[j], part(j, u))) for j in range(3)]; return r
D = lambda u: add(P(u), F(u)); u = add(elem(0), elem(1)); cross = {}
for j in range(3): cross = add(cross, wedge(F(H[j]), part(j, u)))
print("3. the places' scalars alone: the law done twice is nothing, whatever they are:", P(P(u)) == {}, "| beside a letters' scalar F: it is F twice and the sum of F(h_i) d_i:", add(add(D(D(u)), F(F(u)), -1), cross, -1) == {}, "| the second part is not nothing:", cross != {})
