#!/usr/bin/env python3
"""The finite facts THE_COUNT_GROWS.md uses, and its steps on level 8's matrices. No solver, no data.

    python3 tower_check.py REPOSITORY         REPOSITORY: a checkout that holds M141's patch (scripts/waves/bundles.py)"""
import pathlib
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(sys.argv[1], "scripts", "waves")))
import bundles as B  # noqa: E402
import flow as F  # noqa: E402

P = np.array([[1, 0], [1, 1], [0, 0], [1, 0]])                       # [[1, 1 + w], [0, 1]]: T(z) = conj z + (1 + w)


def bar(q, g):
    return np.stack([g[..., 0] - g[..., 1], -g[..., 1]], -1) % q.n


def coset(q, c, i):
    """the matrix Y of T^c l^i = Y o conj, c odd"""
    y = P
    for _ in range((c - 1) // 2):
        y = q.times(q.a, y)
    return q.times(y, bar(q, q.element(F.longitude_word()))) if i else y % q.n


def main():
    q4, q8 = B.Quotient(4), B.Quotient(8)
    assert (q4.order, q8.order) == (320, 20480) and q8.order == 64 * q4.order
    assert int(q4.key((-q4.one) % 4)) in set(q4.keys.tolist())
    upper = [g for g in q4.el if not g[2].any()]
    odd = [g for g in upper if g[0][1] % 4 == 2]                                # diagonal entry +-(1 + 2w) modulo 4
    assert len(upper) == 16 and len(odd) == 8 and all((2 * g[1][0] - g[1][1]) % 4 == 2 for g in odd)
    print("fact 1: |H_4| = 320, |H_8| = 64 x 320, -1 is in H_4; of its 16 upper triangular matrices the 8 with diagonal")
    print("        +-(1 + 2w) have an entry x above the diagonal with x + conj x = 2 modulo 4")
    names = [(c, i) for c in (1, 3, 5, 7) for i in (0, 1)]
    want = {int(q8.key(coset(q8, c, i))): (c, i) for c, i in names}
    back = q8.inverse(bar(q8, q8.el))
    for c, i in names:
        k = q8.key(q8.times(q8.times(q8.el, coset(q8, c, i)), back))
        assert [want[w] for w in want if (k == w).any()] == [(c, i)] and (k == q8.key(coset(q8, c, i))).sum() == 32
        assert (k == q8.key(coset(q8, c + 8, i))).any()
    print("steps 2, 3 at N = 8: T^c l^i, c = 1, 3, 5, 7, i = 0, 1: eight classes, each centraliser in G of order 4N; T^(c+8) l^i ~ T^c l^i")
    n, gram, tried, crossed, rng = 8, np.zeros((4, 4), int), 0, 0, np.random.default_rng(1)
    for i in range(len(q8.dims)):
        r = q8.irrep(i)
        x = B.mirror(r)
        if x is None:
            continue
        w, v = np.linalg.eigh((lambda m: m + m.conj().T)(F.word(F.longitude_word(), B.images(r))))
        v = v[:, w < -2 + 1e-7]
        t = np.linalg.eigvals(v.conj().T @ x @ v) if v.shape[1] else np.zeros(0, complex)
        e = np.round(np.angle(t) / np.pi * n).astype(int) % (2 * n)
        assert not len(t) or abs(t - np.exp(1j * np.pi * e / n)).max() < 1e-8
        m = np.bincount(e, minlength=2 * n)
        d = m - np.roll(m, -n)
        assert all(d[k] == 0 for k in range(2 * n) if k % (n // 4))
        f = d[[0, n // 4, n // 2, 3 * n // 4]]
        gram += np.outer(f, f)
        for y in 1 / 3 + rng.uniform(-1 / 12, 1 / 6, 20):
            assert np.sign((t * np.exp(1j * np.pi * y)).imag).sum() == f[0] + f[1] + f[2] - f[3]
            tried += 1
        alpha = (np.angle(t) / np.pi + 1 / 3) % 1
        crossed += int((((-alpha) % 1 < 1 / 6) | (alpha < 1 / 12)).sum())
    assert (gram == n // 2 * np.eye(4, dtype=int)).all()
    print("steps 4 to 6 at N = 8: t and -t occur equally often off the eighth roots of 1; S = n0 + n1 + n2 - n3 at each of %d turns in" % tried)
    print("        (-1/12, 1/6), though %d lines pass frequency zero inside it; the sums of n_r n_s are N/2 on the diagonal, 0 off it" % crossed)


if __name__ == "__main__":
    main()
