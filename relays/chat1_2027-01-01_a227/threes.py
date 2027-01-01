"""A227, second program."""
import random
from collections import Counter
from multiprocessing import Pool
src = open(__file__.replace("threes.py", "answer.py")).read().split("def near(")[0]; exec(src)
def drift(args):
    """letters a pair moves away from a far end, for each step of one of the two"""
    w, n, seed = args; r = random.Random(seed); o = Node(None, None); far = o.to("S").to(1).to("S").to(2).to("S").to(1)
    a = b = o; h0 = None
    for t in range(n):
        if r.random() < .5: a = move(a, b, w, r)
        else: b = move(b, a, w, r)
        if t == 2000: h0 = dist(a, far)+dist(b, far)
    return (dist(a, far)+dist(b, far)-h0)/2/(n-2001)
def nearest(H, i, k, r):
    d = sorted((dist(H[i], H[j]), r.random(), j) for j in range(len(H)) if j != i); return [x[2] for x in d[:k]], d
def groups(args):
    w, k, N, n, seed = args; r = random.Random(seed); H = [Node(None, None)]*N
    for _ in range(n*N):
        i = r.randrange(N); j = r.choice(nearest(H, i, k, r)[0]); H[i] = move(H[i], H[j], w, r)
    g = list(range(N))
    def root(i):
        while g[i] != i: i = g[i]
        return i
    for i in range(N):
        for j in nearest(H, i, k, r)[0]:
            if dist(H[i], H[j]) < 60: g[root(i)] = root(j)
    return tuple(sorted(Counter(root(i) for i in range(N)).values()))
if __name__ == "__main__":
    with Pool(2) as po:
        for w in (1, 2.2, 2.3, 2.4, 2.5, 2.6, 3, 4, 8, 1000):
            x = po.map(drift, [(w, 60000, int(w*100)*1000+i) for i in range(40)], 2); V = sum(x)/40; e = (sum((y-V)**2 for y in x)/40/39)**.5
            print(f"1. w {w}: a pair drifts {V:.4f} +- {e:.4f} a step; a free third gains {(w-2)/(3+w)-2*V:+.4f} +- {2*e:.4f} on it", flush=True)
        for w, k, Ns, n in ((2.2, 1, (3, 4, 5), 6000), (4, 1, (3, 4, 5, 6, 7), 4000), (8, 1, (3, 6), 4000), (8, 2, (4, 5, 6, 7), 3000)):
            for N in Ns: print(f"2. w {w}, each answering to one of its {k} nearest, {N} from one start, {n} steps each: groups", dict(Counter(po.map(groups, [(w, k, N, n, int(w*100)*10**6+k*10**5+N*1000+i) for i in range(40)], 2)).most_common()), flush=True)
