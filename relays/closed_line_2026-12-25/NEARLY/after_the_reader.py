"""What a hostile reader inside this session put against the first draft, made again with the maps of nearly.py. cld-fermat. No data.
(1) sizes that are not the same turned over; one sign by itself. (2) the turn done twice only nearly nothing for the matter. (3) a disc put in where none belongs. (4) a gap with a sign? (5) a place round which the letters read the same backwards."""
import sys
import numpy as np
from nearly import S, SIGNS, cells, draw, held, odd, waves
rng = np.random.default_rng(7); ok = True; f = lambda v: ' '.join('%+.5f' % x for x in v); pre, post = draw(60, rng), draw(60, rng)
print('1. u = lrl, 41 rounds. Sizes by the letter alone, l-steps one set and r-steps another')
g = {x: 3**rng.uniform(-1, 1, 6) for x in 'lr'}; w = pre + ''.join('lrl' if i % 2 == 0 else 'rlr' for i in range(41)) + post; one = {1: [], 2: []}; three = {1: 0, 2: 0}
for c in SIGNS:
    D1, D2, m, n = cells(w, c); G = np.ones(m), np.ones(D1.shape[1]), np.ones(D2.shape[1])
    for j in range(n): q = g[w[j]]; G[0][j] = q[0]; G[1][2*j:2*j + 2] = q[1:3]; G[1][2*m + j] = q[3]; G[2][2*j:2*j + 2] = q[4:]
    C = D1*G[1]/G[0][:, None], D2*G[2]/G[1][:, None], m, n; W = waves(*C[:2])
    for r in (1, 2):
        v = np.array([held(*C, s, W)[0][120:120 + 3*r].sum() for s in S])
        if c == (1, 1): one[r] = v
        else: three[r] = three[r] + v
for r in (1, 2): print('   %d round%s  one number: %s   three signs: %s' % (r, 's' if r > 1 else ' ', f(one[r]), f(three[r])))
ok &= abs(one[1]).max() > .01 and abs(one[2]).max() < 1e-4
u = 'lrllr'; w = pre + ''.join(u if i % 2 == 0 else odd(u) for i in range(41)) + post; print('   one sign by itself, u = lrllr, sizes all alike: ' + '; '.join('%d round%s %.5f' % (r, 's' if r > 1 else '', max(abs(held(*C, s, W)[0][160:160 + 5*r].sum()) for s in S)) for C in [cells(w, (-1, 1))] for W in [waves(*C[:2])] for r in (1, 2, 3, 6)))
print('2. closed, the disc kept, and the turn gives the matter a small angle, so that done twice it is only nearly nothing. u = lrl')
for th in (.3, .1, .01):
    out = []
    for grp in (SIGNS[:1], SIGNS[1:]):
        v = np.zeros(len(S))
        for c in grp:
            D1, D2, m, n = cells('lrl', c, True, True); D1, D2 = D1.astype(complex), D2.astype(complex); z = np.exp(1j*th); e = np.zeros(m); e[0] = 1; D1[0, 2*m + n - 1] *= z; D2[0:2, 2*(n - 1):2*n] *= z; D2[2*m:2*m + n, -1] = 1 + z                       # what comes over from the last step to the first
            W = [np.linalg.eigh(X) for X in (D1 @ D1.conj().T, D1.conj().T @ D1 + D2 @ D2.conj().T, D2.conj().T @ D2)]; v += np.array([sum(sg*np.exp(-s*e).sum() for sg, (e, _) in zip((1, -1, 1), W)) for s in S])
        out.append(v)
    print('   angle %.2f  one number: %s   three signs: %s' % (th, f(out[0]), f(out[1])))
ok &= abs(out[0] - 1).max() < .01 and abs(out[1] - 3).max() < .02
print('3. a disc put over two rounds of a history that is only nearly back (u = lrl, 41 rounds)'); w = pre + ''.join('lrl' if i % 2 == 0 else 'rlr' for i in range(41)) + post; D1, D2, m, n = cells(w, (1, 1)); d = np.zeros((D2.shape[0], 1)); d[2*m + 120:2*m + 126] = 1; e = np.linalg.norm(D1 @ d); E = np.hstack([D2, d]); base = held(D1, D2, m, n, 1)[0].sum(); print('   its edge is not closed: what is missing has the length %.4f, for every number of rounds. All steps and the disc, less the same without it: %s' % (e, f([sum(np.sum(x) for x in held(D1, E, m, n, s)) - base for s in S]))); ok &= abs(e - 2**.5) < 1e-9
print('4. the lowest wave above nought with the sign (-,+), drawn histories: ' + ', '.join('%d letters %.5f' % (N, min(x[x > 1e-9].min() for x in (np.linalg.eigvalsh(C[0] @ C[0].T), np.linalg.eigvalsh(C[1].T @ C[1])))) for N in (40, 80, 160, 320) for C in [cells(draw(N, rng), (-1, 1))]))
print('5. a place round which the letters read the same backwards for so many steps, drawn ones beyond. The count with the turn put in, one number')
for name, sw, M in (('backwards; a goes into its opposite, b stays (the space is not turned over)', False, np.array([[-1, 0], [0, 1.]])), ('backwards, l and r exchanged; a goes into b, b into the opposite of a (the space is turned over)', True, np.array([[0, -1.], [1, 0]]))):
    print('   ' + name)
    for k in (2, 4, 8, 16, 32):
        h = draw(80, rng); left = h[:k][::-1]; w = draw(80 - k, rng) + (odd(left) if sw else left) + h; c = 80; D1, D2, m, n = cells(w, (1, 1)); J0 = np.zeros((m, m)); J1 = np.zeros((D1.shape[1],)*2); J2 = np.zeros((D2.shape[1],)*2)
        for i in range(-k, k + 1): J0[c - i, c + i] = 1; J1[2*(c - i):2*(c - i) + 2, 2*(c + i):2*(c + i) + 2] = M
        for j in range(c - k, c + k): J1[2*m + 2*c - 1 - j, 2*m + j] = -1
        for j in range(c - k, c + k): p = 2*c - 1 - j; y, res, *_ = np.linalg.lstsq(D2[:, 2*p:2*p + 2], J1 @ D2[:, 2*j:2*j + 2], rcond=None); assert np.allclose(D2[:, 2*p:2*p + 2] @ y, J1 @ D2[:, 2*j:2*j + 2]); J2[2*p:2*p + 2, 2*j:2*j + 2] = y
        W = waves(D1, D2); v = [sum(sg*np.einsum('ij,jk,k,ik->', J, V, np.exp(-s*np.maximum(e, 0)), V, optimize=True) for sg, J, (e, V) in zip((1, -1, 1), (J0, J1, J2), W)) for s in S]; print('      %2d steps: %s' % (k, f(v)))
    ok &= max(abs(np.array(v) - 1)) < .05
print('DECISIVE: every point of the reader holds: %s' % ('yes' if ok else 'NO')); sys.exit(0 if ok else 1)
