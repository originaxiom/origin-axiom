"""B2126, section 3: what is added and not multiplied (sm3, M87), made again by main with tables of its own. Random numbers alone.
A no: one light partner heavier than its d-kind, one lighter, by a factor of 1.5 to 3. The same random term, h times the lightest d-kind, is added to both tables. How often is the no gone?"""
import numpy as np


def lost(h, n=4000, seed=5):
    rng = np.random.default_rng(seed); gone = 0
    small = lambda: np.linalg.qr(np.eye(3) + .03 * rng.normal(size=(3, 3)))[0]
    for _ in range(n):
        m = np.array([10 ** rng.uniform(-3.5, -2.5), 10 ** rng.uniform(-2, -1.2), 1.]); f = np.exp(rng.uniform(np.log(1.5), np.log(3), 2)); s = rng.choice([1, -1]); l = m * np.array([f[0] ** s, f[1] ** -s, 1.])
        H = h * m[0] * rng.normal(size=(3, 3)); a, b = (np.sort(np.linalg.svd(small() @ np.diag(v) @ small() + H, compute_uv=False)) for v in (m, l)); gone += (b[0] - a[0]) * (b[1] - a[1]) >= 0
    return 100 * gone / n


if __name__ == '__main__':
    for h in (0, .1, .3, 1, 3, 10): print('the added term is %4.1f times the lightest d-kind: the no is gone in %4.1f of a hundred' % (h, lost(h)))
