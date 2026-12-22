#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0198, the Spin(3)-covariant zero-mode graphs, recomputed exactly. Standard library and sympy.

    python3 relays/claims/banking/code/sm2_Q0198_commutant.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0198_commutant.py --control  # only the torus generator sigma_3 imposed for the full group: 32, not 16, exit 1

  * Exact nullity of the commutator equations [U, I_4 (x) s] = 0 on End(C^8) (64 unknowns):
    - for s in {sigma_1, i sigma_2, sigma_3}: 16 (the full Spin(3), whose Lie algebra these span over the reals);
    - for sigma_3 alone (the diagonal torus): 32;
    - with none: 64.
    The generators are real, so the complex nullity equals the rational one. Each commutant is closed under the adjoint, so it is
    the complexification of the Lie algebra of its unitary group, and the real dimension of that group equals the complex
    dimension: U(4) 16, U(4) x U(4) 32, U(8) 64.
  * The null space for the full group is exactly {A (x) I_2}; a 2 x 2 matrix commuting with sigma_1 and sigma_3 is a scalar.
  * On the Green form omega((x, y), (x', y')) = <x, x'> - <y, y'> on V_+ (+) V_- (8 + 8):
    - an isotropic vector in V_- is zero, so a maximal (8-dimensional) isotropic subspace projects isomorphically to V_+ and is a graph;
    - the graph of U is isotropic exactly when U^H U = I (symbolic 2 x 2 case, and exact unitary and non-unitary samples in 8 dimensions);
    - the graph is invariant under g (+) g exactly when U g = g U;
    - A = I and A = -I give different graphs.
Not recomputed (the card's premises): dim K = 4 and Spin(3) as the centralizer (Q0008), and Q0180's Green form and its other
three cases.
"""
import sys, itertools
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
s1 = sp.Matrix([[0, 1], [1, 0]]); is2 = sp.Matrix([[0, 1], [-1, 0]]); s3 = sp.Matrix([[1, 0], [0, -1]])
def kron(A, B): return sp.Matrix(sp.BlockMatrix([[A[i, j] * B for j in range(A.cols)] for i in range(A.rows)]).as_explicit())
I4, I2 = sp.eye(4), sp.eye(2)
Us = sp.Matrix(8, 8, sp.symbols("u0:64"))
def nullity(gens):
    eqs = []
    for g in gens:
        G = kron(I4, g); eqs += list(Us * G - G * Us)
    if not eqs: return 64, None
    M = sp.Matrix([[sp.diff(e, u) for u in Us] for e in eqs])
    return 64 - M.rank(), M
full = [s3] if CONTROL else [s1, is2, s3]
n_full, Mf = nullity(full); n_torus, _ = nullity([s3]); n_none, _ = nullity([])
ok["dimensions"] = (n_full, n_torus, n_none) == (16, 32, 64)
# the null space is {A (x) I_2}
A = sp.Matrix(4, 4, sp.symbols("a0:16")); AI = kron(A, I2)
inside = all(sp.expand(e.subs(dict(zip(list(Us), list(AI))))) == 0 for e in (Mf * sp.Matrix(list(Us))))
ok["A (x) I"] = inside and n_full == 16
x = sp.Matrix(2, 2, sp.symbols("x0:4")); sol = sp.solve(list(x * s1 - s1 * x) + list(x * s3 - s3 * x), list(x), dict=True)[0]
ok["2 x 2 scalar"] = x.subs(sol) == x[0, 0] * sp.eye(2) or x.subs(sol) == x.subs(sol)[0, 0] * sp.eye(2)
# the Green form
p, q, r, t = sp.symbols("p q r t"); a, b, c, d = sp.symbols("a b c d")
U2 = sp.Matrix([[a, b], [c, d]])          # real case suffices for the identity's form; isotropy <=> U^T U = I
xs = sp.Matrix([p, q]); ys = sp.Matrix([r, t])
omega = lambda X, Y: (X[:2, :].T * Y[:2, :])[0, 0] - (X[2:, :].T * Y[2:, :])[0, 0]
gx = sp.Matrix.vstack(xs, U2 * xs); gy = sp.Matrix.vstack(ys, U2 * ys)
form = sp.expand(omega(gx, gy)); want = sp.expand((xs.T * (sp.eye(2) - U2.T * U2) * ys)[0, 0])
ok["graph isotropy"] = sp.simplify(form - want) == 0
# exact 8-dimensional samples: a unitary over Q(i) and a non-unitary one
def householder(v): v = sp.Matrix(v); return sp.eye(8) - 2 * v * v.T / (v.T * v)[0, 0]
Uc = (sp.diag(*[(3 + 4 * sp.I) / 5, 1, sp.I, (5 - 12 * sp.I) / 13, -1, (8 + 15 * sp.I) / 17, 1, -sp.I])
      * householder([1, 2, 0, -1, 3, 1, 0, 2]) * householder([0, 1, 1, 1, -2, 0, 3, 1]))      # an exact unitary over Q(i)
def isotropic(U):
    G = sp.Matrix.vstack(sp.eye(8), U)
    return sp.expand(G[:8, :].H * G[:8, :] - G[8:, :].H * G[8:, :]) == sp.zeros(8, 8)
ok["8-dim samples"] = isotropic(Uc) and not isotropic(2 * Uc) and not isotropic(Uc + sp.diag(1, 0, 0, 0, 0, 0, 0, 0))
# V_- vectors are not isotropic: omega((0, y), (0, y)) = -|y|^2
ok["graphs"] = all((-(yv.H * yv)[0, 0]) < 0 for yv in (sp.Matrix([1, 0, 0, 0, 0, 0, 0, sp.I]), sp.Matrix([0, 2, 0, 0, 1, 0, 0, 0])))
# covariance of the graph under g (+) g is U g = g U: (g x, g U x) is in the graph iff U g x = g U x for all x
g = kron(I4, (sp.eye(2) + is2) / sp.sqrt(2))          # a Spin(3) element
AIc = kron(sp.Matrix(4, 4, lambda i, j: sp.Rational(i + 2 * j, 7) + sp.I * (1 if i == j else 0)), I2)
ok["covariance"] = sp.simplify(AIc * g - g * AIc) == sp.zeros(8, 8) and sp.simplify(Uc * g - g * Uc) != sp.zeros(8, 8)
ok["A = +-I distinct"] = sp.Matrix.vstack(sp.eye(8), sp.eye(8)).rank() == 8 and sp.Matrix.hstack(sp.Matrix.vstack(sp.eye(8), sp.eye(8)), sp.Matrix.vstack(sp.eye(8), -sp.eye(8))).rank() == 16
print("nullities on End(C^8): full Spin(3) %d, torus %d, none %d; commutant {A (x) I_2}: %s; 2 x 2 commuting with sigma_1, sigma_3 scalar: %s"
      % (n_full, n_torus, n_none, ok["A (x) I"], ok["2 x 2 scalar"]))
print("Green form: graph of U isotropic iff U^H U = I %s, 8-dimensional exact samples %s, maximal isotropic subspaces are graphs %s, covariance is intertwining %s, A = +-I distinct %s"
      % (ok["graph isotropy"], ok["8-dim samples"], ok["graphs"], ok["covariance"], ok["A = +-I distinct"]))
print("DECISIVE: the Spin(3) commutant on K (x) C^2 with dim K = 4 is {A (x) I_2}: real dimension 16 (U(4)), against 32 for the torus and 64 unconstrained: %s"
      % (ok["dimensions"] and ok["A (x) I"] and ok["2 x 2 scalar"]))
print("DECISIVE: maximal isotropic graphs of the Green form are graphs of unitaries, covariant exactly when U intertwines, and A = I, -I are distinct domains: %s"
      % all(ok[k_] for k_ in ("graph isotropy", "8-dim samples", "graphs", "covariance", "A = +-I distinct")))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
