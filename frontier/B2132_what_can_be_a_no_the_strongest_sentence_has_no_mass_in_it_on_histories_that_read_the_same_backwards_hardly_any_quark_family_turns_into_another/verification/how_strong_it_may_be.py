"""T over L beside R as the count grows: made-up row, corner and block, u-table empty there; m = middle over heaviest, e = count.  Nothing measured."""
import numpy as np
across = lambda v: np.array([-v[1], v[0]]) / np.hypot(*v)
def off(m, e, n=4000):
    rng = np.random.default_rng(7); o = []
    for _ in range(n):
        a, b = rng.uniform(0, 2 * np.pi, 2); p, c = np.array([np.cos(a), np.sin(a)]), m * np.array([np.cos(b), np.sin(b)]); C = rng.normal(size=(2, 2)); C /= np.linalg.norm(C); R = np.hypot(*(C @ p)) / abs(across(c) @ C @ across(p))
        if not .1 < R < 2: continue
        Y = np.zeros((3, 3)); Y[0, 1:] = p; Y[1:, 0] = c; Y[1:, 1:] = e * C; U, s, _ = np.linalg.svd(Y); o.append((np.hypot(U[1, 0], U[2, 0]) / (s[2] / s[0]) / R - 1, s[2] / s[1]))
    o = np.array(o); return np.median(abs(o[:, 0])), np.quantile(abs(o[:, 0]), .9), np.median(o[:, 1])
for m in (.1, .03, .01):
    for f in (.01, .03, .1, .3, 1.): a, b, l = off(m, f * m); print("middle over heaviest %.2f, count over middle %.2f (lightest over middle, median %.3f): T/L off R by %.3f (nine in ten below %.3f)" % (m, f, l, a, b))
