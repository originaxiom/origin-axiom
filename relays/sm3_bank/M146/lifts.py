#!/usr/bin/env python3
"""M146, first half. Who moves the way of putting spin, who moves the bundle, and what becomes of the product.
   python3 lifts.py            the tables
   python3 lifts.py --control  the same with the bundle's sign at the end left out; must fail (exit 1)
Everything is made here from L, R, P: lifts of the moves to the free group <a,b> that leave l = [a,b] as it is."""
import sys, itertools
import numpy as np, warnings
warnings.filterwarnings('ignore')
from scipy.optimize import linprog, minimize

MAT = {'L': [[1, 1], [0, 1]], 'R': [[1, 0], [1, 1]], 'P': [[0, 1], [1, 0]], 'h': [[-1, 0], [0, -1]],
       'l': [[1, -1], [0, 1]], 'r': [[1, 0], [-1, 1]]}
MAT = {k: np.array(v, dtype=object) for k, v in MAT.items()}
inv = np.linalg.inv

def act(pair, c):
    """(rho(a), rho(b)) -> (rho(c a), rho(c b)) for the lift of the move c that keeps l (P: turns it over)."""
    a, b = pair
    if c == 'L': return a, b @ a
    if c == 'R': return a @ b, b
    if c == 'P': return b, a
    if c == 'l': return a, b @ inv(a)
    if c == 'r': return a @ inv(b), b
    if c == 'h': return b @ inv(a) @ inv(b), b @ a @ inv(b) @ inv(a) @ inv(b)
def acts(pair, word):
    for c in word: pair = act(pair, c)
    return pair
def matrix(word):
    m = np.array([[1, 0], [0, 1]], dtype=object)
    for c in word: m = m.dot(MAT[c])
    return m
def comm(p): return p[0] @ p[1] @ inv(p[0]) @ inv(p[1])

def conjugator(P, Q):
    """M of determinant 1 with M P_i = Q_i M."""
    rows = [np.kron(np.eye(2), p.T) - np.kron(q, np.eye(2)) for p, q in zip(P, Q)]
    u, s, v = np.linalg.svd(np.vstack(rows))
    assert s[-1] < 1e-7 and s[-2] > 1e-6, s
    m = (-1) * v[-1].conj().reshape(2, 2)          # rows of M, row-major
    return m / np.sqrt(np.linalg.det(m) + 0j)

# ---------------------------------------------------------------- the complete curved shape of the space of a word in L, R
def shape(word):
    n = len(word); ids = itertools.count(3); tri = [0, 1, 2]; tet = []
    for c in word:
        a, b, ab = tri; new = next(ids)
        if c == 'L': tet.append((b, a, ab, new)); tri = [a, ab, new]
        else:        tet.append((a, ab, b, new)); tri = [ab, b, new]
    par = {i: i for i in range(n + 3)}
    def root(i):
        while par[i] != i: i = par[i]
        return i
    for i in range(3):
        par[root(tri[i])] = root(i)
    edges = sorted({root(i) for i in range(n + 3)})
    A = np.zeros((len(edges) + n, 3 * n)); rhs = np.r_[2 * np.pi * np.ones(len(edges)), np.pi * np.ones(n)]
    for i, (o, p, q, w) in enumerate(tet):
        for e, col, k in ((o, 0, 1), (w, 0, 1), (p, 1, 2), (q, 2, 2)): A[edges.index(root(e)), 3 * i + col] += k
        A[len(edges) + i, 3 * i:3 * i + 3] = 1
    lp = linprog(np.r_[np.zeros(3 * n), -1], A_eq=np.c_[A, np.zeros(len(A))], b_eq=rhs,
                 A_ub=np.c_[-np.eye(3 * n), np.ones(3 * n)], b_ub=np.zeros(3 * n), bounds=[(0, None)] * (3 * n + 1))
    x0 = lp.x[:-1]; u, s, v = np.linalg.svd(A); N = v[(s > 1e-9).sum():].T
    def parts(y): return x0 + N @ y
    y = np.zeros(N.shape[1])                       # Newton for the largest volume: gradient -log 2 sin
    for _ in range(200):
        x = parts(y); g = N.T @ (-np.log(2 * np.sin(x))); H = N.T @ np.diag(-1 / np.tan(x)) @ N
        d = -np.linalg.solve(H, g) if np.all(np.linalg.eigvalsh(H) < 0) else g * .1
        s = 1.
        while np.min(parts(y + s * d)) <= 0: s /= 2
        y = y + s * d * (0.5 if s < 1 else 1)
        if np.linalg.norm(g) < 1e-12: break
    x = parts(y).reshape(n, 3)
    return tet, x
def fixed_triple(word):
    tet, x = shape(word); n = len(word); good = []
    for flip in (0, 1):
        rat = []
        for c, al, be in x:                         # (p/q)^2 = -z at the pair (old,new), z = e^{ic} times a ratio of sines
            z = np.exp(1j * c) * (np.sin(al) / np.sin(be) if flip else np.sin(be) / np.sin(al)); rat.append(-z)
        # triple before step 0: one ratio from step 0, one from step n-1
        for s1 in (1, -1):
            for s2 in (1, -1):
                r0 = s1 * np.sqrt(rat[0] + 0j); r1 = s2 * np.sqrt(rat[-1] + 0j)
                # step n-1 had sides (p,q); after it: L -> a=p, b=q ; R -> a=p(ab), b=q
                xa, yb = r1, 1.0
                if word[0] == 'L': zc = xa / r0     # p=a, q=ab
                else: zc = r0 * yb                  # p=ab, q=b
                t = (xa * xa + yb * yb + zc * zc) / (xa * yb * zc); T = np.array([xa, yb, zc]) * t
                T = polish(word, T)
                if T is not None and np.linalg.norm(T - np.array(T).real) > 1e-6 and geometric(word, T):
                    if not any(np.allclose(T, g) for g in good): good.append(T)
    return good
def step(T, c): x, y, z = T; return np.array([x, z, x * z - y]) if c == 'L' else np.array([z, y, z * y - x])
def run(T, word):
    for c in word: T = step(T, c)
    return T
def polish(word, T):
    f = lambda T: np.r_[run(T, word) - T, T @ T - T[0] * T[1] * T[2]]
    for _ in range(40):
        F = f(T); J = np.array([(f(T + e) - f(T - e)) / 2e-6 for e in 1e-6 * np.eye(3)]).T
        if not np.all(np.isfinite(J)): return None
        d = np.linalg.lstsq(J, -F, rcond=None)[0]; T = T + d
        if np.linalg.norm(d) < 1e-13: break
    return T if np.linalg.norm(f(T)) < 1e-6 else None
def geometric(word, T):
    sg = []
    for c in word:
        x, y, z = T; sg.append(((x / z) ** 2 if c == 'L' else (z / y) ** 2).imag); T = step(T, c)
    return min(sg) > 1e-9 or max(sg) < -1e-9
def matrices(T):
    x, y, z = T
    a = np.array([[x, 1], [-1, 0]], complex)        # then b with tr b = y, tr ab = z, det 1
    # b = [[p,q],[r,y-p]] ; tr ab = x p + r - q = z
    # choose p = 0: r - q = z, q r = -1
    q = (-z + np.sqrt(z * z - 4 + 0j)) / 2; r = q + z
    return a, np.array([[0, q], [r, y]], complex)

# ---------------------------------------------------------------- the common point
I2 = np.eye(2, dtype=complex)
qi = np.array([[1j, 0], [0, -1j]]); qj = np.array([[0, 1], [-1, 0]], complex)
COMMON = (qi, qj)

def sign_of(Q, l):
    """Q = +- (l)^k with l = -(parabolic): returns (k, sign) with Q = sign * l^k."""
    for k in range(-6, 7):
        W = np.linalg.matrix_power(l if k >= 0 else inv(l), abs(k))
        for s in (1, -1):
            if np.linalg.norm(Q - s * W) < 1e-5 * (1 + np.linalg.norm(W)): return k, s
    raise ValueError('not a power of l')

# ---------------------------------------------------------------- mirrors of a word
def cyc(w): return [w[i:] + w[:i] for i in range(len(w))]
SW = str.maketrans('LR', 'RL'); INV = {'L': 'l', 'R': 'r', 'P': 'P'}
J = 'lRl'                                            # J A^T J^-1 = A^-1
def mirrors(w):
    out = []
    for i in range(len(w)):
        p = w[:i]
        out.append(('keeps the base', p + 'P')); out.append(('turns the base', p + J))
    res = []; A = matrix(w); Ai = matrix(''.join(INV[c] for c in reversed(w)))
    for kind, k in out:
        K = matrix(k); Ki = np.array([[K[1][1], -K[0][1]], [-K[1][0], K[0][0]]], dtype=object) * (K[0][0] * K[1][1] - K[0][1] * K[1][0])
        if (K.dot(A).dot(Ki) == (A if kind == 'keeps the base' else Ai)).all(): res.append((kind, k))
    return res
def words(nmax):
    seen = set(); out = []
    for n in range(2, nmax + 1):
        for t in itertools.product('LR', repeat=n):
            w = ''.join(t)
            if 'L' not in w or 'R' not in w: continue
            if any(n % d == 0 and w == w[:d] * (n // d) for d in range(1, n)): continue
            m = min(cyc(w) + cyc(w.translate(SW)) )
            if m in seen: continue
            seen.add(m); out.append(m)
    return out

def torsion(pair, M, word, t):
    """det(t - Phi) on crossed homs over det(t - Phi) on the trivial ones; (Phi u)(w) = M^-1 u(A w)."""
    a, b = pair; G = {'a': a, 'b': b, 'A': inv(a), 'B': inv(b)}; Mi = inv(M)
    E = {'a': np.hstack([I2, 0 * I2]), 'b': np.hstack([0 * I2, I2])}
    E['A'] = -G['A'] @ E['a']; E['B'] = -G['B'] @ E['b']
    rows = []
    # build the values of a crossed hom on A a, A b step by step, to avoid long words
    u = (E['a'], E['b']); g = (a, b)
    def mul(p, q): return p[0] @ q[0], p[1] + p[0] @ q[1]
    def neg(p): gi = inv(p[0]); return gi, -gi @ p[1]
    x, y = (a, E['a']), (b, E['b'])
    for c in word:
        if c == 'L': y = mul(y, x)
        elif c == 'R': x = mul(x, y)
        elif c == 'P': x, y = y, x
        elif c == 'h': x, y = mul(mul(y, neg(x)), neg(y)), mul(mul(mul(mul(y, x), neg(y)), neg(x)), neg(y))
    Phi = np.vstack([Mi @ x[1], Mi @ y[1]])
    num = np.linalg.det(t * np.eye(4) - Phi); den = np.linalg.det(t * I2 - Mi)
    return num / den

def main(control):
    bad = 0; say = print
    a, b = COMMON
    say('A. What the opposite does, by itself')
    l = comm(COMMON); ha, hb = act(COMMON, 'h')
    say('   on the eight elements of the common point its lift e does nothing:', np.allclose(ha, a) and np.allclose(hb, b), ' and l is', int(round(l[0, 0].real)), 'there')
    G = np.random.default_rng(1)
    X = [g / np.sqrt(np.linalg.det(g) + 0j) for g in G.normal(size=(2, 2, 2)) + 1j * G.normal(size=(2, 2, 2))]
    L0 = comm(X); ok = [np.allclose(comm(acts(X, c)), L0 if c != 'P' else inv(L0)) for c in 'LRhP']
    two = acts(X, 'hh'); ok.append(any(all(np.allclose(t, W @ x @ inv(W)) for t, x in zip(two, X)) for W in (L0, inv(L0))))
    say('   the lifts keep l (P turns it over), and e twice is one turn of l:', all(ok)); bad += not all(ok)

    say('\nB. Runs with an odd number of exchanges, with the opposite and without')
    n = alike = back = 0
    J0 = np.array([[0, 1], [-1, 0]], dtype=object); J1 = -J0
    for k in range(1, 8):
        for t in itertools.product(('L', 'LP', 'R', 'RP'), repeat=k):
            w = ''.join(t)
            if w.count('P') % 2 == 0: continue
            H = matrix(w)
            if H[0][0] + H[1][1] == 0: continue
            n += 1
            u1, u2 = (conjugator(COMMON, acts(COMMON, x)) for x in (w, 'h' + w))
            alike += abs(abs(np.trace(u1)) - abs(np.trace(u2))) < 1e-9
            Hti = np.array([[H[1][1], -H[1][0]], [-H[0][1], H[0][0]]], dtype=object) * (H[0][0] * H[1][1] - H[0][1] * H[1][0])
            back += (J0.dot(Hti).dot(J1) == -H).all()
    say(f'   {n} runs of 1 to 7 moves. -H turns the cube as H does: {alike}. -H is H read backwards and undone: {back}.')
    bad += n != alike or n != back

    say('\nC. October\'s states: the words that are their own mirror image, to 12 letters, with the opposite (-) and without (+)')
    amph = [w for w in words(12) if mirrors(w)]
    say(f'   {len(amph)} words'); stat = {}; pairs = []; both = []
    for w in amph:
        good = fixed_triple(w); T = good[0]; base = matrices(T)
        ms = mirrors(w); kinds = {k for k, _ in ms}
        half = len(w) // 2; sq = next((m for k, m in ms if k == 'keeps the base' and (matrix(m).dot(matrix(m)) == matrix(w)).all()), None)
        for sgn, full in (('+', w), ('-', 'h' + w)):
            A = matrix(w); spins = []
            for ea, eb in itertools.product((1, -1), repeat=2):
                pr = (ea * base[0], eb * base[1]); im = acts(pr, full)
                if not np.allclose([np.trace(im[0]), np.trace(im[1]), np.trace(im[0] @ im[1])], [np.trace(pr[0]), np.trace(pr[1]), np.trace(pr[0] @ pr[1])], atol=1e-5): continue
                M = conjugator(pr, im)
                for m in (1, -1): spins.append((ea, eb, m, pr, m * M))
            zero = 0; th = []
            for s in spins:
                v = [np.angle(torsion(s[3], s[4], full, t)) % np.pi for t in (2., 3., .6)]
                free = all(min(abs(x), abs(x - np.pi), abs(x - np.pi / 2)) < 1e-4 for x in v); zero += free; th.append(free)
            # the mirrors, one by one, on the ways of putting spin
            kept_fibre = {}; kept = [0] * len(spins); joint = {}
            for kind, k in ms:
                for i, s in enumerate(spins):
                    c = (s[3][0].conj(), s[3][1].conj())
                    for j, s2 in enumerate(spins):
                        im = acts(s2[3], k)
                        if not np.allclose([np.trace(im[0]), np.trace(im[1]), np.trace(im[0] @ im[1])], [np.trace(c[0]), np.trace(c[1]), np.trace(c[0] @ c[1])], atol=1e-5): continue
                        N = conjugator(c, im); X = N @ s[4].conj() @ inv(N)
                        kk, sg = sign_of(X @ (inv(s2[4]) if kind == 'keeps the base' else s2[4]), comm(s2[3]))
                        if sg == 1:
                            kept[i] |= i == j
                            if s[:2] == s2[:2]: kept_fibre.setdefault((kind, k), {})[i] = (i == j, kk)
            # the common point's bundle, mu -> e(t) U, under the same mirrors, and the product with each way of putting spin
            U = conjugator(COMMON, acts(COMMON, full))
            for kind, k in ms:
                V = conjugator(COMMON, acts(COMMON, k)); W = V @ U @ inv(V); tgt = U if kind == 'keeps the base' else inv(U)
                sg = 1 if np.allclose(W, tgt) else -1; assert np.allclose(W, sg * tgt)
                for i, (same, kk) in kept_fibre.get((kind, k), {}).items():
                    lsign = 1 if control else (-1) ** kk       # the bundle's own sign at the end
                    spinsign = 1 if same else -1
                    need = sg * lsign * spinsign               # keeps the base: need = 1 at every t; turns it: e(2t) = need
                    joint.setdefault(kind, []).append(need)
            fib = any(kept_fibre.values())
            pairs.append((w, sgn, len(spins), zero, sum(kept), kinds, joint, sq, th, kept, fib))
    for sgn in '+-':
        R = [p for p in pairs if p[1] == sgn]
        say(f'   {sgn} : {len(R)} states, {sum(p[2] for p in R)} ways of putting spin; free of a phase {sum(p[3] for p in R)}; kept by some mirror {sum(p[4] for p in R)}; '
            f'free of a phase just where a mirror keeps them: {all(list(map(bool, p[8])) == list(map(bool, p[9])) for p in R)}')
        say(f'       every state has a mirror that keeps a way of putting spin on the fibre: {all(p[10] for p in R)}')
    plus = [p for p in pairs if p[1] == '+']
    from collections import Counter
    say('   +, free of a phase out of all:', dict(Counter(f'{p[3]} of {p[2]}' for p in plus)))
    bad += sum(p[3] for p in pairs if p[1] == '-') != 0 or sum(p[2] for p in pairs) != 304
    say('\n   the mirrors that keep the way round the base (the state is a run H done twice):')
    for sgn in '+-':
        R = [p for p in pairs if p[1] == sgn and 'keeps the base' in p[6]]
        v = [x for p in R for x in p[6]['keeps the base']]
        say(f'   {sgn} : {len(R)} states; spin times the common point\'s bundle is kept, at every value of the free phase, in {v.count(1)} of {len(v)}')
        bad += v.count(1) != len(v)
    say('   the mirrors that turn the base round:')
    for sgn in '+-':
        R = [p for p in pairs if p[1] == sgn and 'turns the base' in p[6]]
        v = [x for p in R for x in p[6]['turns the base']]
        say(f'   {sgn} : {len(R)} states; kept at the phases 0 and 1/2 in {v.count(1)}, at the phases 1/4 and 3/4 in {v.count(-1)}, of {len(v)}')
    say('\nD. States without the opposite that carry both hands by the pages\' own words')
    R = [p for p in plus if p[7]]; B = [p for p in R if p[3] < p[2]]
    say(f'   {len(R)} + states are a run H done twice; on {len(B)} of them some ways of putting spin have a phase that is not nought: ' + ', '.join(f'{p[0]} ({p[2] - p[3]} of {p[2]})' for p in B))
    say('\n' + ('all as it should be' if not bad else f'{bad} thing(s) not as they should be'))
    return 1 if bad else 0
if __name__ == '__main__': sys.exit(main('--control' in sys.argv))
