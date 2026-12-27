"""B2123, section 4: agy's number for the space that a long history takes for each unit of its size (M74, row 2465), by main's own way: histories written by the rule of section 1. Needs SnapPy.
python3 space_per_size.py SEED N : N histories with 40 exchanges each, after a start of 60: space, size, exchanges.   python3 space_per_size.py sum FILE : all together.
A row of more than 40 letters adds no space that one could see; its size is taken whole. (To throw such histories away gives 0.83: they are large and take little space.)"""
import math, random, sys


def rows(rng, m=40, start=60):                                      # each record grows with the chance of its own share: p/(p + q), y the first over the second
    y, last, out, k = 1.0, None, [], 0
    while len(out) < start + m + 1:
        l = rng.random() < y / (1 + y); y = y + 1 if l else y / (1 + y)
        if l == last or last is None: k += 1
        else: out.append(k); k = 1
        last = l
    return out[start:start + m]


def size(r):
    a, b, c, d = 1, 0, 0, 1
    for i, k in enumerate(r): a, b, c, d = (a, a * k + b, c, c * k + d) if i % 2 == 0 else (a + b * k, b, c + d * k, d)
    return 2 * math.log(a + d)                                      # so large that nothing else counts


if __name__ == "__main__" and sys.argv[1] == "sum":
    R = [tuple(map(float, l.split())) for l in open(sys.argv[2])]; f = lambda S: [sum(x[i] for x in S) / sum(x[j] for x in S) for i, j in ((0, 1), (2, 1), (0, 2))]; rnd = random.Random(1); B = [f([rnd.choice(R) for _ in R]) for _ in range(2000)]; x = f(R); s = [(sum((b[i] - x[i])**2 for b in B) / len(B))**.5 for i in range(3)]
    print("%d long histories: space for each unit of size %.3f +- %.3f; exchanges for each unit of size %.3f +- %.3f (known 0.4214); space for each exchange %.2f +- %.2f" % (len(R), x[0], s[0], x[1], s[1], x[2], s[2]))
elif __name__ == "__main__":
    import snappy
    rng = random.Random(int(sys.argv[1]))
    for _ in range(int(sys.argv[2])): r = rows(rng); print("%.6f %.6f %d" % (float(snappy.Manifold("b++" + "".join("LR"[i % 2] * min(k, 40) for i, k in enumerate(r))).volume()), size(r), len(r)), flush=True)
