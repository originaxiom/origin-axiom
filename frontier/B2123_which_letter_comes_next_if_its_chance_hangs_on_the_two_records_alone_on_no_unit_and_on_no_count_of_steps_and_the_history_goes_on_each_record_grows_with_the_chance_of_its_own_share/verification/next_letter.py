"""B2123: which letter comes next? Two records p, q; a step: p takes in q (l), or q takes in p (r). Main's own. No data."""
import itertools, math
from fractions import Fraction as Q

STEP = {'l': lambda s: (s[0] + s[1], s[1]), 'r': lambda s: (s[0], s[0] + s[1])}


def chance(s, w):                                                   # letter by letter: each record grows with the chance of its share
    c = Q(1)
    for x in w: c *= Q(s[0] if x == 'l' else s[1], s[0] + s[1]); s = STEP[x](s)
    return c, s


def weight(s, p, q, N=260):                                         # a rule for s above one: half of the two axes, and all a, b from one on without a common part
    return .5 * (p**(-2 * s) + q**(-2 * s)) + sum((a * p + b * q)**(-2.0 * s) for a in range(1, N) for b in range(1, N) if math.gcd(a, b) == 1)


def rings(T):                                                       # closed odd histories with a trace up to T, each once; by what is kept: all three signs, one, none
    tot = [0.0] * 3; st = [[1, 0, 0, 1, 0]]
    while st:
        s = st[-1]; s[4] += 1; a, b, c, d, k = s; x, y, z, w = a * k + b, a, c * k + d, c
        if x + w > T: st.pop(); continue
        m = len(st)
        if m % 2: tot[2 if (x + w) % 2 else 0 if y % 2 == z % 2 == 0 else 1] += 1 / m
        st.append([x, y, z, w, 0])
    return tot


def small(T):                                                       # the closed odd histories with a trace up to T: trace, size, what is kept, the letters (F the tick, L the add)
    out, st = set(), [()]
    while st:
        r = st.pop(); a, b, c, d = 1, 0, 0, 1
        for k in r: a, b, c, d = a * k + b, a, c * k + d, c
        if r and a + d > T: continue
        if len(r) % 2: out.add((a + d, "all three" if b % 2 == c % 2 == 0 else "none" if (a + d) % 2 else "one", min("".join("L" * (k - 1) + "F" for k in r[i:] + r[:i]) for i in range(len(r)))))
        st += [r + (k,) for k in range(1, T + 1)]
    return sorted(out)


if __name__ == "__main__":
    W = [w for n in range(1, 8) for w in itertools.product('lr', repeat=n)]
    print("the chance of a stretch is the product before over the product after:", all(chance(s, w)[0] == Q(s[0] * s[1], math.prod(chance(s, w)[1])) for s in ((1, 1), (5, 3), (2, 7)) for w in W))
    print("from 1 and 1, all stretches of nine letters together:", sum(Q(1, math.prod(chance((1, 1), w)[1])) for w in itertools.product('lr', repeat=9)))
    print("gone on for k steps, k steps more:", ", ".join("%d: %.4f to %.4f" % (k, .5, (k + 1) / (2 * k + 1)) for k in (1, 2, 5, 20)), "; for 1 and 1:", ", ".join("%d: %.4f" % (k, chance((k + 1, 1), 'l' * k)[0]) for k in (1, 2, 5, 20)))
    for ring, tr in (('lr', 3), ('llr', 4), ('llrr', 6), ('llrlrr', 15)):
        s, c = (1, 1), None
        for _ in range(9): c, s = chance(s, ring)
        big = (tr + math.sqrt(tr * tr - 4)) / 2; print("the ring %-6s the ninth round has the chance %.9f, e to the minus its size is %.9f" % (ring, c, big**-2))
    for s in (1.5, 2, 3):
        p, q = 1.7, 1.0; f, g = weight(s, p, q), weight(s, p + q, q) + weight(s, p, p + q)
        print("s = %.1f: the weight gives itself away whole to one in %.0e; from 1.7 and 1 the first grows with the chance %.3f (by the share %.3f), and with %.3f it never stops growing" % (s, f / abs(f - g), weight(s, p + q, q) / f, p / (p + q), .5 * q**(-2 * s) / f))
    e = lambda x: 1 / (1 + x); G = lambda s, t, x, K=4000: sum((x + k)**(-2 * s) * t(1 / (x + k)) for k in range(1, K)); print("the sum gives 1/(1 + x) back at s = 1: %s; at s = 0.9 it gives more: %s; at 1.1 less: %s" % tuple(["%.3f" % (G(s, e, x) / e(x)) for x in (0, .5, 1)] for s in (1, .9, 1.1)))
    for T in (12, 60, 300):
        t = rings(T); print("closed odd histories with a trace up to %3d: %6.0f; all three signs %.4f, one %.4f, none %.4f" % ((T, sum(t)) + tuple(x / sum(t) for x in t)))
    print("the smallest closed odd histories, their size and the signs that they keep:", "; ".join("%s %.3f %s" % (w, 2 * math.asinh(x / 2), k) for x, k, w in small(8)))
