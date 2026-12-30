"""agy-002's breaks of B2138 and B2139 (M217), by main.  Nothing measured.
1. How often do all three of ours grow, and how often do one, two, three further ones shrink: light things alone (a force along ours), and with a force that may point along all six at a place?
2. Is a wave of the force along a further direction, odd over the turn, light near a beginning?  3. Three flat lengths of fixed product: what goes round, as one gets short."""
import math, numpy as np
rnd = np.random.default_rng(20261230); N = 400000
v = rnd.normal(size=(N, 6)); v -= v.mean(1, keepdims=True); v /= np.linalg.norm(v, axis=1, keepdims=True); p = 1 / 6 + v * math.sqrt(1 - 1 / 6)      # sum 1, sum of squares 1, evenly
assert abs(p.sum(1) - 1).max() < 1e-12 and abs((p * p).sum(1) - 1).max() < 1e-12
ours, far = p[:, :3], p[:, 3:]; grow = (ours > 0).all(1); mag = (1 - ours[:, 0] - ours[:, 1] > 0) & (1 - ours[:, 0] - ours[:, 2] > 0) & (1 - ours[:, 1] - ours[:, 2] > 0)
print("1. all three of ours grow, nothing asked: %.4f" % grow.mean())
for name, ok in (("a force along ours, its pull and its turning", grow & mag), ("its turning alone", mag)):
    k = (far[ok] < 0).sum(1); print("   %-45s share %.4f; further ones that shrink 0, 1, 2, 3: %s; one of ours shrinks: %.4f" % (name, ok.mean(), " ".join("%.4f" % (k == i).mean() for i in range(4)), (ours[ok] < 0).any(1).mean()))
print("   a force that can point along all six at a place: share left alone %.5f (sum one and squares one ask that one of six be below nothing)" % (p > 0).all(1).mean())
print("2. weight of the wave once round over the rate of growth, pi t^(1 - p)/|p|:", "; ".join("p = %+.2f: %s" % (q, " ".join("%.1e" % (math.pi * t ** (1 - q) / abs(q)) for t in (1e-2, 1e-6, 1e-12))) for q in (.4, -.25)))
def round_(L, n=14):
    k = np.arange(-n, n + 1); a, b, c = np.meshgrid(k, k, k); r2 = (a * L[0]) ** 2 + (b * L[1]) ** 2 + (c * L[2]) ** 2; r2 = r2[r2 > 0]; return -(r2 ** -3.5).sum()
base = round_((1, 1, 1))
print("3. product of the lengths fixed at one:", " | ".join("one length %.2f: %.1f, times u^7 %.4f" % (u, round_((u, u ** -.5, u ** -.5)) / base, u ** 7 * round_((u, u ** -.5, u ** -.5)) / base) for u in (1, .5, .3, .15)))
