"""M98: what of the masses on an evenly curved history stands if the law may join label with space (EXPECT_M98)?
python3 what_stands.py [--control]        the control lets the block of the bendings differ between d and e
Matter along the history: space spin 1/2 x label (1/2 + 3/2), twelve parts.  Everything is asked at one place, for any law with one
difference that only the turn of all together leaves alone; so the curving does not come in."""
import sys
import numpy as np

CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(98)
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
S = np.array([K(x, np.eye(2), np.eye(3)) for x in s])
LAB = np.array([K(np.eye(2), x, np.eye(3))+K(np.eye(2), np.eye(2), y) for x, y in zip(s, v)])
J = S+LAB
P1 = (15/4*np.eye(12)-sum(x @ x for x in LAB))/3


def null(A):
    w, V = np.linalg.eigh(A.conj().T @ A)
    return V[:, w < 1e-9]


def into(gens):
    """all maps from a thing with the turns gens into matter that go with the turn of all together"""
    d = gens.shape[1]
    N = null(np.vstack([np.kron(j, np.eye(d))-np.kron(np.eye(12), g.T) for j, g in zip(J, gens)]))
    return N.T.reshape(-1, 12, d)


vv = np.array([np.kron(x, np.eye(3))+np.kron(np.eye(3), x) for x in v])
u = null(sum(x @ x for x in vv)-6*np.eye(9))                # spin 2 in the pairs of directions
v2 = np.array([u.conj().T @ x @ u for x in vv])
size, step, bend = into(np.zeros((3, 1, 1))), into(v), into(v2)
say("matter has the spin 0 once, the spin 1 twice, the spin 2 once", (len(size), len(step), len(bend)) == (1, 2, 1))
share = lambda f: np.linalg.norm(P1 @ f)**2/np.linalg.norm(f)**2
print("   label 1/2 in the size %.2f, in the bending %.2f" % (share(size[0]), share(bend[0])))

mot = into(np.array([np.kron(j, np.eye(3))+np.kron(np.eye(12), x) for j, x in zip(J, v)]))
print("motions with one difference:", len(mot))
say("thirteen of them", len(mot) == 13)

# at a place: the step's differences are spin 2 alone, a bending's spin 3 alone (no trace, no curl), the size's none
q3 = np.array([np.kron(x, np.eye(3))+np.kron(np.eye(5), y) for x, y in zip(v2, v)])
top = null(sum(x @ x for x in q3)-12*np.eye(15))            # spin 3 in (spin 2) x (direction)
off, kinds, angle = 0, set(), []
for _ in range(400):
    c = rng.normal(size=13)+1j*rng.normal(size=13)
    D = np.tensordot(c, mot, 1).reshape(12, 12, 3)
    off = max(off, np.abs(np.einsum("abi,bj,jin->an", D, bend[0], top.reshape(5, 3, -1))).max())
    A = np.array([np.einsum("abi,bj,jin->an", D, f, u.reshape(3, 3, -1)).ravel() for f in step]).T
    N = null(A)
    kinds.add(N.shape[1])
    angle.append(share(np.tensordot(N[:, 0], step, 1)))
say("for 400 laws drawn at random a bending is light as it stands", off < 1e-10)
say("and just one of the two shapes of the step is", kinds == {1})
print("   label 1/2 in that step: a tenth of the laws below %.2f, the middle %.2f, nine tenths below %.2f" % tuple(np.quantile(angle, (.1, .5, .9))))
own = [x.reshape(12, 12, 3) for x in mot]
C = np.array([np.linalg.norm(np.einsum("ab,bci->aci", P1, x)-np.einsum("abi,bc->aci", x, P1)) for x in own])
B = np.array([(np.einsum("ab,bci->aci", P1, x)-np.einsum("abi,bc->aci", x, P1)).ravel() for x in own]).T
keep = null(B)
g = []
for _ in range(50):
    D = np.tensordot(keep @ (rng.normal(size=keep.shape[1])+0j), mot, 1).reshape(12, 12, 3)
    N = null(np.array([np.einsum("abi,bj,jin->an", D, f, u.reshape(3, 3, -1)).ravel() for f in step]).T)
    g.append(share(np.tensordot(N[:, 0], step, 1)))
print("   motions that keep the label's kind: %d; with these the step is a pure label 1/2: %.6f at the least" % (keep.shape[1], min(g)))
say("so to keep the kind is enough for the step to be pure, though label and space are joined", min(g) > 1-1e-9 and keep.shape[1] > 2)

# any law with matter twice and what gives mass once: which light waves does it join?
g_ = [np.kron(j, np.eye(3))+np.kron(np.eye(12), x) for j, x in zip(J, v)]
yu = null(np.vstack([np.kron(j.T, np.eye(36))+np.kron(np.eye(12), g.T) for j, g in zip(J, g_)])).T.reshape(-1, 12, 36)    # J on all three together makes nothing
print("terms with a ten, a five-bar and what gives mass, any law:", len(yu))
bad = [0., 0., 0.]
for _ in range(200):
    T = np.tensordot(rng.normal(size=len(yu)), yu, 1).reshape(12, 12, 3)
    e1, e2 = (u @ rng.normal(size=5)+0j for _ in range(2))
    E1, E2 = (bend[0] @ (u.conj().T @ e) for e in (e1, e2))
    h = rng.normal(size=3)+0j
    f = lambda x, y: np.einsum("abk,a,b,k", T, x, y, h)
    scale = np.linalg.norm(T)*np.linalg.norm(E1)*np.linalg.norm(E2)*np.linalg.norm(h)
    bad[0] = max(bad[0], abs(f(E1, E2)+f(E2, E1))/scale)
    bad[1] = max(bad[1], abs(f(size[0][:, 0], E1))/scale, abs(f(E1, size[0][:, 0]))/scale)
    bad[2] = max(bad[2], abs(f(E1, E2))/scale)
print("   two bendings with the step: ten and five-bar changed over adds to %.0e (one of them %.2f); size with a bending %.0e" % (bad[0], bad[2], bad[1]))
say("two bendings turn their sign when ten and five-bar change over, so the block is the same in d and e; the corner is empty", bad[0] < 1e-10 and bad[1] < 1e-10 and bad[2] > 1e-3)

# the long relation on tables of that form
worst = 0
cn = lambda *n: rng.normal(size=n)+1j*rng.normal(size=n)
for _ in range(3000):
    w, bl = cn(2), cn(2, 2)
    Md, Me = np.zeros((3, 3), complex), np.zeros((3, 3), complex)
    Md[0, 0], Me[0, 0] = cn(2)
    Md[0, 1:], Me[0, 1:] = cn(1)*w, cn(1)*w
    Md[1:, 1:], Me[1:, 1:] = bl, -bl
    if CONTROL:
        Me[1:, 1:] = cn(2, 2)
    m, U = np.linalg.eigh(Md @ Md.conj().T)
    l = np.linalg.eigvalsh(Me @ Me.conj().T)
    t = abs(U[0])**2
    k = np.roots(t[0]*np.poly(m[[1, 2]])+t[1]*np.poly(m[[0, 2]])+t[2]*np.poly(m[[0, 1]])).real
    r = [np.prod(x-l)/np.prod(x-m) for x in k]
    worst = max(worst, abs(r[0]-r[1])/(abs(r[0])+abs(r[1])))
print("   the long relation on 3000 tables, a step's row with any numbers in d and in e: off by %.0e at the worst" % worst)
say("the long relation holds without the line", worst < 1e-4)
sys.exit(0 if ok else 1)
