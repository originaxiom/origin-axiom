"""The neutral ones for every law (EXPECT_NEUTRAL_FOR_EVERY_LAW); beside what_stands.py, whose first part it repeats.
python3 neutral_ones.py [--control]     the control puts an entry between a size and a bending into the own weights"""
import sys
import numpy as np

CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(1229)
ok = True


def say(t, good):
    global ok
    ok &= bool(good)
    print(("holds   " if good else "FAILS   ")+t)


s = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])/2
v = np.zeros((3, 3, 3), complex)
for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    v[i, j, k], v[i, k, j] = -1j, 1j
K = lambda a, b, c: np.kron(np.kron(a, b), c)
J = np.array([K(x, np.eye(2), np.eye(3))+K(np.eye(2), x, np.eye(3))+K(np.eye(2), np.eye(2), y) for x, y in zip(s, v)])


def null(A):
    w, V = np.linalg.eigh(A.conj().T @ A)
    return V[:, w < 1e-9]


def into(gens):
    d = gens.shape[1]
    return null(np.vstack([np.kron(j, np.eye(d))-np.kron(np.eye(12), g.T) for j, g in zip(J, gens)])).T.reshape(-1, 12, d)


vv = np.array([np.kron(x, np.eye(3))+np.kron(np.eye(3), x) for x in v])
u = null(sum(x @ x for x in vv)-6*np.eye(9))
size, bend = into(np.zeros((3, 1, 1)))[0][:, 0], into(np.array([u.conj().T @ x @ u for x in vv]))[0]

# own weights: matter twice, nothing else, left alone by the turn of all together, at one place and without differences
own = null(np.vstack([np.kron(j.T, np.eye(12))+np.kron(np.eye(12), j.T) for j in J])).T.reshape(-1, 12, 12)
sym = [(x+x.T)/2 for x in own]
r = np.linalg.matrix_rank(np.array([x.ravel() for x in sym]), tol=1e-9)
print("own weights that change nothing if two change places:", r)
worst = [0., 0.]
for _ in range(300):
    M = sum(c*x for c, x in zip(rng.normal(size=len(sym)), sym))
    raw = rng.normal(size=(2, 3, 3))
    E = [(x+x.T)/2-np.trace(x)/3*np.eye(3) for x in raw]
    f = [bend @ (u.conj().T @ (x.ravel()+0j)) for x in E]
    g = lambda a, b: a @ M @ b
    scale = np.linalg.norm(M)*np.linalg.norm(f[0])*np.linalg.norm(f[1])
    worst[0] = max(worst[0], abs(g(size, f[0]))/scale*np.linalg.norm(f[1])/np.linalg.norm(size))
    one = g(f[0], f[0])/np.sum(E[0]*E[0])
    worst[1] = max(worst[1], abs(g(f[0], f[1])-one*np.sum(E[0]*E[1]))/scale)
print("   a size with a bending %.0e; two bendings against their overlap times one number %.0e" % tuple(worst))
say("a size with a bending has no own weight, and two bendings go with their overlap, for any own weights", max(worst) < 1e-10)

# tables: L = step, two bendings with the sign; N = size, two bendings without; in bases of unit waves, which are real
off = turned = 0.
cn = lambda *n: rng.normal(size=n)+1j*rng.normal(size=n)
for _ in range(3000):
    w, B = rng.normal(size=2), rng.normal(size=(2, 2))
    D = np.zeros((3, 3), complex)
    a, p, b, M1, M3 = cn(5)
    D[0, 0], D[0, 1:], D[1:, 1:] = a, p*w, b*B
    M = np.diag([M1, M3, M3])
    if CONTROL:
        M[0, 1] = M[1, 0] = cn()
    m = -D @ np.linalg.inv(M) @ D.T
    row, blk = B @ w, B @ B.T
    x = (row @ m[0, 1:])/(row @ row)
    y = np.trace(m[1:, 1:] @ blk)/np.trace(blk @ blk)
    big = np.abs(m).max()
    off = max(off, np.abs(m[0, 1:]-x*row).max()/big, np.abs(m[1:, 1:]-y*blk).max()/big)
    e = np.zeros((2, 2), complex)+cn()*B                   # the e-table among the bendings
    c = m[1:, 1:] @ (e @ e.conj().T).conj()-(e @ e.conj().T) @ m[1:, 1:]
    turned = max(turned, np.abs(c).max()/np.abs(m[1:, 1:]).max()/np.abs(e @ e.conj().T).max())
print("   3000 tables against the form with three numbers: off by %.0e at the worst" % off)
say("six entries of the light neutral table hang on three numbers, for every law", off < 1e-10)
say("among the bendings alone the neutral ones and the e-kinds lie alike", turned < 1e-10)
sys.exit(0 if ok else 1)
