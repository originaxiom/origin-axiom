"""A216, point 5: the five shadows of a run, and runs that no shadow shows. Exact."""
import itertools, collections
def red(w):
    o = []
    for x in w:
        if o and o[-1] == -x: o.pop()
        else: o.append(x)
    return tuple(o)
def inv(w): return tuple(-x for x in reversed(w))
# (i) the place walks among the four others: words in the free group on x1,x2,x3 ; x4 = (x1 x2 x3)^-1
#     forgetting point j kills xj ; the fifth shadow forgets the place itself and is nothing for every such walk
def kill(w, j):
    if j < 4: return red(tuple(x for x in w if abs(x) != j))
    sub = {3: (-2, -1), -3: (1, 2)}                     # x3 = (x1 x2)^-1
    o = []
    for x in w: o += list(sub.get(x, (x,)))
    return red(tuple(o))
def shadows(w): return tuple(kill(w, j) for j in (1, 2, 3, 4))
nothing = ((), (), (), ())
def comm(u, v): return red(u+v+inv(u)+inv(v))
x4 = (-3, -2, -1)
ex = comm(comm((1,), (2,)), comm((3,), x4))
print("example [[x1,x2],[x3,x4]] :", ex, "length in x1..x3:", len(ex), "; nothing in every shadow:", shadows(ex) == nothing,
      "; itself nothing:", ex == ())
alt = {1: (1,), 2: (2,), 3: (3,), 4: x4}
# length counted in all four loops x1..x4 (each a walk round one point): search by meeting in the middle
letters = [(k, s) for k in (1, 2, 3, 4) for s in (1, -1)]
def lw(l): k, s = l; return alt[k] if s == 1 else inv(alt[k])
lev = {(): 0}; fr = [()]
by = collections.defaultdict(list); by[nothing].append(())
best = None
for d in range(1, 8):
    nx = []
    for w in fr:
        for l in letters:
            u = red(w+lw(l))
            if u not in lev: lev[u] = d; nx.append(u); by[shadows(u)].append(u)
    fr = nx
    hit = [(lev[p]+lev[q], p, q) for k, v in by.items() if len(v) > 1 for p, q in itertools.combinations(v, 2)] if d <= 7 else []
    print("walks up to", d, "steps:", len(lev), "; pairs with the same shadows but not the same walk:", len(hit),
          "; least total", min((h[0] for h in hit), default=None), flush=True)
    if hit:
        m = min(h[0] for h in hit); el = {red(p+inv(q)) for s, p, q in hit if s == m}
        print("   shortest walks no shadow shows:", m, "steps, number", len({min(e, inv(e)) for e in el}))
        e = min(el, key=lambda w: (len(w), w)); print("   one of them:", e, shadows(e) == nothing, e != ())
        best = e; break
# (ii) general runs, by strands: forget strand i from a braid word on five strands; what is left as a 2x2 matrix up to sign
L = ((1, 1), (0, 1)); Li = ((1, -1), (0, 1)); Q = ((1, 0), (-1, 1)); Qi = ((1, 0), (1, 1))
M = {1: L, -1: Li, 2: Q, -2: Qi, 3: L, -3: Li}
def mm(A, B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
def shadow(word, i):
    pos = i; out = []
    for s in word:
        k = abs(s)-1
        if pos == k: pos = k+1
        elif pos == k+1: pos = k
        else: out.append((1 if s > 0 else -1)*(k+1 if k < pos else k))
    A = ((1, 0), (0, 1))
    for s in out: A = mm(A, M[s])
    return pos == i, A, out
def norm(A): return max(A, tuple(tuple(-v for v in r) for r in A))
one = norm(((1, 0), (0, 1)))
print("relations of the sphere in every shadow:")
for name, w in (("round all", (1, 2, 3, 4, 4, 3, 2, 1)), ("full turn", (1, 2, 3, 4)*5)):
    print("  ", name, [norm(shadow(w, i)[1]) == one for i in range(5)])
def A(i, j):                                            # strand i once round strand j, i<j, positions 0..4
    up = tuple(range(j, i+1, -1)); return up + (i+1, i+1) + tuple(-s for s in reversed(up))
def walk(w):                                            # place = strand 4 round strand k-1
    o = ()
    for x in w:
        g = A(abs(x)-1, 4); o += g if x > 0 else tuple(-s for s in reversed(g))
    return o
for nm, w in (("the shortest", best), ("the example", ex)):
    if not w: continue
    W = walk(w); print(nm, "as a run of strands, crossings", len(W), ": five shadows",
                       [(shadow(W, i)[0], norm(shadow(W, i)[1]) == one) for i in range(5)])
# control: a walk that shows
W = walk((1, 2, -1)); print("control, a walk that is not hidden:", [norm(shadow(W, i)[1]) == one for i in range(5)])
# (iii) a history and what the other four see: L^p R^q with the place at rest, squared or cubed until points return
print("one history, place at rest, seen from the five sides (trace, up to sign):")
for nm, w in (("add, exchange (even form LR)^3", (1, -2)*3), ("(LLR)^2.. until return", (1, 1, -2)*2), ("LL RR", (1, 1, -2, -2))):
    n = 1
    while not all(shadow(w*n, i)[0] for i in range(5)): n += 1
    print("  ", nm, "times", n, ":", [abs(shadow(w*n, i)[1][0][0]+shadow(w*n, i)[1][1][1]) for i in range(5)])
