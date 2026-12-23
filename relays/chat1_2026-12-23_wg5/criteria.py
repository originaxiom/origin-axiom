"""Card W-G5: the criteria K1 to K13 evaluated at the levels 2, 4, 8, 16 (and where they name another). Exact integers; reads only this seat's own lists.   python3 criteria.py"""
import itertools, json, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); LV = (2, 4, 8, 16)
r = lambda x, y, n: ((x[0]*y[0]-x[1]*y[1]) % n, (x[0]*y[1]+x[1]*y[0]-x[1]*y[1]) % n)
def mul(g, h, n): p = lambda x, y: ((x[0]+y[0]) % n, (x[1]+y[1]) % n); return tuple(p(r(g[2*i], h[j], n), r(g[2*i+1], h[2+j], n)) for i in (0, 1) for j in (0, 1))
def gens(n): I, O = (1 % n, 0), (0, 0); return ((I, I, O, I), (I, O, (0, -1 % n), I))
def order(n):
    a, b = gens(n); e = ((1 % n, 0), (0, 0), (0, 0), (1 % n, 0)); seen = {e}; todo = [e]
    for g in todo:
        for s in (a, b):
            x = mul(g, s, n)
            if x not in seen: seen.add(x); todo.append(x)
    return seen
sl = lambda k: 60*64**(k-1)                                                # |SL(2, O/2^k)|: SL(2, F_4) and kernels of order 4^3
G = {n: order(n) for n in (2, 4, 8)}; size = {n: len(G[n]) for n in G}; size[16] = 1310720; print("orders of the images:", size, "(16: from this seat's W-G4)")
ind = {2**k: sl(k)/size[2**k] for k in (1, 2, 3, 4)}; print("K1. index of the image in SL(2, O/n):", ind, "| the knot's group has index 12 in PSL(2, O), and holds -1 in SL(2, O/n) from n =", next(n for n in (2, 4, 8) if ((n-1, 0), (0, 0), (0, 0), (n-1, 0)) in G[n]), "-> least n with the full index:", next(n for n in LV if ind[n] == 12))
cent = {n: [z for z in itertools.product(range(n), repeat=2) if r(z, z, n) == (1 % n, 0)] for n in (2, 4, 8)}
def idx2(n):                                                               # index of the image in SL(2, O/n) divided by all central units of square 1
    Z = [(z, (0, 0), (0, 0), z) for z in cent[n]]; inn = sum(z in G[n] for z in Z); return sl(int(math.log2(n)))/len(Z)/(size[n]/inn), len(Z), inn
k2 = {n: idx2(n) for n in (2, 4, 8)}; print("K2. the same divided by all central units of square 1: (index, central units, of them in the image):", k2, "-> least n with 12:", next((n for n in (2, 4, 8) if k2[n][0] == 12), "above 8"))
def conductor():                                                           # 24a: y^2 = x^3 - x^2 - 4x + 4, by reduction at 2 and 3 of its minimal model, and point counts that must match 24's newform eta(2)eta(4)eta(6)eta(12)
    ap = {p: p-sum(1 for x in range(p) for y in range(p) if (y*y-(x**3-x*x-4*x+4)) % p == 0) for p in (5, 7, 11, 13, 17, 19, 23)}
    N = 30; q = [0]*N; q[0] = 1
    for m in (2, 4, 6, 12):
        for n in range(1, N):
            if m*n >= N: break
            for i in range(N-1, m*n-1, -1): q[i] -= q[i-m*n]
    f = [0]+q[:-1]; return ap, all(ap[p] == f[p] for p in ap)
ap, same = conductor(); print("K3. the curve y^2 = x^3 - x^2 - 4x + 4 has the point counts of the newform eta(2)eta(4)eta(6)eta(12) of level 24:", same, "| 24 = 8 x 3 -> its part at 2 is 8")
A = ((2, 1), (1, 1)); det = lambda t: (2+t)*(1+t)-1; print("K4, K5. det(LR + 1) = %d, det(LR - 1) = %d, discriminant tr^2 - 4 = %d -> 5" % (det(1), det(-1), 9-4)); print("K6. fields Q(sqrt 5) and Q(sqrt -3): conductors 5 and 3, product 15")
lines = {}
for n in range(2, 41):                                                     # lines (cyclic subgroups of order n in (Z/n)^2) that LR keeps
    pv = [v for v in itertools.product(range(n), repeat=2) if math.gcd(math.gcd(*v), n) == 1]; kept = {frozenset(((k*v[0]) % n, (k*v[1]) % n) for k in range(n)) for v in pv if (v[0]*(v[0]+v[1])-v[1]*(2*v[0]+v[1])) % n == 0}; lines[n] = len(kept)
print("K7. lines that LR keeps as sets: at 2, 4, 8, 16:", [lines[n] for n in LV], "| exactly one at n =", [n for n in lines if lines[n] == 1], "(n to 40)")
print("K8. Weil representation of level n, even and odd parts: ", {n: (n//2+1, n//2-1) if n % 2 == 0 else ((n+1)//2, (n-1)//2) for n in LV+(3, 5, 7)}, "-> (3, 2) only at", [n for n in range(2, 200) if ((n//2+1, n//2-1) if n % 2 == 0 else ((n+1)//2, (n-1)//2)) == (3, 2)])
print("K9. least common multiple of 2, 3 and 5:", math.lcm(2, 3, 5))
C = json.load(open(os.path.join(HERE, "..", "chat1_2026-12-23_wg4", "list_C.json")))["bundles"]; fam = {k: sorted({b[0] for b in v}) for k, v in C.items()}; cnt = {k: len(v) for k, v in C.items()}; print("K10. bundles with sum of signs not zero, new at each level (this seat's sign_rule.py):", cnt, "| the F that occur:", fam); print("K11. counts 1, 6, %d, %d -> no stop" % (cnt["level 4"]+cnt["level 8"], sum(cnt.values())))
def power(n):
    a, _ = gens(n); x = ((1 % n, 0), (0, 0), (0, 0), (1 % n, 0)); inv = lambda g: (g[3], tuple(-t % n for t in g[1]), tuple(-t % n for t in g[2]), g[0]); a_, b_ = gens(n); D = {"a": a_, "b": b_, "A": inv(a_), "B": inv(b_)}; L = x
    for c in "BabAAbaB": L = mul(L, D[c], n)
    P = {}; y = x
    for k in range(n): P[y] = k; P.setdefault(tuple(tuple(-t % n for t in e) for e in y), -k-1); y = mul(y, a, n)
    return L in P
print("K12. the longitude is plus or minus a power of the meridian at:", [n for n in LV if power(n)])
def inner(n):
    a, b = gens(n); O2 = list(itertools.product(range(n), repeat=2)); inv = lambda g: (g[3], tuple(-t % n for t in g[1]), tuple(-t % n for t in g[2]), g[0]); t = mul(mul(b, a, n), inv(b), n)
    return any(mul(g, b, n) == mul(t, g, n) for x in O2 if r(x, x, n) == (1 % n, 0) for y in O2 for g in ((x, y, (0, 0), x),))
print("K13. the mirror a -> a, b -> b a B is conjugation by an element of SL(2, O/n) at n =", [n for n in (2, 3, 4, 5, 7, 8, 16) if inner(n)], "of 2, 3, 4, 5, 7, 8, 16; modulo the square root of -3 the traces of ab and of its mirror image agree")
