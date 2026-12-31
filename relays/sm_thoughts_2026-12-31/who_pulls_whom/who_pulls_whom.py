"""WHO_PULLS_WHOM: of all pairs of light halves of one family of one hand, which does the force of five letters draw together most, if its kept part pulls with 1 and its parted part with b (0 <= b <= 1)?
One exchange, the usual sum of Casimirs, from the matrices themselves. No strength, no size, no measured number.   python3 who_pulls_whom.py      --control: the parted part pulls with the wrong sign"""
import itertools, sys
import numpy as np
BAD = "--control" in sys.argv
def letters(blocks):
    """the 24 moves of five letters, as (matrix, kept or not) for a parting into blocks"""
    n = 5; where = [k for k, b in enumerate(blocks) for _ in range(b)]; out = []
    for i, j in itertools.combinations(range(n), 2):
        for M in (np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]])):
            T = np.zeros((n, n), complex); T[np.ix_([i, j], [i, j])] = M / 2; out.append((T, where[i] == where[j]))
    for k in range(1, n): out.append((np.diag([1.] * k + [-k] + [0.] * (n - k - 1)).astype(complex) / np.sqrt(2 * k * (k + 1)), True))
    return out
PAIRS = list(itertools.combinations(range(5), 2))
def family(T):
    """what a move does to ten + five-bar + one"""
    R = np.zeros((16, 16), complex)
    for c, (i, j) in enumerate(PAIRS):
        for k in range(5):
            for (a, b), z in (((k, j), T[k, i]), ((i, k), T[k, j])):
                if a != b: s = 1 if a < b else -1; R[PAIRS.index((min(a, b), max(a, b))), c] += s * z
    R[10:15, 10:15] = -T.T; return R
def study(blocks, steps):
    G = [(family(T), kept) for T, kept in letters(blocks)]; one = np.eye(16); pull = lambda want: -2 * sum(np.kron(R, R) for R, kept in G if kept == want).real if any(k == want for _, k in G) else np.zeros((256, 256))
    K, P = pull(True), pull(False) * (-1 if BAD else 1); swap = np.zeros((256, 256)); swap[[16 * j + i for i in range(16) for j in range(16)], [16 * i + j for i in range(16) for j in range(16)]] = 1
    # charges of a pair: how many letters of each block it carries (a ten carries two, a five-bar takes one away), and how it stands to the kept force as a whole
    cut = np.cumsum([0] + list(blocks)); num = [family(np.diag([1. if cut[k] <= i < cut[k + 1] else 0. for i in range(5)]).astype(complex)).real for k in range(len(blocks))]; num = [np.kron(x, one) + np.kron(one, x) for x in num]
    two = [np.kron(R, one) + np.kron(one, R) for R, kept in G if kept]; C = sum(X @ X for X in two).real; out = []
    for b in steps:
        w, v = np.linalg.eigh(K + b * P); top = {}
        for x in np.unique(np.round(w, 9))[::-1]:
            U = v[:, np.abs(w - x) < 1e-7]
            for sgn in (1, -1):                                                              # like a sum of two families, or like their difference
                u, d, _ = np.linalg.svd((U + sgn * swap @ U) / 2, full_matrices=False); W = u[:, d > .5]
                if not W.shape[1]: continue
                Z = sum(np.sqrt(p) * W.T @ N @ W for p, N in zip((2, 3, 5, 7, 11), num)) + W.T @ C @ W / np.sqrt(13); z, q = np.linalg.eigh(Z)      # part it by what it carries and by how the kept force takes it
                for y in np.unique(np.round(z, 7)):
                    Y = W @ q[:, np.abs(z - y) < 1e-6]; key = (tuple(int(round(np.trace(Y.T @ N @ Y) / Y.shape[1])) for N in num), sgn, Y.shape[1], round(float(np.trace(Y.T @ C @ Y) / Y.shape[1]), 6)); top.setdefault((round(float(x), 9), key), 0)
        out.append((b, sorted(top, key=lambda t: -t[0])))
    return out
if __name__ != "__main__": sys.modules[__name__].__dict__.setdefault("quiet", True)
else:
    good = True; steps = [0, .1, .25, .5, .75, .9, 1]
    print("three letters and two. A pair is named by the letters that it carries (of the three, of the two); + is like a sum of two families, - like their difference")
    for b, L in study((3, 2), steps):
        get = lambda want: max((x for x, k in L if want(k)), default=float("nan"))
        D, T, M = get(lambda k: k[0] == (3, 1) and k[1] == 1 and k[2] == 2), get(lambda k: k[0] == (2, 2) and k[1] == 1 and k[2] == 3), get(lambda k: k[0] == (3, 1) and k[1] == -1 and k[2] == 2)
        x, k = max(((x, k) for x, k in L if (k[0], k[1], k[2]) not in (((3, 1), 1, 2), ((3, 1), -1, 2), ((2, 2), 1, 3))), key=lambda t: t[0]); hD, hT = 14 / 5 + 2 * b, 9 / 5 + np.sqrt(1 + 8 * b * b); first = max(y for y, _ in L)
        ok = abs(D - hD) < 1e-7 and abs(T - hT) < 1e-7 and abs(M - (14 / 5 - 2 * b)) < 1e-7 and abs(first - D) < 1e-9 and x < D - 1e-3 and ((T < D - 1e-9 and M < D - 1e-9) if 0 < b < 1 else True); good &= ok
        tied = [n for n, y in (("its coloured partner", T), ("the same doublet as a difference of two families", M)) if abs(y - D) < 1e-9]
        print("  b = %-4s doublet of Q with u %.6f (by hand %.6f) | its coloured partner %.6f (by hand %.6f) | the next of another kind %.6f, carries %s%s | tightest: %s" % (b, D, hD, T, hT, x, k[0], "+-"[k[1] < 0], ("the doublet, " + ("alone" if not tied else "with " + " and ".join(tied))) if ok else "ANOTHER"))
    print("so of all pairs the doublet is the tightest, and for 0 < b < 1 alone:", "yes" if good else "NO")
    if not BAD:
        print("\nnot foretold: the other partings of five, at b = 1/2: the tightest pair, what it carries of each block, how many it is, and whether anything is as tight")
        for blocks in ((4, 1), (3, 1, 1), (2, 2, 1), (2, 1, 1, 1), (1, 1, 1, 1, 1)):
            (b, L), = study(blocks, [.5]); t = [k for x, k in L if x > L[0][0] - 1e-7]; print("  %-16s pull %.4f | %s | next %.4f" % ("+".join(map(str, blocks)), L[0][0], "; ".join("%s%s, %d" % (k[0], "+-"[k[1] < 0], k[2]) for k in t), next(x for x, k in L if x < L[0][0] - 1e-7)))
    def by_hand(rest, b):
        """rest: the blocks of the four letters that the pair has"""
        w = lambda i, j: 1. if rest[i] == rest[j] else b; x, y, z = w(0, 1) + w(2, 3), w(0, 2) + w(1, 3), w(0, 3) + w(1, 2); return 4 / 5 + np.linalg.eigvalsh(np.array([[0, x, y], [x, 0, z], [y, z, 0]]))[-1]
    if not BAD:
        far, least = 0., True
        for blocks in ((3, 2), (4, 1), (3, 1, 1), (2, 2, 1), (2, 1, 1, 1), (1, 1, 1, 1, 1)):
            name = [k for k, n in enumerate(blocks) for _ in range(n)]
            for b in (0., .3, .7, 1.):
                pulls = {name[i]: by_hand(name[:i] + name[i + 1:], b) for i in range(5)}; (_, L), = study(blocks, [b]); far = max(far, abs(max(pulls.values()) - max(x for x, _ in L))); least &= pulls[min(range(len(blocks)), key=lambda k: blocks[k])] >= max(pulls.values()) - 1e-12
        print("\nby hand, from three small numbers, for all six partings and four values of b: the same as the matrices to %.0e; the tightest pair always lacks a letter of the smallest part: %s" % (far, "yes" if least else "NO")); good &= far < 1e-9 and least
    sys.exit(0 if good else 1)
