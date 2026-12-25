"""B2087, section 3: can a field of forms that lives in all the dimensions take matter's anomaly from a special point?  (The web seat's theorem, M165; main's own program.)  What sits at a point has three legs along the history; a form of
degree p joins a class of degree p + 2 to one of degree D + 3 - p, or, at a point, p - 1 and D - p: both at the point would need p odd and p even.  So one factor is a class of the whole, of SU(5) or of gravity, and neither may be a bare number.
Test: is the part of degree D/2 + 1 of the sum over the sixteen states (sign of T) e^(charge) in  (classes of the whole) x (classes of positive degree at the point)?   T is -1 on K of the five.   python3 forms_at_a_point.py"""
import itertools, sys
import sympy as sp
X = sp.symbols('x1:6')
def part(K, n):
    tot = 0
    for k in (0, 2, 4):
        for s in itertools.combinations(range(5), k): tot += (-1)**len(set(s) & set(K))*(sum(X[i] for i in s) - sum(X)/2)**n
    return sp.expand(tot/sp.factorial(n))
h = lambda n, v: sum(sp.prod(c) for c in itertools.combinations_with_replacement(v, n))
BASIS = [sp.expand(h(5 - i, X[:i + 1])) for i in range(5)]                          # of the ideal of the whole five's classes: h5(x1), h4(x1, x2), ..., h1(x1 ... x5)
def left(p):
    """what is left of p when every class of the whole five is set to nothing: its remainder"""
    r = sp.Poly(p, *X); G = [sp.Poly(b, *X) for b in BASIS]; return sp.reduced(r, G, *X[::-1], order='lex')[1].as_expr() if r else sp.Integer(0)
def alone(p, n):
    """the coefficient of the whole five's own class of degree n, standing by itself and not in a product: by a place where every product with a class of the whole is nothing.  The fifth roots of one: e1 = ... = e4 = 0, e5 = 1"""
    if n != 5: return None
    z = [sp.exp(2*sp.pi*sp.I*k/5) for k in range(5)]; return [sp.nsimplify(sp.N(p.subs(dict(zip(X, z))), 30), rational=False)]
if __name__ == '__main__':
    out = {}
    for K, name in (((), 'T is nothing on the five'), ((3, 4), 'T turns two'), ((1, 2, 3, 4), 'T turns four')):
        for D in (4, 6, 8, 10):
            n = D//2 + 1; p = part(K, n).subs(X[4], -sum(X[:4])); p = sp.expand(p); hands = sum((-1)**len(set(s) & set(K)) for k in (0, 2, 4) for s in itertools.combinations(range(5), k))
            if K == (): ans = 'nothing is asked' if p == 0 else 'no: %s' % ('c4 stands alone' if n == 4 else 'c5 stands alone' if n == 5 else 'gravity\'s own part stands alone, %d hands' % hands)
            else:
                q = sp.expand(part(K, n)); r = sp.expand(left(q)); 
                if n == 5 and r == 0:                                                 # inside the ideal: is c5 there by itself?  p less a multiple of e5 has to be a sum of products
                    e = [sum(sp.prod(c) for c in itertools.combinations(X, k)) for k in range(6)]; v = complex(sp.N(q.subs({x: sp.exp(2*sp.pi*sp.I*k/5) for k, x in enumerate(X)}))); ans = 'no: c5 stands alone' if abs(v) > 1e-9 else 'yes'
                else: ans = 'no: something of the planes in five is left' if r != 0 else 'yes, if gravity cannot turn the history\'s own directions'
            out[K, D] = ans; print('%-26s %2d further dimensions: %s' % (name, D, ans))
    ok = out[(), 4] == 'nothing is asked' and all(out[k].startswith('no') for k in out if k[1] in (6, 8) or k in (((), 10), ((3, 4), 10))) and out[(1, 2, 3, 4), 10].startswith('yes'); print('as stated' if ok else 'NOT as stated'); sys.exit(0 if ok else 1)
