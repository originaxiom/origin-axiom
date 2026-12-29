"""B2129: what is there without a line of the argument?  Whole numbers, exact.  python3 each_line.py
1. In four further dimensions, with N letters and the products of an even number of them: is something charged left that cannot cancel, and do the sums vanish?  Twice, for the force that turns letters into letters, and for the
   larger one that turns letters into their opposites as well.
2. All 32 products of five letters in the place of 16: what is left, for a turn that takes all letters over or none, with and without a sign of its own on the odd products.
3. How many states of one family have to come together to make something without any charge?
4. Phases on the letters that are their own opposite."""
import itertools
from collections import Counter
from math import comb


def states(N): return [tuple(2 * (i in s) - 1 for i in range(N)) for n in range(0, N + 1, 2) for s in itertools.combinations(range(N), n)]


def third(N, ortho):
    """the sum of (q.x)^3 over the states of one hand, on two directions x of the force; for letters into letters the x add up to nothing"""
    xs = [[1, 2, 3, 5, 8, 13, 21][:N], [2, -3, 5, 7, -11, 4, 9][:N]]
    if not ortho: xs = [x[:-1] + [-sum(x[:-1])] for x in xs]
    return [sum(sum(a * b for a, b in zip(q, x))**3 for q in states(N)) for x in xs]


def charged_and_left(N, ortho):
    """the states that have no partner of the opposite charge and the same hand. For letters into letters the charge is q up to a number added to all"""
    key = (lambda q: q) if ortho else (lambda q: tuple(N * a - sum(q) for a in q)); c = Counter(map(key, states(N)))
    return sum(max(0, n - c[tuple(-a for a in q)]) for q, n in c.items() if any(q))


def verdict(N, ortho):
    left, sums = charged_and_left(N, ortho), third(N, ortho)
    return "nothing charged is left" if not left else "%d left, the sums do not vanish" % left if any(sums) else "%d charged states left, the sums vanish" % left


FIVE = [s for n in range(6) for s in itertools.combinations(range(5), n)]; Q = lambda s: tuple(2 * (i in s) - 1 for i in range(5)); neg = lambda q: tuple(-a for a in q); FAM = states(5)


def all_products(turned, own):
    c = Counter()
    for s in FIVE: h = (-1)**len(set(s) & set(range(turned))) * (own if len(s) % 2 else 1); c[Q(s) if h > 0 else neg(Q(s))] += 1
    net = Counter({q: n - c[neg(q)] for q, n in c.items() if n > c[neg(q)]}); n = sum(net.values()); assert n % 16 == 0 and (not n or len(net) == 16 and len(set(net.values())) == 1)
    return n // 16


def neutral(k, ortho):
    """how often k states of one family make something without a charge (Weyl's rule on the weights)"""
    pos = [(i, j, -1) for i, j in itertools.combinations(range(5), 2)] + ([(i, j, 1) for i, j in itertools.combinations(range(5), 2)] if ortho else [])
    tot = Counter({(0,) * 5: 1})
    for _ in range(k):
        new = Counter()
        for q, n in tot.items():
            for w in FAM: new[tuple(a + b for a, b in zip(q, w))] += n
        tot = new
    wt = Counter({(0,) * 5: 1})
    for i, j, b in pos:
        new = Counter(wt)
        for q, n in wt.items(): v = list(q); v[i] += 2; v[j] += 2 * b; new[tuple(v)] -= n
        wt = new
    if not ortho:
        sh = Counter()
        for q, n in tot.items(): sh[tuple(5 * a - sum(q) for a in q)] += n
        return sum(n * sh[tuple(-(5 * a - sum(q)) for a in q)] for q, n in wt.items())
    return sum(n * tot[neg(q)] for q, n in wt.items())


if __name__ == "__main__":
    print("1. four further dimensions, one of the two halves of the products")
    for N in range(1, 8): print("   %d letters | letters into letters: %s | and into their opposites: %s" % (N, verdict(N, False), verdict(N, True)))
    print("2. all products of five letters; whole families of one hand that are left, for each value of the label")
    for t in (0, 5): print("   the turn takes %d letters over: %d; with a sign of its own on the odd products: %d" % (t, all_products(t, 1), all_products(t, -1)))
    print("3. k states of one family that make something without a charge, k = 1 to 5: letters into letters %s; and into their opposites %s" % ([neutral(k, False) for k in range(1, 6)], [neutral(k, True) for k in range(1, 5)]))
    print("4. phases of order n on five letters, all multiplied being none, up to the order of the letters: " + "; ".join("n = %d: %d" % (n, sum(sum(c) % n == 0 for c in itertools.combinations_with_replacement(range(n), 5))) for n in (2, 3, 4, 5, 8, 24)))
