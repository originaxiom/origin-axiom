"""A226: the best guess of the start, ties shared out. (In after_the_reader.py, point 3, ties between edges that meet at one place were all
given to the start: wrong.) Crossing a place from an edge with b ends behind it to one with c ends beyond it multiplies the likelihood by 2^(c - b)."""
import random
from collections import Counter
random.seed(6)
end = lambda: (random.randrange(2),)+tuple(random.choices((1, 2), k=60))
def tied(cur, i, N):
    """edges beyond the one whose far ends are cur, as likely as it; -1 if one is likelier"""
    b = N-len(cur); m = 0; q = {}
    for e in cur: q.setdefault(e[i], []).append(e)
    for M in q.values():
        if len(M) > b: return -1
        if len(M) == b:
            r = tied(M, i+1, N)
            if r < 0: return -1
            m += 1+r
    return m
def chance(N):
    E = [end() for _ in range(N)]; m = 1
    for s in (0, 1):
        r = tied([e for e in E if e[0] == s], 1, N)
        if r < 0: return 0.
        m += r
    return 1/m
for N, K in ((3, 200000), (4, 200000), (10, 200000), (30, 100000), (100, 30000)): print("N", N, "the best guess is the start:", round(sum(chance(N) for _ in range(K))/K, 4), flush=True)
