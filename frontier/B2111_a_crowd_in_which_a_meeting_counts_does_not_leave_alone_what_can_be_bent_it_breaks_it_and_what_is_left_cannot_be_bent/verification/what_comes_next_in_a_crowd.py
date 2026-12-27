"""B2111, dated note of 2026-12-27: what a crowd in which a meeting costs adds up to, one step past its law of rest. Main's own: added up outright, no graphs.
Two kinds, activities z, costs A/N between different ones. Z = sum over counts of prod (N z)^n / n! exp(-(nAn - diag A n)/(2N)).
log Z = N (sum x + xAx/2) + (1/2) Tr[T - log(1 + T)] + O(1/N), x = z exp(-A x), T = root x A root x (the physical seat, row 2512)."""
from math import lgamma, log
import numpy as np
CASES = (('weak, inside the bound of its proof', ((.12, .06), (.06, .24)), (.6, .9)), ('strong, outside it', ((2, 1), (1, 4)), (1., 2.)), ('a cost between unlike ones alone', ((0, 1.5), (1.5, 0)), (1., .7)))


def rest(A, z):
    x = np.array(z, float)
    for _ in range(5000): x = .5 * x + .5 * np.array(z) * np.exp(-A @ x)
    assert np.allclose(x, np.array(z) * np.exp(-A @ x), atol=1e-13); return x


def log_sum(A, z, N, itself=False):
    m = int(max(z) * N * 2.2) + 60; n = np.arange(m); a, b = n[:, None], n[None, :]; f = np.array([lgamma(k + 1) for k in range(m)])
    e = a * log(N * z[0]) + b * log(N * z[1]) - f[:, None] - f[None, :] - (A[0, 0] * a * a + A[1, 1] * b * b + 2 * A[0, 1] * a * b - (0 if itself else 1) * (A[0, 0] * a + A[1, 1] * b)) / (2 * N)
    t = e.max(); return t + log(np.exp(e - t).sum())


def over(A, z, N, itself=False, linear=True):
    """N times what is left when both parts are taken off; it has to stay where it is as N grows"""
    A = np.array(A, float); x = rest(A, z); s = np.sqrt(x); T = s[:, None] * A * s[None, :]
    c = .5 * ((np.trace(T) if linear else 0) - np.linalg.slogdet(np.eye(2) + T)[1]); return N * (log_sum(A, z, N, itself) - N * (x.sum() + x @ A @ x / 2) - c)


if __name__ == '__main__':
    for name, A, z in CASES: print('%-36s left over, times N, for N = 50, 100, 200, 400: %s' % (name, ' '.join('%.4f' % over(A, z, N) for N in (50, 100, 200, 400))))
    print('controls on the second: each pays for itself as well: %s; the same without the linear part: %s' % (' '.join('%.2f' % over(*CASES[1][1:], N, True) for N in (50, 100, 200)), ' '.join('%.2f' % over(*CASES[1][1:], N, True, False) for N in (50, 100, 200))))
