"""P-1008: how many bendings has each phase, on every evenly curved closed odd run up to a trace of 60?  Main's own way, which knows nothing of
the SM seat's formula: the room K is the run done twice and closed, its group and its shape from SnapPy with one generator for each face that is
glued and one short word for each edge, so that nothing grows; a bending is a class in H^1(K; the four directions of light and space, with a phase).
ALL phases of K are asked, t x t of them.  The run keeps t of these and turns t over; on each of these two bendings must stand, by the special points.
A pair beside the three is there if one of them has four.
python3 two_or_four.py PART PARTS   (six parts at once: a minute and a half)      python3 two_or_four.py first 8      ... plain: the control"""
import itertools, json, sys, warnings
warnings.filterwarnings('ignore')
import numpy as np, snappy
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
TABLE = next(p for a in HERE.parents for p in a.glob('B2144_*/verification/table_60.json'))
D = sorted((d for d in json.loads(TABLE.read_text()) if d['closed'] > 0), key=lambda d: d['trace'])


def word(ms):
    w, flip = '', False
    for m in ms*2: w += ('R' if flip else 'L')*m; flip = not flip
    return w


CUT, PLAIN = 1e-12, 'plain' in sys.argv        # plain: the control, the four directions left alone by the room; a phase that the run keeps has one step, so four times one
P = [np.array(m, complex) for m in ([[1, 0], [0, 1]], [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
def lorentz(g): h = g.conj().T; return np.array([[np.trace(P[i]@g@P[j]@h).real/2 for j in range(4)] for i in range(4)])


def last_two(E, t):
    """whole-number columns v, w that span the solutions of E x = 0 modulo t (the group of rounds is t x t)"""
    A = [[int(x) for x in r] for r in E]; k = len(A[0]); V = [[int(i == j) for j in range(k)] for i in range(k)]; r = 0; dia = []
    while r < min(len(A), k):
        c = [(abs(A[i][j]), i, j) for i in range(r, len(A)) for j in range(r, k) if A[i][j]]
        if not c: break
        _, i, j = min(c); A[r], A[i] = A[i], A[r]
        for M in (A, V):
            for row in M: row[r], row[j] = row[j], row[r]
        p = A[r][r]
        for i in range(r + 1, len(A)):
            q = A[i][r]//p
            if q: A[i] = [x - q*y for x, y in zip(A[i], A[r])]
        for j in range(r + 1, k):
            q = A[r][j]//p
            if q:
                for M in (A, V):
                    for row in M: row[j] -= q*row[r]
        if all(A[i][r] == 0 for i in range(r + 1, len(A))) and all(A[r][j] == 0 for j in range(r + 1, k)): dia.append(abs(p)); r += 1
    from math import gcd
    cols = []
    for j in range(k):
        d = dia[j] if j < len(dia) else 0; g = gcd(d, t)
        if g > 1: cols.append(([V[i][j]*(t//g) % t for i in range(k)], g))
    return cols


def room(ms, size):
    for i in range(120):
        M = snappy.ManifoldHP('b++' + word(ms))
        if i: M.randomize()
        M.dehn_fill((0, 1)); s = M.solution_type()
        if ('positively' in s or 'negatively' in s) and abs(float(M.volume()) - 2*size) < 1e-4:
            G = M.fundamental_group(False, False, False); gens = G.generators(); rel = [r for r in G.relators() if r]
            R = {}
            for g in gens: m = G.SL2C(g); A = lorentz(np.array([[complex(m[a, b]) for b in (0, 1)] for a in (0, 1)])); R[g] = A; R[g.swapcase()] = np.linalg.inv(A)
            yield M, gens, rel, R


def ask(d):
    ms, t = tuple(d['run']), d['trace']
    for M, gens, rel, R in room(ms, d['closed']):
        k = len(gens); far = 0; one = {g: i for i, g in enumerate(gens)}; big = max(np.abs(m).max() for m in R.values())
        def letters(r): return r if isinstance(r, (list, tuple)) else ([c for c in r] if all(len(g) == 1 for g in gens) else None)
        W = [letters(r) for r in rel]
        if None in W or big > (300 if d['trace'] < 45 else 3000): continue
        for w in W:
            T = np.eye(4)
            for c in w: T = T@R[c]
            far = max(far, np.abs(T - np.eye(4)).max())
        if far < 1e-7: break
    else: return None
    E = np.array([[sum((c == g) - (c == g.swapcase()) for c in w) for g in gens] for w in W]); cols = last_two(E, t); n = 1
    for _, g in cols: n *= g
    assert n == t*t, (cols and [g for _, g in cols], t)
    if PLAIN: R = {g: np.eye(4) for g in R}
    # for each relator the derivative is a sum of (matrix) x (monomial in the phase): lay it out once
    out = {}; worst, least = 0., 1.; S0 = np.zeros((4*len(W), 4*k), complex)
    terms = []
    for q, w in enumerate(W):
        T, ex = np.eye(4), np.zeros(k, int)
        for c in w:
            i = one[c] if c in one else one[c.swapcase()]
            if c in one: terms.append((q, i, T.copy(), ex.copy())); T = T@R[c]; ex[i] += 1
            else: T = T@R[c]; ex[i] -= 1; terms.append((q, i, -T.copy(), ex.copy()))
    EX = np.array([e for *_, e in terms])
    for m in itertools.product(*[range(g) for _, g in cols]):
        v = np.zeros(k, int)
        for a, (c, _) in zip(m, cols): v += a*np.array(c)
        z = np.exp(2j*np.pi*(v % t)/t); f = np.exp(2j*np.pi*((EX@v) % t)/t); S = S0.copy()
        for (q, i, T, _), h in zip(terms, f): S[4*q:4*q + 4, 4*i:4*i + 4] += h*T
        s = np.linalg.svd(S, compute_uv=False); s = np.concatenate([s, np.zeros(max(0, 4*k - len(s)))])/s[0]; rank = int((s > CUT).sum()); dim = 4*k - rank - 4; out[dim] = out.get(dim, 0) + 1      # four are the empty ones
        a = np.sort(s); worst = max(worst, a[dim + 3]); least = min(least, a[dim + 4])
    kept = 2*t - {'ring': 1, 'one stays, two change': 2, 'each kept': 4}[d['signs']]
    return dict(t=t, words=len(W), rounds=t*t, bendings=dict(sorted(out.items())), as_foretold=out.get(2, 0) == kept and not any(x > 2 for x in out), greatest_nought='%.0e' % worst, least_other='%.0e' % least)


if __name__ == '__main__':
    A = [a for a in sys.argv[1:] if a != 'plain']; L = D[:int(A[1])] if A[0] == 'first' else D[int(A[0])::int(A[1])]
    for d in L: print(d['trace'], d['run'], ask(d), flush=True)
