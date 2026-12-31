"""If the law weighs forms of unlike degree unlike, what changes? A made-up closed space in small: random maps d0, d1, d2 between spaces of forms with a label that is carried with a curving (so d1 d0 is not nought).
The law takes even forms to odd ones: (f, w) -> (a d0 f + b d1^T w, c d2 w). Asked: how many light things of each hand, and the heavy steps. No measured number."""
import numpy as np
rng = np.random.default_rng(3); n0, n1, n2, n3 = 7, 12, 9, 3
d0 = rng.normal(size=(n1, n0)); d1 = rng.normal(size=(n2, n1)); d2 = rng.normal(size=(n3, n2)); d2[2] = d2[0] + d2[1]
d0[:, 6] = d0[:, 0] - d0[:, 1]                                   # a light thing put in, so that both hands have some
def law(a, b, c): return np.block([[a * d0, b * d1.T], [np.zeros((n3, n0)), c * d2]])
def ask(w, plant=False):
    m = law(*w)
    if plant: m[n1, 0] += .5                                     # the plant: a way from the lowest forms to the highest, which is no weight of a degree
    s = np.linalg.svd(m, compute_uv=False); r = int((s > 1e-10).sum()); return n0 + n2 - r, n1 + n3 - r, [float(x) for x in np.round(np.sort(s[s > 1e-10])[:3], 3)]
if __name__ == "__main__":
    for w in ((1, 1, 1), (1.3, .7, 2.1), (.2, 5, 1)): print("weights", w, "| light, one hand %d | light, other hand %d | least heavy steps %s" % ask(w))
    print("the plant, a term that is no weight: %d and %d" % ask((1, 1, 1), True)[:2])
