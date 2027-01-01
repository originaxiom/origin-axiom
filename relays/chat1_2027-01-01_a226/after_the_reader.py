"""A226: the cold reader's points, made again. Ends are drawn as the walks give them: from the half-turn edge of the start every
turn is a fair coin (tested in 1 on real walks). An end is a side and a row of turns; an edge is a side and a beginning of such a row."""
import random
from collections import Counter
src = open(__file__.replace("after_the_reader.py", "together.py")).read().split('if __name__')[0].replace('"chat1_2027-01-01_a226/together.py"', '"chat1_2027-01-01_a226/after_the_reader.py"'); exec(src)
random.seed(5)
def turns(w):
    """side of the start's half-turn edge, then the turns"""
    return ((1,)+tuple(x for x in w if x != "S")) if w[0] == "S" else ((0,)+tuple(x for x in w if x != "S"))
K = 60000; c = Counter()
for _ in range(K):
    t = turns(go(120, False))
    for d in range(1, 5): c[t[:d]] += 1
print("1. real walks: share of each edge times 2^d, d letters from the start edge counted from 1, least and most:", [(d, round(min(v for k, v in c.items() if len(k) == d)/K*2**d, 3), round(max(v for k, v in c.items() if len(k) == d)/K*2**d, 3)) for d in range(1, 5)])
end = lambda: (random.randrange(2),)+tuple(random.choices((1, 2), k=60))
def together(a, b):
    i = 0
    while i < len(a) and a[i] == b[i]: i += 1
    return a[:i]
K = 200000; c = Counter()
for _ in range(K):
    e = [end() for _ in range(3)]; p = sorted((together(e[0], e[1]), together(e[0], e[2]), together(e[1], e[2])), key=len)[-1]; c[len(p)] += 1
print("2. three: letters from the start edge to their middle:", [round(c[d]/K, 4) for d in range(1, 6)], "foretold", [round(1.5*(2.**-d-4.**-d), 4) for d in range(1, 6)], "mean", round(sum(d*v for d, v in c.items())/K, 3), "(7/3)")
def best(E):
    """the evenest edge; ties go to the end of the tied stretch on the larger side"""
    N = len(E); pre = (); n = N; side = Counter(e[0] for e in E); s = max(side, key=lambda x: (side[x], random.random())); cur = [e for e in E if e[0] == s]; i = 1; edge = None
    if 2*len(cur) == N: return True
    val = 2*len(cur)-N; first = val
    while True:                                         # walk outward along the heavy side
        q = Counter(e[i] for e in cur); s = max(q, key=q.get); k = q[s]; v = abs(2*k-N)
        if v < val or (v == val and 2*k >= N): return False
        return True
for N, K in ((3, 100000), (10, 100000), (30, 60000), (100, 20000)): print("3. N", N, ": the best guess is the start", round(sum(best([end() for _ in range(N)]) for _ in range(K))/K, 4), flush=True)
def places(E):
    P = set()
    def down(pre, L):
        if len(L) < 2: return
        q = {}
        for e in L: q.setdefault(e[len(pre)], []).append(e)
        if len(q) == 2 and pre: P.add(pre)
        for s, M in q.items(): down(pre+(s,), M)
    down((), E); return P
for N, K in ((5, 20000), (10, 5000), (30, 800), (100, 60)):
    o = t = 0
    for _ in range(K):
        P = list(places([end() for _ in range(N)]))
        for i in range(len(P)):
            for j in range(i): a, b = P[i], P[j]; m = min(len(a), len(b)); o += a[:m] == b[:m]; t += 1
    print("4. N", N, ": pairs of places of which one comes before the other", round(o/t, 3), flush=True)
def lop(n):
    w = []
    for j in random.choices(range(4), (.4, .4, .1, .1), k=n):
        for x in ST[j][1]: put(w, x)
    return w
go0 = go; go = lambda n, swap: lop(n)
for N, K in ((30, 500), (100, 200)): r = [crowd(N, 200, False) for _ in range(K)]; print("5. adding four times as likely as taking back, N", N, ": the evenest edge is the start in", sum(x[0] for x in r), "of", K, "; within one letter of it", sum(x[1] <= 1 for x in r), flush=True)
