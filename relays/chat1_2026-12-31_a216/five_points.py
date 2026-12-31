"""A216: the space of five points on a sphere, beside the record's two letters. Exact; no data; no waves."""
import itertools, collections
from fractions import Fraction as Fr
import sympy as sp

# ---------- free group words: tuples of nonzero ints
def red(w):
    o = []
    for x in w:
        if o and o[-1] == -x: o.pop()
        else: o.append(x)
    return tuple(o)
def inv(w): return tuple(-x for x in reversed(w))
def app(f, w):
    o = []
    for x in w: o += list(f[x-1] if x > 0 else inv(f[-x-1]))
    return red(o)
def comp(f, g): return tuple(app(f, w) for w in g)      # first g, then f put in: (f o g)(x) = f(g(x))
a, b = (1,), (2,)
I2 = (a, b)

print("1. THE MOVES ON TWO LETTERS ARE BRAIDS OF FOUR STRANDS")
base = {'a:ab': ((1, 2), b), 'a:ba': ((2, 1), b), 'b:ab': (a, (1, 2)), 'b:ba': (a, (2, 1))}
def finv(f):
    for x in ({**base}).values(): pass
    return None
S = {}
for n, f in base.items(): S[n] = f
S['a:aB'] = ((1, -2), b); S['a:Ba'] = ((-2, 1), b); S['b:Ab'] = (a, (-1, 2)); S['b:bA'] = (a, (2, -1))
trip = []
for x, y, z in itertools.permutations(S, 3):
    X, Y, Z = S[x], S[y], S[z]
    if x < z and comp(X, Z) == comp(Z, X) and comp(X, comp(Y, X)) == comp(Y, comp(X, Y)) \
       and comp(Z, comp(Y, Z)) == comp(Y, comp(Z, Y)): trip.append((x, y, z))
print("   triples of shears with the braid relations of four strands:", len(trip), trip[:3])
t = next(q for q in trip if q[0][0] == q[2][0] and q[0] != q[2])
s1, s2, s3 = (S[k] for k in t); print("   taken:", t)
c = comp(s1, comp(s2, s3)); c4 = comp(comp(c, c), comp(c, c)); print("   (s1 s2 s3)^4 acts as nothing:", c4 == I2)
invs = {}
for p in S:
    for q in S:
        if comp(S[p], S[q]) == I2: invs[p] = q
gens = {k: S[k] for k in t}; gens.update({'-'+k: S[invs[k]] for k in t})
seen = {I2}; fr = [I2]
for d in range(6):
    nx = []
    for g in fr:
        for h in gens.values():
            u = comp(g, h)
            if u not in seen: seen.add(u); nx.append(u)
    fr = nx
print("   all eight shears are among short products of the three:", all(v in seen for v in S.values()))

print("2. INDEX IN THE MOVES OF FIVE POINTS")
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup
F, x1, x2, x3, x4 = free_group("x1,x2,x3,x4")
R = [x1*x2*x1*(x2*x1*x2)**-1, x2*x3*x2*(x3*x2*x3)**-1, x3*x4*x3*(x4*x3*x4)**-1, x1*x3*x1**-1*x3**-1,
     x1*x4*x1**-1*x4**-1, x2*x4*x2**-1*x4**-1, x1*x2*x3*x4*x4*x3*x2*x1, (x1*x2*x3*x4)**5]
G = FpGroup(F, R)
print("   cosets of <x1,x2,x3>:", len(G.coset_enumeration([x1, x2, x3], max_cosets=5000).table))
print("   the count of the space, two ways: torus with place", Fr(-1, 12)*(-1), "; five points over 24:", Fr(2, 24))

print("3. TWO DIFFERENT GROUPS OF 24")
# mod 2 pictures: maps of the four half places v -> M v + t ; M = action on letters mod 2, t from inner part.
def perm4(w): return w
P = {1: (1, 0, 2, 3), 2: (0, 2, 1, 3), 3: (0, 1, 3, 2)}            # s_i exchanges points i, i+1
def pm(p, q): return tuple(p[i] for i in q)                        # p after q
def pinv(p): r = [0]*len(p); [r.__setitem__(v, i) for i, v in enumerate(p)]; return tuple(r)
names = {1: s1, 2: s2, 3: s3, -1: S[invs[t[0]]], -2: S[invs[t[1]]], -3: S[invs[t[2]]]}
Pp = {**P, **{-k: pinv(v) for k, v in P.items()}}
# walk of the place = inner automorphism; find words for conj by a and by b
def conj(w): return (red(w + a + inv(w)), red(w + b + inv(w)))
want = {conj(a): 'round a', conj(b): 'round b', conj((1, 2)): 'round ab'}
q = collections.deque([(I2, (0, 1, 2, 3), ())]); vis = {I2}; found = {}
while q and len(found) < 3:
    g, p, w = q.popleft()
    if g in want and g not in found: found[g] = (p, w)
    if len(w) > 7: continue
    for k in names:
        u = comp(g, names[k])
        if u not in vis: vis.add(u); q.append((u, pm(p, Pp[k]), w+(k,)))
for g, (p, w) in found.items(): print("   the place walks", want[g], ": word", w, "exchanges the four points as", p)
# the cube at the common point: linear parts of trace maps at x=y=z=0
x, y, z = sp.symbols('x y z')
def tr(w):
    w = list(w)
    A = {1: sp.Matrix([[x, -1], [1, 0]])}
    return None
# x=trA, y=trB, z=trAB ; a->ab : (z, y, yz-x) ; b->ab: (x, z, xz-y)
J = {'a:ab': sp.Matrix([[0, 0, 1], [0, 1, 0], [-1, 0, 0]]), 'b:ab': sp.Matrix([[1, 0, 0], [0, 0, 1], [0, -1, 0]])}
def order(M):
    n, X = 1, M
    while X != sp.eye(3): X = X*M; n += 1
    return n
grp = {tuple(sp.eye(3))}; fr = [sp.eye(3)]
while fr:
    X = fr.pop()
    for M in J.values():
        Y = X*M
        if tuple(Y) not in grp: grp.add(tuple(Y)); fr.append(Y)
print("   at the common point the two moves turn a cube: order of the group", len(grp), "; each move has order",
      [order(M) for M in J.values()], "; on the four points each has order 2, and the walks of the place are not nothing")

print("4. THE CLOSED SPACE")
sgn = [1, -1, -1, -1, -1]
dot = lambda u, v: sum(s*p*q for s, p, q in zip(sgn, u, v))
E = lambda i: tuple(1 if j == i else 0 for j in range(5))
sub = lambda u, v: tuple(p-q for p, q in zip(u, v))
K = (-3, 1, 1, 1, 1); H = E(0)
rng = range(-3, 4)
lines = [v for v in itertools.product(rng, repeat=5) if dot(v, v) == -1 and dot(v, K) == -1]
con = [v for v in itertools.product(rng, repeat=5) if dot(v, v) == 0 and dot(v, K) == -2]
roots = [v for v in itertools.product(rng, repeat=5) if dot(v, v) == -2 and dot(v, K) == 0]
corners = [(p, q) for p, q in itertools.combinations(lines, 2) if dot(p, q) == 1]
print("   edges", len(lines), "corners", len(corners), "families", len(con), "roots", len(roots))
# each edge = the pair of families in whose broken members it does NOT lie: dot(line, conic) = 0 or 1
pairs = {l: tuple(i for i, f in enumerate(con) if dot(l, f) == 1) for l in lines}
print("   each edge meets this many families crosswise:", collections.Counter(len(v) for v in pairs.values()),
      "; the pairs are all different:", len(set(pairs.values())) == 10)
print("   corner = two pairs with nothing in common:", all(not set(pairs[p]) & set(pairs[q]) for p, q in corners),
      "; so each corner names 2+2+1 of the five; count", len(corners))
sr = [sub(con[i], con[i+1]) for i in range(4)]
print("   chain of the lattice:", [[-dot(u, v) for v in sr] for u in sr])
g5 = set()
for r in roots:
    refl = lambda v: tuple(p+dot(v, r)*q for p, q in zip(v, r))
    g5.add(tuple(con.index(refl(f)) for f in con))
grp5 = {tuple(range(5))}; fr = [tuple(range(5))]
while fr:
    p = fr.pop()
    for q in g5:
        u = pm(p, q)
        if u not in grp5: grp5.add(u); fr.append(u)
print("   the lattice's turnings exchange the five families in", len(grp5), "ways")
print("   K.K =", dot(K, K), "; ways round: 1,5,1 -> count", 7, "; plus minus", 1, 4, "-> difference", 1-4)
print("   chi of m times K:", [1 + 5*m*(m-1)//2 for m in range(0, 5)])
print("   a run of the whole returns how many of the five points, over all 120:",
      sorted(collections.Counter(sum(p[i] == i for i in range(5)) for p in itertools.permutations(range(5))).items()),
      "mean", Fr(sum(sum(p[i] == i for i in range(5)) for p in itertools.permutations(range(5))), 120))

print("6. THE MEETING WITH THE MIRROR IMAGE")
orders = {min([tuple((o[(s+e*i) % 5]) for i in range(5)) for s in range(5) for e in (1, -1)])
          for o in itertools.permutations(range(5))}
print("   rooms (orders of five on a circle):", len(orders), "; walls each 5, each wall shared by 2 at a corner of 4:",
      "faces", 12, "sides", 12*5//2, "corners", 12*5//4, "-> count", 12-30+15)
r5 = sp.sqrt(5); phi = (1+r5)/2
co = [sp.expand_complex(sp.exp(2*sp.pi*sp.I*k/5)) for k in range(5)]
def cr(p): return (p[0]-p[2])*(p[1]-p[3])/((p[0]-p[3])*(p[1]-p[2]))
def jinv(l): return sp.nsimplify(sp.simplify(256*(l*l-l+1)**3/(l*l*(1-l)**2)))
js = []
for i in range(5):
    pts = [co[k] for k in range(5) if k != i]
    l = complex(sp.N(cr(pts), 40)); js.append(256*(l*l-l+1)**3/(l*l*(1-l)**2)); 
print("   middle of a room: the five shadows' shapes, number j:", [round(v.real, 9) for v in js],
      "; with the golden number exactly:", sp.simplify(256*(phi**2-phi+1)**3/(phi**2*(1-phi)**2)))
# all places where the five shadows have one j: solve in the open space x3=0,x4=1,x5=inf, points u,v
u, v = sp.symbols('u v')
def J5(P):
    out = []
    for i in range(5):
        q = [P[k] for k in range(5) if k != i]
        if None in q:
            q = [w for w in q if w is not None]; l = sp.together((q[0]-q[2])/(q[1]-q[2]))
        else: l = sp.together(cr(q))
        n, d = sp.fraction(l); out.append(((n*n-n*d+d*d)**3, n*n*d*d*(n-d)**2))
    return out
JJ = J5([u, v, sp.Integer(0), sp.Integer(1), None])
eqs = [sp.factor(JJ[i][0]*JJ[i+1][1]-JJ[i+1][0]*JJ[i][1]) for i in range(4)]
bad = [u, v, u-1, v-1, u-v]
fac = []
for e in eqs:
    fs = [f for f, m in sp.factor_list(e)[1] if all(sp.expand(f-b) != 0 and sp.expand(f+b) != 0 for b in bad)]
    fac.append(fs)
sols = set(); curves = set()
for choice in itertools.product(*fac):
    try: g = sp.groebner(choice, u, v, order='lex')
    except Exception as ex: print('   ?', ex); continue
    if g.exprs == [1]: continue
    if not g.is_zero_dimensional: curves.add(tuple(map(str, g.exprs))); continue
    pu = sp.Poly(g.exprs[-1], v)
    for vv in pu.nroots(n=30, maxsteps=200):
        eqsu = [sp.Poly(h.subs(v, vv), u) for h in g.exprs[:-1]]
        for uu in eqsu[0].nroots(n=30, maxsteps=200):
            if all(abs(sp.N(c_.subs({u: uu, v: vv}))) < 1e-12 for c_ in choice) and \
               all(abs(sp.N(b_.subs({u: uu, v: vv}))) > 1e-9 for b_ in bad):
                sols.add((complex(round(sp.re(uu), 10), round(sp.im(uu), 10)),
                          complex(round(sp.re(vv), 10), round(sp.im(vv), 10))))
print("   places where all five shadows have one shape:", len(sols), "; whole curves of them:", len(curves))
vals = collections.Counter()
for uu, vv in sols:
    n, d = JJ[0]; val = complex(n.subs({u: uu, v: vv})/d.subs({u: uu, v: vv})) * 256
    vals[(round(val.real, 4), round(val.imag, 4))] += 1
print("   by the common j:", dict(vals))
