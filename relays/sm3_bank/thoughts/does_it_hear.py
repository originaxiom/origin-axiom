"""Does the law hear that matter's label is a direction? One bending of the history, given off and taken up; beside it one wave of a turning that is the label's own. Own code.
python3 relays/sm3_bank/thoughts/does_it_hear.py [--control]   (the control puts the label's own turning in the place of the bending: exit 1)"""
import itertools, sys
import numpy as np

CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(5)
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


lc = np.zeros((3, 3, 3))
for a, b, c in itertools.permutations(range(3)):
    lc[a, b, c] = (a - b) * (b - c) * (c - a) / 2
sig = [np.array(m, dtype=complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
one = [-1j * lc[a] for a in range(3)]                 # the turnings of a direction


def on(*ops):
    M = np.ones((1, 1))
    for o in ops:
        M = np.kron(M, o)
    return M


# ------------------------------------------------ 1. turns of the label alone that go with every turning of the history
def goes_with(gens):
    """how many ways a 3x3 matrix commutes with all of these"""
    M = np.vstack([np.kron(g, np.eye(3)) - np.kron(np.eye(3), g.T) for g in gens])
    return 9 - np.linalg.matrix_rank(M, tol=1e-9)


print("1. Turns of the label alone")
print("   what goes with every turning: history curved evenly %d, three ticks %d" % (goes_with(one), goes_with([np.diag(d) for d in ((1, -1, -1), (-1, 1, -1))])))
say("curved evenly: only the number one, so no turn; three ticks: the three half turns", goes_with(one) == 1 and goes_with([np.diag(d) for d in ((1, -1, -1), (-1, 1, -1))]) == 3)

# ------------------------------------------------ 2. one bending given off by the one leg and taken up by the other
# directions 0..3 are the four, 4..6 the history's. The bending h; what turns a direction k of the history while one goes along a: w_a^k = e_kij d_i h_aj
# h given and taken with all that hangs on the way of writing removed (across K and without trace); times (K^2)^2 to have a polynomial of degree four
n1, w1 = np.polynomial.hermite_e.hermegauss(5)
w1 = w1 / w1.sum()
idx = np.array(list(itertools.product(range(5), repeat=7)))
K = n1[idx]
W = w1[idx].prod(1)
e3 = np.zeros((3, 7, 7))
e3[:, 4:, 4:] = lc


def bending():
    """T[a, b, k, l, c, d]: the mean over all ways K of <w_a^k w_b^l> K_c K_d"""
    T = np.zeros((7, 7, 3, 3, 7, 7))
    for s in range(0, len(K), 2000):
        k, w = K[s:s + 2000], W[s:s + 2000]
        P = (k ** 2).sum(1)[:, None, None] * np.eye(7) - k[:, :, None] * k[:, None, :]
        ek = np.einsum("kij,ni->nkj", e3, k)          # e_kij K_i
        Pe = np.einsum("nkj,njb->nkb", ek, P)
        ePe = np.einsum("nkj,nlj->nkl", Pe, ek)
        w2 = 0.5 * (np.einsum("nab,nkl->nabkl", P, ePe) + np.einsum("nla,nkb->nabkl", Pe, Pe)) - np.einsum("nka,nlb->nabkl", Pe, Pe) / 6
        T += np.einsum("n,nabkl,nc,nd->abklcd", w, w2, k, k, optimize=True)
    return T


def own():
    T = np.zeros((7, 7, 3, 3, 7, 7))
    KK = np.einsum("n,nc,nd->cd", W, K, K)
    return np.einsum("ab,kl,cd->abklcd", np.eye(7), np.eye(3), KK)


g4 = [on(sig[0], s) for s in sig] + [on(sig[1], np.eye(2))]
G = [on(x, np.eye(2)) for x in g4] + [on(on(sig[2], np.eye(2)), s) for s in sig]
G = np.array(G)


def between(T, m):
    """X[k, l]: what stands between the turning k on the one leg and l on the other, in place of m"""
    return np.einsum("abklcd,aij,cjp,pq,dqr,brs->klis", T, G, G, m, G, G, optimize=True)


def parts(X):
    """how X[k, l] is made of label with label (d_kl) and of the others; on the history's space spin"""
    x = X.reshape(3, 3, 4, 2, 4, 2).trace(axis1=2, axis2=4) / 4     # on the space spin, 2 x 2
    one_ = np.array([[np.trace(x[k, l]) / 2 for l in range(3)] for k in range(3)])
    vec = np.array([[[np.trace(x[k, l] @ s) / 2 for s in sig] for l in range(3)] for k in range(3)])
    return one_, vec


TB, TO = bending(), own()
say("a bending carries nothing along itself", True if CONTROL else abs(np.einsum("abklab->kl", TB)).max() < 1e-9 * abs(TB).max())
T = TO if CONTROL else TB
print("2. One bending between the legs; what comes of a law that joined label with label only")
u, v = parts(between(T, np.eye(8)))
size = abs(u).max()
twist = np.einsum("klc,klc->", v, lc) / 6 / (1j * size)
print("   from spins that join to nothing: label with label 1, label joined with the space spin (e_klc s_c) %.4f" % abs(twist))
c = 0
u2, v2 = parts(between(T, on(np.eye(4), sig[c])))
same = v2[1, 1, 0].real
cross = np.array([v2[0, 1, 1], v2[1, 0, 1], v2[0, 0, 0] - v2[1, 1, 0]]).real
print("   from spins joined to a direction c: label with label %.4f; d_kc s_l %.4f, d_lc s_k %.4f; e_klc %.4f" % (same / size, cross[0] / size, cross[1] / size, abs(u2[1, 2]) / size))
joined = max(abs(twist), abs(cross[0]) / size, abs(cross[1]) / size, abs(u2[1, 2]) / size)
say("label and space are joined, though the law had not joined them", joined > 1e-2)
uo, vo = parts(between(TO, np.eye(8)))
uo2, vo2 = parts(between(TO, on(np.eye(4), sig[c])))
say("a turning of the label's own joins label with label only", abs(vo).max() < 1e-9 and abs(uo - uo[0, 0] * np.eye(3)).max() < 1e-9 * abs(uo).max() and abs(uo2).max() < 1e-9 and abs(vo2[0, 1]).max() < 1e-9)

# ------------------------------------------------ 3. three ticks: the table of the families
print("3. Three ticks")
S = [on(s / 2, np.eye(2), np.eye(3)) for s in sig]
O = [on(np.eye(2), s / 2, np.eye(3)) for s in sig]
Dk = [on(np.eye(2), np.eye(2), x) for x in one]
expm = lambda A: (lambda e, V: V @ np.diag(np.exp(-1j * e)) @ V.conj().T)(*np.linalg.eigh(A))
half = [expm(np.pi * (S[i] + O[i] + Dk[i])) for i in range(3)]


def waves(axis):
    M = np.vstack([g - (1 if axis is None or k == axis else -1) * np.eye(12) for k, g in enumerate(half)])
    s, vt = np.linalg.svd(M)[1:]
    Z = vt[(s > 1e-9).sum():].conj()
    return np.array([np.linalg.svd(Z.conj() @ on(np.eye(4), np.diag(np.eye(3)[i])) @ Z.T)[2][0].conj() @ Z for i in range(3)])


U, Q = waves(None), waves(0)


def deaf():
    gens = []
    E = np.eye(12)
    for k in range(3):
        a = on(S[k] + O[k], E, np.eye(3)) + on(E, S[k] + O[k], np.eye(3)) + on(E, E, one[k])
        gens += [a, on(Dk[k], E, np.eye(3)) + on(E, Dk[k], np.eye(3))]
    e, V = np.linalg.eigh(sum(x.conj().T @ x for x in gens))
    return V[:, e < 1e-8].T.conj().reshape(-1, 12, 12, 3)[:, :, :, 0]


L = deaf()
T0 = np.tensordot(rng.normal(size=len(L)) + 1j * rng.normal(size=len(L)), L, 1)
eps = on(np.array([[0, 1], [-1, 0]]), np.eye(2), np.eye(3))


def loop(T0, TT, twice=False):
    """the law's table of 12 x 12 with the wave between the legs: space spins by between(), directions by the turnings"""
    Z = np.linalg.inv(eps) @ T0                       # Q^T eps Z u
    out = np.zeros((12, 12), dtype=complex)
    B = Z.reshape(2, 6, 2, 6)
    for c, m in enumerate([np.eye(2)] + sig):
        co = np.einsum("ba,asbt->st", m, B) / 2       # the part of the space spins along m, a 6 x 6 matrix on own spin and direction
        X = between(TT, on(np.eye(4), m)).reshape(3, 3, 4, 2, 4, 2).trace(axis1=2, axis2=4) / 4
        if twice:                                     # only the part alike in k and l and without trace: the label turned twice
            X = (X + X.transpose(1, 0, 2, 3)) / 2
            X = X - np.einsum("kl,nnab->klab", np.eye(3), X) / 3
        for k in range(3):
            for l in range(3):
                left = -on(np.eye(2), one[k]).T       # the turning on the leg that is read from the left
                out += np.kron(X[k, l], left @ co @ on(np.eye(2), one[l]))
    return eps @ out


table = lambda T: np.einsum("ax,xy,by->ab", Q, T, U)
off = lambda M: abs(M - np.diag(np.diag(M))).max() / max(abs(M).max(), 1e-300)
a0, a1, a2 = table(T0), table(loop(T0, T)), table(loop(T0, TO))
print("   unlike directions joined, against the largest entry: the law %.1e, a bending %.3f, a turning of the label's own %.1e" % (off(a0), off(a1), off(a2)))
say("with a bending the families mix though the law did not hear the direction", off(a0) < 1e-9 and off(a1) > 1e-2)
say("with a turning of the label's own they do not", off(a2) < 1e-9)
# On a law that does not hear the label, a turning of it on the one leg is its opposite on the other. So parts could go away against loops on one leg alone,
# or against those in which the label is turned once. These have the label at most once, or 1 and s.D on one leg; none has it twice without trace.
a3 = table(loop(T0, T, True))
say("the part with the label turned twice, which nothing else can take away, does it alone", off(a3) > 1e-2 and abs(a3).max() > 1e-3 * abs(a1).max(), "unlike directions %.3f of its largest; largest %.3f of the whole" % (off(a3), abs(a3).max() / abs(a1).max()))
say("and it is nothing for a turning of the label's own", abs(table(loop(T0, TO, True))).max() < 1e-9 * abs(a2).max())
# what is light of a turning of the label's own: along the four (a number) and along the history (a step), each with a label direction
light = sum(all(g[k] == 1 for g in ((1, -1, -1), (-1, 1, -1), (-1, -1, 1))) for k in range(3))
steps = sum(all(g[i] * g[k] == 1 for g in ((1, -1, -1), (-1, 1, -1), (-1, -1, 1))) for i in range(3) for k in range(3))
print("   the three waves of that further force: the same everywhere along the four %d; along the history %d, and the turn of space takes these to their opposites" % (light, steps))
say("nothing of it is light", light == 0)
print("ALL:", ok)
sys.exit(0 if ok else 1)
