"""Which lines of docs/THE_ARGUMENT.md say one thing, that what is left does not cancel?  Part 1: line 12. Matter holds the products of an even number of N letters; the turn takes k letters over, and may have a sign of its own on
each multiplet of the letters' force. The hand of what is left goes by the turn's sign (B2098). In D further dimensions, D even, the sums of the powers D/2 + 1, D/2 - 1, ... of the charges have to vanish (line 4), with nothing else there
to make them good (line 5). For which k do they, and is anything left, net?  Exact, whole numbers.      python3 does_not_cancel.py"""
import itertools
from fractions import Fraction


def charges(S, N): return [2 * (i in S) - 1 for i in range(N)]


def sums_vanish(hands, N, D, rng):
    """the polynomials sum of hand * (q.x)^p for p = D/2 + 1, D/2 - 1, ... down to nought or one, on x whose sum is nothing (the letters' force and no more), at points drawn at random: exact, so a zero is a zero but for chance"""
    for p in range(D // 2 + 1, -1, -2):
        if p == 0: continue                                                          # how many of each hand: asked for by gravity in 2, 6, 10 only, and there p runs through the even numbers
        for x in rng:
            if sum(h * sum(q * t for q, t in zip(charges(S, N), x))**p for S, h in hands.items()): return False
    return not (D % 4 == 2 and sum(hands.values()))


def run(N, D, all_products=False):
    import random
    r = random.Random(12); pts = []
    for _ in range(6): v = [r.randint(-9, 9) for _ in range(N - 1)]; pts.append(v + [-sum(v)])
    out = []; sub = [frozenset(c) for k in range(0, N + 1, 1 if all_products else 2) for c in itertools.combinations(range(N), k)]; sizes = sorted({len(s) for s in sub})
    for k in range(N + 1):
        for own in itertools.product((1, -1), repeat=len(sizes) - 1):
            sign = dict(zip(sizes, (1,) + own)); hands = {s: sign[len(s)] * (-1)**len(s & frozenset(range(k))) for s in sub}
            if not sums_vanish(hands, N, D, pts): continue
            net = {}                                                                  # a state of one hand and the opposite charge with the same hand cancel into nothing; count by charge, the opposite taken with a minus where D is four, eight ...
            for s, h in hands.items():
                q = tuple(charges(s, N)); m = tuple(-c for c in q)
                if D % 4 == 0 and m in net: net[m] -= h
                else: net[q] = net.get(q, 0) + h
            out.append((k, own, sum(map(abs, net.values()))))
    return out


if __name__ == "__main__":
    for N, D in ((5, 4), (7, 4), (7, 8)):
        g = run(N, D); one = [(k, o) for k, o, n in g if n and all(x == 1 for x in o)]
        print("%d letters, %d dimensions, the even products as one field (no sign of its own on a multiplet): letters turned over for which the sums vanish: %s" % (N, D, sorted({k for k, _ in one})))
        print("     with a sign of its own on each multiplet: %s; states left, net: %s" % (sorted({(k, o) for k, o, n in g if n}), sorted({n for _, _, n in g})))
    g = run(5, 4, True); print("5 letters, 4 dimensions, all products: (letters turned, states left, net) with no sign of its own: %s" % sorted({(k, n) for k, o, n in g if all(x == 1 for x in o)}))
