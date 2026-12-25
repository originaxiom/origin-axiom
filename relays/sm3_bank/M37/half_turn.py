"""M37: H and -H for runs with an odd number of swaps. Exact. --control: the same claims for an even number of swaps."""
import sys
from itertools import product, permutations
from collections import Counter
import numpy as np
from words import lift, inv, l, red, app, comp, L, LP, mul, rho
CONTROL = "--control" in sys.argv
m2 = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
ML, MP, J, ONE = ((1, 1), (0, 1)), ((0, 1), (1, 0)), ((0, 1), (-1, 0)), ((1, 0), (0, 1))
neg = lambda A: tuple(tuple(-x for x in r) for r in A)
det = lambda A: A[0][0] * A[1][1] - A[0][1] * A[1][0]
minv = lambda A: tuple(tuple(x * det(A) for x in r) for r in ((A[1][1], -A[0][1]), (-A[1][0], A[0][0])))
def mat(bits):
    M = ONE
    for b in bits: M = m2(M, ML); M = m2(M, MP) if b else M
    return M
rots = lambda t: [t[i:] + t[:i] for i in range(len(t))]
neck = lambda t: t == min(rots(t))
back = lambda t: min(rots(t[::-1]))                              # the run's steps in the other order
nm = lambda t: "".join("LP" if x else "L" for x in t)
runs = lambda N, odd=1: [t for n in range(1, N + 1) for t in product((0, 1), repeat=n) if sum(t) % 2 == odd and neck(t)]
ok = True
# 1. -H is the backward run undone, in an explicit frame
n = bad = 0
for t in runs(12, 0 if CONTROL else 1):
    H, B = mat(t), mat(t[::-1]); hit = False
    # backward word: transpose of H up to P and a cyclic step
    for W0 in (ONE, MP, m2(MP, ML), m2(ML, MP), ML, minv(ML), m2(MP, minv(ML)), m2(minv(ML), MP)):
        W = m2(J, W0)
        for V in (W, minv(W), m2(minv(J), W0), m2(W0, J)):
            if m2(m2(V, minv(B)), minv(V)) == neg(H): hit = True
    n += 1; bad += not hit
print("runs of up to twelve adds:", n, " -H is the backward run undone, up to a frame, on all but", bad); ok &= bad == 0
if CONTROL: sys.exit(0 if ok else 1)
# 2. the half-turn and the closing curve, in the group of a, b, h:  h a h = 1/a, h b h = 1/b;  element = (word, 0 or 1)
hh = {1: (-1,), 2: (-2,)}
def em(x, y): return red(x[0] + (app(hh, y[0]) if x[1] else y[0])), (x[1] + y[1]) % 2
E = ((2, 1), 1); Ei = (app(hh, inv((2, 1))), 1)
assert em(E, Ei) == ((), 0) and em(E, E) == (inv(l), 0)
n = 0
for t in runs(8):
    f = lift(t)                                                   # T' x 1/T' = f(x), f(l) = 1/l;  f(h) = u h with u to be found
    # T' h 1/T' = c h where conjugation by it inverts f(a), f(b): f(h) = u h, u h x h 1/u = f(h x h)
    # f(e) has to be a root of l: the only roots of l among the elements are +-e, so f(e) = 1/e, and f(h) = f(1/(b a)) 1/e
    fh = em((inv(app(f, (2, 1))), 0), Ei)
    fhi = (app(hh, inv(fh[0])), 1)
    good = all(em(em(fh, (app(f, (k,)), 0)), fhi) == (inv(app(f, (k,))), 0) for k in (1, 2)) and em(fh, fh) == ((), 0)
    ok &= good; n += good
print("T' e 1/T' = 1/e, so e T' done twice is T' done twice:", n, "of", len(runs(8)), "odd runs")
# 3. how many runs read the same both ways
hand = lambda t: (lambda A, B: sum(q[0] for i, q in enumerate((A, B, mul(A, B))) if q[1] == i + 1) != -1)(*(rho(lift(t)[k]) for k in (1, 2)))
for N in (4, 8, 12, 14):
    R = [t for t in runs(N) if hand(t)]
    print("up to", N, "adds:", len(R), "runs with a hand;", sum(back(t) == t for t in R), "read the same both ways; up to the half-turn", len({min(t, back(t)) for t in R}), "histories")
# 4. homology and phases
def cok(M):
    from math import gcd
    g = 0
    for r in M:
        for x in r: g = gcd(g, x)
    return g, abs(det(M)) // g
same = all(cok(tuple(tuple(H[i][j] - (i == j) for j in (0, 1)) for i in (0, 1))) == cok(tuple(tuple(H[i][j] + (i == j) for j in (0, 1)) for i in (0, 1))) for t in runs(12) for H in [mat(t)])
print("the phases kept by H and by -H form the same group, on every run:", same); ok &= same
# 5. do the undivided closed spaces of a run and its backward run differ?  maps to S_k with a, b moving everything into everything
def homs(t, k):
    f = lift(t); A, B = rho(f[1]), rho(f[2]); s = sum(q[0] for i, q in enumerate((A, B, mul(A, B))) if q[1] == i + 1)
    ax = {3: 1, 1: 2, 0: 3}[s]
    S = np.array(list(permutations(range(k))), dtype=np.int8); cls = {}
    ct = lambda p: tuple(sorted(len(c) for c in cyc(p)))
    for i, p in enumerate(S): cls.setdefault(ct(p), []).append(i)
    tot = Counter()
    for c, idx in cls.items():
        a = np.repeat(S[idx[0]][None], len(S), 0); b = S
        ai, bi = np.argsort(a, 1), np.argsort(b, 1); M = {1: a, 2: b, -1: ai, -2: bi}
        def ev(w):                                                # product x y: first y, then x
            r = np.repeat(np.arange(k)[None], len(S), 0)
            for x in reversed(w): r = np.take_along_axis(M[x], r, 1)
            return r
        fa, fb = ev(f[1]), ev(f[2])
        reach = np.zeros((len(S), k), bool); reach[:, 0] = True
        for _ in range(k):
            for g in (a, b): np.logical_or.at(reach, (np.arange(len(S))[:, None], g), reach)
        for i in np.nonzero(reach.all(1))[0]:
            # T determined by the image of 0:  T a = f(a) T
            pa, pb, qa, qb = a[i], b[i], fa[i], fb[i]
            for s0 in range(k):
                T = [-1] * k; T[0] = s0; st = [0]; good = True
                while st and good:
                    x = st.pop()
                    for g, q in ((pa, qa), (pb, qb)):
                        y, v = g[x], q[T[x]]
                        if T[y] == -1: T[y] = v; st.append(y)
                        elif T[y] != v: good = False; break
                if not good or len(set(T)) < k: continue
                P = list(range(k))
                for _ in range(2 * ax): P = [T[x] for x in P]
                if P == list(range(k)): tot["maps"] += len(idx)
    return tot["maps"]
def cyc(p):
    seen, out = set(), []
    for i in range(len(p)):
        c = []
        while i not in seen: seen.add(i); c.append(i); i = p[i]
        if c: out.append(c)
    return out
pairs = [t for t in runs(8) if hand(t) and t < back(t)]
for t in pairs:
    r = [(k, homs(t, k), homs(back(t), k)) for k in ((3, 4, 5, 6, 7, 8) if t == (0, 0, 0, 1, 0, 1, 1) else (3, 4, 5, 6, 7))]
    print(nm(t), "and backwards", nm(back(t)), "maps onto moving sets of k:", r, "differ" if any(x[1] != x[2] for x in r) else "not told apart")
sys.exit(0 if ok else 1)
