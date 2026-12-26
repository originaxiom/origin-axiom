"""HOW_SHARP_THE_SENTENCE_IS.md: the long relation, read as an equation for rho, the one number that carries the e-kinds up to the d-kinds. All masses and shares here are drawn at random; the program knows no measured number.   python3 how_sharp.py        --control: the e-table gets a last part of its own"""
import sys
import numpy as np
BAD = "--control" in sys.argv
def from_d(m, t):
    """what the d-kinds and the shares of the heavy u-kind say: s, n, d (squares of masses in, one row for each draw)"""
    S = m.sum(1); T = m[:, 0] * m[:, 1] + m[:, 0] * m[:, 2] + m[:, 1] * m[:, 2]; P = m.prod(1); a = 1 / (t / m).sum(1); A = (t * m).sum(1); s = S - A; d = P / a
    with np.errstate(divide="ignore", invalid="ignore"): n = (T - a * s - d) / (A - a)
    return s, n, d
def named(m, t, l):
    """the values of rho that the masses name: at most three for each draw, nan where there is none"""
    s, n, d = from_d(m, t); S = l.sum(1); T = l[:, 0] * l[:, 1] + l[:, 0] * l[:, 2] + l[:, 1] * l[:, 2]; P = l.prod(1); out = np.full((len(m), 3), np.nan)
    for i in range(len(m)):
        # in units of the middle ones, so that the numbers stay near one
        u = m[i, 1] / l[i, 1]; c = np.array([-(P[i] / d[i]) * (s[i] - n[i]) * u ** 3, T[i] * u ** 2, -n[i] * S[i] * u, s[i] * n[i] - d[i]]); c = c / np.abs(c).max()
        if not np.isfinite(c).all(): continue
        r = np.roots(c); r = np.sort(r[(np.abs(r.imag) < 1e-7 * np.abs(r)) & (r.real > 0)].real) * u; g = r * S[i] - s[i] - r ** 3 * P[i] / d[i]; r = r[g > -1e-9 * r * S[i]]; out[i, :len(r)] = r
    return out
def tables(rng, k, wide):
    """tables of the form that every history and every law along it gives; the numbers in them spread over 'wide' powers of ten"""
    z = lambda *n: 10 ** rng.uniform(-wide, 0, n) * np.exp(2j * np.pi * rng.uniform(size=n)); C = z(k, 2, 2); p = z(k, 2); D = np.zeros((k, 3, 3), complex); E = np.zeros((k, 3, 3), complex); D[:, 0, 0] = z(k); E[:, 0, 0] = z(k); D[:, 0, 1:] = p * z(k, 1); E[:, 0, 1:] = p * z(k, 1); D[:, 1:, 1:] = C; E[:, 1:, 1:] = z(k, 2, 2) if BAD else C
    U, x, _ = np.linalg.svd(D); y = np.linalg.svd(E, compute_uv=False); return x[:, ::-1] ** 2, np.abs(U[:, 0, ::-1]) ** 2, y[:, ::-1] ** 2
near = lambda r, r0, e: (np.abs(np.log(r / r0)) < np.log(1 + e)).any(1)
def far_apart(m, t, l):
    """the relation where the third kinds lie far above the second: of the third nothing is left but q1 and q2, its mass times the shares of the two others. Left side less right side, over the larger"""
    q = t[:, :2] * m[:, 2:]; s = m[:, 0] + m[:, 1] + q.sum(1); d = m[:, 0] * m[:, 1] + q[:, 0] * m[:, 1] + q[:, 1] * m[:, 0]; w = m[:, 0] * m[:, 1] / d; n = (m[:, 0] + m[:, 1] - w * s) / (1 - w); x = l[:, 0] + l[:, 1]; y = n + l[:, 0] * l[:, 1] / d * (s - n); return (x - y) / np.maximum(x, y), n, w
if __name__ == "__main__":
    rng = np.random.default_rng(11); k = 20000; good = True
    print("1. tables of the right form, each with a rho of its own, drawn between 1/10 and 10:")
    for wide in (.5, 1.5, 3.):
        m, t, l = tables(rng, k, wide); r0 = 10 ** rng.uniform(-1, 1, k); r = named(m, t, l / r0[:, None]); have = np.isfinite(r).sum(1); own = np.nanmin(np.abs(np.log(np.where(np.isfinite(r), r, 1e300) / r0[:, None])), 1); ok = own < 1e-3; good &= ok.mean() > .97
        q = np.abs(np.log10(r0 * (l / r0[:, None])[:, 1] / m[:, 1])); print("   numbers over %.1f powers of ten: their own rho is among the named %.1f in 100; one, two, three named: %s in 100 | rho times the second e-kind over the second d-kind: half of them within a factor %.2f, nine in ten within %.1f" % (wide, 100 * ok.mean(), " ".join("%.0f" % (100 * (have == j).mean()) for j in (1, 2, 3)), 10 ** np.median(q), 10 ** np.quantile(q, .9)))
    print("2. three masses and three masses drawn blindly, their squares over so many powers of ten, the shares of a direction drawn at random:")
    for wide in (1., 3., 6., 10.):
        for name, share in (("any direction", None), ("near the third", .01)):
            m, l = (np.sort(10 ** rng.uniform(-wide, 0, (k, 3)), 1) for _ in range(2)); v = rng.normal(size=(k, 6)); v = v[:, :3] ** 2 + v[:, 3:] ** 2
            if share: v[:, 0] *= share ** 2; v[:, 1] *= share
            t = v / v.sum(1, keepdims=True); r = named(m, t, l); have = np.isfinite(r).sum(1); print("   over %4.1f, %-15s none named: %2.0f in 100; one, two, three: %s | near a rho of 3 to a tenth: 1 in %.0f, to a fiftieth: 1 in %.0f" % (wide, name, 100 * (have == 0).mean(), " ".join("%2.0f" % (100 * (have == j).mean()) for j in (1, 2, 3)), 1 / max(near(r, 3., .1).mean(), 1e-9), 1 / max(near(r, 3., .02).mean(), 1e-9)))
    print("3. where the third kinds lie far above the second, and all but a small part of the heavy u-kind goes with the third d-kind (rho put in already):")
    m, t, l = tables(rng, 900000, 3.)
    for lo in (30, 300, 3000):
        j = (m[:, 2] > lo * m[:, 1]) & (l[:, 2] > lo * l[:, 1]) & (t[:, 0] + t[:, 1] < 1 / lo) & (m[:, 1] < l[:, 2] / lo); x, n, w = far_apart(m[j], t[j], l[j]); x = np.abs(x); good &= np.median(x) < 1 / lo and np.quantile(x, .9) < 10 / lo; print("   by more than %4d, with less than 1/%d elsewhere, %5d draws: the short form holds to %.5f for half of them, to %.5f for nine in ten" % (lo, lo, j.sum(), np.median(x), np.quantile(x, .9)))
        q = (t[:, :2] * m[:, 2:] / m[:, :2]).max(1); h = j & (q < .1); p = t[h, :2] / m[h, :2]; 
        for name, e in (("and besides q1 and q2 below a tenth of the first and of the second", h), ("  and t1 over m1 more than ten times t2 over m2", h & (t[:, 0] / m[:, 0] > 10 * t[:, 1] / m[:, 1]))):
            if e.sum() > 60: v = l[e, 1] / m[e, 1]; print("      %s, %d draws: rho l2 over m2 is %.3f for the middle one, between %.3f and %.3f for eight in ten" % (name, e.sum(), np.median(v), *np.quantile(v, (.1, .9))))
    print("4. if the last part of the e-table is off by one in a hundred:")
    for wide in (.5, 1.5, 3.):
        z = lambda *n: 10 ** rng.uniform(-wide, 0, n) * np.exp(2j * np.pi * rng.uniform(size=n)); K = 6000; C = z(K, 2, 2); p = z(K, 2); D, E = np.zeros((K, 3, 3), complex), np.zeros((K, 3, 3), complex); D[:, 0, 0] = z(K); E[:, 0, 0] = z(K); D[:, 0, 1:] = p * z(K, 1); E[:, 0, 1:] = p * z(K, 1); D[:, 1:, 1:] = C; E[:, 1:, 1:] = C * (1 + .01 * (rng.normal(size=(K, 2, 2)) + 1j * rng.normal(size=(K, 2, 2))) / 2 ** .5)
        U, x, _ = np.linalg.svd(D); y = np.linalg.svd(E, compute_uv=False); r = named(x[:, ::-1] ** 2, np.abs(U[:, 0, ::-1]) ** 2, y[:, ::-1] ** 2); lost = ~np.isfinite(r).any(1); v = np.nanmin(np.abs(np.log(np.where(np.isfinite(r), r, 1e300))), 1)[~lost]; print("   numbers over %.1f powers of ten: the rho that is named is off by %.1f in 100 for half of them, by %.0f in 100 or more for one in ten; no rho named any more: %.0f in 100" % (wide, 100 * np.median(v), 100 * (np.exp(np.quantile(v, .9)) - 1), 100 * lost.mean()))
    sys.exit(0 if good else 1)
