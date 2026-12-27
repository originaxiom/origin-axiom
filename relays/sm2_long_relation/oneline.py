#!/usr/bin/env python3
"""The long relation in one line, tried on random numbers only. numpy. python3 oneline.py
x_j = rho l_j ; m_i ; t_i the shares. Tables: M = [[a0, b0 p], [0, C]] for the d-kinds, the same with (a0', g0) for the e-kinds (rho put in already)."""
import numpy as np
rng = np.random.default_rng(1227); K = 200000
def draw(wide, k=K):
    z = lambda *n: 10 ** rng.uniform(-wide, 0, n) * np.exp(2j * np.pi * rng.uniform(size=n)); C, p = z(k, 2, 2), z(k, 2); D = np.zeros((2, k, 3, 3), complex)
    for i in (0, 1): D[i, :, 0, 0] = z(k); D[i, :, 0, 1:] = z(k)[:, None] * p; D[i, :, 1:, 1:] = C
    U, m, _ = np.linalg.svd(D[0]); x = np.linalg.svd(D[1], compute_uv=False); return m[:, ::-1] ** 2, abs(U[:, 0, ::-1]) ** 2, x[:, ::-1] ** 2
chi = lambda r, z: np.prod(r - z[:, None], axis=1)
m, t, x = draw(.5, 20000); d = t[:, 0] * m[:, 1] * m[:, 2] + t[:, 1] * m[:, 0] * m[:, 2] + t[:, 2] * m[:, 0] * m[:, 1]; s = m.sum(1) - (t * m).sum(1); a = m.prod(1) / d; T = lambda r: r[:, 0] * r[:, 1] + r[:, 0] * r[:, 2] + r[:, 1] * r[:, 2]; n = (T(m) - a * s - d) / (m.sum(1) - s - a)
c = n * n - s * n + d; L, R = d * chi(x, n), (x.prod(1) - n * d) * c; print("1. the exact relation as d (l1 - n)(l2 - n)(l3 - n) = (P(l) - n d)(c1 - n)(c2 - n): off by at most %.0e, middle %.0e" % ((abs(L - R) / (abs(L) + abs(R))).max(), np.median(abs(L - R) / (abs(L) + abs(R)))))
print("2. third kinds far above the second and the shares t1, t2 small: t1 (m2 - x1)(m2 - x2) = t2 (m1 - x1)(x2 - m1)?")
def line(m, t, x): L = t[:, 0] * (m[:, 1] - x[:, 0]) * (m[:, 1] - x[:, 1]); R = t[:, 1] * (m[:, 0] - x[:, 0]) * (x[:, 1] - m[:, 0]); return (L - R) / (t[:, 0] * m[:, 1] * (m[:, 1] + x[:, 1]) + t[:, 1] * (m[:, 0] + x[:, 0]) * x[:, 1])
between = lambda m, x, e=0.: (np.log(m[:, 0] / x[:, 0]) * np.log(m[:, 1] / x[:, 1]) < 0) & (np.minimum(abs(np.log(m[:, 0] / x[:, 0])), abs(np.log(m[:, 1] / x[:, 1]))) > np.log(1 + e))
parts = [draw(3.) for _ in range(6)]; m, t, x = (np.concatenate(q) for q in zip(*parts))
for lo in (10, 30, 100, 1000):
    j = (m[:, 2] > lo * m[:, 1]) & (x[:, 2] > lo * x[:, 1]) & (m[:, 2] > lo * x[:, 1]) & (x[:, 2] > lo * m[:, 1]) & (t[:, 0] + t[:, 1] < 1 / lo); v = abs(line(m[j], t[j], x[j])); b = between(m[j], x[j]); b1 = between(m[j], x[j], .1); print("   far = %4d, %6d tables: off by %.0e in the middle, %.0e for nine in ten; rho between the two old ratios: %.2f in 100, by more than a tenth on both sides: %.2f in 100" % (lo, j.sum(), np.median(v), np.quantile(v, .9), 100 * b.mean(), 100 * b1.mean()))
for w in (.3, 1., 2., 3.): a_, b_, c_ = draw(w); print("3. all tables, nothing asked of them, numbers over %.1f powers of ten: rho between, by more than a tenth: %.1f in 100" % (w, 100 * between(a_, c_, .1).mean()))
print("4. by luck: masses drawn blindly, squares over w powers of ten, no relation at all:")
for w in (1., 3., 6., 10.): a_, b_ = (np.sort(10 ** rng.uniform(-w, 0, (K, 3)), 1) for _ in range(2)); print("   w = %4.1f: rho = 1 between, by more than a tenth: %.0f in 100" % (w, 100 * between(a_, b_, .1).mean()))
print("5. if the last part of the e-table is off by one in ten: rho between by more than a tenth / by more than a half on both sides")
def spoiled(wide, e, k=K):
    z = lambda *n: 10 ** rng.uniform(-wide, 0, n) * np.exp(2j * np.pi * rng.uniform(size=n)); C, p = z(k, 2, 2), z(k, 2); D = np.zeros((2, k, 3, 3), complex)
    for i in (0, 1): D[i, :, 0, 0] = z(k); D[i, :, 0, 1:] = z(k)[:, None] * p * (1 + i * e * (rng.normal(size=(k, 2)) + 1j * rng.normal(size=(k, 2)))); D[i, :, 1:, 1:] = C * (1 + i * e * (rng.normal(size=(k, 2, 2)) + 1j * rng.normal(size=(k, 2, 2))))
    U, m, _ = np.linalg.svd(D[0]); x = np.linalg.svd(D[1], compute_uv=False); return m[:, ::-1] ** 2, abs(U[:, 0, ::-1]) ** 2, x[:, ::-1] ** 2
m, t, x = (np.concatenate(q) for q in zip(*[spoiled(3., .1) for _ in range(5)])); j = (m[:, 2] > 30 * m[:, 1]) & (x[:, 2] > 30 * x[:, 1]) & (t[:, 0] + t[:, 1] < 1 / 30); print("   %d tables: %.1f / %.1f in 100" % (j.sum(), 100 * between(m[j], x[j], .1).mean(), 100 * between(m[j], x[j], .5).mean()))
