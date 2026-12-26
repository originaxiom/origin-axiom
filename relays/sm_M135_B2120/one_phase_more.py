"""ONE_PHASE_MORE.md: the five letters' phases (they multiply to one) and one more, m on the ten, - 3 m on the five-bar, 5 m on the one. All that the turn keeps are gone through; the force hears the differences of the letters, matter all sixteen. What is cheapest, and does the letter that gives mass (its five places: the letters' phases less 2 m) then have a doublet alone?
python3 one_phase_more.py RUN [longest way, 2.8] [end of the times, 1]      (path as for light_with_a_phase.py)"""
import sys, itertools
import numpy as np
from cost_again import counts
run = sys.argv[1]; longest = float(sys.argv[2]) if len(sys.argv) > 2 else 2.8; end = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
u, q = np.polynomial.legendre.leggauss(100); lo, hi = np.log(1e-3), np.log(end); ts = np.exp(lo + (u + 1) / 2 * (hi - lo)); dt = q / 2 * (hi - lo) / ts ** 2; N, ch, c = counts(run, longest, ts); c = c.real; e = np.exp(-ts)[:, None]
F = dt @ (1.5 * (c[0] + c[3]) * e + .5 * c[1]); M = dt @ (2 * (2 * c[0] * e + c[1]) + 2 * (2 * c[0] * e ** 4 + 2 * c[1] * e ** 3 + c[2])); ix = {tuple(x): i for i, x in enumerate(ch)}; n = len(ch); add = np.array([[ix[tuple((x + y) % N)] for y in ch] for x in ch]); opp = np.array([ix[tuple(-x % N)] for x in ch]); o = ix[(0, 0)]; mul = lambda k: np.array([ix[tuple(k * x % N)] for x in ch])
K = np.array(list(itertools.combinations_with_replacement(range(n), 4)), dtype=np.int32); last = opp[add[add[K[:, 0], K[:, 1]], add[K[:, 2], K[:, 3]]]]; K = np.column_stack([K, last]); K = K[K[:, 4] >= K[:, 3]]; pairs = list(itertools.combinations(range(5), 2)); force = 4 * F[o] + 2 * sum(F[add[K[:, i], opp[K[:, j]]]] for i, j in pairs); three, five = mul(3), mul(5); best = {}
part = np.array([int("".join(map(str, sorted((list(k).count(x) for x in set(k)), reverse=True)))) for k in K.tolist()])
for m in range(n):
    val = force - (M[five[m]] + sum(M[add[three[m], K[:, i]]] for i in range(5)) + sum(M[add[m, add[K[:, i], K[:, j]]]] for i, j in pairs)); t2 = add[m, m]; alone = ((K == t2[None] if np.ndim(t2) else K == t2).sum(1))                     # places of the letter that gives mass that have no phase
    for p in np.unique(part):
        for a in ((alone > 0), (alone == 0)):
            w = (part == p) & a
            if w.any():
                i = np.flatnonzero(w)[val[w].argmax()]; key = (int(p), int(alone[i]))
                if key not in best or val[i] > best[key][0]: best[key] = (val[i], K[i].tolist(), m)
order = sorted(best.items(), key=lambda z: -z[1][0]); top = order[0][1][0]; name = lambda p: "whole" if p == 5 else "+".join(str(p)); say = lambda k, v: "%s%s" % (name(k[0]), "" if not k[1] else ", %d of the letter's places without a phase" % k[1]); d31 = next(((v[0], v) for k, v in order if k == (32, 3)), None); wh = next(v[0] for k, v in order if k[0] == 5)
print("%-9s %d phases | cheapest: %s | next: %s | the force whole is %.0f behind; three and two with the doublet alone %.0f behind, with m = %s of %d" % (run, n, say(*order[0]), "; ".join("%s, %.0f" % (say(k, v), top - v[0]) for k, v in order[1:4]), top - wh, top - d31[0], tuple(int(z) for z in ch[d31[1][2]]), N), flush=True)
