"""B2126, section 3, after M146: a term at the two points of the form that is allowed there, against any table. Main's own; random numbers alone.
Tables M = [[a, u], [0, K]]: u the closed step's row, K the bendings' block, the same for d and e; the row of e is g u. u is like a, so that partners differ.
Allowed: the same block added to K in both, nothing in the corner, a row of its own in d and in e. Any: one random table, the same to both.
A right table looks like a no if the two squared ratios of e- to d-kind lie on two sides of one, by more than a factor of 1.1 each."""
import numpy as np
low = lambda M: np.linalg.svd(M, compute_uv=False)[:, ::-1]


def tables(n, seed):
    rng = np.random.default_rng(seed); z = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s); N = 6 * n; q = lambda: np.linalg.qr(z(N, 2, 2))[0]
    k = np.sort(10 ** rng.uniform(-4, -1.5, (N, 2)), 1); K = q() * k[:, None, :] @ q(); u = z(N, 2) * 10 ** rng.uniform(-1, .5, (N, 1)); M = np.zeros((2, N, 3, 3), complex); g = 10 ** rng.uniform(-.6, .6, (N, 1))
    M[:, :, 1:, 1:] = K; M[0, :, 0, 0] = 1; M[1, :, 0, 0] = 10 ** rng.uniform(-.3, .3, N); M[0, :, 0, 1:] = u; M[1, :, 0, 1:] = g * u
    m, l = low(M[0]), low(M[1]); j = np.flatnonzero((m[:, 2] > 10 * m[:, 1]) & (l[:, 2] > 10 * l[:, 1]))[:n]; return M[:, j], m[j], z


def looks_like_a_no(size, form, n=8000, seed=11):
    """in a thousand; size in units of the lightest d-kind, or for form 'row' in units of the row"""
    M, m, z = tables(n, seed); n = M.shape[1]; h = size * (np.linalg.norm(M[0, :, 0, 1:], axis=1) if form == 'row' else m[:, 0]); H = z(2, n, 3, 3) / 2 * h[None, :, None, None]
    if form == 'any': H[1] = H[0]
    else: H[:, :, :, 0] = 0; H[1, :, 1:, 1:] = H[0, :, 1:, 1:]
    if form == 'row': H[:, :, 1:, :] = 0
    a, b = low(M[0] + H[0]), low(M[1] + H[1]); x, y = 2 * np.log(b[:, 0] / a[:, 0]), 2 * np.log(b[:, 1] / a[:, 1]); return 1000 * np.mean((x * y < 0) & (np.minimum(abs(x), abs(y)) > np.log(1.1)))


if __name__ == '__main__':
    for s in (0, .3, 1, 3, 10, 30, 100): print('a term %5.1f times the lightest d-kind; right tables that look like a no, in a thousand: any table %3.0f, of the allowed form %3.0f' % (s, looks_like_a_no(s, 'any'), looks_like_a_no(s, 'allowed')))
    for s in (.03, .1, .3, 1): print('a row of its own in each, %4.2f times the row: %3.0f in a thousand' % (s, looks_like_a_no(s, 'row')))
