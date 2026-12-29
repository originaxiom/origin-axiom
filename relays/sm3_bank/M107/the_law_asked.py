"""M107: the law with a little count, attacked (EXPECT_M107).  Own code; own tables; no measured number.
python3 the_law_asked.py [--control]     (the control lets what gives mass join labels at will: exit 1)"""
import itertools, sys
from math import pi
import numpy as np
CONTROL = "--control" in sys.argv
rng = np.random.default_rng(107)
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""), flush=True)


# ------------------------------------------------ 1. which breakings can make a block entry (R = -2, no leptons counted)
print("1. ways to the empty place, by counting")
B = {"own weight 1/2": (2, 2), "own weight 3/2": (-2, 2), "the force's sheets": (-4, 0)}
own = {"the law's two fives, 1/2 with 3/2": (0, 2)}


def reach(gens, goal=(-2, 0), top=6):
    """fewest breakings (each may be undone as well) that add up to the goal"""
    names = list(gens)
    best = None
    for k in itertools.product(range(-top, top + 1), repeat=len(names)):
        s = sum(abs(x) for x in k)
        if s <= top and tuple(sum(x * gens[n][i] for x, n in zip(k, names)) for i in (0, 1)) == goal and (best is None or s < best[0]):
            best = (s, {n: x for n, x in zip(names, k) if x})
    return best


print("   with own weights and sheets:", reach(B), "; with the law's own term as well:", reach({**B, **own}))
say("closed without the law's own term, open with it", reach(B) is None and reach({**B, **own}) is not None)

# ------------------------------------------------ 2. is y(1/2,3/2) = - y(3/2,1/2) kept when what gives mass goes round?
print("2. what gives mass, going round: the weight that a product of k letters gets")
b = []
for i in range(5):
    m = np.zeros((32, 32))
    for s in range(32):
        if s >> i & 1: m[s ^ (1 << i), s] = (-1) ** bin(s & ((1 << i) - 1)).count("1")
    b.append(m)
count = np.array([bin(s).count("1") for s in range(32)])
a2, d2 = 0.7, 0.2                                           # strengths squared: of the letter added (u-kinds, neutral), of the letter taken (d- and e-kinds)
W = np.diag(sum(a2 * x @ x.T + d2 * x.T @ x for x in b))      # a letter can be added in 5 - k ways, taken in k
by = {k: sorted({round(float(w), 9) for w, c in zip(W, count) if c == k}) for k in range(6)}
form = {k: a2 * (5 - k) + d2 * k for k in range(6)}
print("   by k:", by, "; (5 - k) A + k D:", {k: round(v, 9) for k, v in form.items()})
say("it is (5 - k) A + k D", all(len(v) == 1 and abs(v[0] - form[k]) < 1e-9 for k, v in by.items()))


def spin(j):
    n = int(2 * j + 1); m = j - np.arange(n)
    up = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1)
    return np.array([(up + up.T) / 2, (up - up.T) / 2j, np.diag(m)])


S, T3 = spin(.5), spin(1.5)
V = np.array([[[-1j * np.linalg.det(np.eye(3)[[k, i, j]]) for j in range(3)] for i in range(3)] for k in range(3)])
rows = [np.kron(np.kron(S[k].T, np.eye(4)), np.eye(3)) + np.kron(np.kron(np.eye(2), T3[k].T), np.eye(3)) + np.kron(np.eye(8), V[k].T) for k in range(3)]
u, s, vt = np.linalg.svd(np.vstack(rows))
C = vt[-1].conj().reshape(2, 4, 3)                          # the one way to join 1/2, 3/2 and a direction
hs, ht = np.einsum("abi,cbi->ac", C, C.conj()), np.einsum("abi,aci->bc", C, C.conj())
say("one way to join them; a label 1/2 gets twice what a 3/2 gets", s[-1] < 1e-12 < s[-2] and np.allclose(hs, hs[0, 0] * np.eye(2)) and np.allclose(ht, hs[0, 0] / 2 * np.eye(4)))
k1 = np.einsum("abi,cbj,cdi->adj", C, C.conj(), C)
kap = (k1 * C.conj()).sum() / (abs(C) ** 2).sum()
say("what joins the two legs does the same to both orders", np.allclose(k1, kap * C) and np.allclose(np.einsum("abi,cbj,cdi->adj", C, C.conj(), C).transpose(1, 0, 2), np.einsum("bai,bcj,dci->adj", C, C.conj(), C).transpose(0, 1, 2)))
# ten: k = 2 (3 A + 2 D), five-bar: k = 4 (A + 4 D).  log |y13/y31| = - half of (ten 1/2 + five 3/2 - ten 3/2 - five 1/2)
Z = lambda k, half: ((5 - k) * a2 + k * d2) * (1.0 if half else 0.5)
drift = -0.5 * (Z(2, True) + Z(4, False) - Z(2, False) - Z(4, True))
print("   the logarithm of |y(1/2,3/2)| over |y(3/2,1/2)|, in units of one round: %.4f; - (A - D)/2 = %.4f" % (drift, -(a2 - d2) / 2))
say("the two numbers come apart by half of A less D", abs(drift + (a2 - d2) / 2) < 1e-12)
c4, c7 = 1 / (16 * pi ** 2), lambda L: (2 / 7) / (120 * pi ** 4) * L ** 3 / 3
print("   one round, in four dimensions for each e in the size: %.5f; in seven, all down to the shortest length a, for volume 5 (the size of the curving one):" % c4,
      ", ".join("a = %.2f: %.4f" % (a, 5 * c7(1 / a)) for a in (0.3, 0.2, 0.1, 0.05)))

# ------------------------------------------------ 3. how the families turn in that law, on a history that is its own reverse and on others
print("3. the turning of u- against d-families; rows: the step and two bendings, columns: the size and two bendings; 4,000 draws")
z = lambda *n: (rng.normal(size=n) + 1j * rng.normal(size=n)) / 2 ** .5


def tables(own_reverse, eps, X, point=0.0):
    """U and D with common waves: overlaps g (size with step, with 1/2 1/2), a (step with bendings), block; corners by the force"""
    aw, blk = z(2), z(2, 2)
    out = []
    for heavy, e in ((1.0, eps[0]), (0.03, eps[1])):
        M = np.zeros((3, 3), complex)
        M[0, 0] = e * z(1)[0]
        M[0, 1:] = aw
        M[1:, 0] = X * z(2)
        M[1:, 1:] = e * z(1)[0] * blk
        if CONTROL: M[1:, 1:] = 0.3 * z(1)[0] * blk; M[0, 0] = z(1)[0]
        if own_reverse:                                     # like with like: the second bending keeps to itself (in a row it is the other one that joins the step)
            M[0, 2] = M[2, 0] = M[1, 2] = M[2, 1] = 0
        if point:
            r = point * z(3, 3); r[0, 1:] = r[1:, 0] = 0      # a term at the points: keeps the label's kind, does not keep to the reversal
            M = (np.eye(3) + r) @ M
        out.append(heavy * M)
    return out


def turn(U, D):
    a, su = np.linalg.svd(U)[:2]; c, sd = np.linalg.svd(D)[:2]
    return np.abs(a.conj().T @ c), su, sd


res = {}
for name, own_, e, pt in (("own reverse, no count", True, (0, 0), 0), ("own reverse, a little count", True, (1e-3, 1e-3), 0), ("the same, ten times the count", True, (1e-2, 1e-2), 0),
                          ("the same as the second, with a term at the points of 0.01", True, (1e-3, 1e-3), 0.01), ("not its own reverse, a little count", False, (1e-3, 1e-3), 0)):
    A, F = [], []
    for _ in range(4000):
        U, D = tables(own_, e, 0.03, pt)
        v, su, sd = turn(U, D)
        off = v.copy()
        # which family goes with which is read off, not taken by weight
        best = max(itertools.permutations(range(3)), key=lambda p: sum(v[i, p[i]] for i in range(3)))
        w = v[:, best]
        A.append([w[0, 1], w[0, 2], w[1, 2]]); F.append(sd[2] / sd[0])
    A = np.array(A); res[name] = A
    print("   %-60s heavy with middle %.1e (nine in ten under %.1e), heavy with light %.1e (%.1e), middle with light %.1e (%.1e); lightest over heaviest d %.1e"
          % (name, np.median(A[:, 0]), np.quantile(A[:, 0], .9), np.median(A[:, 1]), np.quantile(A[:, 1], .9), np.median(A[:, 2]), np.quantile(A[:, 2], .9), np.median(F)))
say("own reverse: nothing turns without the count", res["own reverse, no count"].max() < 1e-9)
say("with a little count the heavy one turns by about that little, the lone one not at all", np.quantile(res["own reverse, a little count"][:, 0], .9) < 2e-2 and np.quantile(res["own reverse, a little count"][:, 2], .9) < 1e-9)
say("elsewhere the middle and the light one turn by a number of the history, that may be large", np.median(res["not its own reverse, a little count"][:, 2]) > 0.1)
print("ALL:", ok)
sys.exit(0 if ok else 1)
