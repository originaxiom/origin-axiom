"""sm3's PHASES made again by another road, on the eight histories whose closed ways are on file (the SM seat's lists, B2113/verification/ways_up_to_2_5.txt, with the records counted modulo the trace).
Each of the five letters carries a phase that the run keeps; the five multiply to one. On a way the force counts |sum|^2 - 1 and matter 2 x prod (1 + phase); the costs of a way are B2113's.
python3 phases_again.py [the time up to which it is added up, 1]
Prints for each history: the trace, what it leaves by five, the cheapest parting and what is behind it; and what the five do on the shortest way."""
import itertools, pathlib, sys
import numpy as np
V = next(pathlib.Path(__file__).resolve().parents[2].glob('B2113_*')) / 'verification'; sys.path.insert(0, str(V))
import cheapest as C
W = C.ways(); TIME = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
def act(run):
    M = np.eye(2, dtype=int)
    for c in run: M = M @ (np.array([[1, 1], [0, 1]]) if c == "L" else np.array([[1, 1], [1, 0]]))
    return M
def weights(X, end=1.0, nodes=120):
    """for every way: what it counts for the force and for matter (times up to `end`), the class of its records"""
    l, x, over, a, b, n = X.T; keep = over == 0; c, c2 = np.cos(x), np.cos(2 * x); u, w = np.polynomial.legendre.leggauss(nodes); lo, hi = np.log(1e-3), np.log(end); T = np.exp(lo + (u + 1) / 2 * (hi - lo))
    base = n * l / np.where(keep, 2 * (np.cosh(l) - np.where(keep, c, 0)), 2 * np.sinh(l)); f = np.zeros(len(l)); m = np.zeros(len(l))
    for t, q in zip(T, w / 2 * (hi - lo)): v = base * np.exp(-l * l / (4 * t)) / np.sqrt(4 * np.pi * t) * q / (t * t); e = np.exp(-t); f += v * np.where(keep, 3 * e + 2 * c, 3 * e); m += v * keep * (2 * e + 2 * c + 2 * e**4 + 4 * e**3 * c + 2 * c2)
    return f, m, a.astype(int), b.astype(int)
rows = []
for run, signs in C.SIGNS.items():
    H = act(run); N = int(np.trace(H)); X = W[run]; f, m, a, b = weights(X, TIME); I = np.eye(2, dtype=int)
    for name, G in (("rows", H), ("columns", H.T)):
        ch = [(u, v) for u in range(N) for v in range(N) if not (np.array([u, v]) @ (G - I) % N).any()]
        if N % 2 or all((N // 2 * s[0], N // 2 * s[1]) in ch for s in signs): break
    assert len(ch) == N and all((N // 2 * s[0], N // 2 * s[1]) in ch for s in signs if N % 2 == 0)
    P = {q: np.cos(2 * np.pi * (q[0] * a + q[1] * b) / N) for q in ch}; F = {q: float((f * P[q]).sum()) for q in ch}; M = {q: float((m * P[q]).sum()) for q in ch}
    add = lambda *qs: tuple(sum(q[i] for q in qs) % N for i in (0, 1)); o = (0, 0); best = {}
    for five in itertools.combinations_with_replacement(ch, 5):
        if add(*five) != o: continue
        force = 5 * F[o] + 2 * sum(F[add(x, (-y[0], -y[1]))] for x, y in itertools.combinations(five, 2)) - F[o]; matter = 2 * (M[o] + sum(M[add(*s)] for k in range(1, 6) for s in itertools.combinations(five, k)))
        heap = "+".join(map(str, sorted((five.count(x) for x in set(five)), reverse=True))); key = heap if heap != "5" else ("5, no phase" if five[0] == o else "5 alike"); val = (force - matter) / 2
        if key not in best or val > best[key][0]: best[key] = (val, five)
    top = sorted(best.items(), key=lambda z: -z[1][0]); k = int(np.argmin(X[:, 0] + 100 * X[:, 2])); ph = [360 * ((q[0] * a[k] + q[1] * b[k]) % N) / N for q in top[0][1][1]]; many = len({(q[0] * a[k] + q[1] * b[k]) % N for q in ch})
    print("%-8s trace %2d, by five leaves %d | shortest way %.3f, turns %3.0f, has %2d phases | cheapest %-11s | behind it %s | on the shortest way %s" % (run, N, N % 5, X[k, 0], abs(np.degrees(X[k, 1])), many, top[0][0], ", ".join("%s %.0f" % (h, top[0][1][0] - v[0]) for h, v in top[1:4]), [round((p + 180) % 360 - 180) for p in ph]), flush=True)
