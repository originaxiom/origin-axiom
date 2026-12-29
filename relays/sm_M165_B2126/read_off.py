"""THREE_LINES.md: put in five numbers, read off three bands.  For the history L F L F L F F F with the sign 01 and the law of P-979.  All weights are weights (not squares), all at the size of the history.
python3 read_off.py X U Y N a        X: the force's strength over 4 pi.  U, Y, N: the squares of the weights of the heaviest u-kind, d- or e-kind and neutral one, each over 4 pi v.  a: the shortest length over the curving.
A band is what comes when every number below runs over its range, each by itself."""
import sys, math, itertools
# number of the history: (middle, least, largest)
LIGHT = dict(X=(8.4, 7.4, 8.8), Y=(-1.2, -1.6, -.4), U=(-5.2, -5.4, -5.0), N=(1.3, 1.2, 1.3), law=(0., -4., 4.))                # law: one number of the law of order one, times Y
D = dict(X=(6.0, 5.6, 6.1), U=(4.2, 4.1, 4.3), Y=(8.5, 7.9, 8.8), N=(1.3, 1.1, 1.3)); E = dict(X=(12.9, 12.5, 13.0), U=(3.8, 3.4, 3.9), Y=(11.4, 11.0, 11.7), N=(-1.2, -1.2, -1.2))
HEAVY = dict(X=(-5.7, -6.4, -5.5), Y=(.1, -.3, 1.6), U=(2.1, 0., 2.6), N=(-2.2, -2.3, -1.6)); GROWS = .057                      # times (2 Y + N - 3 U)/a^3, times something between 0 and 2
NEXT = 10.                                                                                                                       # the next order of the middle pair, not reckoned: some 10 X either way
def band(f, tables):
    keys = [(i, k) for i, t in enumerate(tables) for k in t]; mid = f([{k: v[0] for k, v in t.items()} for t in tables]); lo = hi = mid
    for ends in itertools.product((1, 2), repeat=len(keys)):
        t = [dict() for _ in tables]
        for (i, k), e in zip(keys, ends): t[i][k] = tables[i][k][e]
        v = f(t); lo, hi = min(lo, v), max(hi, v)
    return mid, lo, hi
def read(X, U, Y, N, a):
    L = math.log(1 / a ** 2); put = dict(X=X, U=U, Y=Y, N=N, law=Y); s = lambda t: sum(v * put[k] for k, v in t.items()); g = GROWS * (2 * Y + N - 3 * U) / a ** 3
    one = band(lambda t: s(t[0]) + .017 * X * L, [LIGHT]); two = band(lambda t: math.log(abs(s(t[0])) / abs(s(t[1]))), [D, E]); size = band(lambda t: math.sqrt(abs(s(t[0]) * s(t[1]))), [D, E]); three = band(lambda t: s(t[0]) - .021 * X * L + t[1]["g"] * g, [HEAVY, dict(g=(1., 0., 2.))])
    return [("lightest d over lightest e", [math.exp(x) for x in one]), ("(middle x heaviest) of d over that of e", [math.exp(two[0]), math.exp(two[1] - NEXT * X), math.exp(two[2] + NEXT * X)]), ("root of (middle d x middle e) over (heaviest d x heaviest e)", [size[0], size[1] * math.exp(-NEXT * X), size[2] * math.exp(NEXT * X)]), ("heaviest d over heaviest e", [math.exp(x) for x in three])]
if __name__ == "__main__":
    v = [float(x) for x in sys.argv[1:6]]
    for name, (m, lo, hi) in read(*v): print("%-62s %8.3f   from %.3f to %.3f" % (name, m, lo, hi))
