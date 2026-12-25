"""The SM seat's section 7, by other lines: the changes of the letters, theta_a -> something of the exterior algebra of the five, as SU(5) sees them; the anomaly of every piece; which sets of pieces can stand; and
what is left if the measure has to stand as well.  Whole numbers."""
import itertools, collections
N = 5
half = lambda par: [c for k in range(par, N + 1, 2) for c in itertools.combinations(range(N), k)]
wt = lambda c, a=None: tuple(int(i in c) - int(i == a) for i in range(N))
def norm(w): m = w[-1]; return tuple(v - m for v in w)                               # weights of SU(5): five whole numbers up to a common one
def dominant(ws): return [w for w in ws if all(w[i] >= w[i + 1] for i in range(N - 1))]
def dim(l):                                                                          # Weyl
    n = d = 1
    for i in range(N):
        for j in range(i + 1, N): n *= l[i] - l[j] + j - i; d *= j - i
    return n//d
def character(l):
    """weights with multiplicity, by semistandard tableaux of shape l"""
    out = collections.Counter(); rows = [r for r in l if r]
    def fill(k, col, prev, cur, cnt):
        if k == len(rows): out[tuple(cnt)] += 1; return
        if col == rows[k]: fill(k + 1, 0, cur, [], cnt); return
        lo = cur[-1] if cur else 0
        if prev is not None: lo = max(lo, prev[col] + 1)
        for v in range(lo, N): c = list(cnt); c[v] += 1; fill(k, col + 1, prev, cur + [v], c)
    fill(0, 0, None, [], [0]*N); return collections.Counter({norm(w): m for w, m in out.items()})
def pieces(ws):
    c = collections.Counter(norm(w) for w in ws); out = []
    while +c:
        top = max(dominant(list((+c).keys())), key=lambda w: (sum((N - i)*w[i] for i in range(N)), w)); l = norm(top); l = tuple(v - min(l) for v in l); ch = character(l); out.append(l); c.subtract(ch); assert min(c.values()) >= 0
    return out
def cubic(l, q=(1, 2, -3, 0, 0)): five = sum(v**3 for v in q); s = sum(m*sum(a*b for a, b in zip(w, q))**3 for w, m in character(l).items()); assert s % five == 0; return s//five
name = lambda l: '%d%s' % (dim(l), '' if (sum(l) % 5) in (1, 2, 0) else 'b')
for par, say in ((0, 'even'), (1, 'odd')):
    ws = [wt(c, a) for c in half(par) for a in range(N)]; P = pieces(ws); A = {i: cubic(l) for i, l in enumerate(P)}
    print('the letters go to the %s half: %d states =' % (say, len(ws)), ' + '.join('%s (%s, anomaly %d)' % (dim(l), ''.join(map(str, l)), A[i]) for i, l in enumerate(P)), '| together', sum(A.values()))
    free = [S for k in range(1, len(P) + 1) for S in itertools.combinations(range(len(P)), k) if sum(A[i] for i in S) == 0]; print('   sets of pieces with no anomaly:', [[dim(P[i]) for i in S] for S in free])
    # the measure: the divergence of theta_a -> S_a is the sum of dS_a/dtheta_a, a map onto the other half less its top or bottom
    tr = [wt(c) for c in half(1 - par) if len(c) < N]; T = pieces(tr); R = list(P); [R.remove(t) for t in T]; B = [cubic(l) for l in R]
    print('   what the divergence sees: %s, anomaly %s; what keeps the measure:' % ([dim(l) for l in T], [cubic(l) for l in T]), [(dim(l), b) for l, b in zip(R, B)], '| sets of these with no anomaly:', [S for k in range(1, len(R) + 1) for S in itertools.combinations(range(len(R)), k) if sum(B[i] for i in S) == 0])
print('a generation, the places\' changes: anomaly', sum(cubic(l) for l in pieces([wt(c) for c in half(0)])))
