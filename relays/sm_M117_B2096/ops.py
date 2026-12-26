"""M117, own checks on the 32 products of five letters: opposites, lengths, the sentence, flat directions, a cost that is a count."""
import itertools
import numpy as np
rng = np.random.default_rng(117); N = 5; dim = 2 ** N
def put(a):
    M = np.zeros((dim, dim))
    for s in range(dim):
        if not s >> a & 1: M[s | 1 << a, s] = (-1) ** bin(s & ((1 << a) - 1)).count("1")
    return M
T = [put(a) for a in range(N)]; D = [t.T for t in T]; I = np.eye(dim)
def prod(ms): r = I; [r := r @ m for m in ms]; return r
def changes(k):
    """a letter to k letters, no divergence: an orthonormal set (operator length) of real operators, and the coefficients"""
    idx = [(c, a) for c in itertools.combinations(range(N), k) for a in range(N)]; ops = np.array([prod([T[i] for i in c]) @ D[a] for c, a in idx]); rows = {}
    for n, (c, a) in enumerate(idx):
        if a in c: j = c.index(a); rows.setdefault(c[:j] + c[j + 1:], np.zeros(len(idx)))[n] = (-1) ** j
    if rows: R = np.array(list(rows.values())); _, s, vh = np.linalg.svd(R); K = vh[(s > 1e-9).sum():]
    else: K = np.eye(len(idx))
    return K, np.tensordot(K, ops, 1)
W = {k: changes(k) for k in range(5)}; print("changes of the letters without divergence:", {k: len(W[k][0]) for k in W}, "sum", sum(len(W[k][0]) for k in W))
def isder(M):
    """is the operator a change: nothing on 1, and told by what it does to single letters"""
    if np.abs(M[:, 0]).max() > 1e-9: return False
    best = sum((sum(M[s, 1 << a] * prod([T[i] for i in range(N) if s >> i & 1]) for s in range(dim)) @ D[a] for a in range(N)), np.zeros((dim, dim))); return np.abs(best - M).max() < 1e-9
print("1. how many of each kind have an opposite that is a change:", {k: sum(isder(m.T) for m in W[k][1]) for k in W})
g = {k: np.array([[np.sum(a * b) for b in W[k][1]] for a in W[k][1]]) for k in W}; print("2. the operator length is the length of the coefficients times", {k: round(g[k][0, 0], 6) for k in W}, "for each kind, exactly:", all(np.allclose(g[k], g[k][0, 0] * np.eye(len(g[k]))) for k in W))
B = {k: W[k][1] / np.sqrt(g[k][0, 0]) for k in W}; rc = lambda k: np.tensordot(rng.normal(size=len(B[k])) + 1j * rng.normal(size=len(B[k])), B[k], 1)
z = lambda M: np.abs(M).max() < 1e-9; F0, F2, F4 = rc(0), rc(2), rc(4)
print("3. F twice: nothing twice %s, four twice %s, two with four %s; so a letter to four alone, any of the 15, costs nothing and is no Lie algebra, and a letter to nothing alone neither" % (z(F0 @ F0), z(F4 @ F4), z(F2 @ F4 + F4 @ F2)))
# 4. flat directions of the second form at a letter that goes to nothing
P0 = D[0] + T[0]; tab = {}
for k in (0, 2, 4):
    vec = []
    for m in B[k]:
        for ph in (1, 1j): X = ph * m; Y = X + X.conj().T; Z = P0 @ Y + Y @ P0; vec.append(np.concatenate([Z.real.ravel(), Z.imag.ravel()]))
    tab[k] = np.array(vec)
A = np.vstack([tab[k] for k in (0, 2, 4)]); r = np.linalg.matrix_rank(A, tol=1e-9); print("4. second form, 130 real directions: cost something %d, nothing %d; by kind, nothing:" % (r, len(A) - r), {k: len(tab[k]) - int(np.linalg.matrix_rank(tab[k], tol=1e-9)) for k in tab})
# 5. a cost that the history can say: how many of the 32 the law done twice does not take to nothing
rank = lambda M: int(np.linalg.matrix_rank(M, tol=1e-8))
def names(g_):
    """the change of names of the letters by any complex matrix, on the 32"""
    M = np.zeros((dim, dim), complex)
    for s in range(dim):
        v = np.zeros(dim, complex); v[0] = 1
        for i in reversed([i for i in range(N) if s >> i & 1]): v = sum(g_[j, i] * (T[j] @ v) for j in range(N))
        M[:, s] = v
    return M
G = names(rng.normal(size=(5, 5)) + 1j * rng.normal(size=(5, 5))); Gi = np.linalg.inv(G); F = F0 + F2 + F4; br = lambda pairs: sum((c * T[i] @ T[j] @ D[a] for i, j, a, c in pairs), np.zeros((dim, dim)))
heis = br([(0, 1, 2, 1.0)]); sl2 = br([(0, 1, 2, 1.0), (1, 2, 0, 1.0), (2, 0, 1, 1.0)]); print("5. rank of F twice: any F %d, the same after any complex change of names %d; one bracket each (Heisenberg's, sl(2)): %d, %d; a letter to nothing with a letter to two, any: %d" % (rank(F @ F), rank(G @ F @ F @ Gi), rank(heis @ heis), rank(sl2 @ sl2), rank((F0 + F2) @ (F0 + F2))))
# 6. the plain theory with the same sentence: the scalar 5 puts a letter in and takes it away
H = rng.normal(size=5) + 1j * rng.normal(size=5); Ph = sum(H[a] * T[a] + H[a].conj() * D[a] for a in range(5)); print("6. the plain theory's 5 as (put in + take away), done twice, is its length squared times one:", np.allclose(Ph @ Ph, np.sum(np.abs(H) ** 2) * I))
vals = sorted({rank(f @ f) for f in [br([(0, 1, 2, 1.0)]), br([(0, 1, 2, 1.0), (2, 3, 4, 1.0)]), br([(0, 1, 2, 1.0), (2, 3, 4, 1.0), (3, 4, 0, 1.0)]), br([(0, 1, 2, 1.0), (1, 2, 3, 1.0), (2, 3, 4, 1.0), (3, 4, 0, 1.0), (4, 0, 1, 1.0)]), rc(2), F0 + rc(2)]}); print("7. as a cost it takes the values %s and others, and it is 0 just at a law" % vals)
