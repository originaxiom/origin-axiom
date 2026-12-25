"""Main's own look at the closed odd histories as spaces, with its own set-up. A run is a word of adds L with an odd number m of swaps: L^a1 P L^a2 P ... L^am P. Done twice it is L^a1 R^a2 L^a3 ... (R = P L P), a bundle of the
punctured torus. Closing along T T with an axis of order n is filling its end along the curve that meets the fibre once and stands square on it, n times. Volumes and kinds of solution from SnapPy. No data."""
import itertools, snappy, warnings
warnings.filterwarnings('ignore')
def necklaces(total, m):
    """(a1..am), each >= 0, sum = total, one for each rotation class, primitive or not"""
    seen = set()
    for a in itertools.product(range(total + 1), repeat=m):
        if sum(a) != total: continue
        k = min(a[i:] + a[:i] for i in range(m))
        if k not in seen: seen.add(k); yield k
def mat(a):
    M = ((1, 0), (0, 1)); mul = lambda A, B: tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
    for x in a: M = mul(mul(M, ((1, x), (0, 1))), ((0, 1), (1, 0)))
    return M
def turn(a):                                                                              # the order of the run on the three parities
    M = mat(a); k, N = 1, tuple(tuple(x % 2 for x in r) for r in M); P = N
    while P != ((1, 0), (0, 1)): P = tuple(tuple(sum(P[i][j]*N[j][l] for j in (0, 1)) % 2 for l in (0, 1)) for i in (0, 1)); k += 1
    return k
def edge(M):
    """the edge of the fibre: the one curve along which filling leaves the first homology infinite"""
    import math
    for p, q in sorted(itertools.product(range(-6, 7), repeat=2), key=lambda x: abs(x[0]) + abs(x[1])):
        if (p, q) != (0, 0) and math.gcd(p, q) == 1 and (p > 0 or (p == 0 and q > 0)):
            N = M.copy(); N.dehn_fill((p, q))
            if N.homology().betti_number() == 1: return (p, q)
    raise ValueError
rows = []
for total in range(1, 9):
    for m in (1, 3, 5, 7):
        if m > total: continue
        for a in necklaces(total, m):
            if 0 in a: continue                                                           # two swaps in a row are nothing: counted with fewer swaps
            w = ''.join(('L' if i % 2 == 0 else 'R')*x for i, x in enumerate(a + a)); t = abs(mat(a)[0][0] + mat(a)[1][1]); rows.append((a, w, t, turn(a)))
print('odd runs of up to eight adds:', len(rows), '; by the turn of the cube:', {k: sum(1 for r in rows if r[3] == k) for k in (1, 2, 3)})
out = []
for a, w, t, n in rows:
    M = snappy.Manifold('b++' + w); l = edge(M); G = None
    for p, q in itertools.product(range(-8, 9), repeat=2):                                 # the curve that meets l once and is square on it
        if abs(p*l[1] - q*l[0]) == 1:
            mer, lon = [complex(x) for x in M.cusp_translations()[0]]; c = p*mer + q*lon; d = l[0]*mer + l[1]*lon
            if abs((c/d).real) < 1e-6: G = (p, q, abs(c))
    if G is None: out.append((a, t, n, 'no square curve', None)); continue
    F = M.copy(); F.dehn_fill((n*G[0], n*G[1])); best = (0, None)
    for _ in range(12):
        s, v = F.solution_type(), float(F.volume())
        if s == 'all tetrahedra positively oriented': best = (v, s); break
        if best[1] is None or v > best[0]: best = (v, s)
        F.randomize()
    out.append((a, t, n, best[1], round(best[0], 5)))
good = [r for r in out if r[3] == 'all tetrahedra positively oriented']; rest = [r for r in out if r[3] != 'all tetrahedra positively oriented']
[print('   every positive one: swaps between adds %-18s axis %d  volume found %s' % (r[0], r[2], r[4])) for r in good]; print('closed with the least axis: %d of %d with a positive hyperbolic solution; the smallest volumes: %s' % (len(good), len(out), sorted((r[4], r[0], r[2]) for r in good)[:5])); print('the others:'); [print('   swaps between adds %-18s trace %3d axis %d  %s  volume found %s' % (r[0], r[1], r[2], r[3], r[4])) for r in rest]
