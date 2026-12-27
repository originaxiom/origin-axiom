"""HOW_MUCH_A_YES_WOULD_SAY.md: blind draws against 'one of the two light e-kinds weighs, rho put in, what one of the two light d-kinds weighs, and that d-kind has next to no share in the heavy u-kind'. The program knows no measured number.     python3 how_much_a_yes.py"""
import numpy as np
rng = np.random.default_rng(1227); K = 2000000; F = (1.03, 1.1, 1.3, 2.); S = (.01, .03, .1, .3)
draw = lambda w: np.sort(rng.uniform(0, w * np.log(10), (K, 3)), 1)
print("weights spread over w powers of ten; within a factor f. In a hundred: any light e-kind with any light d-kind (by hand 9.6 log f/(w log 10)) | in their order (6)")
keep = {}
for w in (2, 3, 4, 6):
    m, l = draw(w), draw(w); d = np.abs(l[:, :2, None] - m[:, None, :2]); keep[w] = d; row = []
    for f in F: e = np.log(f); any4, order = (d < e).any((1, 2)).mean(), ((d[:, 0, 0] < e) | (d[:, 1, 1] < e)).mean(); row.append("f %.2f: %5.1f (%5.1f) | %5.1f (%5.1f)" % (f, 100 * any4, 960 * e / (w * np.log(10)), 100 * order, 600 * e / (w * np.log(10))))
    print("  w = %d   %s" % (w, "    ".join(row)))
print("and the share of that d-kind below s x s; w = 3; one blind draw in so many. The three shares are those of a direction drawn at random")
v = rng.normal(size=(K, 6)); v = v[:, :3] ** 2 + v[:, 3:] ** 2; t = v / v.sum(1, keepdims=True); d = keep[3]
for f in (1.03, 1.1, 1.3): print("     f %.2f: %s      (without the share 1 in %.0f)" % (f, "   ".join("s %.2f: 1 in %.0f" % (s, 1 / max(((d < np.log(f)).any(1) & (t[:, :2] < s * s)).any(1).mean(), 1e-9)) for s in S), 1 / (d < np.log(f)).any((1, 2)).mean()))
print("if both light shares are of one small size, sigma x sigma, drawn at random about it: a yes with the share below s x s is rarer than one without by the factor (by hand r r/(1 + r r), r = s/sigma)")
sg = .02; v[:, 0] *= sg ** 2; v[:, 1] *= sg ** 2; t = v / v.sum(1, keepdims=True); hit = d < np.log(1.1); base = hit.any((1, 2)).mean(); print("     s over sigma: " + "   ".join("%.1f: %.3f (%.3f)" % (r, (hit.any(1) & (t[:, :2] < (r * sg) ** 2)).any(1).mean() / base, r * r / (1 + r * r)) for r in (.1, .3, 1., 2.)))
