"""B2075, section 1a: which numbers D of further dimensions can matter have if a field T of SU(5) may run along the five?  Matter once, the even half of
the exterior algebra of the five, on a closed odd history with an axis of order n: T^(2n) = 1, and a state on which T is z has net hand 1 for z = 1,
-1 for z = -1, 0 else (B2071). Free of anomalies in D: with X = sum over the 16 states of hand * e^(charge), the parts of X of degree D/2 + 1, D/2 - 1,
D/2 - 3, ... all vanish (gauge, mixed, gravity's own: gravity's factor has a part in every even degree, and no two of them are alike). No data."""
from itertools import combinations, combinations_with_replacement, product
import sympy as sp
x = sp.symbols('x1:5'); X = list(x) + [-sum(x)]
states = [()] + [(i, j) for i, j in combinations(range(5), 2)] + [tuple(k for k in range(5) if k != i) for i in range(5)]        # even forms: none, two, four of the five
charged = states[1:]

def vector(p, d, basis={}):
    """the coefficients of a form of degree d in x1, ..., x4"""
    if d not in basis: basis[d] = [m for m in product(range(d + 1), repeat=4) if sum(m) == d]
    q = sp.Poly(p, *x).as_dict(); return [q.get(m, 0) for m in basis[d]]
P = {(c, d): vector(sp.expand(sp.Add(*[X[i] for i in c])**d) if c else sp.Integer(1 if d == 0 else 0), d) for c in states for d in range(9)}

print('1. The fifteen charges to the power d, on x1 + ... + x5 = 0: how many relations there are between them')
for d in range(2, 9):
    M = sp.Matrix([P[c, d] for c in charged]); N = M.T.nullspace()
    print('   d = %d: %2d relation(s)%s' % (d, len(N), ', all fifteen hands alike' if len(N) == 1 and len(set(N[0])) == 1 else ''))

def hands(e, m):
    z = [sum(e[i] for i in c) % m for c in states]
    return tuple(1 if k == 0 else -1 if 2*k == m else 0 for k in z)
def free(h, D):
    return all(not any(sum(a*v[k] for a, v in zip(h, (P[c, d] for c in states)) if a) for k in range(len(P[(), d]))) for d in range(D//2 + 1, -1, -2))
print('2. Every field along the run that closes, and every even D up to 14: something charged stands and there is no anomaly')
for n in range(1, 7):
    m = 2*n; T = [e for e in combinations_with_replacement(range(m), 5) if sum(e) % m == 0]; seen = {}
    for e in T: seen.setdefault(hands(e, m), []).append(e)
    good = {D: [e for h in seen for e in seen[h] if any(h[1:]) and free(h, D)] for D in range(2, 15, 2)}
    print('   axis of order %d, %3d fields: ' % (n, len(T)) + '; '.join('D = %d: %d' % (D, len(g)) for D, g in good.items() if g) + ('   (D = 4: T = 1; D = 2: T with the phases %s of a half turn)' % (sorted(good[2])[0],) if n == 1 else ''), '| and with nothing charged standing: %d' % sum(len(seen[h]) for h in seen if not any(h[1:])))
    assert good[4] == [(0,)*5] and not any(good[D] for D in (6, 8, 10, 12, 14))
