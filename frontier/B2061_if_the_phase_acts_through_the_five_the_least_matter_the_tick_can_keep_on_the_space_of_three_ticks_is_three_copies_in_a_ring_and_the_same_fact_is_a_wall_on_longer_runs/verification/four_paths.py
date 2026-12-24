"""The runs that leave the cube unturned, all of them: the kernel K of the moves' action on the common point, in GL(2,Z)/+-1 (index 24). Exact.
1. K is free; its first homology, with the action of the 24 rotations on it.   2. The shortest odd classes of K: how many, and their sum.   3. Phases of K that the moves keep."""
import itertools
from fractions import Fraction as Q
def mul(a, b): return (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3], a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3])
def inv(a): d = a[0]*a[3]-a[1]*a[2]; return (a[3]*d, -a[1]*d, -a[2]*d, a[0]*d)
def pm(a): return max(a, tuple(-x for x in a))
det = lambda a: a[0]*a[3]-a[1]*a[2]
L, R_, P, I = (1,1,0,1), (1,0,1,1), (0,1,1,0), (1,0,0,1)
# the moves on the common point: rotations of the cube as signed permutation matrices of the units (i, j, k). A move is an automorphism of the free group: images of a and b
def q(x, y):                                                      # product of unit quaternions given as (index, sign), index 0 = 1
    t = {(1,2):(3,1),(2,3):(1,1),(3,1):(2,1),(2,1):(3,-1),(3,2):(1,-1),(1,3):(2,-1)}
    if x[0] == 0: return (y[0], x[1]*y[1])
    if y[0] == 0: return (x[0], x[1]*y[1])
    if x[0] == y[0]: return (0, -x[1]*y[1])
    k, s = t[(x[0], y[0])]; return (k, s*x[1]*y[1])
def rot(ia, ib):                                                  # the rotation taking i -> ia, j -> ib, k -> ia ib
    im = [ia, ib, q(ia, ib)]; M = [[0]*3 for _ in range(3)]
    for c, (k, s) in enumerate(im): M[k-1][c] = s
    return tuple(map(tuple, M))
i, j = (1, 1), (2, 1)
# the automorphisms that keep the loop round the puncture, [a, b], up to its sense: L: a -> a, b -> b a;  R: a -> a b, b -> b;  P: exchange (so P L P = R)
gens = {'L': (L, rot(i, q(j, i))), 'R': (R_, rot(q(i, j), j)), 'P': (P, rot(j, i))}
def mm(A, B): return tuple(tuple(sum(A[r][k]*B[k][c] for k in range(3)) for c in range(3)) for r in range(3))
ID3 = ((1,0,0),(0,1,0),(0,0,1))
# automorphisms compose contravariantly on states: find which order makes (matrix, rotation) a homomorphism, by the relations of the group
def words(n): return itertools.product('LRP', repeat=n)
def act(w, order):
    A, M = I, ID3
    for x in w: A = mul(A, gens[x][0]); M = mm(M, gens[x][1]) if order else mm(gens[x][1], M)
    return pm(A), M
for order in (0, 1):
    seen = {}; ok = True
    for n in range(0, 8):
        for w in words(n):
            A, M = act(w, order)
            if seen.setdefault(A, M) != M: ok = False; break
        if not ok: break
    print('composition', order, ': the rotation depends on the matrix only:', ok, '; matrices seen', len(seen), '; rotations', len(set(seen.values())))
    if ok: ORDER = order
rho = lambda w: act(w, ORDER)
# coset representatives and Schreier generators of K
G = [(pm(gens[x][0]), gens[x][1], x) for x in 'LRP'] + [(pm(inv(gens[x][0])), tuple(zip(*gens[x][1])), x.lower()) for x in 'LRP']
rep = {ID3: I}; todo = [ID3]; mult = (lambda M, g: mm(M, g)) if ORDER else (lambda M, g: mm(g, M))
while todo:
    M = todo.pop(0)
    for A, g, _ in G:
        N = mult(M, g)
        if N not in rep: rep[N] = pm(mul(rep[M], A)); todo.append(N)
print('the 24 rotations:', len(rep))
# abelianisation of K as cohomology: homomorphisms K -> Q are cocycles on the Schreier graph. Edges (M, x) for x in L, R, P; relations of GL(2,Z)/+-1 lifted to every vertex
idx = {(M, x): n for n, (M, x) in enumerate(itertools.product(rep, 'LRP'))}
GX = {x: gens[x][1] for x in 'LRP'}
rel = ['PP', 'PLPr', 'LrLLrL', 'LrLRlR']                          # P^2 = 1, P L P = R, (L R^-1 L)^2 = 1 up to sign, L R^-1 L = R^-1 L R^-1
def check(w):
    A = I
    for x in w: A = mul(A, gens[x.upper()][0] if x.isupper() else inv(gens[x][0] if x in gens else gens[x.upper()][0]))
    return pm(A) == I
rel = [w for w in ('PP', 'PLPr', 'LrLLrL', 'LrLRlR') ]; print('relations hold in GL(2,Z)/+-1:', [(w, check(w)) for w in rel])
def path(M, w):
    row = [0]*len(idx)
    for x in w:
        if x.isupper(): row[idx[(M, x)]] += 1; M = mult(M, GX[x])
        else: X = x.upper(); M = mult(M, tuple(zip(*GX[X]))); row[idx[(M, X)]] -= 1
    return row, M
def rank_basis(rows, n):
    rows = [list(map(Q, r)) for r in rows]; piv = []; r = 0
    for c in range(n):
        p = next((k for k in range(r, len(rows)) if rows[k][c] != 0), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]; v = rows[r][c]; rows[r] = [x/v for x in rows[r]]
        for k in range(len(rows)):
            if k != r and rows[k][c] != 0: f = rows[k][c]; rows[k] = [x-f*y for x, y in zip(rows[k], rows[r])]
        piv.append(c); r += 1
        if r == len(rows): break
    return rows[:r], piv
R2 = [path(M, w)[0] for M in rep for w in rel]; assert all(path(M, w)[1] == M for M in rep for w in rel)
tree = {ID3}; cut = []; todo = [ID3]                              # a spanning tree: its edges set to 0
while todo:
    M = todo.pop(0)
    for x in 'LRP':
        N = mult(M, GX[x])
        if N not in tree: tree.add(N); todo.append(N); row = [0]*len(idx); row[idx[(M, x)]] = 1; cut.append(row)
n = len(idx); B, piv = rank_basis(R2 + cut, n); free = [c for c in range(n) if c not in piv]; print('rank of the first homology of K:', len(free))
hom = []                                                          # a basis of homomorphisms K -> Q
for f in free:
    v = [Q(0)]*n; v[f] = Q(1)
    for row, p in zip(B, piv): v[p] = -row[f]
    hom.append(v)
def cls(w, M=ID3):                                                # the class in Q^3 of a word that closes at M
    row, N = path(M, w); assert N == M, 'the word does not leave the cube unturned'
    return tuple(sum(a*b for a, b in zip(row, h)) for h in hom)
# the shortest odd classes: L P L P L P started at each of the 24 vertices (conjugates by the 24 rotations)
F3 = 'LPLPLP'; S = {}
for M in rep: S.setdefault(cls(F3, M), []).append(M)
print('the tick done three times, started from each of the 24 positions of the cube: %d different classes, each from %s positions' % (len(S), sorted(map(len, S.values()))))
C = list(S); print('  their sum:', tuple(sum(c[k] for c in C) for k in range(3)), '; rank', len(rank_basis(C, 3)[1]))
for w, name in (('LLLL', 'L four times'),):
    T = {}
    for M in rep: T.setdefault(cls(w, M), []).append(M)
    print(name, ':', len(T), 'classes; +- pairs:', sum(tuple(-x for x in c) in T for c in T))
    D = list(T)
    pairs = {tuple(a+b for a, b in zip(C[x], C[y])) for x in range(4) for y in range(x)} if len(C) == 4 else set(); print('  the sums of two of the four are exactly these classes:', pairs == set(D), len(pairs))
# 4. the shape: coordinates in which the six classes of L four times are +-2 along three axes
Dl = [c for c in T]; ax = []
for c in Dl:
    if tuple(-x for x in c) not in ax: ax.append(c)
A3 = [[ax[r][c]/2 for r in range(3)] for c in range(3)]            # columns: half the three axes
def solve3(M, v):
    det3 = lambda m: m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])
    d = det3(M); return tuple(det3([[v[r] if c == k else M[r][c] for c in range(3)] for r in range(3)])/d for k in range(3))
print('L four times     :', sorted(tuple(map(int, solve3(A3, c))) for c in T)); print('the tick 3 times :', sorted(tuple(map(int, solve3(A3, c))) for c in S))
# the 24 rotations on this space: conjugation by a coset path. The matrix of x -> g x g^-1 for the moves L, P and the tick, by where the classes from each position go
def action(x):
    im = {}
    for w in ('LLLL', 'LPLPLP'):
        for M in rep:
            u, v = solve3(A3, cls(w, mult(M, GX[x]))), solve3(A3, cls(w, M))
    # conjugating a closed path at the base: go back along x, then the path, then x: cls(X w x) at the base for w closed at the vertex reached
    cols = []
    for k in range(3):
        target = tuple(2 if r == k else 0 for r in range(3)); found = None
        for M in rep:
            if solve3(A3, cls('LLLL', M)) == target: found = M; break
        # a closed word at the base in this class: tree path to found, LLLL, back
        pathto = {ID3: ''}; todo = [ID3]
        while todo:
            m = todo.pop(0)
            for y in 'LRP':
                nn = mult(m, GX[y])
                if nn not in pathto: pathto[nn] = pathto[m] + y; todo.append(nn)
        w = pathto[found] + 'LLLL' + ''.join(z.lower() for z in reversed(pathto[found])); assert solve3(A3, cls(w)) == target
        cols.append([c/2 for c in solve3(A3, cls(x.lower() + w + x))] if mult(ID3, tuple(zip(*GX[x]))) in rep else None)
    return tuple(tuple(int(cols[c][r]) for c in range(3)) for r in range(3))
for x, name in (('L', 'L'), ('P', 'P')):
    M = action(x); tr = sum(M[k][k] for k in range(3)); print(name, 'acts on this space by', M, 'trace', tr, '; on the cube by trace', sum(GX[x][k][k] for k in range(3)))
