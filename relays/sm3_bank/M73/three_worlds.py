"""M73: four letters and two dimensions, five and four, six and six. Whole numbers and exact matrices, own code.
python3 relays/sm3_bank/M73/three_worlds.py [--control]   (the control forgets that values of the field anticommute: exit 1)"""
import itertools, sys
from math import comb
import numpy as np

CONTROL = "--control" in sys.argv[1:]
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


# ------------------------------------------------ 1. which sums over the charges vanish
def sums(N, p, half=False):
    """sum of (-1)^k q^p over all products of N letters (or of q^p over the even ones), for a few charges that add up to nothing"""
    rng, out = np.random.default_rng(N), []
    for _ in range(4):
        x = [int(v) for v in rng.integers(-9, 10, N - 1)]
        x.append(-sum(x))
        s = 0
        for k in range(N + 1):
            if half and k % 2:
                continue
            for c in itertools.combinations(x, k):
                s += (1 if half else (-1) ** k) * sum(c) ** p
        out.append(s)
    return all(v == 0 for v in out)


first = {N: next(p for p in range(0, 20) if not sums(N, p)) for N in range(3, 9)}
print("1. the first power of the charges that does not add up to nothing, all products, the odd ones counted against:", first)
say("it is the number of letters", all(N == p for N, p in first.items()))


def adds_up(N, D, half):
    top = D // 2 + 1
    powers = range(top, 0 if half else -1, -2)
    return all(sums(N, p, half) for p in powers)


# ------------------------------------------------ 2. when can the field be its own opposite: exact matrices
s0, s1, s2, s3 = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])


def steps(n):
    """n anticommuting matrices with square one, n odd"""
    m = (n - 1) // 2
    out = []
    for i in range(m):
        for s in (s1, s2):
            M = np.eye(1)
            for j in range(m):
                M = np.kron(M, s3 if j < i else s if j == i else s0)
            out.append(M)
    M = np.eye(1)
    for j in range(m):
        M = np.kron(M, s3)
    return out + [M]


def pairing(G):
    """C with C G C^-1 = e G^T for all steps, e = 1 or -1, and whether C is symmetric (1) or not (-1)"""
    for e in (1, -1):
        d = len(G[0])
        X = np.random.default_rng(1).normal(size=(d, d)) + 0j
        for g in G:                                       # project onto C g = e g^T C
            X = (X + e * g.T @ X @ np.linalg.inv(g)) / 2
        for g in G:
            X = (X + e * g.T @ X @ np.linalg.inv(g)) / 2
        if np.abs(X).max() > 1e-9:
            X = X / np.abs(X).max()
            return e, 1 if np.allclose(X, X.T) else -1 if np.allclose(X, -X.T) else 0
    return None


def allowed(N, D):
    """is there a law psi C (steps) psi on D + 3 directions with own spin 1/2 and all products of N letters, that the turn leaves alone? returns the turns: letters all taken, or none"""
    G = steps(D + 3)
    e, sym = pairing(G)
    # the kinetic term psi^T C G d psi: a difference changes sign when put on the other side, so for anticommuting values C G has to be symmetric
    CG = sym * e                                          # (C G)^T = G^T C^T = sym e C G
    need = 1 if not CONTROL else -1
    out = []
    for letters in (N, 0):                                # all taken, none taken
        # the pairing P of k letters with N - k: symmetric up to (-1)^(k (N - k)); for N odd any sign can be had
        signs = {1, -1} if N % 2 else {(-1) ** (N // 2)}
        if need * CG * -1 not in signs:                   # -1: the own spin's pairing
            continue
        # the turn: i G1 G2 G3 on the spins, the letters' sign (-1)^k; it goes through C with the sign that three steps give
        g = 1j * G[0] @ G[1] @ G[2]
        a = 1 if np.allclose(g @ G[4] @ np.linalg.inv(g), G[4]) else -1     # what the turn does to a step along the D directions
        # psi -> g psi: psi^T g^T C G4 g psi; g^T C = c C g
        X = None
        d = len(G[0])
        X = np.random.default_rng(1).normal(size=(d, d)) + 0j
        for _ in range(2):
            for h in G:
                X = (X + e * h.T @ X @ np.linalg.inv(h)) / 2
        c = 1 if np.allclose(g.T @ X, X @ g) else -1
        total = c * a * (1 if np.allclose(g @ g, np.eye(d)) else -1) * ((-1) ** N if letters else 1)
        if total == 1:
            out.append("all" if letters else "none")
    return out


table, one, ones = {}, {}, {}
for N in range(3, 9):
    good = []
    for D in range(2, 13, 2):
        t = allowed(N, D)
        if "all" in t and adds_up(N, D, False):
            good.append(D)
    table[N] = good
print("2. letters: numbers of further dimensions, matter all products and its own opposite:", table)
say("as B2116 has it: 4: 2, 5: 4, 6: 6, 7: 4 and 8, 8: 2 and 10", table == {3: [], 4: [2], 5: [4], 6: [6], 7: [4, 8], 8: [2, 10]})
say("the greatest is twice the letters less six, for every number of letters", all(v[-1] == 2 * N - 6 for N, v in table.items() if v))
half = {N: [D for D in range(4, 13, 4) if adds_up(N, D, True)] for N in range(3, 9)}
print("   the products of an even number of letters:", half)
say("there it is the greatest too, for an odd number of letters", all(half[N][-1] == 2 * N - 6 for N in (5, 7)))

# ------------------------------------------------ 3. letters and dimensions taken as one: D - 1 directions and one of time, the letters as 2N directions of time's kind
# a spinor of p + q directions with p of space's kind and q of time's can be real and of one hand just if p - q is divisible by eight (known)
rule = {N: [D for D in range(2, 13, 2) if (D - 1 - (2 * N + 1)) % 8 == 0 and D <= 2 * N - 6] for N in range(3, 10)}
print("3. if a real spinor of one hand is asked for in D - 1 and 2N + 1 directions:", rule)
say("the same three, and seven letters with eight dimensions besides", {N: v for N, v in rule.items() if len(v) == 1} == {4: [2], 5: [4], 6: [6], 7: [8]})
say("in all of them the two kinds of directions differ by eight", all((2 * N + 1) - (v[-1] - 1) == 8 for N, v in rule.items() if v))

# ------------------------------------------------ 4. partings by one sign: an even number of letters has a minus
for N in (4, 5, 6):
    heaps = sorted({tuple(sorted((k, N - k), reverse=True)) for k in range(0, N + 1, 2) if 0 < k < N})
    print("4. %d letters: partings by one sign %s" % (N, heaps))
cut = {N: len({tuple(sorted((k, N - k))) for k in range(0, N + 1, 2) if 0 < k < N}) for N in (4, 5, 6)}
say("four and six have one, five has two", cut == {4: 1, 5: 2, 6: 1})
# the products as charges: is the one hand the same as its opposite?
for N, D in ((4, 2), (5, 4), (6, 6)):
    left = [k for k in range(0, N + 1, 2)]
    print("   %d and %d: one hand %s; the opposites of these are products of %s letters; states %d and %d" % (N, D, "+".join(str(comb(N, k)) for k in left), [N - k for k in left], sum(comb(N, k) for k in left), sum(comb(N, k) for k in range(1, N + 1, 2))))
print("ALL:", ok)
sys.exit(0 if ok else 1)
