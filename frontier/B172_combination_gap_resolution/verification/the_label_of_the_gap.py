#!/usr/bin/env python3
"""Which label has the gap at 0.611? (P-318, 2026-12-27.) The count below the gap, averaged over many starting phases at two lengths, the difference of the two taking the edges out.
Control: the golden gap (1, 0) by the same way. numpy alone, about a minute."""
import numpy as np

al = lambda m: 1 / ((m + (m * m + 4) ** .5) / 2)
g, s, LAM, R = al(1), al(2), 1.5, 1.32471795724474602596


def below(E, N, P):
    """how many states lie below E, for each phase (the signs of the pivots)"""
    n = np.arange(1, N + 1)[:, None]
    d = LAM * (((n * g + P[:, 0]) % 1 >= 1 - g).astype(float) + ((n * s + P[:, 1]) % 1 >= 1 - s).astype(float)) - E
    q = d[0].copy(); c = (q < 0).astype(np.int64)
    for k in range(1, N): q = d[k] - 1 / np.where(q == 0, -1e-300, q); c += q < 0
    return c


def density(E, M=60000, times=6, seed=2):
    rng, out, k = np.random.default_rng(seed), [], np.arange(M)
    for _ in range(times):
        a, b = rng.random(2); P = np.stack([(a + k / R) % 1, (b + k / R ** 2) % 1], 1); m = [np.concatenate([below(E, N, P[i:i + 20000]) for i in range(0, M, 20000)]).mean() for N in (1000, 2000)]
        out.append((m[1] - m[0]) / 1000)
    return np.mean(out), np.std(out) / times ** .5


if __name__ == "__main__":
    v, e = density(2.3891); w = (3 * g - 3 * s) % 1; print("the gap at 0.611: %.8f +- %.1e; against (3, -3): %+.1e, %d errors" % (v, e, v - w, abs(v - w) / e))
    c, f = density(2.5189, times=1); print("control, the golden gap: %+.1e from (1, 0)" % (c - g)); print("refuted" if abs(v - w) > 20 * e and abs(c - g) < 1e-6 else "NOT DECIDED")
