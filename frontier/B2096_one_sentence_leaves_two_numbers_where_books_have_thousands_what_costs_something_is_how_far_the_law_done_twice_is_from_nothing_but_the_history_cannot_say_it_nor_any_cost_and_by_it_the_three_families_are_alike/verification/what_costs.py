"""P-937: what costs something is how far the law done twice is from nothing.  Five letters, the 32 products of them; a length on the letters makes 'take away' the opposite of 'put in'.
1. Which changes of the letters have an opposite that is a change again.
2. The law d + F, with F an odd change without divergence: a letter goes to nothing (5), to two (45), to four (15).  F twice, by where it lands: one letter to one (24), one to three (40).
3. The second form, F and its opposite together: the second variation at the lowest value, F = 'the fifth letter goes to nothing'.
Made again by main without reading agy-exp's program (M129's note, row 2321).   python3 what_costs.py"""
import itertools, numpy as np
N = 5; SETS = [s for r in range(N + 1) for s in itertools.combinations(range(N), r)]; IX = {s: i for i, s in enumerate(SETS)}; D = len(SETS)
def put(a):
    M = np.zeros((D, D))
    for s in SETS:
        if a not in s: M[IX[tuple(sorted(s + (a,)))], IX[s]] = (-1)**sum(x < a for x in s)
    return M
P = [put(a) for a in range(N)]; T = [p.T for p in P]
def prod(s):
    M = np.eye(D)
    for x in s: M = M @ P[x]
    return M
def changes(k):
    """an orthonormal basis of the changes that send a letter to k letters and have no divergence"""
    raw = [(s, a) for s in itertools.combinations(range(N), k) for a in range(N)]; ops = np.array([(prod(s) @ T[a]).ravel() for s, a in raw]); low = list(itertools.combinations(range(N), k - 1)) if k else []; div = np.zeros((len(low), len(raw)))
    for j, (s, a) in enumerate(raw):
        if a in s: i = s.index(a); div[low.index(s[:i] + s[i + 1:]), j] = (-1)**i
    null = np.eye(len(raw)) if not low else np.linalg.svd(div)[2][np.linalg.matrix_rank(div):]; return np.linalg.qr((null @ ops).T)[0].T.reshape(-1, D, D)
B = {k: changes(k) for k in range(5)}
W = np.array([(prod(s) @ T[a]).ravel() for k in range(6) for s in itertools.combinations(range(N), k) for a in range(N)]); V = np.linalg.svd(W, full_matrices=False)[2][:np.linalg.matrix_rank(W)]
def opposites(k): return int((np.linalg.svd(np.array([x.T.ravel() for x in B[k]]) @ V.T, compute_uv=False) > 1 - 1e-9).sum())
def lands(j, k):
    """the span of the brackets of a change to j letters with one to k: its size, and to how many letters it goes"""
    M = np.array([(x @ y + y @ x).ravel() for x in B[j] for y in B[k]]); r = np.linalg.matrix_rank(M, tol=1e-8); home = [m for m in range(5) if r and np.linalg.norm(M - (M @ B[m].reshape(len(B[m]), -1).T) @ B[m].reshape(len(B[m]), -1)) < 1e-8]; return r, home
def second_variation():
    odd = [(k, x) for k in (0, 2, 4) for x in B[k]]; H = [(k, x + x.T) for k, x in odd] + [(k, 1j*(x - x.T)) for k, x in odd]; g = P[4] + T[4]; assert np.allclose(g @ g, np.eye(D)); out = {}
    for q in (0, 2, 4):
        A = np.array([(lambda m: np.concatenate([m.real.ravel(), m.imag.ravel()]))(g @ h + h @ g) for k, h in H if k == q]); n = np.array([np.trace(h.conj().T @ h).real for k, h in H if k == q]).mean(); w, c = np.unique(np.round(np.linalg.eigvalsh(A @ A.T)/n, 6) + 0., return_counts=True); out[q] = dict(zip([round(float(x), 6) for x in w], c.tolist()))
    return out
if __name__ == '__main__':
    print('changes without divergence, by how many letters a letter goes to: %s, in all %d' % (', '.join('%d: %d' % (k, len(b)) for k, b in B.items()), sum(map(len, B.values())))); print('of these the opposite is a change again: %s' % ', '.join('%d: %d' % (k, opposites(k)) for k in B))
    print('F twice: %s' % '; '.join('to %d with to %d: %s' % (j, k, 'nothing' if not r else '%d directions, a letter to %d' % (r, h[0])) for j, k in ((0, 0), (0, 2), (0, 4), (2, 2), (2, 4), (4, 4)) for r, h in [lands(j, k)]))
    v = second_variation(); print('the second form at its lowest, 130 real directions; how much they cost, in units of the value squared, and how many: %s' % '; '.join('to %d: %s' % (k, ', '.join('%g: %d' % x for x in d.items())) for k, d in v.items())); print('that cost nothing: %d' % sum(d.get(0., 0) for d in v.values()))
