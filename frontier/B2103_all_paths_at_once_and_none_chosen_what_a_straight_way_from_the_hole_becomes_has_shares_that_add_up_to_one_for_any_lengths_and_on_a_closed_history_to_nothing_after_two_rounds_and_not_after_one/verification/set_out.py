"""The same shares with no theorem: set out from the hole in directions taken evenly, follow the path until it first crosses its own track, and ask which way round the loop goes (steps along a, steps along b).
The path is a line down from the hole; it crosses itself where it meets its image under a motion; the crossing is made at the later of the two times.   python3 set_out.py"""
from collections import Counter
import numpy as np
from path_shares import surface, inv, all_paths, share
def motions(A, B, n, most=400.0):
    """all motions of up to n steps whose image of the hole is not too small to matter here, with their steps along a and along b"""
    G = np.array([A, inv(A), B, inv(B)]); D = np.array([(1, 0), (-1, 0), (0, 1), (0, -1)]); M, H, last = G.copy(), D.copy(), np.arange(4); Ms, Hs = [M], [H]
    for _ in range(n - 1):
        N, K, L = [], [], []
        for k in range(4): ok = last != (k ^ 1); N.append(M[ok] @ G[k]); K.append(H[ok] + D[k]); L.append(np.full(ok.sum(), k))
        M, H, last = np.concatenate(N), np.concatenate(K), np.concatenate(L); Ms.append(M); Hs.append(H)
    M, H = np.concatenate(Ms), np.concatenate(Hs); c = np.abs(M[:, 1, 0]); ok = (c > 1e-9) & (c < most); return M[ok], H[ok]
def follow(x, y, N, steps):
    A, B, z, W = surface(x, y); M, H = motions(A, B, steps); a, b, c, d = M[:, 0, 0], M[:, 0, 1], M[:, 1, 0], M[:, 1, 1]; e = a/c; found, free = Counter(), 0
    for t in (np.arange(N) + 0.5)/N*W:
        f = (a*t + b)/(c*t + d); m = -(e - t)*(f - t); h = np.sqrt(np.where(m > 0, m, 0)); own = h/np.maximum((c*t - a)**2 + (c*h)**2, 1e-300); later = np.minimum(h, np.where(m > 0, own, 0)); k = int(np.argmax(later))
        if later[k] <= 0: free += 1; continue
        p, q = map(int, H[k]); found[max((p, q), (-p, -q))] += 1
    return found, free, {h: share(u) for h, (u, v) in all_paths(A, B).items()}
def main(N=1500, steps=11):
    for x, y in ((3.0, 3.0), (3.2, 4.1)):
        found, free, true = follow(x, y, N, steps); print('%d directions, %d not yet caught by loops of %d steps, %d loops that no history writes ; the first six, found and share: %s' % (N, free, steps, sum(n for h, n in found.items() if h not in true), ', '.join('%s %.3f %.3f' % (h, n/N, true[h]) for h, n in sorted(found.items(), key=lambda s: (-s[1], s[0]))[:6])))
if __name__ == '__main__': main()
