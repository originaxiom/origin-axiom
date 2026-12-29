"""B2128, the correction: without line 12, in which numbers of further dimensions D may five letters live?  The web seat found it (A186); main again with the sums of does_not_cancel.py and not by the web seat's program.
Matter is the products of an even number of N letters, once; the turn takes k of them over.      python3 two_dimensions.py"""
import itertools, random


def sums(N, k, p, x): return sum((-1)**len(set(s) & set(range(k))) * sum((1 if i in s else -1) * x[i] for i in range(N))**p for n in range(0, N + 1, 2) for s in itertools.combinations(range(N), n))


def passes(N, k, D, pts):
    """a hand is there, and the sums of the powers D/2 + 1 and every second one below it vanish, the nought-th, how many, among them"""
    return all(sums(N, k, p, x) == 0 for p in range(D // 2 + 1, -1, -2) for x in (pts if p else pts[:1]))


def rule(N, k, D): u = next(v for v in (k, N - k) if v % 2 == (D // 2 + 1) % 2); return u > D // 2 + 1


def first(D, most=5):
    """for each number of letters: the turns k for which something charged is left that has no partner to cancel with, and the sums vanish; the letters' own force"""
    from collections import Counter
    out = {}
    for N in range(1, most + 1):
        x = [[1, 2, 5, -7, 11][:N], [3, -4, 1, 6, 2][:N]]; x = [v[:-1] + [-sum(v[:-1])] for v in x]
        for k in range(N + 1):
            c = Counter()
            for n in range(0, N + 1, 2):
                for s in itertools.combinations(range(N), n):
                    q = tuple(N * (2 * (i in s) - 1) - sum(2 * (j in s) - 1 for j in range(N)) for i in range(N)); c[tuple((-1)**len(set(s) & set(range(k))) * a for a in q)] += 1          # all written with one hand
            if D == 4 and any(any(q) and m > c[tuple(-a for a in q)] for q, m in c.items()) and all(sums(N, k, p, v) == 0 for p in (3, 1) for v in x): out.setdefault(N, []).append(k)
    return out


if __name__ == "__main__":
    r = random.Random(186); bad = n = 0; five = {}
    for N in (3, 5, 7, 9):
        pts = [[r.randint(-9, 9) for _ in range(N - 1)] for _ in range(3)]; pts = [v + [-sum(v)] for v in pts]
        for k in range(N + 1):
            for D in range(2, 17, 2):
                q = passes(N, k, D, pts); n += 1; bad += q != rule(N, k, D)
                if N == 5 and q: five.setdefault(D, []).append(k)
    print("five letters: numbers of further dimensions in which a hand is there and the sums vanish, and how many letters the turn takes over: %s" % five)
    print("the web seat's rule, u more than D/2 + 1, u the one of k and N - k that is even or odd as D/2 + 1 is: %d cases for three to nine letters and up to sixteen dimensions, %d exceptions" % (n, bad))
    print("four further dimensions, whatever the turn does to the letters: numbers of letters up to five that leave something charged with sums that vanish, and the turns: %s" % first(4))
