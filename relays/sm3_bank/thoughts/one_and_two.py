"""How many light waves of the sort s are there, net (EXPECT_ONE_AND_TWO)?
python3 one_and_two.py DIRECTORY [--control]      DIRECTORY as for M74 (make.py there); the control forgets what the turn does to the polynomials
The sort s goes with the first cohomology of the history's group, the turn T in it, with the harmonic polynomials of degree s - 1 in
space-time; T counted as plus and as minus."""
import glob, os, sys
from itertools import combinations_with_replacement
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, os.pardir, "M69"))
from words import lift, L, LP

CONTROL = "--control" in sys.argv
ETA = np.diag([-1., 1, 1, 1])
rng = np.random.default_rng(12)


def harmonic(d):
    """points and a base: polynomials are told by their values; returns a function from a 4 x 4 matrix to its matrix on them"""
    mon = [np.bincount(c, minlength=4) for c in combinations_with_replacement(range(4), d)] if d else [np.zeros(4, int)]
    ix = {tuple(m): i for i, m in enumerate(mon)}
    if d >= 2:
        low = [np.bincount(c, minlength=4) for c in combinations_with_replacement(range(4), d-2)] if d > 2 else [np.zeros(4, int)]
        jx = {tuple(m): i for i, m in enumerate(low)}
        B = np.zeros((len(low), len(mon)))
        for m in mon:
            for i in range(4):
                if m[i] >= 2:
                    k = m.copy()
                    k[i] -= 2
                    B[jx[tuple(k)], ix[tuple(m)]] += ETA[i, i]*m[i]*(m[i]-1)
        base = np.linalg.svd(B)[2][len(low):].T
    else:
        base = np.eye(len(mon))
    X = rng.normal(size=(6*len(mon), 4))
    val = lambda P: np.stack([np.prod(P**m, 1) for m in mon], 1) @ base
    inv = np.linalg.pinv(val(X))
    return lambda g: inv @ val(X @ np.linalg.inv(g).T)       # (g f)(x) = f(g^-1 x)


REP = {s: harmonic(s-1) for s in (1, 2, 3, 4)}


def rank(M):
    s = np.linalg.svd(M, compute_uv=False)
    if not len(s) or s[0] < 1e-9:
        return 0, 1., 1e-17
    s = np.append(s, 1e-17*s[0])
    big = np.nonzero(s[:-1] > 1e-7*s[0])[0]
    r = 1+int(big[np.argmax(s[big]/np.maximum(s[big+1], 1e-17*s[0]))])
    return r, s[r-1], s[r]


def count(G, code, q, tau, s):
    """the records after each letter are things of their own, so that no long word is ever multiplied out"""
    e = lambda k: (-1.)**q[k-1]
    f = REP[s]
    n = s*s
    pair = [(G[1], e(1), 0), (G[2], e(2), 1)]                 # matrix, sign, which unknown
    T = (tau*(np.eye(n) if CONTROL else f(G["t"])), 2)
    N, rel = 3, []

    def val(word, pr):
        Z, m, g, sg = {}, np.eye(n), np.eye(4), 1.
        for x in word:
            M, c, k = pr[abs(x)-1]
            R = c*f(M)
            if x > 0:
                Z[k] = Z.get(k, 0)+m
                m, g = m @ R, g @ M
            else:
                m, g = m @ np.linalg.inv(R), g @ np.linalg.inv(M)
                Z[k] = Z.get(k, 0)-m
            sg *= c
        return Z, m, g, sg
    for ch in code:
        new = []
        for k in (1, 2):
            Z, m, g, sg = val((LP if ch == "F" else L)[k], pair)
            Z[N] = Z.get(N, 0)-np.eye(n)
            rel.append(Z)
            new.append((g, sg, N))
            N += 1
        pair = new
    R, t = T
    rel.append({t: np.eye(n)+R})                              # T T = 1
    off = 0.
    for (M, c, k), (M1, c1, k1) in zip(((G[1], e(1), 0), (G[2], e(2), 1)), pair):       # T x = x' T
        A, B = c*f(M), c1*f(M1)
        off = max(off, np.abs(G["t"] @ M-M1 @ G["t"]).max()/np.abs(M1).max())
        rel.append({t: np.eye(n)-B, k: R, k1: -np.eye(n)})
    A = np.zeros((len(rel)*n, N*n))
    for i, Z in enumerate(rel):
        size = max(np.abs(np.asarray(z)).max() for z in Z.values())
        for k, z in Z.items():
            A[i*n:(i+1)*n, k*n:(k+1)*n] += z/max(size, 1)
    r1, a1, b1 = rank(A)
    r2, a2, b2 = rank(np.vstack([np.eye(n)-e(1)*f(G[1]), np.eye(n)-e(2)*f(G[2]), np.eye(n)-R]))
    return N*n-r1-r2, min(a1/max(b1, 1e-300), a2/max(b2, 1e-300)), off


bad = cases = 0
clear = 1e99
shown = {}
for path in sorted(glob.glob(os.path.join([a for a in sys.argv[1:] if not a.startswith("--")][0], "gen_*.npz")), key=lambda p: (len(p), p)):
    nm = os.path.basename(path)[4:-4]
    if len(nm) > 9:
        continue
    d = np.load(path)
    G = {1: d["A"], 2: d["B"], "t": d["T"]}
    w, v = np.linalg.eig(G["t"])                               # put the place that T keeps in the middle
    p = np.real(v[:, np.argmin(abs(w-1))])
    p = p/np.sqrt(-(p @ ETA @ p))*np.sign(p[0])
    boost = np.eye(4)
    boost[0], boost[:, 0] = p, p
    boost[1:, 1:] = np.eye(3)+np.outer(p[1:], p[1:])/(1+p[0])
    back = ETA @ boost.T @ ETA
    G = {k: back @ g @ boost for k, g in G.items()}
    h = lift(tuple(int(c == "F") for c in nm))
    H = np.array([[sum(int(np.sign(x)) for x in h[k] if abs(x) == j) for k in (1, 2)] for j in (1, 2)])
    for q in [(0, 0)]+[q for q in ((0, 1), (1, 0), (1, 1)) if tuple(np.array(q) @ H % 2) == q]:
        out = []
        for s in (1, 2, 3, 4):
            (a, g1, off), (b, g2, off) = (count(G, nm, q, t, s) for t in (1, -1))
            sharp = min(g1, g2)
            if sharp < 30:
                out.append("%d: not clear" % s)
                continue
            clear = min(clear, sharp)
            cases += 1
            want = 0 if s == 1 and q == (0, 0) else s
            bad += (a-b)*(-1)**s != want
            out.append("%d: %d and %d" % (s, a, b))
        print("%-10s sign %d%d   " % (nm, *q)+"   ".join(out), flush=True)
print("cases:", cases, "; the net number is another one than s in", bad, "; the least gap between what is counted and what is nought: %.0e" % clear)
sys.exit(1 if bad or not cases else 0)
