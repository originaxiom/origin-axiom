"""M21. No weight at all: every word of up to N letters once, a soft end in the number of letters as in B2124 (cos^6). The words are not listed: what all words of n letters add up to is the n-th coefficient, in z, of - log det(1 - L L), read off a circle.
So N can go on far beyond 18. python3 no_weight.py FROM TO : a stretch of pitches, kept in a file; python3 no_weight.py all : the eight highest places for each N. No data."""
import glob, sys
import numpy as np
from runs_sum import L, N as D
R0, M, TOP = .52, 128, 56
def coefficients(r):
    z = R0*np.exp(2j*np.pi*np.arange(M)/M); v = []
    for y in z: A = L(-1j*r, y); v.append(np.linalg.eigvals(A @ A))
    v = np.array(v); lam = -np.log(1 - v).sum(1); ph = np.unwrap(lam.imag); c = np.fft.fft(lam.real + 1j*ph)/M; return (c[:TOP + 1]/R0**np.arange(TOP + 1)).real
if sys.argv[1] != 'all':
    a, b = float(sys.argv[1]), float(sys.argv[2]); r = np.arange(a, b - 1e-9, .04); np.save('part_%05.2f.npy' % a, np.column_stack([r, [coefficients(x) for x in r]]))
else:
    T = np.concatenate([np.load(f) for f in sorted(glob.glob('part_*.npy'))]); r, C = T[:, 0], T[:, 1:]; print('places from %.2f to %.2f; tones 9.53 12.17 13.78 14.36 16.14 16.64 17.74 18.18 19.42 19.48' % (r[0], r[-1]))
    for N in (14, 18, 24, 32, 42, 56):
        n = np.arange(2, N + 1); S = C[:, n] @ np.cos(np.pi*n/(2*N + 2))**6; f = S - np.polynomial.chebyshev.chebval((r - 13.5)/6.5, np.polynomial.chebyshev.chebfit((r - 13.5)/6.5, S, 6)); pk = [(f[m], r[m]) for m in range(1, len(r) - 1) if f[m] == f[max(0, m - 7):m + 8].max()]; pk = sorted(pk, reverse=True)[:8]
        print('    up to %2d letters: %s   the highest is %.1f times the eighth' % (N, ' '.join('%.2f' % q for q in sorted(p[1] for p in pk)), pk[0][0]/abs(pk[-1][0])))
