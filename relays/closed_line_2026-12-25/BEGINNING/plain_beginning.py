"""The plainest beginning: the first wall is folded by both records into their opposites, with time turned back; then come drawn letters. cld-fermat's own. No data.
That turn goes with every add, so any letters may follow; done twice it is nothing. Folded, the cells of the first wall that the turn takes into themselves with a minus are gone, and all later ones are there whole.
The hand held near the beginning for the time s: even cells less odd ones after spreading, up to the middle of a later wall. Loop round both records closed (a face on every wall, a solid cell on every step) or left open.
A field may answer the turn with a sign e of its own. python3 plain_beginning.py [planted]: the fold is left out"""
import sys
import numpy as np
PLANT = len(sys.argv) > 1; S = (.3, 1, 3, 10, 30); SIGNS = [(1, 1), (-1, 1), (1, -1), (-1, -1)]; rng = np.random.default_rng(20261229)
def draw(N):
    out = []; x = 2**rng.random() - 1; c = 0
    while len(out) < N: y = 1/x; k = int(y); x = max(y - k, 1e-9); out += ['lr'[c]]*min(k, N); c = 1 - c
    return ''.join(out[:N])
def space(w, c, e, closed):
    n = len(w); m = n + 1; F = m if closed else 0; D1 = np.zeros((m, 2*m + n)); D2 = np.zeros((2*m + n, 2*n + F)); D3 = np.zeros((2*n + F, n if closed else 0)); first = c; a = lambda j: 2*j; b = lambda j: 2*j + 1; t = lambda j: 2*m + j; A = lambda j: 2*j; B = lambda j: 2*j + 1; f = lambda j: 2*n + j
    for j in range(m):
        D1[j, a(j)] = c[0] - 1; D1[j, b(j)] = c[1] - 1
        if closed: D2[a(j), f(j)] = 1 - c[1]; D2[b(j), f(j)] = c[0] - 1
        if j == n: break
        d = (c[0], c[0]*c[1]) if w[j] == 'l' else (c[0]*c[1], c[1]); D1[j + 1, t(j)] = 1; D1[j, t(j)] = -1; D2[a(j + 1), A(j)] = D2[b(j + 1), B(j)] = 1; D2[a(j), A(j)] = D2[b(j), B(j)] = -1; D2[t(j), A(j)] = 1 - d[0]; D2[t(j), B(j)] = 1 - d[1]
        if w[j] == 'l': D2[a(j), B(j)] = -c[1]
        else: D2[b(j), A(j)] = -c[0]
        c = d
    if closed:
        for j in range(n):
            for sg in (-1, 1):                                                                            # the face of this wall may come over with the sign of its base point
                y, *_ = np.linalg.lstsq(D2[:, [A(j), B(j)]], -(D2[:, f(j + 1)] + sg*D2[:, f(j)]), rcond=None); z = np.zeros(2*n + F); z[[A(j), B(j)]] = y; z[f(j + 1)] = 1; z[f(j)] = sg
                if np.allclose(D2 @ z, 0): D3[:, j] = z; break
            else: raise SystemExit('no solid cell')
            if (first == (1, 1)): D3[f(j), j] = -1
    assert not np.any(D1 @ D2) and np.allclose(D2 @ D3, 0); x = first; keep0, keep1, keep2 = np.ones(m, bool), np.ones(2*m + n, bool), np.ones(2*n + F, bool)
    if not PLANT:
        keep0[0] = e == 1; keep1[a(0)] = -x[0]*e == 1; keep1[b(0)] = -x[1]*e == 1
        if closed: keep2[f(0)] = x[0]*x[1]*e == 1
    G = [D1[keep0][:, keep1], D2[keep1][:, keep2], D3[keep2]]; return G, (keep0, keep1, keep2), m, n
def count(w, c, e, closed, J):
    (D1, D2, D3), keep, m, n = space(w, c, e, closed); W = [np.linalg.eigh(X) for X in (D1 @ D1.T, D1.T @ D1 + D2 @ D2.T, D2.T @ D2 + D3 @ D3.T, D3.T @ D3)]; out = []
    for s in S:
        full = []
        for (E, V), k, size in zip(W, (*keep, None), (m, 2*m + n, 2*n + (m if closed else 0), n)):
            d = (V*V) @ np.exp(-s*np.maximum(E, 0)) if len(E) else np.zeros(0)
            if k is None: full.append(d)
            else: z = np.zeros(size); z[k] = d; full.append(z)
        p, q, r, u = full; wall = lambda j: p[j] - q[2*j] - q[2*j + 1] + (r[2*n + j] if closed else 0); step = lambda j: -q[2*m + j] + r[2*j] + r[2*j + 1] - (u[j] if closed else 0); out.append(sum(wall(j) + step(j) for j in range(J)) + wall(J)/2)
    return np.array(out)
if __name__ == '__main__':
    ok = True; far = 0
    for closed, w in [(q, draw(70)) for q in (True, False) for _ in range(4)]:
        print('the loop round both records %s; letters %s...' % ('closed' if closed else 'left open', w[:30])); seen = {}
        for c in SIGNS:
            for e in (1, -1): seen[c, e] = v = count(w, c, e, closed, 40); far = max(far, abs(v - round(2*v[0])/2).max()); print('   sign %-8s the turn answered with %+d: %s' % (str(c), e, ' '.join('%+.4f' % x for x in v)))
        plain = {round(2*float(seen[(1, 1), e][0])) for e in (1, -1)}; signed = {round(2*float(seen[c, e][0])) for c in SIGNS[1:] for e in (1, -1)}; print('   halves held: without a sign %s, with one %s; the same for some choice: %s' % (sorted(plain), sorted(signed), bool(plain & signed))); ok &= plain == ({-4, 4} if closed else {-3, 3}) and signed == ({0} if closed else {-1, 1})
    print('the largest distance from a whole number of halves, for any time and history: %.2f' % far)
    print('DECISIVE: the plainest beginning parts every family, by whatever answer to the turn: %s' % ('yes' if ok else 'NO')); sys.exit(0 if ok else 1)
