"""A223. The walk L, R, and their undoings, all four alike. Classes of the state after n steps.
In PSL(2,Z) = <S> * <U>, S^2 = U^3 = 1: L = SU, R = SU^-1. A cyclically reduced word S U^e1 S U^e2 .. is the cyclic
word e1 e2 .. in L (+1) and R (-1). Mirror-symmetric: that cyclic word equals itself with L, R exchanged, read
forwards or backwards."""
import random
from collections import defaultdict
mm = lambda A, B: (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
ST = [((1, 1, 0, 1), ("S", 1)), ((1, 0, 1, 1), ("S", 2)), ((1, -1, 0, 1), (2, "S")), ((1, 0, -1, 1), (1, "S"))]
def put(w, x):
    if not w: w.append(x)
    elif x == "S": w.pop() if w[-1] == "S" else w.append("S")
    elif w[-1] == "S": w.append(x)
    else:
        t = (w.pop()+x) % 3
        if t: w.append(t)
def core(w):
    w = list(w)
    while len(w) > 1 and (w[0] == "S") == (w[-1] == "S"):
        a = w.pop(0)
        if a == "S": w.pop()
        else:
            t = (w.pop()+a) % 3
            if t: w.append(t)
    return [x for x in w if x != "S"] if len(w) > 1 else None
def rot(c, d): return len(c) == len(d) and any(c[i:]+c[:i] == d for i in range(len(c)) if c[i] == d[0])
def sym(c): s = [3-x for x in c]; return rot(c, s) or rot(c, s[::-1])
def cls(m, w):
    t = m[0]+m[3]
    if abs(t) <= 2: return "short"
    c = core(w); assert c and 1 in c and 2 in c
    return ("sym" if sym(c) else "not")+("-" if t < 0 else "+")
def word_matrix(w):
    S, U = (0, -1, 1, 0), (0, -1, 1, 1); m = (1, 0, 0, 1)
    for x in w:
        for _ in range(1 if x == "S" else x): m = mm(m, S if x == "S" else U)
    return m
NAMES = ("short", "not+", "not-", "sym+", "sym-")
print("exact: share of the walks of n steps that end in each class"); p = {((1, 0, 0, 1), ()): 1}
for n in range(1, 13):
    q = defaultdict(int)
    for (m, w), v in p.items():
        for g, l in ST:
            z = list(w)
            for x in l: put(z, x)
            q[(mm(m, g), tuple(z))] += v
    p = q; k = defaultdict(int)
    for (m, w), v in p.items():
        if n <= 6: u = word_matrix(w); assert u in (m, tuple(-x for x in m))
        k[cls(m, w)] += v
    print(f"{n:3d}", "  ".join(f"{a} {k[a]/4**n:.5f}" for a in NAMES), "  places", len(p))
print("by draws (seed 11)"); random.seed(11)
for n, T in ((20, 200000), (30, 200000), (40, 200000), (60, 100000), (100, 50000), (200, 20000)):
    k = defaultdict(int)
    for _ in range(T):
        m = (1, 0, 0, 1); w = []
        for _ in range(n):
            g, l = random.choice(ST); m = mm(m, g)
            for x in l: put(w, x)
        k[cls(m, w)] += 1
    print(f"{n:3d}", "  ".join(f"{a} {k[a]/T:.5f}" for a in NAMES), "  draws", T)
