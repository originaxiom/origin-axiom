"""Main's own check of the web seat's W-P1b, from the definitions. The two Weil representations of SL(2, F5) on functions of x mod 5: T: diag z^(a x x), S: c times the Fourier kernel z^(-2 a x y),
z = exp(2 pi i/5), a = 1 (one class) or 2 (the other). Weyl operators D(p, q) = z^(half of p q) X^p Z^q, made symmetric so that no phase is left. Which ways K of labelling the 24 operators does a representation carry along,
rho(g) D(K v) rho(g)^-1 = D(K A(g) v)? Does the line's twin v -> 2 v change the class? Do the two Gramians of O = sum A(v) (x) D(K v) tell the classes apart? No data."""
import itertools, numpy as np
z = np.exp(2j*np.pi/5); I = np.eye(5); X = np.roll(I, 1, axis=0); half = 3
def rho(a):
    T = np.diag([z**(a*x*x) for x in range(5)]); F = np.array([[z**(-2*a*x*y) for y in range(5)] for x in range(5)])/np.sqrt(5)
    FT = F @ T; c = (np.trace(F @ F @ np.linalg.inv(np.linalg.matrix_power(FT, 3)))/5); assert np.allclose(np.linalg.matrix_power(F, 2), c*np.linalg.matrix_power(FT, 3)); return T, c*F
def ops(s):                                                                                 # X Z = z^s Z X ; symmetric Weyl operators
    Z = np.diag([z**((-s*x) % 5) for x in range(5)]); return {(p, q): z**((-s*half*p*q) % 5)*np.linalg.matrix_power(X, p) @ np.linalg.matrix_power(Z, q) for p in range(5) for q in range(5)}
def action(g, D):
    """the linear map of labels that conjugation by g makes, or None if a phase is left or it is not linear"""
    gi = np.linalg.inv(g); img = {}
    for v in ((1, 0), (0, 1)):
        M = g @ D[v] @ gi; hit = [w for w in D if np.allclose(M, D[w])]
        if len(hit) != 1: return None
        img[v] = hit[0]
    m = np.array([img[1, 0], img[0, 1]]).T
    return m if all(np.allclose(g @ D[v] @ gi, D[tuple(int(x) for x in (m @ np.array(v)) % 5)]) for v in D) else None
D = ops(-1); assert np.allclose(X @ np.diag([z**x for x in range(5)]), np.conj(z)*np.diag([z**x for x in range(5)]) @ X)
R = {a: rho(a) for a in (1, 2)}; A = {a: [action(g, D) for g in R[a]] for a in R}; assert all(m is not None for a in A for m in A[a]); print('each class moves the 24 labels linearly, with no phase:', {a: [m.tolist() for m in A[a]] for a in A})
frame = [m for m in A[2]]                                                                   # the frame's transport is the one the class a = 2 makes with the labels as they are (B1953)
GL = [np.array(k).reshape(2, 2) for k in itertools.product(range(5), repeat=4) if (k[0]*k[3] - k[1]*k[2]) % 5]
def carried(a): return [K for K in GL if all(((A[a][i] @ K - K @ frame[i]) % 5 == 0).all() for i in (0, 1))]
sq = {1: 'square', 4: 'square', 2: 'not', 3: 'not'}
for a in (1, 2): Ks = carried(a); print('class a = %d carries the frame along with %d labellings, determinants %s: %s' % (a, len(Ks), sorted({int(K[0, 0]*K[1, 1] - K[0, 1]*K[1, 0]) % 5 for K in Ks}), [K.tolist() for K in Ks]))
print('the line\'s twin, v -> 2 v, has determinant 4, a square: it is a labelling of class 2:', any((K == 2*np.eye(2, dtype=int)).all() for K in carried(2)), '; of class 1:', any((K == 2*np.eye(2, dtype=int)).all() for K in carried(1)))
Pm = np.array([[1.0 if (x + y) % 5 == 0 else 0 for y in range(5)] for x in range(5)]); P3, P2 = (I + Pm)/2, (I - Pm)/2
rng = np.random.default_rng(3); half_set = [v for v in D if v != (0, 0)]; Av = {}
for v in half_set:
    m = tuple((-x) % 5 for x in v); Av[v] = Av[m] if m in Av else rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3))
def gram(K, Pi):
    O = sum(np.kron(Av[v], D[tuple(int(x) for x in (K @ np.array(v)) % 5)]) for v in half_set); G = O @ np.kron(np.eye(3), Pi) @ O.conj().T; return G.reshape(3, 5, 3, 5).trace(axis1=1, axis2=3)
S = [sum(Av[v] @ Av[tuple(int(k*x) % 5 for x in v)].conj().T for v in half_set) for k in (1, 2)]                       # even couplings
for name, Pi in (('the 3', P3), ('the 2', P2)):
    g = {a: [gram(K, Pi) for K in carried(a)] for a in (1, 2)}; within = max(np.abs(x - g[a][0]).max() for a in g for x in g[a]); between = np.abs(g[1][0] - g[2][0]).max(); r = {a: (lambda e: tuple(round(float(x), 4) for x in e[:2]/e[2]))(np.sort(np.linalg.eigvalsh(g[a][0]))) for a in g}
    print('Gramian over %s: the same for all labellings of one class to %.0e; between the classes the largest entry differs by %.1f; ratios of eigenvalues, class 2 %s, class 1 %s' % (name, within, between, r[2], r[1]))
tot = {a: gram(carried(a)[0], P3) + gram(carried(a)[0], P2) for a in (1, 2)}; print('their sum is the same in both:', np.allclose(tot[1], tot[2]))
for a in (1, 2): print('class a = %d: the exponents of T on the three even functions %s, on the two odd ones %s' % (a, sorted({(a*x*x) % 5 for x in range(5)}), sorted({(a*x*x) % 5 for x in range(1, 5)})))
