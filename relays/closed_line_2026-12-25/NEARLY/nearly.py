"""Is it enough if a history comes back nearly? cld-fermat's own. No data.
Cells of a history of l and r (l: a stays, b -> b a; r: a -> a b, b stays): at each step one place v, three ways a, b, t (t goes on to the next step), two rules A, B (what a and b of the next step are in letters of this one).
Coefficients: one of the four signs that two records can carry, (+,+) being the number that nothing touches; a step takes signs into signs, so each is followed by itself.
The hand held at a step for the time s: exp(-s Laplacian) on the even cells of the step less the same on its odd ones. On a closed history all steps together (and the disc) give the count for every s.
A closed odd history u: after u the records change places; the turn done twice is nothing: one disc over the way gone round twice. (The last cell of all is taken over into its opposite by the turn, and is not there if every sign is kept; B2090.)
Each cell may have a size of its own, told by the letters round it (section 5): then the maps are rescaled, and nothing else changes.
python3 nearly.py [planted]    planted: the disc is left out of the closed ones, which must be caught"""
import sys
import numpy as np
PLANT = len(sys.argv) > 1; SIGNS = [(1, 1), (-1, 1), (1, -1), (-1, -1)]; S = (.3, 1, 3, 10, 30, 100)
def follow(c, x): return (c[0], c[0]*c[1]) if x == 'l' else (c[0]*c[1], c[1])                                              # the sign as the next step's letters see it
def cells(w, c, closed=False, disc=False):
    """the two boundary maps, from ways to places and from rules to ways"""
    n = len(w); m = n if closed else n + 1; D1 = np.zeros((m, 2*m + n)); D2 = np.zeros((2*m + n, 2*n + disc)); a = lambda j: 2*j; b = lambda j: 2*j + 1; t = lambda j: 2*m + j; start = c
    for j in range(m):
        D1[j, a(j)] += c[0] - 1; D1[j, b(j)] += c[1] - 1
        if j == n: break
        d = follow(c, w[j]); k = j + 1; swap = closed and k == n; k %= m; D1[k, t(j)] += 1; D1[j, t(j)] -= 1; A, B = 2*j, 2*j + 1
        if swap: D2[b(k), A] += 1; D2[a(k), B] += 1                                                                               # the records change places
        else: D2[a(k), A] += 1; D2[b(k), B] += 1
        D2[t(j), A] += 1 - d[0]; D2[t(j), B] += 1 - d[1]; D2[a(j), A] -= 1; D2[b(j), B] -= 1
        if w[j] == 'l': D2[a(j), B] -= c[1]
        else: D2[b(j), A] -= c[0]
        c = d
    if closed: assert (c[1], c[0]) == start, 'this sign is not kept'
    if disc: D2[2*m:2*m + n, -1] = 2
    assert not np.any(D1 @ D2); return D1, D2, m, n
def waves(D1, D2): return [np.linalg.eigh(X) for X in (D1 @ D1.T, D1.T @ D1 + D2 @ D2.T, D2.T @ D2)]
def held(D1, D2, m, n, s, W=None):
    """what each step holds, and what the disc holds"""
    p, q, r = [(V*V) @ np.exp(-s*np.maximum(e, 0)) for e, V in (W or waves(D1, D2))]; h = p.copy(); h -= q[0:2*m:2] + q[1:2*m:2]; h[:n] -= q[2*m:]; h[:n] += r[0:2*n:2] + r[1:2*n:2]; return h, r[2*n:].sum()
def sized(w, C, f):
    """sizes by the letters: is the letter before, and the one after, like this one; and is the record the one that grows at this step. Told so, a stretch turned over has the same sizes"""
    D1, D2, m, n = C; at = lambda j: (int(0 < j < n and w[j - 1] == w[j]), int(j + 1 < n and w[j + 1] == w[j])); g = np.ones(m), np.ones(D1.shape[1]), np.ones(D2.shape[1])
    for j in range(n):
        u, v = at(j); r = int(w[j] == 'r'); g[0][j] = f[0, 0, u, v]; g[1][2*j + 1 - r] = f[1, 0, u, v]; g[1][2*j + r] = f[1, 1, u, v]; g[1][2*m + j] = f[0, 1, u, v]; g[2][2*j + 1 - r] = f[2, 0, u, v]; g[2][2*j + r] = f[2, 1, u, v]
    return D1*g[1]/g[0][:, None], D2*g[2]/g[1][:, None], m, n
def odd(u): return u.translate(str.maketrans('lr', 'rl'))
def draw(N, rng):
    """by the share: in runs, as B2123 has it; x is the smaller record over the larger one"""
    out = []; x = 2**rng.random() - 1; c = 0
    while len(out) < N: y = 1/x; k = int(y); x = y - k; out += ['lr'[c]]*min(k, N); c = 1 - c; x = x if x > 1e-9 else 2**rng.random() - 1
    return ''.join(out[:N])
if __name__ == '__main__':
    ok = True; rng = np.random.default_rng(20261227); print('1. CLOSED odd histories that keep all three signs: the count, for the time s = ' + ', '.join('%g' % s for s in S))
    for u in ('lrl', 'lrlrr', 'lrlrlrlrl'):
        for disc in (True, False):
            one, three = [], []
            for c in SIGNS:
                C = cells(u, c, True, disc and not PLANT); W = waves(*C[:2]); v = [sum(np.sum(z) for z in held(*C, s, W)) for s in S]; (one if c == (1, 1) else three).append(v)
            one, three = np.array(one).sum(0), np.array(three).sum(0); print('   %-10s %-28s one number: %s   three signs: %s' % (u, 'the turn twice is nothing' if disc else 'closed, its end left open', ' '.join('%.6f' % abs(x) for x in one), ' '.join('%.6f' % abs(x) for x in three))); ok &= np.allclose(one, disc) and np.allclose(three, 3*disc)
    print('2. NEARLY: a drawn history of 60 letters, then u, u turned over, u, ... for so many rounds, then a drawn one of 60 letters. What the middle round holds'); pre, post = draw(60, rng), draw(60, rng); last = {}
    for u in ('lrl', 'lrlrr'):
        for k in (1, 3, 5, 9, 17, 33):
            w = pre + ''.join(u if i % 2 == 0 else odd(u) for i in range(k)) + post; i = 60 + (k//2)*len(u); rows = []
            for c in SIGNS: C = cells(w, c); W = waves(*C[:2]); rows.append([held(*C, s, W)[0][i:i + len(u)].sum() for s in S])
            one, three = np.array(rows[0]), np.array(rows[1:]).sum(0); last[u, k] = max(abs(one).max(), abs(three).max()); print('   %-6s %2d rounds   one number: %s   three signs: %s' % (u, k, ' '.join('%+.5f' % x for x in one), ' '.join('%+.5f' % x for x in three)))
        ok &= last[u, 33] < .1*last[u, 1] and last[u, 33] < .02
    print('3. FOUND, not planted: in a drawn history of 400,000 letters the places where it comes back turned over for longest'); w = draw(400000, rng); x = np.frombuffer(w.encode(), np.uint8) == ord('l')
    for n in range(3, 12, 2):
        e = np.r_[False, x[n:] != x[:-n], False]; z = np.flatnonzero(np.diff(e.astype(int))); g = z[1::2] - z[::2]; best = None
        for i in np.argsort(-g)[:400]:
            p, q = z[2*i], g[i]; r = w[p:p + n]
            if min(r.count('l'), r.count('r')) and not any(n % d == 0 and r == ''.join(r[:d] if (j % 2 == 0) else odd(r[:d]) for j in range(n//d)) for d in range(1, n)): best = (p, q, r); break
        if not best: continue
        p, q, r = best; a, b = max(0, p - 60), p + q + n + 60; y = w[a:b]; i = p - a + (q//2); rows = []
        for c in SIGNS: C = cells(y, c); W = waves(*C[:2]); rows.append([held(*C, s, W)[0][i:i + n].sum() for s in S])
        one, three = np.array(rows[0]), np.array(rows[1:]).sum(0); print('   %-12s alike for %2d letters more   one number: %s   three signs: %s' % (r, q, ' '.join('%+.5f' % v for v in one), ' '.join('%+.5f' % v for v in three)))
    print('4. IS THERE A GAP? The lowest waves above nought, with the number that nothing touches; even / odd cells')
    for N in (50, 100, 200, 400):
        C = cells(draw(N, rng), (1, 1)); e0, e1, e2 = [np.linalg.eigvalsh(X) for X in (C[0] @ C[0].T, C[0].T @ C[0] + C[1] @ C[1].T, C[1].T @ C[1])]; ev = np.sort(np.r_[e0, e2]); od = e1; up = lambda v: v[v > 1e-9][:3]*N*N; print('   open, %3d letters: times the square of the number of letters  even %s   odd %s   at nought: %d even, %d odd' % (N, np.round(up(ev), 2), np.round(up(od), 2), (ev < 1e-9).sum(), (od < 1e-9).sum()))
    for k in (3, 9, 27, 81):
        C = cells(''.join('lr'[j % 2] for j in range(k)), (1, 1), True, True); v = np.sort(np.r_[np.linalg.eigvalsh(C[0] @ C[0].T), np.linalg.eigvalsh(C[1].T @ C[1])]); od = np.linalg.eigvalsh(C[0].T @ C[0] + C[1] @ C[1].T); print('   closed, %2d letters: the first above nought %.5f, times the square of the letters %.2f   at nought: %d even, %d odd' % (k, v[v > 1e-9][0], v[v > 1e-9][0]*k*k, (v < 1e-9).sum(), (od < 1e-9).sum()))
    print('5. DOES IT HANG ON THE SIZES OF THE CELLS? Sizes drawn between a third and three, by the letters round each cell, five times; u = lrlrr; the largest of all s and of one number and three signs')
    for q in range(5):
        f = 3**rng.uniform(-1, 1, (3, 2, 2, 2)); row = []
        for k in (1, 5, 17, 41):
            w = pre + ''.join('lrlrr' if i % 2 == 0 else odd('lrlrr') for i in range(k)) + post; i = 60 + (k//2)*5; v = []
            for c in SIGNS: C = sized(w, cells(w, c), f); W = waves(*C[:2]); v.append([held(*C, s, W)[0][i:i + 5].sum() for s in S])
            v = np.array(v); row.append(max(abs(v[0]).max(), abs(v[1:].sum(0)).max()))
        print('   1, 5, 17, 41 rounds: %s' % ' '.join('%.6f' % x for x in row)); ok &= row[-1] < .003 and row[-1] < row[0]
    print('DECISIVE: closed with the turn done twice nothing, one and three at every s; closed and left open, nought; nearly closed, nought, the more exactly the longer it is alike: %s' % ('yes' if ok else 'NO')); sys.exit(0 if ok else 1)
