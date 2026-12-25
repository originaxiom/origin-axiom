"""The closed space of three ticks as a crystal, exactly: a, b, T as motions of flat space, found by solving the relations. a: half-turn about x with a shift; b: about y; T: minus one. T a T^-1 = H(a), T b T^-1 = H(b), T T = 1; H = the tick three times. No data."""
import sympy as sp
class M:                                                                                       # x -> d x + v, d diagonal
    def __init__(s, d, v): s.d, s.v = tuple(d), tuple(sp.expand(sp.sympify(x)) for x in v)
    def __mul__(s, o): return M([a*b for a, b in zip(s.d, o.d)], [p + a*q for p, a, q in zip(s.v, s.d, o.v)])
    def inv(s): return M(s.d, [-a*p for a, p in zip(s.d, s.v)])
def tick(a, b): return b * a, a                                                                # (a, b) -> (b a, a), as in things_by_order.py
V = sp.symbols('a1 a2 a3 b1 b2 b3 t1 t2 t3'); A, B, T = M((1, -1, -1), V[:3]), M((-1, 1, -1), V[3:6]), M((-1, -1, -1), V[6:])
def relations(A, B, T):
    a, b = A, B
    for _ in range(3): a, b = tick(a, b)
    return [(T*A*T.inv(), a), (T*B*T.inv(), b)]
R = relations(A, B, T); assert all(g.d == h.d for g, h in R); sol = sp.solve([x - y for g, h in R for x, y in zip(g.v, h.v)] + list((T*T).v), V, dict=True)
print('the shifts that close, T T = 1:', sol)
X, Y, Z = sp.symbols('X Y Z', positive=True); at = {V[0]: X/2, V[4]: Y/2, V[5]: Z/2, V[6]: 0, V[7]: 0, V[8]: 0}; put = lambda g: M(g.d, [sp.expand(v.subs(sol[0]).subs(at)) for v in g.v]); A, B, T = put(A), put(B), put(T)
name = {(1, 1, 1): 'shift', (1, -1, -1): 'half-turn x', (-1, 1, -1): 'half-turn y', (-1, -1, 1): 'half-turn z', (-1, 1, 1): 'mirror x', (1, -1, 1): 'mirror y', (1, 1, -1): 'mirror z', (-1, -1, -1): 'minus one'}
for n, g in (('a', A), ('b', B), ('a b', A*B), ('T', T), ('T a', T*A), ('T b', T*B), ('T a b', T*A*B), ('a a', A*A), ('b b', B*B), ('a b a b', A*B*A*B), ('l = a b a^-1 b^-1', A*B*A.inv()*B.inv()), ('T l', T*A*B*A.inv()*B.inv())): print('%-20s %-12s %s' % (n, name[g.d], g.v))
