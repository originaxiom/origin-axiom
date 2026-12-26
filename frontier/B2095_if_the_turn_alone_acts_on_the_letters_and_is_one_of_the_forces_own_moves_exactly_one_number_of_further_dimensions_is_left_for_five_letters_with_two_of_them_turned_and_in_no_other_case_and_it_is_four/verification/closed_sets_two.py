"""Two of five letters turned: is the greatest list of odd changes without an anomaly the three whole families, if what is there has to be closed under every ordinary change that stands?  (Line 14 of the argument; sm2 found it so, M50; made again.)
Odd changes that stand: of letters on the constant (a letter to 0, 2, 4; 33) and on the volume (to 1, 3, 5; 32); of places on degree one (0, 2, 4 letters) and two (1, 3, 5), each for three directions.  Ordinary ones: the same with the other number.
A change acts by the bracket; forms of a degree above three are nothing; the three directions do nothing to one another (P-930).   python3 closed_sets_two.py"""
import itertools, numpy as np
from collections import Counter
N = 5; SETS = [s for r in range(N + 1) for s in itertools.combinations(range(N), r)]; IX = {s: i for i, s in enumerate(SETS)}; sg = lambda s: (-1)**sum(i > 2 for i in s)
def put(a):
    M = np.zeros((32, 32))
    for s in SETS:
        if a not in s: M[IX[tuple(sorted(s + (a,)))], IX[s]] = (-1)**sum(x < a for x in s)
    return M
P = [put(a) for a in range(N)]; T = [p.T for p in P]
def prod(s):
    M = np.eye(32)
    for x in s: M = M @ P[x]
    return M
def letters(ks, sign):
    """divergence-free changes a -> products of k letters with the given sign, as operators on the 32 products, an orthonormal basis"""
    out = []
    for k in ks:
        raw = [(s, a) for s in itertools.combinations(range(N), k) for a in range(N) if sg(s)*sg((a,)) == sign]
        if not raw: continue
        low = list(itertools.combinations(range(N), k - 1)) if k else []; div = np.zeros((max(1, len(low)), len(raw)))
        for j, (s, a) in enumerate(raw):
            if a in s: i = s.index(a); div[low.index(s[:i] + s[i + 1:]), j] = (-1)**i
        u, sv, vt = np.linalg.svd(div); null = vt[int((sv > 1e-9).sum()):]; out += [sum(c*(prod(s) @ T[a]) for c, (s, a) in zip(v, raw)) for v in null]
    return out
def places(ks, sign): return [np.eye(32)[IX[s]] for s in SETS if len(s) in ks and sg(s) == sign]
E = {'L0': letters((1, 3, 5), 1), 'L3': letters((0, 2, 4), -1), 'P1': places((1, 3, 5), 1), 'P2': places((0, 2, 4), -1)}
O = {'L0': letters((0, 2, 4), 1), 'L3': letters((1, 3, 5), -1), 'P1': places((0, 2, 4), 1), 'P2': places((1, 3, 5), -1)}
HAND = {'L0': -1, 'L3': 1, 'P1': 1, 'P2': -1}
force = [P[a] @ T[b] for a in range(N) for b in range(N) if a != b and (a > 2) == (b > 2)]; cartan = [P[a] @ T[a] for a in range(N)]
comm = lambda A, B: A @ B - B @ A          # two changes that both take odd things past each other have the sum instead: a letter's odd change past the volume and another
def basis(vs, tol=1e-8):
    if not len(vs): return np.zeros((0, 0))
    M = np.array([v.ravel() for v in vs]); u, s, vt = np.linalg.svd(M, full_matrices=False); return vt[s > tol*max(1, s[0])] if s.size and s[0] > tol else np.zeros((0, M.shape[1]))
def matrix(kind, x, V):
    """what x does to the span of the rows of V, as a matrix"""
    if kind[0] == 'L': U = V.reshape(-1, 32, 32); return V @ (x @ U - U @ x).reshape(len(V), -1).T
    return V @ (x @ V.T)
colour = [P[a] @ T[b] for a in range(3) for b in range(3) if a != b]
def split(kind):
    """the pieces under the Standard Model's force, told apart by its Casimirs and the charge: [rows of an orthonormal basis]"""
    B = basis(O[kind]); cas = lambda xs: sum(matrix(kind, x, B) @ matrix(kind, x.T, B) for x in xs); H = [matrix(kind, h, B) for h in cartan]; sq = [h @ h for h in H]
    M = cas(force) + sum(sq) + 0.37*sum(H[:3]) + 0.113*sum(H[3:]) + 0.61803*(cas(colour) + sum(sq[:3])); w, U = np.linalg.eigh((M + M.T)/2); cut = [0] + [i for i in range(1, len(w)) if w[i] - w[i - 1] > 1e-6] + [len(w)]; return [U[:, i:j].T @ B for i, j in zip(cut, cut[1:])]
PIECES = [(kind, k, V) for kind in ('L0', 'L3', 'P1', 'P2') for k, V in enumerate(split(kind))]
def brings(kind, V):
    """the spaces that the ordinary changes make of a piece"""
    out = {k: [] for k in O}; ops = [v.reshape(32, 32) for v in V] if kind[0] == 'L' else list(V)
    if kind == 'L0':
        for o in ops: out['L0'] += [comm(e, o) for e in E['L0']]; out['L3'] += [e @ o + o @ e for e in E['L3']]; out['P1'] += [o @ f for f in E['P1']]; out['P2'] += [o @ f for f in E['P2']]
    elif kind == 'L3':
        for o in ops: out['L3'] += [comm(e, o) for e in E['L0']]
    else:
        for o in ops: out[kind] += [e @ o for e in E['L0']]
    return {i for i, (k, _, W) in enumerate(PIECES) if out[k] and np.linalg.norm(np.array([x.ravel() for x in out[k]]) @ W.T) > 1e-7}
BR = [brings(k, V) for k, _, V in PIECES]
def close(S):
    S = set(S)
    while True:
        T_ = S | {j for i in S for j in BR[i]}
        if T_ == S: return frozenset(S)
        S = T_
rng = np.random.default_rng(3); XS = [(lambda x: np.append(x, -x.sum()))(rng.integers(-9, 10, 4)) for _ in range(12)]
def conditions(kind, V):
    """linear and cubic sums over the weights, at twelve sets of charges"""
    ws = []
    for x in XS:
        M = matrix(kind, sum(int(c)*cartan[i] for i, c in enumerate(x)), V); w = np.linalg.eigvalsh((M + M.T)/2); ws += [w.sum(), (w**3).sum()]
    return HAND[kind]*np.round(ws).astype(int)
CON = [conditions(k, V) for k, _, V in PIECES]; SIZE = [len(V) for *_, V in PIECES]
if __name__ == '__main__':
    print('ordinary changes that stand', {k: len(v)*(3 if k[0] == 'P' else 1) for k, v in E.items()}, '; odd', {k: len(v)*(3 if k[0] == 'P' else 1) for k, v in O.items()}); print('pieces', dict(Counter(k for k, *_ in PIECES)), [SIZE[i] for i in range(len(PIECES))])
    L = [i for i, p in enumerate(PIECES) if p[0][0] == 'L']; PL = [i for i, p in enumerate(PIECES) if p[0][0] == 'P']
    sets = set()
    for r in range(len(L) + 1):
        for c in itertools.combinations(L, r): sets.add(close(c))
    sets = {s for s in sets}; print('closed sets of the letters\' pieces (with what they bring of places, on all three directions):', len(sets))
    pc = {close(c) for r in range(len(PL) + 1) for c in itertools.combinations(PL, r)}; print('closed sets of the places\' pieces on one direction:', len(pc))
    good = []
    for s in sets:
        forced = {i for i in s if i in PL}; base = sum((CON[i] for i in s if i in L), np.zeros(24, int)); opts = Counter()
        for q in pc:
            if forced <= q: opts[tuple(sum((CON[i] for i in q), np.zeros(24, int))), sum(SIZE[i] for i in q)] += 1
        for trio in itertools.combinations_with_replacement(sorted(opts), 3):
            if not (base + sum(np.array(t[0]) for t in trio)).any(): good.append((sum(SIZE[i] for i in s if i in L) + sum(t[1] for t in trio), sum(SIZE[i] for i in s if i in L)))
    print('closed sets without an anomaly, by size and how much of it are letters\' changes:', sorted(Counter(good).items()))
