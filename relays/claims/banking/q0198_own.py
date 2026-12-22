"""Q0198, banking seat V1 (fam1-v1-unset-04): this seat's own check of the covariant zero-mode graphs.

V_+ = V_- = K (x) C^2 with dim K = 4 (Q0008's verified count 8 = 4 x 2, as carried in Q0180), the gauge group acting as
I_4 (x) g on both Green-form eigenspaces. A maximal isotropic subspace of the form diag(I, -I) on V_+ (+) V_- is the graph
of a unitary U: V_+ -> V_-; it is covariant iff U commutes with I_4 (x) g. The commutant dimensions are computed by exact
ranks over Q(i); the real dimension of the covariant unitaries by the exact real rank of the skew-Hermitian commutant.
--control drops sigma_1 from the generators (torus only) while keeping the expectation 16, and must exit 1.
"""
import sys
import sympy as sp

I = sp.I
CONTROL = "--control" in sys.argv[1:]
fails = []


def check(ok, what):
    if not ok:
        fails.append(what)


s1 = sp.Matrix([[0, 1], [1, 0]])
s2 = sp.Matrix([[0, -I], [I, 0]])
s3 = sp.Matrix([[1, 0], [0, -1]])
I2, I4, I8 = sp.eye(2), sp.eye(4), sp.eye(8)


def kron(a, b):
    return sp.kronecker_product(a, b)


def commutant_dim(gens, n):
    """complex dimension of {X in M_n(C): X g = g X for all g}: n^2 minus the rank of the stacked vec equations"""
    if not gens:
        return n * n
    rows = [kron(g.T, sp.eye(n)) - kron(sp.eye(n), g) for g in gens]
    M = sp.Matrix.vstack(*rows)
    return n * n - M.rank(simplify=True)


def real_skew_commutant_dim(gens, n):
    """real dimension of {X skew-Hermitian, X g = g X}: X = P + i Q with P, Q real, as a real linear system"""
    syms = sp.symbols("p0:%d" % (2 * n * n), real=True)
    X = sp.Matrix(n, n, lambda r, c: syms[r * n + c] + I * syms[n * n + r * n + c])
    eqs = []
    for e in list(X + X.H) + [x for g in gens for x in list(X * g - g * X)]:
        e = sp.expand(e)
        eqs += [sp.re(e), sp.im(e)]
    A = sp.Matrix([[sp.diff(e, s) for s in syms] for e in eqs if e != 0])
    return 2 * n * n - A.rank()


lift = lambda m: kron(I4, m)   # the gauge acts on the S3 factor of K (x) S3
spin3 = [lift(I * s1), lift(I * s3)] if not CONTROL else [lift(I * s3)]
spin3_alg = [lift(I * s1), lift(I * s2), lift(I * s3)]
torus = [lift(I * s3)]

d_full = commutant_dim(spin3, 8)
d_alg = commutant_dim(spin3_alg, 8)
d_torus = commutant_dim(torus, 8)
d_none = commutant_dim([], 8)
r_full = real_skew_commutant_dim(spin3, 8)
r_torus = real_skew_commutant_dim(torus, 8)
check(d_full == 16 and r_full == 16, "full Spin(3): complex %d, real unitary %d (expected 16, 16)" % (d_full, r_full))
check(d_alg == 16, "Spin(3) Lie algebra: %d" % d_alg)
check(d_torus == 32 and r_torus == 32, "torus: %d, %d" % (d_torus, r_torus))
check(d_none == 64, "no covariance: %d" % d_none)

# the commutant is exactly M_4 (x) I_2: a basis of it lies in the commutant and has the right count
basis = [kron(sp.Matrix(4, 4, lambda r, c: 1 if (r, c) == (i, j) else 0), I2) for i in range(4) for j in range(4)]
check(all((B * g - g * B).is_zero_matrix for B in basis for g in spin3_alg), "M_4 (x) I_2 not in the commutant")

# scalar-block lemma: 2 x 2 matrices commuting with sigma_1 and sigma_3
d_block = commutant_dim([s1, s3], 2)
check(d_block == 1, "2 x 2 commutant of sigma_1, sigma_3 has dimension %d" % d_block)

# graphs: a unitary graph is isotropic and maximal; a non-unitary one is not. A = Cayley transform of a rational
# skew-Hermitian matrix (an exact unitary in Q(i))
S = sp.Matrix([[I, 1, 0, 2], [-1, 0, I / 2, 1], [0, I / 2, -3 * I, 1 - I], [-2, -1, -1 - I, 0]])
assert (S + S.H).is_zero_matrix
A = (I4 - S).inv() * (I4 + S)
check(sp.simplify(A.H * A - I4).is_zero_matrix, "Cayley A not unitary")
G = sp.diag(I8, -I8)


def isotropic(U):
    gr = sp.Matrix.vstack(I8, U)           # columns span the graph {(x, U x)}
    return sp.simplify(gr.H * G * gr).is_zero_matrix and gr.rank() == 8


U = kron(A, I2)
check(isotropic(U), "graph of A (x) I_2 not isotropic")
check(all(sp.simplify(U * g - g * U).is_zero_matrix for g in spin3_alg), "A (x) I_2 not covariant")
check(not isotropic(2 * I8), "graph of 2 I isotropic")
Uplus, Uminus = kron(I4, I2), kron(-I4, I2)
check(isotropic(Uplus) and isotropic(Uminus) and
      sp.Matrix.hstack(sp.Matrix.vstack(I8, Uplus), sp.Matrix.vstack(I8, Uminus)).rank() == 16,
      "A = I and A = -I do not give distinct domains")

# Q0180's verified zero-weight multiplicities across the four register and spin cases (a premise, read)
mult = [8, 0, 0, 0]
free_none = [d * d for d in mult]
free_spin3 = [(d // 2) ** 2 for d in mult]
check(free_none == [64, 0, 0, 0] and free_spin3 == [16, 0, 0, 0], "case dimensions")

print("DECISIVE: covariant unitary graph dimension (real): Spin(3) %d, torus %d, none %d; complex commutant %d, %d, %d"
      % (r_full, r_torus, d_none, d_full, d_torus, d_none))
print("DECISIVE: 2x2 commutant of sigma_1, sigma_3 has dimension %d; commutant = M_4 (x) I_2; unitary graphs isotropic, "
      "2I not; A = +-I distinct: %s" % (d_block, "yes" if not any("distinct" in f for f in fails) else "no"))
print("DECISIVE: per case (Q0180 multiplicities %s, read): free %s, Spin(3)-covariant %s" % (mult, free_none, free_spin3))
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print("all checks hold")
