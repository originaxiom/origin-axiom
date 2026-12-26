"""Hostile reading of M12: own code for the ladder. T-invariants are found on the quotient itself, not by a trace. Data-free."""
import itertools, sys, pathlib, random
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent)); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.parent/'K10/first'))
rk = lambda M: 0 if 0 in M.shape else int(np.linalg.matrix_rank(M, tol=1e-7))
def ker(M):
    u, s, v = np.linalg.svd(M); return v[int((s > 1e-7).sum()):].T
# a word is a list of (letter, +-1); a run is a dict letter -> word
inv = lambda w: [(x, -e) for x, e in reversed(w)]
def sub(p, w): return [y for x, e in w for y in (p[x] if e > 0 else inv(p[x]))]
def red(w):
    o = []
    for x in w:
        if o and o[-1] == (x[0], -x[1]): o.pop()
        else: o.append(x)
    return o
def mat(w, G, d):
    M = np.eye(d)
    for x, e in w: M = M @ (G[x] if e > 0 else np.linalg.inv(G[x]))
    return M
def fox(w, x, G, d):
    M, D = np.eye(d), np.zeros((d, d))
    for y, e in w:
        if e > 0: D = D + (M if y == x else 0); M = M @ G[y]
        else: M = M @ np.linalg.inv(G[y]); D = D - (M if y == x else 0)
    return D
def ladder(p, l, G, T, n=1):
    X = sorted(p); d = len(T); I = np.eye(d); q = {x: [(x, 1)] for x in X}
    for _ in range(2*n): q = {x: red(sub(p, q[x])) for x in X}
    turned = red(sub(p, l)) == red(inv(l)); kept = red(sub(p, l)) == red(l); assert turned or kept
    J = np.block([[fox(p[x], y, G, d) for y in X] for x in X]); Ti = np.linalg.inv(T); L = mat(l, G, d)
    ds = [np.zeros((d, 0)), np.vstack([G[x] - I for x in X]), np.block([[fox(q[x], y, G, d) for y in X] for x in X]) - np.eye(d*len(X)), np.hstack([fox(l, y, G, d) for y in X]), np.zeros((0, d))]
    t1 = np.kron(np.eye(len(X)), Ti) @ J; t = [Ti, t1, t1, -Ti @ np.linalg.inv(L) if turned else Ti]
    good = max(np.abs(ds[k + 1] @ ds[k]).max(initial=0) for k in range(4)) < 1e-7 and all(np.abs(ds[k + 1] @ t[k] - t[k + 1] @ ds[k + 1]).max() < 1e-7 for k in range(3))
    h = []
    for k in range(4):
        Z = ker(ds[k + 1]) if ds[k + 1].shape[0] else np.eye(len(t[k])); B = ds[k]; Y = (t[k] - np.eye(len(t[k]))) @ Z       # z with (t - 1) z a difference, less the differences
        h.append(Z.shape[1] - (rk(np.hstack([Y, B])) - rk(B)) - rk(B))
    s = sum(np.trace(np.linalg.matrix_power(T, k)) + np.trace(np.linalg.matrix_power(T, k) @ L) for k in range(1, 2*n, 2))/(2*n) if turned else 0
    return good, tuple(h), h[0] - h[1] + h[2] - h[3], s
a, b, c, d_ = [[(x, 1)] for x in 'abcd']; Lm = {'a': a, 'b': b + a}; Pm = {'a': b, 'b': a}
def run(w):
    p = {'a': a, 'b': b}
    for m in w.replace('F', 'LP'): p = {x: red(sub(p, (Lm if m == 'L' else Pm)[x])) for x in p}      # m1 o m2 o ...
    return p
l2 = a + b + inv(a) + inv(b)
if __name__ == '__main__':
    S = [np.eye(4)[list(q)] for q in itertools.permutations(range(4))]; R = random.Random(1); bad = 0
    for n in (1, 2, 3):
        cnt, nets, non = 0, set(), 0
        for w in ('F', 'FFF', 'FLL', 'FFFL', 'FL', 'FF', 'FFL'):
            p = run(w)
            for A in S:
                for B in S:
                    G = {'a': A, 'b': B}; pa, pb = mat(p['a'], G, 4), mat(p['b'], G, 4)
                    for T in S:
                        if (np.linalg.matrix_power(T, 2*n) == S[0]).all() and (n == 1 or not (T @ T == S[0]).all()) and np.allclose(T @ A, pa @ T) and np.allclose(T @ B, pb @ T):
                            if R.random() > .25: continue
                            g, h, net, s = ladder(p, l2, G, T, n); cnt += 1; bad += not g or abs(net - s) > 1e-6; nets.add(net); non += not np.allclose(A @ B, B @ A)
        print('two records, T to the power %d nothing: %d ways of moving four things (%d where the words do not commute), odd and even runs, nets %s, off so far %d' % (2*n, cnt, non, sorted(nets), bad))
    l4 = l2 + c + d_ + inv(c) + inv(d_); turn = {'a': d_, 'b': c, 'c': b, 'd': a}; adds = [{'a': a, 'b': b + a, 'c': c, 'd': d_}, {'a': a, 'b': b, 'c': c, 'd': d_ + c}, {'a': a + b, 'b': b, 'c': c, 'd': d_}]
    S3 = [np.eye(3)[list(q)] for q in itertools.permutations(range(3))]; I1 = np.eye(1); cnt, nets, non = 0, set(), 0
    for k in range(4):
        for seq in itertools.product(range(3), repeat=k):
            p = dict(turn)
            for i in seq: p = {x: red(sub(p, adds[i][x])) for x in p}
            assert red(sub(p, l4)) == red(inv(l4)); g, h, net, s = ladder(p, l4, {x: I1 for x in 'abcd'}, I1); bad += not g or net != 1 or s != 1
            if k == 3 and seq in ((0, 1, 2), (0, 0, 1), (2, 0, 2)):
                print('   four records, adds %s after a>d b>c c>b d>a: V = 1 stands %s' % (seq, h))
                for Q in itertools.product(S3, repeat=4):
                    G = dict(zip('abcd', Q))
                    for T in S3:
                        if (T @ T == S3[0]).all() and all(np.allclose(T @ G[x], mat(p[x], G, 3) @ T) for x in G): g, h, net, s = ladder(p, l4, G, T); cnt += 1; bad += not g or abs(net - s) > 1e-6; nets.add(net); non += not np.allclose(mat(l4, G, 3), S3[0])
    print('four records: a>d b>c c>b d>a turns the loop of both pairs round; with adds 1, 4, 4, 1 goes; %d ways of moving three things (%d where the loop does something), nets %s, off %d' % (cnt, non, sorted(nets), bad))
    from ladder import runs
    H = lambda w: np.linalg.multi_dot([np.eye(2)] + [np.array([[1, 1], [1, 0]]) if m == 'F' else np.array([[1, 0], [1, 1]]) for m in w] + [np.eye(2)])
    odd = [w for w in runs(8) if w.count('F') % 2]; tr = {}
    for w in odd:
        p = run(w); M = np.array([[sum(e for x, e in p[y] if x == z) for z in 'ab'] for y in 'ab']); tr[w] = abs(int(M.trace())); 
        if (M % 2 == np.eye(2)).all(): print('   leaves the three signs alone:', w, 'trace', tr[w])
    print('traces of the 42 odd runs above 60, passed over by ladder.py: %s; phases kept by the others %d' % ([w for w in odd if tr[w] > 60], sum(v for v in tr.values() if v <= 60)))
    print('swap alone, V = 1:', ladder(Pm, l2, {'a': I1, 'b': I1}, I1)[1:]); I4 = np.eye(4)
    print('the tick, four numbers (1, -1, -1, -1): the ladder', ladder(run('F'), l2, {'a': I4, 'b': I4}, np.diag([1., -1, -1, -1]))[1:3], '; the group of the words alone is nothing, and there only the start is left: +1')
    print('OFF: %d' % bad)
