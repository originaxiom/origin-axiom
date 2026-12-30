"""R7: the part of the force of 24 (five letters) that goes with given fields.  Exact tables; no data."""
import itertools, numpy as np
N = 5; B = []
for i in range(N):
    for j in range(i + 1, N):
        m = np.zeros((N, N), complex); m[i, j] = m[j, i] = 1; B.append(m); m = np.zeros((N, N), complex); m[i, j] = -1j; m[j, i] = 1j; B.append(m)
for k in range(1, N): m = np.diag([1.] * k + [-k] + [0.] * (N - k - 1)).astype(complex); B.append(m)
B = [m / np.sqrt(np.trace(m @ m).real) for m in B]; assert len(B) == 24
def left(T):
    """dimension of what goes with all the fields T"""
    rows = [np.array([(b @ t - t @ b).ravel() for b in B]).T for t in T]; A = np.vstack(rows); A = np.vstack([A.real, A.imag]); return 24 - np.linalg.matrix_rank(A, tol=1e-9)
def spin(n):
    j = (n - 1) / 2; m = np.arange(j, -j - 1, -1); up = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1); return [(up + up.T) / 2, (up - up.T) / 2j, np.diag(m)]
def block(parts):
    out = [np.zeros((N, N), complex) for _ in range(3)]; p = 0
    for n in parts:
        for a in range(3): out[a][p:p + n, p:p + n] = spin(n)[a]
        p += n
    return out
rng = np.random.default_rng(1); rand = lambda k: [sum(c * b for c, b in zip(rng.normal(size=24), B)) for _ in range(k)]
print("three fields at random: left", {left(rand(3)) for _ in range(20)}, "| two:", {left(rand(2)) for _ in range(20)}, "| one:", {left(rand(1)) for _ in range(20)})
print("the three turnings of some letters among themselves:"); [print("   letters grouped", p, ": left", left(block(p))) for p in ((2, 1, 1, 1), (2, 2, 1), (3, 1, 1), (3, 2), (4, 1), (5,))]
best = {}
D = [np.diag(v).astype(complex) for v in itertools.product((-2, -1, 0, 1, 2, 3, -3), repeat=5) if sum(v) == 0 and any(v)]
for k in (1, 2, 3):
    top = 0
    for _ in range(6000):
        T = [D[i] for i in rng.integers(len(D), size=k)]
        if np.linalg.matrix_rank(np.array([np.diag(t).real for t in T])) == k: top = max(top, left(T))
    best[k] = top
Y = np.diag([2, 2, 2, -3, -3]).astype(complex); F = np.diag([1, 1, 1, 1, -4]).astype(complex)
print("fields that go with one another, the most that can be left: with one", best[1], "| two unlike", best[2], "| three unlike", best[3]); print("one alone, telling three letters from two: left", left([Y]), "| one letter from four: left", left([F]), "(so nothing asks for the first)")
