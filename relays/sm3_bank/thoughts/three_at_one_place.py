"""Three histories at one marked shape: which pair comparisons fit together,
and can each pair possibility be counted once by one list of joint placements?
Exact arithmetic, standard library.  --control: the last path is moved by half
a turn of the wrong kind (a comparison taken from another shape) -> exit 1."""
import sys
from fractions import Fraction as F
from itertools import product, permutations
CONTROL = "--control" in sys.argv
bad = []
def say(ok, text):
    print(("ok   " if ok else "FAIL ") + text)
    if not ok: bad.append(text)
def mul(A, B):
    a,b,c,d = A; e,f,g,h = B
    return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)
def det(A): return A[0]*A[3]-A[1]*A[2]
def inv(A):
    D = det(A); return (A[3]*D, -A[1]*D, -A[2]*D, A[0]*D)   # D = +-1
def norm(A):
    for v in A:
        if v: return A if v > 0 else tuple(-x for x in A)
def act(g, z):
    x, y = z; a,b,c,d = g
    if det(g) < 0: y = -y
    n = (c*x+d)**2 + (c*y)**2
    return (((a*x+b)*(c*x+d) + a*c*y*y)/n, det(g)*y/n)
def word(w):
    M = (1,0,0,1)
    for t in w: M = mul(M, (t,1,1,0))
    return M
def on_axis(M, z):
    a,b,c,d = M; x,y = z
    return c*(x*x+y*y)+(d-a)*x-b == 0
R = range(-9, 10)
ALL = [m for m in product(R, repeat=4) if abs(det(m)) == 1 and norm(m) == m]
def moves(z, w): return [g for g in ALL if act(g, z) == w]
def conj(g, M):  return mul(mul(g, M), inv(g))      # trace, hence direction, is kept
def B(M, N):
    """product of the traceless parts: >0 cosine, sign included"""
    t = F(M[0]+M[3], 2); u = F(N[0]+N[3], 2)
    m = (M[0]-t, M[1], M[2], M[3]-t); n = (N[0]-u, N[1], N[2], N[3]-u)
    return (m[0]*n[0]+m[1]*n[2]+m[2]*n[1]+m[3]*n[3])/2
def sign(x): return (x > 0)-(x < 0)

print("A. the small input")
p = (F(5,2), F(3,2)); q = (F(-1,5), F(3,5))
W = [(3,), (1,3,2), (1,1,2)]; P = [p, q, q]; M = []
for w, z in zip(W, P):
    c = [X for X in (word(w), word(w[::-1])) if on_axis(X, z)]
    say(bool(c), f"the axis of {w} goes through its marked point")
    M.append(c[0])
def triples(M, P):
    g = {(i,j): moves(P[i], P[j]) for i,j in ((0,1),(1,2),(0,2))}
    if CONTROL: g[0,2] = [mul((1,1,0,1), h) for h in g[0,2]]
    v = {k: [B(conj(h, M[k[0]]), M[k[1]]) for h in g[k]] for k in g}
    n = [B(X, X) for X in M]; out = []
    for a,b,c in product(*(range(len(g[k])) for k in ((0,1),(1,2),(0,2)))):
        joint = norm(mul(g[1,2][b], g[0,1][a])) == norm(g[0,2][c])
        x,y,z = v[0,1][a], v[1,2][b], v[0,2][c]
        gram = n[0]*n[1]*n[2]+2*x*y*z-n[0]*y*y-n[1]*z*z-n[2]*x*x
        # the same with undirected lines: only the sizes of the cosines kept
        lines = [n[0]*n[1]*n[2]+2*s*abs(x*y*z)-n[0]*y*y-n[1]*z*z-n[2]*x*x for s in (1,-1)]
        out.append((a,b,c,joint,gram,lines))
    return g, v, n, out
g, v, n, T = triples(M, P)
S = len(moves(p, p))
for k in v:
    c2 = [sign(x)*x*x/(n[k[0]]*n[k[1]]) for x in v[k]]
    print(f"     pair {W[k[0]]} {W[k[1]]}: {len(g[k])} comparisons, cos|cos| = {[str(c) for c in c2]}")
    say(len(set(v[k])) == len(g[k]) and all(abs(c) < 1 for c in c2), "     they differ and the paths cross")
J = [t for t in T if t[3]]
say(S == 2 and len(T) == 8 and len(J) == 4, f"moves keeping the shape: {S}; triples {len(T)}, joint {len(J)}")
say(all((t[4] == 0) == t[3] for t in T), "directed angles: determinant zero exactly at the joint triples")
L = [t for t in T if 0 in t[5]]
say(all(0 in t[5] for t in J), "undirected: every joint triple still passes")
print(f"     undirected: {len(L)} of {len(T)} pass the test, {len(J)} of them joint")

print("B. each pair possibility counted once")
def table(perms):
    e = list(perms); ix = {x:i for i,x in enumerate(e)}
    return [[ix[tuple(a[b[i]] for i in range(len(a)))] for b in e] for a in e]
G = {"1 move": table([(0,)]),
     "mirror, 2 moves": table([(0,1),(1,0)]),
     "without exchange, 3 moves": table([(0,1,2),(1,2,0),(2,0,1)]),
     "fourfold, 4 moves (no turn of order 4)": table([(0,1,2,3),(1,0,3,2),(2,3,0,1),(3,2,1,0)]),
     "sixfold, 6 moves": table(permutations(range(3)))}
def rel(t, a, b):                       # a^-1 b : the comparison seen between two frames
    return next(x for x in range(len(t)) if t[a][x] == b)
def most(t):
    """largest number of histories one list of n joint placements can serve"""
    n = len(t); r = [[rel(t,a,b) for b in range(n)] for a in range(n)]
    e = next(x for x in range(n) if all(t[x][y] == y for y in range(n)))
    fits = lambda f, h: len({r[f[i]][h[i]] for i in range(n)}) == n
    # placement number i: first history in frame e, second in frame i, the others free
    second = tuple(range(n))
    good = [h for h in permutations(range(n)) if fits(second, h)] if n > 1 else []
    def grow(have, pool):
        m = len(have)
        for i,h in enumerate(pool):
            m = max(m, grow(have+[h], [x for x in pool[i+1:] if fits(h, x)]))
        return m
    return (2+grow([], good) if n > 1 else None), len(good)
res = {}
for name, t in G.items():
    if len(t) == 1: print(f"     {name}: any number of histories, nothing to choose"); continue
    res[len(t)] = most(t)
    print(f"     {name}: {res[len(t)][1]} lists for three; serves at most {res[len(t)][0]} histories")
say(res[2] == (2,0), "mirror: no list for three")
say(res[6] == (2,0), "sixfold: no list for three")
say(res[4][1] > 0 and res[4][0] == 4, "fourfold: a list exists, for up to four histories")
say(res[3][1] > 0 and res[3][0] == 3, "three moves: a list exists")
# mirror: the weights on the four joint placements are forced
def solve(A, b):
    A = [list(map(F,r))+[F(x)] for r,x in zip(A,b)]; r = 0; m = len(A[0])-1
    for c in range(m):
        k = next((i for i in range(r,len(A)) if A[i][c]), None)
        if k is None: return None
        A[r],A[k] = A[k],A[r]; A[r] = [x/A[r][c] for x in A[r]]
        for i in range(len(A)):
            if i != r: A[i] = [x-A[i][c]*y for x,y in zip(A[i],A[r])]
        r += 1
    return None if any(x[-1] for x in A[r:]) else [A[i][-1] for i in range(m)]
j4 = [(a,b,c) for a,b,c,o,*_ in T if o]
if len(j4) == 4:
    w = solve([[int(t[s]==x) for t in j4] for s in range(3) for x in range(2)], [1]*6)
    say(w == [F(1,2)]*4, f"mirror: the only weights, negative ones allowed, are {[str(x) for x in w]}")
# sixfold: counted twice
def twice(t):
    n = len(t); r = [[rel(t,a,b) for b in range(n)] for a in range(n)]
    col = [2]*n; colr = [2]*n
    def go(i, k, last):
        if i == n: return True
        if k == 2: return go(i+1, 0, 0)
        for b in range(last, n):
            x = r[i][b]
            if col[b] and colr[x]:
                col[b] -= 1; colr[x] -= 1
                if go(i, k+1, b): return True
                col[b] += 1; colr[x] += 1
        return False
    return go(0,0,0)
say(twice(G["mirror, 2 moves"]) and twice(G["sixfold, 6 moves"]), "counted twice, mirror and sixfold have a list too")

print("C. four real histories at the fourfold shape")
i0 = (F(0), F(1)); St = moves(i0, i0)
say(len(St) == 4 and all(norm(mul(s,s)) == (1,0,0,1) for s in St), f"moves keeping it: {St}")
H = [(1,), (2,), (3,), (1,2,1)]; N = [word(h) for h in H]
say(all(on_axis(X, i0) for X in N), f"{H} all go through it")
ok = all(len({B(conj(s, N[a]), N[b]) for s in St}) == 4 for a in range(4) for b in range(a))
say(ok, "every pair: four comparisons, four different angles")
found = None
for h2, h3 in product(permutations(range(4)), repeat=2):
    F4 = [(0,0,0,0)[:0] + (0, k, h2[k], h3[k]) for k in range(4)]
    if all(len({B(conj(St[x[a]], N[a]), conj(St[x[b]], N[b])) for x in F4}) == 4
           for a in range(4) for b in range(a)): found = F4; break
say(found is not None, f"four joint placements give each of the six pairs each of its angles once: {found}")
print("DECISIVE:", "all hold" if not bad else f"{len(bad)} fail")
sys.exit(1 if bad else 0)
