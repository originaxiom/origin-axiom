"""WHAT_I_HEAR_IN_THE_SIX.md, section 3, points 1 and 2. Whole numbers only.   python3 always_one.py      --control: the remainder is counted wrongly and the first line fails"""
import random, sys
BAD = "--control" in sys.argv; random.seed(5); ok = True
# a way round, kept as (how often a, how often b, how often the remainder a b A B is left over): the counts and one thing more of the order
mul = lambda x, y: (x[0] + y[0], x[1] + y[1], x[2] + y[2] - (0 if BAD else x[1] * y[0]))
G = {"a": (1, 0, 0), "b": (0, 1, 0), "A": (-1, 0, 0), "B": (0, -1, 0)}
def kept(w):
    r = (0, 0, 0)
    for c in w: r = mul(r, G[c])
    return r
back = lambda w: w[::-1].swapcase(); some = lambda n: "".join(random.choice("abAB") for _ in range(random.randint(1, n)))
off = 0
for _ in range(4000):
    u, v = some(12), some(12); U, V = kept(u), kept(v); off += kept(u + v + back(u) + back(v)) != (0, 0, U[0] * V[1] - U[1] * V[0])
print("do one way, do the other, take both back: counts nought, and the remainder is there p s - q r times | 4000 pairs, exceptions: %d" % off); ok &= off == 0
off = 0
for _ in range(3000):
    p, q, r, s = 1, 0, 0, 1; sign = 1                                     # the two records of a run, begun as one of each
    for m in random.choices("ax", k=random.randint(1, 30)):
        if m == "a": p, q = p + r, q + s
        else: p, q, r, s, sign = r, s, p, q, -sign
    off += p * s - q * r != sign
print("the two records of a run stand to each other as one, and each exchange turns the sign | 3000 runs, exceptions: %d" % off); ok &= off == 0
x = [(1, 1), (2, 1), (3, 2), (5, 3), (8, 5), (13, 8), (21, 13)]
print("the tick with a pencil:", ", ".join("%d/%d" % y for y in x), "| crosswise, each with the next:", [b[0] * a[1] - b[1] * a[0] for a, b in zip(x, x[1:])])
sys.exit(0 if ok else 1)
