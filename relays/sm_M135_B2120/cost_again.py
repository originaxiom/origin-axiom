"""M135, question 2: the cost once more, from the closed ways themselves, with ways up to 2.5 as on main's page and with longer ones, and with the sum over times ended later. Own sums: first the counts of waves for every phase and time, then what each letter has of them.
A way and its reverse: the lists hold both, with opposite records, so the sum is real by itself; the program says how real.   python3 cost_again.py RUN longest end      (path as for light_with_a_phase.py)"""
import sys, itertools
import numpy as np
import where_the_sign_is_heard as W, one_alone as O
from light_with_a_phase import act
def counts(run, longest, ts):
    D, _, _, a, b = W.closed_ways(run, longest); N = O.trace(run); H = act(run); I = np.eye(2, dtype=int); ch = np.array([q for q in itertools.product(range(N), repeat=2) if not ((np.array(q) @ (H - I)) % N).any()]); th = np.arccos(np.clip(a["cos"], -1, 1)); w = a["share"] / (2 * (np.cosh(a["l"]) - a["cos"])); wb = b["share"] / (2 * np.sinh(b["l"])); pa, pb = np.exp(2j * np.pi * (a["rec"] @ ch.T % N) / N), np.exp(2j * np.pi * (b["rec"] @ ch.T % N) / N); out = np.zeros((4, len(ts), len(ch)), complex)
    for i, t in enumerate(ts):
        h = np.exp(-a["l"] ** 2 / 4 / t) / np.sqrt(4 * np.pi * t); g = np.exp(-b["l"] ** 2 / 4 / t) / np.sqrt(4 * np.pi * t); out[0, i] = (w * h) @ pa; out[1, i] = (w * 2 * np.cos(th) * h) @ pa; out[2, i] = (w * 2 * np.cos(2 * th) * h) @ pa; out[3, i] = (wb * g) @ pb
    return N, ch, out
def cheapest(run, longest, end):
    u, q = np.polynomial.legendre.leggauss(100); lo, hi = np.log(1e-3), np.log(end); ts = np.exp(lo + (u + 1) / 2 * (hi - lo)); dt = q / 2 * (hi - lo) / ts ** 2; N, ch, c = counts(run, longest, ts); real = np.abs(c.imag).max() / np.abs(c.real).max(); c = c.real; e = np.exp(-ts)[:, None]
    force = dt @ (1.5 * (c[0] + c[3]) * e + .5 * c[1]); matter = dt @ (2 * (2 * c[0] * e + c[1]) + 2 * (2 * c[0] * e ** 4 + 2 * c[1] * e ** 3 + c[2]))                          # one letter of the force; one of matter's sixteen (four for a heavy pair)
    ix = {tuple(x): i for i, x in enumerate(ch)}; add = np.array([[ix[tuple((x + y) % N)] for y in ch] for x in ch]); opp = np.array([ix[tuple(-x % N)] for x in ch]); o = ix[(0, 0)]; K = np.array(list(itertools.combinations_with_replacement(range(len(ch)), 4)), dtype=np.int32); last = opp[add[add[K[:, 0], K[:, 1]], add[K[:, 2], K[:, 3]]]]; K = np.column_stack([K, last]); K = K[K[:, 4] >= K[:, 3]]
    pairs = list(itertools.combinations(range(5), 2)); F = 4 * force[o] + 2 * sum(force[add[K[:, i], opp[K[:, j]]]] for i, j in pairs); M = matter[o] + sum(matter[K[:, i]] for i in range(5)) + sum(matter[add[K[:, i], K[:, j]]] for i, j in pairs); val = F - M; best = {}
    for v, k in sorted(zip(val, map(tuple, K)), key=lambda z: -z[0]):
        n = sorted((k.count(x) for x in set(k)), reverse=True); key = "+".join(map(str, n)) if len(n) > 1 else "5, no phase" if k[0] == o else "5 alike"
        if key not in best: best[key] = (v, k)
        if len(best) == 7: break
    top = sorted(best.items(), key=lambda z: -z[1][0]); return N, ch, top, real, o
if __name__ == "__main__":
    run, longest, end = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); N, ch, top, real, o = cheapest(run, longest, end); k = top[0][1][1]; name = lambda i: "none" if i == o else "(%d,%d)/%d" % (*ch[i], N)
    print("%-9s ways up to %.1f, times up to %.1f | cheapest %-11s | behind it %s | the letters' phases %s | what is not real: %.0e" % (run, longest, end, top[0][0], ", ".join("%s %.0f" % (h, top[0][1][0] - v[0]) for h, v in top[1:4]), " ".join("%d x %s" % (k.count(i), name(i)) for i in sorted(set(k), key=k.count)), real))
