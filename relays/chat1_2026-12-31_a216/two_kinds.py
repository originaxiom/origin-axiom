"""A216, second program: hidden runs come in two kinds. Whole numbers only."""
import itertools, collections, importlib.util, io, contextlib, os
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
# non-commuting polynomials: dict word(tuple of 1..3) -> int
def add(p, q, s=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0)+s*v
        if r[k] == 0: del r[k]
    return r
def mul(p, q, D=4):
    r = {}
    for k, v in p.items():
        for l, w in q.items():
            if len(k)+len(l) <= D:
                r[k+l] = r.get(k+l, 0)+v*w
    return {k: v for k, v in r.items() if v}
def br(p, q): return add(mul(p, q), mul(q, p), -1)
X = {i: {(i,): 1} for i in (1, 2, 3)}
y4 = {(1,): -1, (2,): -1, (3,): -1}
Y = [X[1], X[2], X[3], y4]
W4 = list(itertools.product((1, 2, 3), repeat=4)); ix = {w: i for i, w in enumerate(W4)}
vec = lambda p: [p.get(w, 0) for w in W4]
# all brackets of degree four in three letters
gens = [br(br(br(X[i], X[j]), X[k]), X[l]) for i, j, k, l in itertools.product((1, 2, 3), repeat=4) if i != j]
def lattice(rows):                                         # row basis over the integers
    M = [r[:] for r in rows if any(r)]; out = []; col = 0; n = len(rows[0])
    while M and col < n:
        M = [r for r in M if any(r)]
        nz = [r for r in M if r[col]]
        if not nz: col += 1; continue
        while len(nz) > 1:
            nz.sort(key=lambda r: abs(r[col])); p = nz[0]
            for r in nz[1:]:
                q = r[col]//p[col]
                for t in range(n): r[t] -= q*p[t]
            nz = [r for r in nz if r[col]]
        out.append(nz[0]); M = [r for r in M if r is not nz[0]]; col += 1
    return out
L4 = lattice([vec(g) for g in gens]); print("brackets of degree four on three letters: rank", len(L4))
def subst(p, s):                                           # letters -> polynomials of degree one
    r = {}
    for w, v in p.items():
        t = {(): v}
        for x in w: t = mul(t, s[x])
        r = add(r, t)
    return r
Z = {}
forget = [{1: Z, 2: X[2], 3: X[3]}, {1: X[1], 2: Z, 3: X[3]}, {1: X[1], 2: X[2], 3: Z},
          {1: X[1], 2: X[2], 3: {(1,): -1, (2,): -1}}]
poly = lambda r: {W4[i]: v for i, v in enumerate(r) if v}
A = sp.Matrix([sum((vec(subst(poly(r), s)) for s in forget), []) for r in L4])
ker = A.T.nullspace(); print("what all four forgettings kill: rank", len(ker))
# saturated integer kernel through the unimodular transform
def int_kernel(M):                                         # rows m with m*M = 0
    n = len(M); c = len(M[0]); T = [list(M[i])+[1 if j == i else 0 for j in range(n)] for i in range(n)]
    row = 0
    for col in range(c):
        while True:
            nz = [r for r in T[row:] if r[col]]
            if len(nz) <= 1: break
            nz.sort(key=lambda r: abs(r[col])); p = nz[0]
            for r in nz[1:]:
                q = r[col]//p[col]
                for t in range(len(r)): r[t] -= q*p[t]
        for i in range(row, n):
            if T[i][col]: T[row], T[i] = T[i], T[row]; row += 1; break
        if row == n: break
    return [r[c:] for r in T if not any(r[:c])]
Kc = int_kernel([[int(v) for v in A.row(i)] for i in range(A.rows)])
Hid = [[sum(k[i]*L4[i][t] for i in range(len(L4))) for t in range(81)] for k in Kc]
Sym = [vec(br(br(br(Y[p[0]], Y[p[1]]), Y[p[2]]), Y[p[3]])) for p in itertools.permutations(range(4))]
SymB = lattice([r[:] for r in Sym]); print("made of each loop once: rank", len(SymB))
def coords(v, B):
    M = sp.Matrix(B).T; sol = (M.T*M).inv()*(M.T*sp.Matrix(v)); assert M*sol == sp.Matrix(v); return [s for s in sol]
C = sp.Matrix([coords(r, Hid) for r in SymB]); print("each lies in the first:", all(c.is_integer for c in C),
      "; index of the second in the first:", abs(C.det()))
print("   control, forgetting only three of the loops: rank", len(int_kernel([sum((vec(subst(poly(r), s)) for s in forget[:3]), []) for r in L4])))
# the yes-or-no of a hidden walk: its fourth-degree part, read against the second lattice
def magnus(w):
    r = {(): 1}
    for x in w:
        i = abs(x); f = {(): 1, (i,): 1} if x > 0 else {(i,)*k: (-1)**k for k in range(5)}
        r = mul(r, f)
    return r
def kind(w):
    m = magnus(w); low = {k: v for k, v in m.items() if 0 < len(k) < 4}
    assert not low, low
    c = sp.Matrix([coords(vec(m), Hid)]); q = c*C.inv()
    return 'even' if all(t.is_integer for t in q) else 'odd'
def red(w):
    o = []
    for x in w:
        if o and o[-1] == -x: o.pop()
        else: o.append(x)
    return tuple(o)
inv = lambda w: tuple(-x for x in reversed(w))
comm = lambda u, v: red(u+v+inv(u)+inv(v))
def kill(w, j):
    if j < 4: return red(tuple(x for x in w if abs(x) != j))
    sub = {3: (-2, -1), -3: (1, 2)}; o = []
    for x in w: o += list(sub.get(x, (x,)))
    return red(tuple(o))
hid = lambda w: all(kill(w, j) == () for j in (1, 2, 3, 4))
for nm, w in (("[[x1,x2],[x3,x4]]", comm(comm((1,), (2,)), comm((3,), (-3, -2, -1)))),
              ("[[x1,x2],[x1,x2x3]]", comm(comm((1,), (2,)), comm((1,), (2, 3))))):
    print("  ", nm, "hidden:", hid(w), "; kind:", kind(w))
# the shortest ones again, all 84
alt = {1: (1,), 2: (2,), 3: (3,), 4: (-3, -2, -1)}
ls = list(alt.values())+[inv(v) for v in alt.values()]
lev = {(): 0}; fr = [()]; by = collections.defaultdict(list); by[tuple(kill((), j) for j in (1, 2, 3, 4))].append(())
for d in range(1, 7):
    nx = []
    for w in fr:
        for l in ls:
            u = red(w+l)
            if u not in lev: lev[u] = d; nx.append(u); by[tuple(kill(u, j) for j in (1, 2, 3, 4))].append(u)
    fr = nx
el = set()
for v in by.values():
    for p, q in itertools.combinations(v, 2):
        if lev[p]+lev[q] == 12: e = red(p+inv(q)); el.add(min(e, inv(e)))
print("shortest hidden walks:", len(el), "; kinds:", dict(collections.Counter(kind(e) for e in el)),
      "; one of each:", {kind(e): e for e in sorted(el, key=len, reverse=True)})
