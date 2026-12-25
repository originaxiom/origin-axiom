"""B2088: all of B2085's changes that stand, for five letters, by what they can be.  (1) The even ones as an algebra: how much of it keeps a length (the trace form of the algebra on itself), what the rest does, what goes with everything.
(2) What the Standard Model's group leaves alone in each scalar, and where a weak doublet sits.  (3) What couples to two of matter: by the volume (five letters between the three) and at all (invariants of SU(5), the opposite of the scalar allowed).
(4) Which of all things may have a mass by themselves.   python3 the_whole_list.py"""
import itertools, sys
import numpy as np
P = 32003; bits = lambda a: bin(int(a)).count('1'); N, M = 5, 32
def sgn(a, b): return -1 if sum(bits(a >> (i + 1)) for i in range(N) if b >> i & 1) % 2 else 1
def act(i, a, b):
    """(t_i -> monomial a) on the monomial b: (sign, monomial) or nothing"""
    if not b >> i & 1 or a & (b ^ 1 << i): return None
    c = b ^ 1 << i; return (-1)**bits(b & ((1 << i) - 1))*sgn(a, c), a | c
def letters():
    """the even changes of the letters that keep the measure: to one letter (24) and to three (40): combinations of (i, a)"""
    B = [[(i, a, 1)] for a in range(M) for i in range(N) if bits(a) in (1, 3) and not a >> i & 1]
    for g in range(M):
        if bits(g) in (0, 2): free = [i for i in range(N) if not g >> i & 1]; B += [[(i, g | 1 << i, sgn(1 << i, g)), (j, g | 1 << j, -sgn(1 << j, g))] for i, j in zip(free, free[1:])]
    return B
def algebra():
    """structure constants of the 112 even changes: 64 of the letters and three times the sixteen odd products (a place goes to one, three or five letters; those commute among themselves)"""
    B = letters(); n = len(B); odd = [a for a in range(M) if bits(a) % 2]; col = {(i, a): k for k, (i, a) in enumerate(itertools.product(range(N), range(M)))}; X = np.zeros((n, N*M))
    for r, D in enumerate(B):
        for i, a, c in D: X[r, col[i, a]] += c
    inv = np.linalg.pinv(X); L = [np.zeros((N, M, M)) for _ in B]; op = []
    for D in B:
        O = np.zeros((M, M))
        for i, a, c in D:
            for b in range(M):
                r = act(i, a, b)
                if r: O[r[1], b] += c*r[0]
        op.append(O)
    d = n + 3*len(odd); F = np.zeros((d, d, d)); pos = {a: k for k, a in enumerate(odd)}
    for r, D in enumerate(B):
        for s, E in enumerate(B):
            v = np.zeros((N, M))
            for i, a, c in E: v[i] += c*op[r][:, a]
            for i, a, c in D: v[i] -= c*op[s][:, a]
            F[r, s, :n] = v.ravel() @ inv; assert np.allclose(F[r, s, :n] @ X, v.ravel())
        for p in range(3):
            for a in odd:
                k = n + p*len(odd) + pos[a]
                for b in odd:
                    if op[r][b, a]: F[r, k, n + p*len(odd) + pos[b]] += op[r][b, a]; F[k, r, n + p*len(odd) + pos[b]] -= op[r][b, a]
    return F, n
def weights(k): return [tuple(int(i in s) for i in range(N)) for s in itertools.combinations(range(N), k)]
def content():
    """the scalars by weights of the five: 24, 40bar, 5, 10bar, 1; a letter i goes to k letters less the part with a divergence"""
    def V(k): 
        w = [tuple(x - (i == j) for j, x in enumerate(s)) for s in weights(k) for i in range(N)]
        for s in weights(k - 1): w.remove(s) if s in w else None
        return w
    return {'24': V(1), '40bar': V(3), '5': weights(1), '10bar': weights(3), '1': weights(5)}
def singlets_and_doublets(w):
    """how many (1, 1) with no charge and how many weak doublets with the charge of the five's own: by highest weights of SU(3) x SU(2) x U(1)"""
    from collections import Counter
    C = Counter((x[0] - x[1], x[1] - x[2], x[3] - x[4], -2*sum(x[:3]) + 3*sum(x[3:]) ) for x in w); top = sorted(C, key=lambda q: (q[0]*2 + q[1]*2 + q[2]), reverse=True); parts = []
    # peel by the weak and strong groups' own characters
    def su3(p, q):
        out = Counter()
        pat = [(a, b, c) for a in range(q, p + q + 1) for b in range(0, q + 1) for c in range(b, a + 1)]
        for a, b, c in pat: x1, x2, x3 = c, a + b - c, p + 2*q - a - b; out[(x1 - x2, x2 - x3)] += 1
        return out
    C = +C
    while C:
        h = max((q for q in C if q[0] >= 0 and q[1] >= 0 and q[2] >= 0), key=lambda q: (q[0] + q[1], q[2], q[0])); parts.append(h); n = 1
        for (a, b), m in su3(h[0], h[1]).items():
            for t in range(-h[2], h[2] + 1, 2): C[(a, b, t, h[3])] -= m
        assert min(C.values()) >= 0; C = +C
    return sum(p == (0, 0, 0, 0) for p in parts), sum(p[:3] == (0, 0, 1) and abs(p[3]) == 3 for p in parts), len(parts)
def invariants(*ws):
    """the number of invariants of SU(5) in a product of representations given by weights: by Weyl's alternating sum"""
    from collections import Counter
    C = Counter({(0,)*5: 1})
    for w in ws:
        D = Counter()
        for a, m in C.items():
            for b in w: D[tuple(x + y for x, y in zip(a, b))] += m
        C = D
    rho = (4, 3, 2, 1, 0); tot = 0
    for p in itertools.permutations(range(5)):
        s = round(np.linalg.det(np.eye(5)[list(p)])); v = tuple(rho[p[i]] - rho[i] for i in range(5)); tot += s*sum(m for a, m in C.items() if len({x - y for x, y in zip(a, v)}) == 1)
    return tot
if __name__ == '__main__':
    F, n = algebra(); d = len(F); K = F.reshape(d, -1) @ F.transpose(0, 2, 1).reshape(d, -1).T; r = np.linalg.matrix_rank(K, tol=1e-8); u, s, v = np.linalg.svd(K); rad = v[r:]; b1 = np.einsum('xa,yb,abc->xyc', rad, rad, F, optimize=True).reshape(-1, d); q = np.linalg.svd(b1, full_matrices=False); R1 = q[2][q[1] > 1e-8]; b2 = np.einsum('xa,yb,abc->xyc', rad, R1, F, optimize=True); cen = d - np.linalg.matrix_rank(F.reshape(d, -1), tol=1e-8)
    print('(1) even changes: %d, %d of the letters and %d of the places; their own trace form has rank %d; of the %d others twice taken the bracket is %d-dimensional, three times nothing: %s; going with everything: %d' % (d, n, d - n, r, d - r, len(R1), bool(np.abs(b2).max() < 1e-8), cen))
    C = content(); M_ = {'1': weights(0), '10': weights(2), '5bar': weights(4)}; opp = lambda w: [tuple(1 - x for x in a) for a in w] if max(max(a) for a in w) <= 1 and min(min(a) for a in w) >= 0 else [tuple(-x for x in a) for a in w]; let = {'24': None, '40bar': None, '5': 1, '10bar': 3, '1': 5}; ml = {'1': 0, '10': 2, '5bar': 4}; out = {}
    for name, w in C.items():
        sd = singlets_and_doublets(w); pairs = [(a, b) for a, b in itertools.combinations_with_replacement(M_, 2)]; vol = [a + ' ' + b for a, b in pairs if let[name] is not None and ml[a] + ml[b] + let[name] == 5]; gen = [a + ' ' + b + (' and its opposite' if o else '') for a, b in pairs for o in (0, 1) if invariants(M_[a], M_[b], opp(w) if o else w)]; out[name] = (len(w), sd[0], sd[1], tuple(vol), tuple(gen)); print('(2, 3) %-5s %2d states | left alone by the Standard Model\'s group: %d, weak doublets like the five\'s: %d | by the volume: %s | at all: %s' % (name, len(w), sd[0], sd[1], ', '.join(vol) or 'none', ', '.join(gen) or 'none'))
    mass = {a + ' ' + b: invariants(M_[a], M_[b]) for a, b in itertools.combinations_with_replacement(M_, 2)}; print('(4) two of matter with no scalar:', mass, '; a scalar with its opposite: always one')
    ok = (d, n, r, len(R1), cen) == (112, 64, 24, 30, 3) and np.abs(b2).max() < 1e-8 and [out[k][:3] for k in ('24', '40bar', '5', '10bar', '1')] == [(24, 1, 0), (40, 0, 0), (5, 0, 1), (10, 0, 0), (1, 1, 0)] and out['5'][3] == ('1 5bar', '10 10') and out['24'][4] == out['40bar'][4] == () and '10 5bar and its opposite' in out['5'][4] and mass == {'1 1': 1, '1 10': 0, '1 5bar': 0, '10 10': 0, '10 5bar': 0, '5bar 5bar': 0}
    print('as stated' if ok else 'NOT as stated'); sys.exit(0 if ok else 1)
