"""M135, section 3: of all partings into three and two, how far behind the cheapest is the argument's own, nothing on the three colours and a sign on the two others?   python3 sign_behind.py      (path as for light_with_a_phase.py)"""
import numpy as np
import one_alone as O
from cost_again import counts
SIGNS = {"FFFFFL": [(1, 1)], "LFLFFFF": [(1, 1), (0, 1), (1, 0)], "LLFLLFLF": [(1, 0)], "FLFLFLLL": [(1, 0)], "LLFFLFFF": [(1, 1)], "LLFLFFFF": [(0, 1)], "LFLFLFFF": [(0, 1)]}
for run, signs in SIGNS.items():
    u, q = np.polynomial.legendre.leggauss(100); lo = np.log(1e-3); ts = np.exp(lo - (u + 1) / 2 * lo); dt = -q / 2 * lo / ts ** 2; N, ch, c = counts(run, 2.8, ts); c = c.real; e = np.exp(-ts)[:, None]
    F = dt @ (1.5 * (c[0] + c[3]) * e + .5 * c[1]); M = dt @ (2 * (2 * c[0] * e + c[1]) + 2 * (2 * c[0] * e ** 4 + 2 * c[1] * e ** 3 + c[2])); ix = {tuple(x): i for i, x in enumerate(ch)}; g = lambda x: ix[tuple(int(z) % N for z in x)]
    def val(p, w): p, w = np.array(p), np.array(w); return 12 * F[g((0, 0))] + 12 * F[g(p - w)] - (M[g((0, 0))] + 3 * M[g(-p)] + 2 * M[g(-w)] + 6 * M[g(p + w)] + 3 * M[g(2 * p)] + M[g(2 * w)])
    best = max(((val(p, w), tuple(p), tuple(w)) for p in ch for w in ch if not ((3 * p + 2 * w) % N).any() and tuple(p) != tuple(w)), key=lambda z: z[0]); s = max(val((0, 0), (N // 2 * a, N // 2 * b)) for a, b in signs)
    print("%-9s cheapest three and two: colours %s, the others %s of %d | the sign with nothing on the colours is %.0f behind it" % (run, tuple(map(int, best[1])), tuple(map(int, best[2])), N, best[0] - s), flush=True)
