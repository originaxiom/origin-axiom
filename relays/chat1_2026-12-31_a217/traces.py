"""A217, third program: what have the telling states in common? And more of our own pairs."""
import os, io, contextlib, importlib.util, collections, time, sys
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(here, n+'.py')); m = importlib.util.module_from_spec(s)
    src = open(os.path.join(here, n+'.py')).read()
    if n == 'own_pairs': src = src.split("rng = np.random.default_rng(218)")[0]
    m.__file__ = os.path.join(here, n+'.py')
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, n, 'exec'), m.__dict__)
    return m
op = load('own_pairs'); fs = op.fs; t0 = time.time(); rng = np.random.default_rng(219)
def two_part(R, m):                                       # all matrices of determinant one, upper triangular modulo the prime with ones there
    x = np.arange(m.size); a, b, c, d = m.dec(x); return x[m.det1(x)]
def pool(R, m):
    n = R.n; un = np.array([x for x in range(n) if (R.M[x] == m.one1).any()]); iv = np.zeros(n, int); iv[un] = [int(np.where(R.M[x] == m.one1)[0][0]) for x in un]
    non = np.array([x for x in range(n) if x not in set(un)]); a, b, c = np.meshgrid(un, np.arange(n), non, indexing='ij'); a, b, c = a.ravel(), b.ravel(), c.ravel()
    d = R.M[iv[a], R.A[m.one1, R.M[b, c]]]; return m.enc(a, b, c, d)
def tr(R, m, x): a, b, c, d = m.dec(x); return R.A[a, d]
R = fs.F2t(5); m = fs.make(R); P = pool(R, m); T = tr(R, m, P); print("states of the 2-part over", R.name, ":", len(P), "matrices; traces met", sorted(set(T.tolist())))
print("1. free draws"); c = collections.Counter(); pat = collections.Counter(); N = 6000
for _ in range(N):
    X = [int(v) for v in rng.choice(P, 3)]; r = fs.tell(m, *X)
    if r is None: c['nothing'] += 1; continue
    k = 'inside' if r[0] else 'OUTSIDE'; c[k] += 1
    if k == 'OUTSIDE': X4 = int(m.inv(m.mul(m.mul(X[0], X[1]), X[2]))); pat[tuple(sorted(int(tr(R, m, x)) for x in X+[X4]))] += 1
print("  ", dict(c), "; traces of the telling ones:", dict(pat.most_common(12)), round(time.time()-t0), "s", flush=True)
print("2. four equal traces"); c = collections.Counter(); by = {t: P[T == t] for t in set(T.tolist())}; seen = collections.Counter()
while sum(c.values()) < 4000 and time.time()-t0 < 260:
    t = int(rng.choice(list(by))); A = rng.choice(by[t], 3*256).reshape(3, 256); X4 = m.inv(m.mul(m.mul(A[0], A[1]), A[2]))
    for j in np.where(tr(R, m, X4) == t)[0]:
        r = fs.tell(m, *(int(v) for v in A[:, j])); k = 'nothing' if r is None else ('inside' if r[0] else 'OUTSIDE'); c[k] += 1; seen[(t, k)] += 1
print("  ", dict(c), "; by trace:", {str(k): v for k, v in sorted(seen.items()) if k[1] != 'nothing'}, round(time.time()-t0), "s", flush=True)
print("3. our own pairs, 2-part only")
for R, lim in ((fs.F2t(4), 25), (fs.F2t(5), 60), (fs.F4t(3), 60), (fs.F2t(6), 90)):
    m = fs.make(R); P = pool(R, m); c = collections.Counter(); hit = []; t1 = time.time()
    while time.time()-t1 < lim:
        A, B = (int(v) for v in rng.choice(P, 2)); Q = op.Pair(m, A, B)
        if not Q.ok: c['half turn does not go over'] += 1; continue
        r = fs.tell(Q, *Q.X[:3]); k = 'nothing' if r is None else ('inside' if r[0] else 'OUTSIDE'); c[k] += 1
        if k == 'OUTSIDE' and len(hit) < 2: hit.append(([tuple(int(v) for v in m.dec(x)) for x in (A, B)], r[1:]))
    print("  ", R.name, dict(c), hit, round(time.time()-t0), "s", flush=True)
