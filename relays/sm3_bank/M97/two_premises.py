"""M97: may the law join label with space (EXPECT_M97)?  Matter: space spin 2 x own spin 2 x direction 3.
python3 two_premises.py [--control]       the control turns the direction without the own spin"""
import sys
from itertools import product
import numpy as np

CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(97)
ok = True


def say(t, good):
    global ok
    ok &= bool(good)
    print(("holds   " if good else "FAILS   ")+t)


s = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])/2
v = np.zeros((3, 3, 3), complex)
for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    v[i, j, k], v[i, k, j] = -1j, 1j
K = lambda *m: np.kron(np.kron(m[0], m[1]), m[2])
I2, I3 = np.eye(2), np.eye(3)
S = np.array([K(x, I2, I3) for x in s])
OWN, DIR = np.array([K(I2, x, I3) for x in s]), np.array([K(I2, I2, x) for x in v])
L = OWN+DIR
n = 12
cas = sum(x @ x for x in L)
P1 = (15/4*np.eye(n)-cas)/3                       # onto the label 1/2
P3 = np.eye(n)-P1
SWAP = np.arange(n*n).reshape(n, n).T.ravel()


def terms(gens, letter):
    """tensors T[A, B(, k)] left alone by the turns; the letters are alike and matter anticommutes, so T is alike in A, B
    (the two spins of four dimensions of one hand bring the other minus)"""
    m = 3 if letter else 1
    rows = [np.kron(np.kron(g.T, np.eye(n)), np.eye(m))+np.kron(np.kron(np.eye(n), g.T), np.eye(m))+np.kron(np.eye(n*n), h.T if letter else np.zeros((1, 1))) for g, h in gens]
    A = np.vstack(rows+[np.eye(n*n*m)-np.eye(n*n*m)[(SWAP[:, None]*m+np.arange(m)).ravel()]])
    w, V = np.linalg.eigh(A.conj().T @ A)
    return V[:, w < 1e-9].T.reshape(-1, n, n, m)


def rank(T, a, b):
    Q = np.einsum("ai,tijk,jb->tabk", a.T, T, b, optimize=True)
    return int(np.linalg.matrix_rank(Q.reshape(len(T), -1), tol=1e-8)) if len(T) else 0


O = np.zeros((3, 3))
each = [(x, O) for x in S]+list(zip(L, v))
both = list(zip(S+L, v))
like = lambda T: (rank(T, P1, P1), rank(T, P3, P3), rank(T, P1, P3))
# the part in which the two space spins make nothing
e = np.array([[0, 1], [-1, 0]])/np.sqrt(2)


def spin_part(T, none):
    X = T.reshape(-1, 2, 6, 2, 6, T.shape[3])
    p = np.einsum("tapbqk,ab->tpqk", X, e)
    Z = np.einsum("tpqk,ab->tapbqk", p, e)
    return (Z if none else X-Z).reshape(T.shape)


for name, letter in (("matter twice with what gives mass", True), ("the own weights, matter twice", False)):
    a, b = terms(each, letter), terms(both, letter)
    print(f"{name}: each by itself {len(a)}, joining (1/2 1/2, 3/2 3/2, 1/2 3/2) {like(a)}; only both together {len(b)}, {like(b)}")
    f = lambda none: np.linalg.matrix_rank(spin_part(b, none).reshape(len(b), -1), tol=1e-8)
    print(f"   of the {len(b)}: the space spins make nothing in {f(True)}, one in {f(False)}")
    if letter:
        one = a
        say("five terms, one with the space spin left alone; two of the others join a label with its like", len(a) == 1 and len(b) == 5 and f(True) == 1 and like(b)[0] == 1 and like(b)[1] == 1)
    else:
        say("the own weights too: two each by itself, and with both together one that joins 1/2 with 3/2", like(a) == (1, 1, 0) and like(b)[2] >= 1)

# what being carried along makes of the one term: products of S_i and of the label's turns on either leg, all indices free
turn = DIR if CONTROL else L
worst = 0
for _ in range(400):
    A, B = np.eye(n, dtype=complex), np.eye(n, dtype=complex)
    for _ in range(rng.integers(1, 7)):
        g = np.einsum("i,iab->ab", rng.normal(size=3), S if rng.random() < .4 else turn)
        if rng.random() < .5:
            A = A @ g
        else:
            B = B @ g
    T = np.einsum("ia,tijk,jb->tabk", A, one, B, optimize=True)
    size = np.abs(T).max()
    if size > 1e-9:
        for q in (P1, P3):
            worst = max(worst, np.abs(np.einsum("ai,tijk,jb->tabk", q.T, T, q, optimize=True)).max()/size)
print("   the largest entry of a label with its like, after up to six turns:", "%.0e" % worst)
say("whatever carries own spin and direction along together makes no label with its like out of the one term", worst < 1e-10)
r = P1-P3
say("the charge of the label is kept by every such turn", all(np.abs(r @ g-g @ r).max() < 1e-12 for g in [*S, *turn]))
sys.exit(0 if ok else 1)
