"""sm3: is there a V of three dimensions with T = (2, y, 6-y)/12, or of four with T = (2, 2, y, 6-y)/12, in one piece? (axis six, L L P; det b = +1 and -1)
usage: left_over_search.py starts rounds"""
import sys, numpy as np
from multiprocessing import Pool
from collections import defaultdict
import no_circle_left as m
from meeting_fixes_hand import phases, left
D = m.D
def job(z):
    u, minus, st, seed = z; k = len(u)
    # det b = -1: b -> w b with w^k = -1 at the start; the steps keep the determinant. For three it is a sign on both records, nothing new.
    s0 = np.linalg.det
    if minus: np.linalg.det = lambda q: s0(q) * (-1)
    try: a, b, t = m.solve([v / 12 for v in u], st, seed)
    finally: np.linalg.det = s0
    f = defaultdict(int); T = np.diag(t)
    for x, y in zip(a, b):
        l = x @ y @ D(x) @ D(y); d = round(s0(y).real); one = m.commutant([y, T]) == 1
        f[(d, one, phases(6, T @ l), left(6, T, l), round(np.trace(l).real, 3) if one else None)] += 1
    return u, minus, len(a), dict(f)
if __name__ == "__main__":
    st, R = int(sys.argv[1]), int(sys.argv[2]); ys = [(y, (6 - y) % 12) for y in (0, 1, 2, 3, 7, 8, 9)]
    J = [(tuple(sorted((2,) * e + p)), s, st, 50 + r) for e, sg in ((1, (0,)), (2, (0, 1))) for p in ys for s in sg for r in range(R)]
    J += [((0, 6), 1, 200, 5), ((0, 4, 8), 0, 200, 5)]                                                     # controls: both must be found
    n = defaultdict(int); H = defaultdict(int)
    with Pool(4) as P:
        for u, s, c, f in P.imap_unordered(job, J):
            n[(len(u), u, s)] += c
            for z, h in f.items(): H[((len(u), u, s), z)] += h
    for w in sorted(n):
        one = {z: h for (v, z), h in H.items() if v == w and z[1]}
        print("T", w[1], "det b", -1 if w[2] else 1, "| solutions", n[w], "| in one piece", sum(one.values()), dict(list(one.items())[:3]), flush=True)
