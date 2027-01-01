"""A227. Histories whose steps answer to one another. States are nodes of the tree of reduced words in S and U^+-1."""
import random, sys
from collections import Counter
from multiprocessing import Pool
ST = [("S", 1), ("S", 2), (2, "S"), (1, "S")]
class Node:
    __slots__ = ("up", "x", "k", "dep", "ch")
    def __init__(s, up, x): s.up = up; s.x = x; s.dep = up.dep+1 if up else 0; s.k = (up.k if up else 0)+(x in (1, 2)); s.ch = {}
    def to(s, x):
        c = s.ch.get(x)
        if c is None: c = s.ch[x] = Node(s, x)
        return c
def act(a, j):
    for x in ST[j]:
        if x == "S": a = a.up if a.x == "S" else a.to("S")
        elif a.x == "S" or a.up is None: a = a.to(x)
        else: t = (a.x+x) % 3; a = a.up.to(t) if t else a.up
    return a
def dist(a, b):
    """letters between two states"""
    n = a.k+b.k; la = lb = None
    while a.dep > b.dep: la = a; a = a.up
    while b.dep > a.dep: lb = b; b = b.up
    while a is not b: la, lb = a, b; a, b = a.up, b.up
    return n-2*a.k-(1 if la is not None and lb is not None and la.x != "S" and lb.x != "S" else 0)
def move(a, b, w, r, reach=None):
    """one step of a that answers to b"""
    c = [act(a, j) for j in range(4)]; d = dist(a, b)
    if reach is not None and d > reach: return r.choice(c)
    return r.choices(c, [w if dist(x, b) < d else 1 for x in c])[0]
def two(args):
    w, n, seed = args; r = random.Random(seed); a = b = Node(None, None); s = 0
    for t in range(n):
        if r.random() < .5: a = move(a, b, w, r)
        else: b = move(b, a, w, r)
        if t >= n//10: s += dist(a, b)
    return s/(n-n//10), dist(a, b)
def until(args):
    """steps until a pair that answers up to distance R is R + 12 letters apart"""
    w, R, seed = args; r = random.Random(seed); a = b = Node(None, None); t = 0
    while dist(a, b) < R+12:
        if r.random() < .5: a = move(a, b, w, r, R)
        else: b = move(b, a, w, r, R)
        t += 1
    return t
def near(H, i, r):
    d = [(dist(H[i], H[j]), r.random(), j) for j in range(len(H)) if j != i]; return min(d)[2]
def third(args):
    """a pair, and a third one far off that answers to the nearer of them: letters gained on the pair per own step"""
    w, n, seed = args; r = random.Random(seed); o = Node(None, None); far = o
    for _ in range(n): far = far.to("S").to(r.choice((1, 2)))
    H = [o, o, far]; d0 = None
    for t in range(3*n):
        i = r.randrange(3); H[i] = move(H[i], H[near(H, i, r)], w, r)
        if t == n//4: d0 = min(dist(H[2], H[0]), dist(H[2], H[1])); t0 = t
        if d0 and min(dist(H[2], H[0]), dist(H[2], H[1])) < 12: break
    return (d0-min(dist(H[2], H[0]), dist(H[2], H[1])))/((t-t0)/3)
def groups(args):
    """N from one start; at the end, groups by who answers to whom, if the gaps are wide"""
    w, N, n, seed = args; r = random.Random(seed); H = [Node(None, None)]*N
    for _ in range(n*N): i = r.randrange(N); H[i] = move(H[i], H[near(H, i, r)], w, r)
    g = list(range(N))
    def root(i):
        while g[i] != i: i = g[i]
        return i
    for i in range(N): g[root(i)] = root(near(H, i, r))
    return tuple(sorted(Counter(root(i) for i in range(N)).values()))
if __name__ == "__main__":
    with Pool(2) as po:
        for w in (1.5, 2, 2.5, 3, 4):
            x = po.map(two, [(w, 20000, int(w*100)*1000+i) for i in range(40)], 2); q, s = 2/w, (3+w)/w
            print(f"1. two, w {w}: mean letters between {sum(a for a, b in x)/40:.3f}", f"foretold {s/(1-q)**2/(1+s/(1-q)):.3f}" if w > 2 else "", f"; at the end of 20000 steps {sum(b for a, b in x)/40:.1f}", flush=True)
        last = None
        for R in range(2, 8):
            x = po.map(until, [(4, R, R*1000+i) for i in range(300)], 5); m = sum(x)/300; print(f"2. w 4, answering up to {R}: lasts {m:.0f} steps", f"; {m/last:.2f} times the one before" if last else "", flush=True); last = m
        for w in (2.5, 3, 3.5, 4, 4.5, 5, 6, 8):
            x = po.map(third, [(w, 1500, int(w*100)*1000+i) for i in range(24)], 2); m = sum(x)/24; e = (sum((y-m)**2 for y in x)/24/23)**.5; print(f"3. a third behind a pair, w {w}: gains {m:+.4f} +- {e:.4f} letters per own step", flush=True)
        for w, Ns in ((2.5, (3, 4, 5)), (8, (3, 4, 5, 6, 7))):
            for N in Ns:
                x = Counter(po.map(groups, [(w, N, 4000, int(w*100)*10000+N*1000+i) for i in range(60)], 2)); print(f"4. w {w}, {N} from one start, 4000 steps each: groups left", dict(x.most_common()), flush=True)
