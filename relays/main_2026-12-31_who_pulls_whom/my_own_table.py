"""Main's own count, before reading the SM seat's program: the light halves of one family of five letters, ten and five-bar (15 states of one hand).  One exchange of the force pulls two of them with minus the sum over generators T x T.
The kept twelve count 1, the parted twelve b.  Which pair is pulled most, for every way to part the five letters?  A pair that has no spin is symmetric in the rest (one family) or, with families, either.  Exact table by number; no data."""
import itertools, numpy as np
def gens(n):
    G = []
    for i in range(n):
        for j in range(i + 1, n):
            a = np.zeros((n, n), complex); a[i, j] = a[j, i] = .5; G.append((a, (i, j))); a = np.zeros((n, n), complex); a[i, j], a[j, i] = -.5j, .5j; G.append((a, (i, j)))
    for k in range(1, n): d = np.diag([1.] * k + [-k] + [0.] * (n - k - 1)).astype(complex); G.append((d / np.sqrt(2 * k * (k + 1)), None))
    return G
pairs = list(itertools.combinations(range(5), 2)); ix = {p: k for k, p in enumerate(pairs)}
def ten(t):
    M = np.zeros((10, 10), complex)
    for (i, j), c in ix.items():
        for k in range(5):
            for (p, q), z in (((k, j), t[k, i]), ((i, k), t[k, j])):
                if p != q and z: M[ix[tuple(sorted((p, q)))], c] += z * (1 if p < q else -1)
    return M
def rep(t): return np.block([[ten(t), np.zeros((10, 5))], [np.zeros((5, 10)), -t.T]])
def pulls(part, b):
    """largest pull for each set of charges; part: which letters are in the first group"""
    P = np.zeros((225, 225), complex)
    for t, at in gens(5): w = b if at and ((at[0] in part) != (at[1] in part)) else 1.; r = rep(t); P -= w * np.kron(r, r)
    H = np.kron(rep(np.diag([i in part for i in range(5)]) * 1.0 + 0j), np.eye(15)) + np.kron(np.eye(15), rep(np.diag([i in part for i in range(5)]) * 1.0 + 0j)); N = np.kron(rep(np.eye(5) + 0j), np.eye(15)) + np.kron(np.eye(15), rep(np.eye(5) + 0j))
    ev, V = np.linalg.eigh((P + P.conj().T) / 2); out = []
    for e in sorted(set(np.round(ev, 7)), reverse=True)[:4]:
        W = V[:, np.isclose(ev, e, atol=1e-6)]; a = W.conj().T @ H @ W; n = W.conj().T @ N @ W; sw = np.zeros((225, 225)); idx = np.arange(225); sw[idx, (idx % 15) * 15 + idx // 15] = 1
        out.append((round(float(e), 5), W.shape[1], 'letters %s' % sorted({int(round(z)) for z in np.linalg.eigvalsh(n)}), 'of them in the first group %s' % sorted({int(round(z)) for z in np.linalg.eigvalsh(a)}), 'same for both ways round' if np.allclose(sw @ W, W, atol=1e-6) or np.allclose(W.conj().T @ sw @ W, np.eye(W.shape[1]), atol=1e-6) else 'mixed'))
    return out
if __name__ == "__main__":
    for b in (0., .25, .5, .75, 1.):
        d, c = 14/5 + 2*b, 9/5 + (1 + 8*b*b)**.5; print('b = %.2f  by the SM seat\'s formulas, halved (its unit is twice this one): doublet %.5f, coloured %.5f' % (b, d / 2, c / 2))
        for r in pulls({0, 1, 2}, b)[:3]: print('      ', r)
    print('no part of the force parted: ', pulls(set(), 1.)[:2]); print('a pair with an opposite, ten with ten-bar, nothing left over: 2 C(10) in this unit =', 2 * 18 / 5 / 2 * 1.0, '(36/5 in the seat\'s)')
