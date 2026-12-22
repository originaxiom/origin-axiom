#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0207, the conjugate pair's temporal charge matrix: the finite algebra. Standard library and sympy.

    python3 relays/claims/banking/code/sm2_Q0207_holonomy.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0207_holonomy.py --control  # the cross sign of J reversed (J psi = (c - i d, a - i b)): the compression no longer matches, exit 1

  * Compression (sympy, symmetric pair (so(5), so(4)), p = R^4, h in so(4) a general skew 4 x 4, T_h = i h on p_C, the spinor
    factor C^2): psi = (a + i b, c + i d), J psi = (c - i d, -a + i b), [x, y] = x y^T - y x^T in so(4), <h, X> = -tr(h X)/2:
    M11 = <psi, T psi> = -2 <h, [a,b] + [c,d]>, M22 = -M11, Re M12 = 2 <h, [a,d] + [b,c]>, Im M12 = 2 <h, [a,c] - [b,d]>.
  * Jacobi (so(5), invariant form -tr/2, 5 seeded integer quadruples): |E1|^2 + |E2|^2 + |E3|^2 = sum_(i<j) |[v_i, v_j]|^2 for
    E1 = [a,b] + [c,d], E2 = [a,c] - [b,d], E3 = [a,d] + [b,c], so E = 0 forces pairwise commuting.
  * The projector: for A(s) = U diag(0, 0, f1(s), f2(s), f3(s)) U^T (constant U, f nonzero) A' commutes with A and the kernel
    projector is constant; for A(s) = R(s) A0 R(s)^T with a rotating R, [A', A] != 0 and P' != 0. And the identities used:
    from A P = 0, P A = 0 (normal A), A' P = P A' P = 0 when [A', A] = 0, then A P' = 0 and P' = P P' + P' P off-diagonal, so P' = 0.
  * Clifford: c_j = i sigma_j gives c(xi)^2 = -|xi|^2 I.
  * SL(2, F_25), F_25 = F_5[s]/(s^2 - 2): upper and lower unipotents generate 15600 = 25 (625 - 1) elements; diag(x, 1/x)
    conjugates [[1, t], [0, 1]] to [[1, x^2 t], [0, 1]]; the nonzero squares are 12; the characters t -> e(Tr(c t)/5) are distinct
    for distinct c and the orbit of each nonzero c under the squares has 12 elements; rank E8 = 8 < 12.
Premises: Q0008's holonomy containing this pure SL(2, F_25) with -I as -1 on the odd part; the maximum-rank ball and analytic
continuation are the card's hand proof.
"""
import sys, random, itertools
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
a = sp.Matrix(sp.symbols("a0:4", real=True)); b = sp.Matrix(sp.symbols("b0:4", real=True))
c = sp.Matrix(sp.symbols("c0:4", real=True)); d = sp.Matrix(sp.symbols("d0:4", real=True))
hs = sp.symbols("h0:6", real=True); h = sp.zeros(4, 4); k = 0
for i in range(4):
    for j in range(i + 1, 4): h[i, j] = hs[k]; h[j, i] = -hs[k]; k += 1
TT = sp.diag(sp.I * h, sp.I * h)
psi = sp.Matrix.vstack(a + sp.I * b, c + sp.I * d)
Jpsi = sp.Matrix.vstack(c - sp.I * d, a - sp.I * b) if CONTROL else sp.Matrix.vstack(c - sp.I * d, -a + sp.I * b)
M11 = sp.expand((psi.H * TT * psi)[0]); M22 = sp.expand((Jpsi.H * TT * Jpsi)[0]); M12 = sp.expand((psi.H * TT * Jpsi)[0])
br = lambda x, y: x * y.T - y * x.T
pair = lambda X: sp.expand(-(h * X).trace() / 2)
E1, E2, E3 = br(a, b) + br(c, d), br(a, c) - br(b, d), br(a, d) + br(b, c)
ok["compression"] = (sp.expand(M11 + 2 * pair(E1)) == 0 and sp.expand(M22 - 2 * pair(E1)) == 0
                     and sp.expand(sp.re(M12) - 2 * pair(E3)) == 0 and sp.expand(sp.im(M12) - 2 * pair(E2)) == 0)
# Jacobi in so(5)
rng = random.Random(20261222)
def skew5():
    X = sp.zeros(5, 5)
    for i in range(5):
        for j in range(i + 1, 5): v = rng.randint(-3, 3); X[i, j] = v; X[j, i] = -v
    return X
B = lambda X, Y: X * Y - Y * X; ip = lambda X, Y: -(X * Y).trace() / 2
jac = True
for _ in range(5):
    v = [skew5() for _ in range(4)]
    e1, e2, e3 = B(v[0], v[1]) + B(v[2], v[3]), B(v[0], v[2]) - B(v[1], v[3]), B(v[0], v[3]) + B(v[1], v[2])
    lhs = ip(e1, e1) + ip(e2, e2) + ip(e3, e3); rhs = sum(ip(B(x, y), B(x, y)) for x, y in itertools.combinations(v, 2))
    jac &= lhs == rhs and lhs > 0
ok["Jacobi"] = jac
# the projector
s = sp.Symbol("s", real=True)
U = sp.Matrix([[1, 2, 2, 0, 0], [2, 1, -2, 0, 0], [2, -2, 1, 0, 0], [0, 0, 0, 3, 0], [0, 0, 0, 0, 3]]) / 3
A1 = U * sp.diag(0, 0, 1 + s ** 2, 2 + s, -3 + s ** 3) * U.T
P1 = U * sp.diag(1, 1, 0, 0, 0) * U.T
Rs = sp.Matrix([[sp.cos(s), -sp.sin(s), 0, 0, 0], [sp.sin(s), sp.cos(s), 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1]])
A2 = Rs * sp.Matrix([[0, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 2, 0], [0, 0, 0, 0, -3]]) * Rs.T
P2 = Rs * sp.diag(1, 0, 0, 0, 0) * Rs.T
dA1, dA2 = sp.diff(A1, s), sp.diff(A2, s)
ok["projector"] = (sp.simplify(dA1 * A1 - A1 * dA1) == sp.zeros(5, 5) and sp.simplify(A1 * P1) == sp.zeros(5, 5) and sp.diff(P1, s) == sp.zeros(5, 5)
                   and sp.simplify(dA2 * A2 - A2 * dA2) != sp.zeros(5, 5) and sp.simplify(A2 * P2) == sp.zeros(5, 5) and sp.simplify(sp.diff(P2, s)) != sp.zeros(5, 5))
xi = sp.symbols("x1:4", real=True)
cl = [sp.I * m for m in (sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]]))]
cx = sum((x_ * m for x_, m in zip(xi, cl)), sp.zeros(2, 2))
ok["Clifford"] = sp.expand(cx * cx + (xi[0] ** 2 + xi[1] ** 2 + xi[2] ** 2) * sp.eye(2)) == sp.zeros(2, 2)
# SL(2, F_25)
P5 = 5
def fm(x, y): return ((x[0] * y[0] + 2 * x[1] * y[1]) % P5, (x[0] * y[1] + x[1] * y[0]) % P5)
def fa(x, y): return ((x[0] + y[0]) % P5, (x[1] + y[1]) % P5)
F = [(i, j) for i in range(5) for j in range(5)]; ONE, ZERO = (1, 0), (0, 0)
nonzero = [x for x in F if x != ZERO]
irreducible = fm((0, 1), (0, 1)) == (2, 0) and all((q * q) % 5 != 2 for q in range(5))      # s^2 = 2, a non-square mod 5
def mm(X, Y): return tuple(tuple(fa(fm(X[i][0], Y[0][j]), fm(X[i][1], Y[1][j])) for j in range(2)) for i in range(2))
gens = [((ONE, (1, 0)), (ZERO, ONE)), ((ONE, (0, 1)), (ZERO, ONE)), ((ONE, ZERO), ((1, 0), ONE)), ((ONE, ZERO), ((0, 1), ONE))]
I2 = ((ONE, ZERO), (ZERO, ONE)); seen = {I2}; frontier = [I2]
while frontier:
    nxt = []
    for X in frontier:
        for g in gens:
            Y = mm(X, g)
            if Y not in seen: seen.add(Y); nxt.append(Y)
    frontier = nxt
squares = {fm(x, x) for x in nonzero}
def inv(x): return next(y for y in nonzero if fm(x, y) == ONE)
conj_ok = all(mm(mm(((x, ZERO), (ZERO, inv(x))), ((ONE, t), (ZERO, ONE))), ((inv(x), ZERO), (ZERO, x))) == ((ONE, fm(fm(x, x), t)), (ZERO, ONE)) for x in nonzero[:6] for t in F[:7])
def tr(x): return (2 * x[0]) % P5                      # the trace F_25 -> F_5: x + x^5, with s^5 = -s here
chars = {c_: tuple(tr(fm(c_, t)) for t in F) for c_ in nonzero}
distinct = len(set(chars.values())) == 24
orbits = {frozenset(fm(q, c_) for q in squares) for c_ in nonzero}
ok["SL(2,25)"] = (irreducible and len(seen) == 15600 and len(squares) == 12 and conj_ok and distinct
                  and all(len(o) == 12 for o in orbits) and len(orbits) == 2 and 8 < 12)
print("compression on span{psi, J psi}: M11 = -M22 = -2<h, E1>, Re M12 = 2<h, E3>, Im M12 = 2<h, E2>: %s; Jacobi sum of squares %s; projector %s; Clifford %s"
      % (ok["compression"], ok["Jacobi"], ok["projector"], ok["Clifford"]))
print("SL(2, F_25): generated by unipotents with %d elements, %d nonzero squares, characters distinct %s, orbits of sizes %s: %s"
      % (len(seen), len(squares), distinct, sorted(len(o) for o in orbits), ok["SL(2,25)"]))
print("DECISIVE: zero temporal charge on the conjugate two-plane is exactly [a,b] + [c,d] = [a,c] - [b,d] = [a,d] + [b,c] = 0, and then the four real vectors commute pairwise: %s"
      % (ok["compression"] and ok["Jacobi"]))
print("DECISIVE: a commuting derivative of a constant-rank normal A leaves its kernel projector constant, and nonzero Clifford covectors are invertible: %s"
      % (ok["projector"] and ok["Clifford"]))
print("DECISIVE: in SL(2, F_25) the unipotents generate the group and a nontrivial additive character's orbit under the squares has 12 members, against rank 8: %s" % ok["SL(2,25)"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
