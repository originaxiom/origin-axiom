"""M93: a letter that does not count, and what is left of the numbers of the law (EXPECT_M93).
python3 no_count.py [--control]        the control lets the letter count: f(2) and f(4) unlike"""
import sys
from itertools import product
import numpy as np

CONTROL = "--control" in sys.argv[1:]
ok = True
rng = np.random.default_rng(93)


def say(t, good):
    global ok
    ok &= bool(good)
    print(("holds   " if good else "FAILS   ")+t)


# ------------------------------------------------ five letters, all products (32), in whole numbers
def letters():
    b = []
    for i in range(5):
        m = np.zeros((32, 32), int)
        for s in range(32):
            if s >> i & 1:
                m[s ^ (1 << i), s] = (-1)**bin(s & ((1 << i)-1)).count("1")
        b.append(m)
    return b


b = letters()
N = np.diag([bin(s).count("1") for s in range(32)])
even = [s for s in range(32) if bin(s).count("1") % 2 == 0]
# the pairing: a product with what it lacks to be whole, so that every rotation of the ten half-letters leaves it (up to sign)
gam = [x+x.T for x in b]+[1j*(x-x.T) for x in b]
A = [g for g in gam if np.allclose(g.T, -g)]            # the five that change sign when turned over
C = np.linalg.multi_dot(A)
C = (C/C[np.nonzero(C)][0]).real.round().astype(int)
for g in gam:
    assert np.allclose(C @ g @ np.linalg.inv(C), g.T) or np.allclose(C @ g @ np.linalg.inv(C), -g.T)


def table(op):
    return (C @ op)[np.ix_(even, even)]


n_ = np.array([bin(s).count("1") for s in even])
f = lambda x: np.diag([{0: 1, 1: 1, 2: 1, 3: 1 if not CONTROL else 3, 4: 1, 5: 1}[bin(s).count("1")]*x for s in range(32)])
print("1. a letter taken away, joined to matter twice")
alike = all((table(f(1) @ x) == table(f(1) @ x).T).all() for x in b) and all((table(x.T @ f(1)) == table(x.T @ f(1)).T).all() for x in b)
say("without a count it is alike under a change of places, for every letter, added or taken away", alike)
g_ = {}
for x in b[:1]:
    t = table(x)
    g_ = {(int(n_[i]), int(n_[j])) for i, j in zip(*np.nonzero(t))}
    t2 = {(int(n_[i]), int(n_[j])) for i, j in zip(*np.nonzero(table(x.T)))}
print("   taken away it joins products of", sorted(g_), "letters; added", sorted(t2))
w = table(b[0] @ N)
print("   with the count as a factor:", "neither alike nor unlike; the unlike part joins", sorted({(int(n_[i]), int(n_[j])) for i, j in zip(*np.nonzero(w-w.T))}))
# only ten <-> five-bar matters
anti = lambda F1: np.abs((lambda t: t-t.T)(table(np.diag([F1[bin(s).count("1")] for s in range(32)]) @ b[0]))).max()
say("only the factor after going from the ten and after going from the five-bar has to be the same: other factors are free",
    anti([9, 5, 4, 5, 7, 2]) == 0 and anti([1, 5, 1, 6, 1, 1]) > 0)
cas = sum(b[i].T @ b[j] @ b[j].T @ b[i] for i, j in product(range(5), repeat=2))-(N @ N)/5
val = [sorted({round(float(cas[s, s]), 6) for s in range(32) if N[s, s] == k}) for k in range(6)]
print("2. the force's own square on a product of 0 .. 5 letters:", val, " beside N(5 - N):", [6*k*(5-k)/5 for k in range(6)])
say("the force knows the count: its square is 6/5 N (5 - N)", all(len(v) == 1 and abs(v[0]-6*k*(5-k)/5) < 1e-9 for k, v in enumerate(val)))
fb = [np.diag([[1, 2, 1, 1, 1, 1][bin(s).count("1")] for s in range(32)]) @ x for x in b]
say("a letter with a factor that counts does not anticommute with its own undoing to one any more",
    all((x @ x.T+x.T @ x == np.eye(32)).all() for x in b) and not any((x @ x.T+x.T @ x == np.eye(32)).all() for x in fb))


# ------------------------------------------------ the label: 1/2 and 3/2 with a direction
def spin(j):
    d = int(2*j+1)
    m = j-np.arange(d)
    up = np.diag(np.sqrt(j*(j+1)-m[1:]*(m[1:]+1)), 1)
    return np.array([(up+up.T)/2, (up-up.T)/2j, np.diag(m)])


L = np.zeros((3, 6, 6), complex)
L[:, :2, :2], L[:, 2:, 2:] = spin(.5), spin(1.5)
V = np.array([[[-1j*np.linalg.det(np.eye(3)[[k, i, j]]) for j in range(3)] for i in range(3)] for k in range(3)])
rows = []
for k in range(3):                                      # M_ab^i with L^T M + M L + M V = 0
    rows.append(np.kron(np.kron(L[k].T, np.eye(6)), np.eye(3))+np.kron(np.kron(np.eye(6), L[k].T), np.eye(3))+np.kron(np.eye(36), V[k].T))
u, s, vt = np.linalg.svd(np.vstack(rows))
inv = vt[(s > 1e-9).sum():].conj().reshape(-1, 6, 6, 3)


def split(sign):
    P = (inv+sign*inv.transpose(0, 2, 1, 3)).reshape(len(inv), -1)
    q, z, _ = np.linalg.svd(P.T, full_matrices=False)
    M = q[:, z > 1e-9].T.reshape(-1, 6, 6, 3)
    parts = {"1/2 1/2": M[:, :2, :2], "3/2 3/2": M[:, 2:, 2:], "1/2 3/2": M[:, :2, 2:]}
    return len(M), [k for k, v in parts.items() if np.abs(v).max() > 1e-9]


print("4. the label's numbers:", len(inv), "in all; unlike under a change of places", split(-1), "; alike", split(1))
say("unlike: one, and it joins 1/2 with 3/2; alike: three, 1/2 with itself and 3/2 with itself among them", split(-1) == (1, ["1/2 3/2"]) and split(1)[0] == 3 and len(split(1)[1]) == 3)

# with two differences: psi1 eps (d psi2) . dH - (d psi1) eps psi2 . dH for plane waves p1, p2 and the letter - p1 - p2
flip = []
for _ in range(200):
    p1, p2 = rng.normal(size=(2, 3))
    a = lambda p, q: (q-p) @ (-(p+q))
    flip.append(abs(a(p1, p2)+a(p2, p1))/abs(a(p1, p2)))
say("with two differences there is a term that turns its sign when the two places change, so that the label may be alike: (1/2,1/2) and (3/2,3/2) are back without any count", max(flip) < 1e-12)

# ------------------------------------------------ tables: rows the step and two bendings, columns the size and two bendings
print("   sizes: row r = 1 at once, corner c by going round, block e")
for X, e in ((1e-2, 0), (1e-2, 1e-4), (1e-2, 1e-6)):
    z = []
    for _ in range(4000):
        M = np.zeros((3, 3), complex)
        c = lambda n: (rng.normal(size=n)+1j*rng.normal(size=n))/np.sqrt(2)
        M[0, 1:], M[1:, 0], M[1:, 1:] = c(2), X*c(2), e*c((2, 2))
        z.append(np.linalg.svd(M, compute_uv=False))
    print(f"   corner {X:g}, block {e:g}: the three kinds, in the middle", *(f"{v:.1e}" for v in np.median(z, 0)))
if CONTROL:
    print("control: the letter counts")

# ------------------------------------------------ if the three are signs: which kinds meet when the letter carries the sign t beside its own
print("5. the three as signs 01, 10, 11; the letters of the doublet carry 11")
for t in ((0, 0), (0, 1), (1, 0), (1, 1)):
    meet = [(s, tuple((x+y) % 2 for x, y in zip(s, t))) for s in ((0, 1), (1, 0), (1, 1))]
    meet = [(s, r) for s, r in meet if any(r)]
    stands = "stands still" if t == (1, 1) else "is a step"
    print(f"   the letter carries {t[0]}{t[1]} and {stands}: ten with five-bar", ["%d%d-%d%d" % (*s, *r) for s, r in meet], "" if t != (0, 0) else " (each with itself: nothing, if the label has to be unlike)")
sys.exit(0 if ok else 1)
