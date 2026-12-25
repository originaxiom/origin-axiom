"""B2083: the exact part.  A change of the rods is a = x g + H, H symmetric without trace; the volume's answer to three changes is the mixed determinant.  sympy, exact."""
import sympy as sp
from sympy.combinatorics.permutations import Permutation as Perm
import itertools, sys
ok = []
def say(t, g): ok.append(bool(g)); print(t, '|', bool(g))
def mixed(a, b, c):
    """the volume that three changes span together, e e a b c / 6: the polar form of the determinant"""
    s = 0
    for p in itertools.permutations(range(3)):
        for q in itertools.permutations(range(3)): s += Perm(list(p)).signature()*Perm(list(q)).signature()*a[p[0], q[0]]*b[p[1], q[1]]*c[p[2], q[2]]
    return sp.expand(s/6)
x, y, z = sp.symbols('x y z', real=True); A = sp.Matrix(3, 3, sp.symbols('a:9')); B = sp.Matrix(3, 3, sp.symbols('b:9')); C = sp.Matrix(3, 3, sp.symbols('c:9'))
say('the mixed determinant of a, a, a is det a', sp.expand(mixed(A, A, A) - A.det()) == 0)
say('it does not care for the order', sp.expand(mixed(A, B, C) - mixed(C, A, B)) == 0 == sp.expand(mixed(A, B, C) - mixed(B, A, C)))
h = sp.symbols('h11 h12 h13 h22 h23'); H = sp.Matrix([[h[0], h[1], h[2]], [h[1], h[3], h[4]], [h[2], h[4], -h[0] - h[3]]]); g = sp.eye(3)/sp.sqrt(3)
say('det(x g + H) = x^3/(3 sqrt 3) - x |H|^2/(2 sqrt 3) + det H, with |g| = 1', sp.expand((x*g + H).det() - (x**3/(3*sp.sqrt(3)) - x*(H.T*H).trace()/(2*sp.sqrt(3)) + H.det())) == 0)
# three ticks: the edges
M = sp.hessian(x*y*z, (x, y, z)); say('three ticks: N = x y z, and the strengths are the sizes of the values of [[0, z, y], [z, 0, x], [y, x, 0]]: their sum with signs is 0, and their product 2 x y z', M == sp.Matrix([[0, z, y], [z, 0, x], [y, x, 0]]) and M.trace() == 0 and sp.expand(M.det() - 2*x*y*z) == 0)
# its kin: the line, the surface's size and the length of the mirror edge
l, s, u = sp.symbols('l s u', real=True); q1, q2 = sp.symbols('q1 q2', real=True); K = sp.Matrix([[l, 0, 0], [0, s/sp.sqrt(2) + u*q1, u*q2], [0, u*q2, s/sp.sqrt(2) - u*q1]])
say('three ticks and further adds: at a place det = l (s^2/2 - u^2 (q1^2 + q2^2)), so with the mean of 2 (q1^2 + q2^2) one it is l (s^2 - u^2)/2, which is the product of three again', sp.expand(K.det() - l*(s**2/2 - u**2*(q1**2 + q2**2))) == 0 and sp.expand((l*(s**2 - u**2)/2).subs({s: (y + z)/sp.sqrt(2), u: (y - z)/sp.sqrt(2)}) - l*y*z) == 0)
# a curved history: C(y, z) = Re(a w^3 + b w^2 w*)
a1, a2, b1, b2, t = sp.symbols('a1 a2 b1 b2 t', real=True); w = y + sp.I*z; Cc = sp.expand(sp.re(sp.expand((a1 + sp.I*a2)*w**3 + (b1 + sp.I*b2)*w**2*sp.conjugate(w)))); N = x**3/(3*sp.sqrt(3)) - x*(y**2 + z**2)/(2*sp.sqrt(3)) + Cc
say('every form of degree three in y and z is such a C: four numbers', sp.Matrix([[sp.Poly(Cc.diff(v), y, z).coeff_monomial(m) for m in (y**3, y**2*z, y*z**2, z**3)] for v in (a1, a2, b1, b2)]).rank() == 4)
say('the sum of the three strengths, with signs, is 8 Re(b w)', sp.expand(sp.hessian(N, (x, y, z)).trace() - 8*sp.re(sp.expand((b1 + sp.I*b2)*w))) == 0)
c, d = sp.cos(t), sp.sin(t); turned = sp.expand(Cc.subs({y: c*y - d*z, z: d*y + c*z}, simultaneous=True)); ex = lambda k: sp.cos(k*t) + sp.I*sp.sin(k*t)
want = sp.expand(sp.re(sp.expand(sp.expand((a1 + sp.I*a2)*ex(3))*w**3 + sp.expand((b1 + sp.I*b2)*ex(1))*w**2*sp.conjugate(w)))); say('a turn of the two bendings by t turns a by 3 t and b by t', sp.simplify(sp.expand_trig(turned - want)) == 0)
say('a mirror of the two bendings that keeps C leaves the angle of a b*^3 at 0 or a half: with z -> -z kept, a and b are real', sp.solve(sp.Poly(sp.expand(Cc - Cc.subs(z, -z)), y, z).coeffs(), (a2, b2)) in ({a2: 0, b2: 0}, [(0, 0)]))
for k in (3, 5, 7):
    e = sp.exp(2*sp.pi*sp.I/k); keep = (sp.simplify(e**3 - 1) == 0, sp.simplify(e - 1) == 0); say('kept by a turn of a %d-th: a %s, b %s' % (k, 'may stand' if keep[0] else 'is nothing', 'may stand' if keep[1] else 'is nothing'), keep == (k == 3, False))
# directions that return themselves
v = sp.Matrix([1, 0, 0]); say('the size alone returns itself, with the strengths 2 : 1 : 1, on every history', [sp.simplify(e*sp.sqrt(3)) for e in (sp.hessian(N, (x, y, z)).subs({x: 1, y: 0, z: 0})).diagonal()] == [2, -1, -1])
r = sp.symbols('r', positive=True); N0 = N.subs({a1: 0, a2: 0, b1: 0, b2: 0}); sol = {x: 1/sp.sqrt(5), y: 2/sp.sqrt(5), z: 0}; G = sp.Matrix([N0.diff(q) for q in (x, y, z)]).subs(sol); V = sp.Matrix([sol[q] for q in (x, y, z)])
say('where C is nothing there is a ring of others, x^2 = 1/5, with the strengths 3 : 2 : 1', sp.simplify(G.cross(V)) == sp.zeros(3, 1) and sorted(sp.simplify(e*sp.sqrt(15)) for e in sp.hessian(N0, (x, y, z)).subs(sol).eigenvals()) == [-2, -1, 3])
E = sp.Matrix([(x*y*z).diff(q) for q in (x, y, z)]); say('for three ticks seven: the three edges, and four with all three alike', all(E.subs(dict(zip((x, y, z), p))).cross(sp.Matrix(p)) == sp.zeros(3, 1) for p in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1))))
print('all as stated' if all(ok) else 'NOT as stated'); sys.exit(0 if all(ok) else 1)
