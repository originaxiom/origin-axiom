"""Q0207, banking seat V1 (fam1-v1-unset-04): this seat's own computation.

1. Charge compression signs in compact symmetric pairs so(p+q) = k + p, with T_h = i ad(h) on p complexified,
   psi = (a + ib, c + id), J psi = (c - id, -a + ib): the charge matrix on span{psi, J psi} vanishes for every h in k
   iff R1 = [a,b]+[c,d], R2 = [a,c]-[b,d], R3 = [a,d]+[b,c] vanish (the charge functionals span exactly R1, R2, R3).
2. The Jacobi pairing <[a,b],[c,d]> + <[b,c],[a,d]> + <[c,a],[b,d]> = 0 for all a, b, c, d, and under R1 = R2 = R3 = 0
   it equals minus the sum of the three squared brackets.
3. Projector identities on a constant-rank family z(t) with z'(t) in ker ad z(t): P constant, (A')P = 0.
4. Over F_25 = F_5[d]/(d^2 - 2): upper and lower unipotents generate SL(2, F_25) (order 15600); the torus acts on nonzero
   additive-character labels through the 12 nonzero squares, freely, so every orbit has size 12.
--control reverses the cross sign (R2 -> [a,c]+[b,d]); the compression check must then fail (exit 1).
"""
import sys
import itertools
import numpy as np

CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(20261222)
fails = []


def so_basis(n):
    B = []
    for i in range(n):
        for j in range(i + 1, n):
            E = np.zeros((n, n))
            E[i, j], E[j, i] = 1.0, -1.0
            B.append(E)
    return B


def br(x, y):
    return x @ y - y @ x


def ip(x, y):                      # positive invariant inner product on so(n): -tr(xy)/2
    return -np.trace(x @ y) / 2.0


# ---------- 1 and 2: charge compression ----------
worst_res, worst_rank, worst_jac, worst_sq = 0.0, 0, 0.0, 0.0
pairs_ok = True
for (pp, qq) in [(2, 2), (2, 3), (3, 3), (3, 4)]:
    n = pp + qq
    Kb = [E for E in so_basis(n) if (np.nonzero(E)[0].max() < pp) or (np.nonzero(E)[0].min() >= pp)]
    Pb = [E for E in so_basis(n) if not ((np.nonzero(E)[0].max() < pp) or (np.nonzero(E)[0].min() >= pp))]
    dp = len(Pb)
    # complexified p: coordinates in the basis Pb (orthonormal for ip)
    adK = []
    for h in Kb:
        M = np.array([[ip(Pb[r], br(h, Pb[s])) for s in range(dp)] for r in range(dp)])   # real skew matrix of ad h on p
        adK.append(M)

    def vec(x):
        return np.array([ip(E, x) for E in Pb])

    def kvec(x):                    # coordinates of an element of k
        return np.array([ip(E, x) for E in Kb])

    for trial in range(6):
        a, b, c, d = [sum(rng.normal() * E for E in Pb) for _ in range(4)]
        A, B_, C, D = map(vec, (a, b, c, d))
        psi = (A + 1j * B_, C + 1j * D)
        Jpsi = (C - 1j * D, -A + 1j * B_)
        rows = []
        for M in adK:
            T = 1j * M                      # Hermitian on p complexified
            def herm(u, v):
                return sum(np.vdot(u[k], T @ v[k]) for k in range(2))
            m11, m12, m22 = herm(psi, psi), herm(psi, Jpsi), herm(Jpsi, Jpsi)
            rows.append([m11.real, m22.real, m12.real, m12.imag, m11.imag, m22.imag])
        rows = np.array(rows).T            # each row: a real functional of h in k (coordinates over Kb)
        sgn = +1.0 if CONTROL else -1.0
        R = np.array([kvec(br(a, b) + br(c, d)), kvec(br(a, c) + sgn * br(b, d)), kvec(br(a, d) + br(b, c))])
        # each charge functional must be a combination of R1..R3, and R1..R3 combinations of the charge functionals
        X, *_ = np.linalg.lstsq(R.T, rows.T, rcond=None)
        r1 = np.abs(R.T @ X - rows.T).max()
        Y, *_ = np.linalg.lstsq(rows.T, R.T, rcond=None)
        r2 = np.abs(rows.T @ Y - R.T).max()
        worst_res = max(worst_res, r1, r2)
        worst_rank = max(worst_rank, np.linalg.matrix_rank(rows, tol=1e-9))
        # 2. Jacobi pairing for arbitrary a..d in g
        g = so_basis(n)
        w = [sum(rng.normal() * E for E in g) for _ in range(4)]
        J = ip(br(w[0], w[1]), br(w[2], w[3])) + ip(br(w[1], w[2]), br(w[0], w[3])) + ip(br(w[2], w[0]), br(w[1], w[3]))
        worst_jac = max(worst_jac, abs(J))
    # planted zero-charge solution: a maximal abelian subspace of p (block-diagonal "diagonal" generators)
    cart = [np.zeros((n, n)) for _ in range(min(pp, qq))]
    for i, E in enumerate(cart):
        E[i, pp + i], E[pp + i, i] = 1.0, -1.0
    a, b, c, d = [sum(rng.normal() * E for E in cart) for _ in range(4)]
    ok = max(np.abs(br(x, y)).max() for x, y in itertools.combinations((a, b, c, d), 2)) < 1e-12
    pairs_ok = pairs_ok and ok
# under the three relations the Jacobi sum is -(|[a,b]|^2 + |[b,c]|^2 + |[a,c]|^2): symbolic substitution
import sympy as sp
ab, cd, bc, ad, ca, bd = sp.symbols("ab cd bc ad ca bd")      # stand for the brackets, as vectors with a common inner product
# substitute cd = -ab, ad = -bc, bd = ac = -ca  (R2: [a,c] = [b,d])
expr = sp.expand(ab * cd + bc * ad + ca * bd)
sub = sp.expand(expr.subs({cd: -ab, ad: -bc, bd: -ca}))
sq_ok = sp.simplify(sub + ab**2 + bc**2 + ca**2) == 0

c1 = worst_res < 1e-10 and worst_rank == 3
print("DECISIVE: compression: the charge functionals on span{psi, J psi} span exactly R1=[a,b]+[c,d], R2=[a,c]-[b,d], "
      "R3=[a,d]+[b,c] in so(4), so(5), so(6), so(7) symmetric pairs: %s (residual < 1e-10, rank 3)" % ("holds" if c1 else "FAILS"))
c2 = worst_jac < 1e-10 and sq_ok and pairs_ok
print("DECISIVE: Jacobi pairing vanishes for all a,b,c,d (residual < 1e-10) and under R1=R2=R3=0 equals minus three "
      "squared brackets: %s" % ("holds" if c2 else "FAILS"))
if not c1:
    fails.append("compression")
if not c2:
    fails.append("jacobi")

# ---------- 3: projector identities on a constant-rank commuting family ----------
n = 6
g = so_basis(n)
H = [np.zeros((n, n)) for _ in range(3)]
for i, E in enumerate(H):
    E[2 * i, 2 * i + 1], E[2 * i + 1, 2 * i] = 1.0, -1.0
# z(t) in the Cartan with all three weights nonzero and distinct sums: constant rank; z'(t) in ker ad z(t)
def z(t):
    return (1.0 + t) * H[0] + (2.0 - t * t) * H[1] + (4.0 + 0.5 * t) * H[2]
def adm(x):
    return np.array([[ip(g[r], br(x, g[s])) for s in range(len(g))] for r in range(len(g))])
def proj(A):
    U, s, Vt = np.linalg.svd(A)
    k = (s < 1e-9).sum()
    Nn = Vt[len(s) - k:].T
    return Nn @ Nn.T, k
worstP, worstAP, ranks = 0.0, 0.0, set()
for t in np.linspace(-0.3, 0.3, 7):
    A = adm(z(t)); P, k = proj(A); ranks.add(k)
    h = 1e-6
    dA = (adm(z(t + h)) - adm(z(t - h))) / (2 * h)
    dP = (proj(adm(z(t + h)))[0] - proj(adm(z(t - h)))[0]) / (2 * h)
    worstP = max(worstP, np.abs(dP).max())
    worstAP = max(worstAP, np.abs(dA @ P).max())
c3 = len(ranks) == 1 and worstP < 1e-6 and worstAP < 1e-6
print("DECISIVE: projector: on a constant-rank family with z' in ker ad z, dP = 0 and (dA)P = 0 (bound 1e-6): %s"
      % ("holds" if c3 else "FAILS"))
if not c3:
    fails.append("projector")

# ---------- 4: SL(2, F_25) ----------
p = 5
F = [(x, y) for x in range(p) for y in range(p)]          # x + y d, d^2 = 2
def add(u, v): return ((u[0] + v[0]) % p, (u[1] + v[1]) % p)
def mul(u, v): return ((u[0] * v[0] + 2 * u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)
def neg(u): return ((-u[0]) % p, (-u[1]) % p)
ZERO, ONE = (0, 0), (1, 0)
nz = [u for u in F if u != ZERO]
irreducible = all(mul(u, u) != (2, 0) for u in [(x, 0) for x in range(p)])   # 2 is a non-square mod 5
inv = {u: v for u in nz for v in nz if mul(u, v) == ONE}
def mm(X, Y):
    return (add(mul(X[0], Y[0]), mul(X[1], Y[2])), add(mul(X[0], Y[1]), mul(X[1], Y[3])),
            add(mul(X[2], Y[0]), mul(X[3], Y[2])), add(mul(X[2], Y[1]), mul(X[3], Y[3])))
gens = [(ONE, v, ZERO, ONE) for v in [(1, 0), (0, 1)]] + [(ONE, ZERO, v, ONE) for v in [(1, 0), (0, 1)]]
seen = {(ONE, ZERO, ZERO, ONE)}
frontier = list(seen)
while frontier:
    nxt = []
    for X in frontier:
        for g_ in gens:
            Y = mm(X, g_)
            if Y not in seen:
                seen.add(Y); nxt.append(Y)
    frontier = nxt
order = len(seen)
dets_ok = all(add(mul(X[0], X[3]), neg(mul(X[1], X[2]))) == ONE for X in seen)
minusI = (neg(ONE), ZERO, ZERO, neg(ONE)) in seen
# trace pairing Tr(y v) = 2 * (y v)_0 on F_25 over F_5 is nondegenerate: labels y <-> characters v -> zeta^{Tr(yv)}
def tr(u): return (2 * u[0]) % p
nondeg = all(any(tr(mul(y, v)) != 0 for v in F) for y in nz)
squares = sorted({mul(t, t) for t in nz})
orbits, left = [], set(nz)
while left:
    y = min(left)
    orb = {mul(s, y) for s in squares}
    orbits.append(len(orb)); left -= orb
c4 = (irreducible and order == 15600 and dets_ok and minusI and nondeg and len(squares) == 12 and orbits == [12, 12])
print("DECISIVE: SL(2,F_25): unipotents generate a group of order %d with -I in it; nonzero squares %d; orbits of nonzero "
      "character labels %s; trace pairing nondegenerate: %s; so every representation with -I = -1 has dimension >= 12 > 8: %s"
      % (order, len(squares), orbits, nondeg, "holds" if c4 else "FAILS"))
if not c4:
    fails.append("holonomy")

if fails:
    print("checks failing: %s" % ", ".join(fails))
    sys.exit(1)
print("all checks hold")
