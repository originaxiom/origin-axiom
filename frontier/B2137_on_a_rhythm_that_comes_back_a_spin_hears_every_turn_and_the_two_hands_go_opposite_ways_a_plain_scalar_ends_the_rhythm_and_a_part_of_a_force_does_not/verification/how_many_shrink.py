"""R3: n directions of space near a beginning, gravity alone, many turns: how many shrink, read forward in time.  The ball on gravity's table, the powers put back on their sphere after each turn.
Control: with three directions it is one, always.   No data."""
import itertools, sys, numpy as np
def walls(n): one = np.ones(n); e = np.eye(n); return np.array([one + e[i] - e[j] - e[k] for i in range(n) for j, k in itertools.combinations([x for x in range(n) if x != i], 2)])
def sphere(n, p): d = p - p.mean(); return 1. / n + d * np.sqrt(1 - 1. / n) / np.linalg.norm(d)
def run(n, turns, seed):
    r = np.random.default_rng(seed); W = walls(n); up = W - W.sum(1, keepdims=True) / (n - 1); W2 = np.sum(W * up, 1)
    p = sphere(n, r.normal(size=n)); b = 1 + .2 * r.random(n); cnt = np.zeros(n + 1); time = np.zeros(n + 1); last = np.zeros(n + 1)
    while np.min(W @ b) <= 0: b = b + 1.
    for t in range(turns):
        rate = W @ p; now = np.maximum(W @ b, 0); hit = np.full(len(W), np.inf); m = rate < -1e-12; hit[m] = now[m] / -rate[m]; i = int(np.argmin(hit))
        if not np.isfinite(hit[i]): return cnt, time, "ended after %d" % t
        k = int(np.sum(p < 0))
        if t > 30: cnt[k] += 1; time[k] += np.log1p(hit[i] / b.sum())                     # the clock in which every stretch of the table counts alike
        b = b + p * hit[i]; p = p - 2 * (W[i] @ p) / W2[i] * up[i]; p = sphere(n, p / p.sum()); b = b * n / b.sum()
        low = np.min(W @ b)
        if low < 0: b = b - low / (n - 1.) * 1.0000001 if n > 2 else b
    return cnt, time, "goes on"
if __name__ == "__main__":
    for n in (3, 4, 5, 6, 7):
        C = np.zeros(n + 1); T = np.zeros(n + 1); st = {}
        for sd in range(12): c, t, s = run(n, 2500, sd); C += c; T += t; st[s.split()[0]] = st.get(s.split()[0], 0) + 1
        print("%d directions | shrinking, by stretches: %s | by time: %s | %s" % (n, " ".join("%d:%.3f" % (k, x) for k, x in enumerate(C / C.sum()) if x), " ".join("%d:%.3f" % (k, x) for k, x in enumerate(T / T.sum()) if x), st), flush=True)
