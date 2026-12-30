"""P-992, section 4: three ticks, the neutral ones.  Light waves: direction i, and in (spin along the history) x (own spin) the matrix sigma_i eps, times sigma_A for what carries the sign.  Which tables may the own weight have, and does the law settle which of the three stands alone?  No measured number.  python3 neutral_ones.py"""
import itertools
import numpy as np
s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; eps = np.array([[0, 1], [-1, 0]], complex); one = np.eye(2); A = 0; lev = lambda a, b, c: (a - b) * (b - c) * (c - a) / 2
n = [s[i] @ eps for i in range(3)]; L = [s[i] @ s[A] @ eps for i in range(3)]; meet = lambda M, N, K: complex(np.einsum("ab,cd,ac,bd->", M, N, eps, K))
own = [np.array([[f(i, j) for j in range(3)] for i in range(3)]) for f in (lambda i, j: meet(n[i], n[j], eps) * (i == j), lambda i, j: sum(lev(k, i, j) * meet(n[i], n[j], s[k] @ eps) for k in range(3)))]
for nm, t in zip(("like direction with like", "three directions with the own spin"), own): print("own weight, %-34s:" % nm, np.round(t / np.abs(t).max(), 6).tolist(), "| the same when the two change places:", np.allclose(t, t.T))
def join(c, i, j):
    k = A; f = lambda K: meet(L[i], n[j], K); return f(eps) * lev(i, j, k) if c == 0 else {1: f(s[k] @ eps) * (i == j), 2: f(s[j] @ eps) * (i == k), 3: f(s[i] @ eps) * (j == k)}[c]
J = [np.array([[join(c, i, j) for j in range(3)] for i in range(3)]) for c in range(4)]; rng = np.random.default_rng(9); z = lambda m: rng.normal(size=m) + 1j * rng.normal(size=m); least = next(t for t in J if np.linalg.matrix_rank(t) == 2 and np.allclose(np.abs(t), np.abs(t.T)))
def weights(D, N): return np.sort(np.linalg.svd(D @ np.linalg.inv(N) @ D.T, compute_uv=False))
def tally(draw):
    low = high = 0
    for _ in range(4000): a, b, c = weights(*draw()); low += (b * b - a * a) > (c * c - b * b); high += (b * b - a * a) < (c * c - b * b)
    return "the lightest stands alone in %d of 100, the heaviest in %d" % (round(low / 40), round(high / 40))
mix = lambda b: b[0] * own[0] + b[1] * own[1]; print("all four numbers and both own weights at random:", tally(lambda: (sum(x * y for x, y in zip(z(4), J)), mix(z(2)))))
print("the least law, one number: least weight over the largest %.0e;" % max((lambda w: w[0] / w[2])(weights(least, mix(z(2)))) for _ in range(200)), tally(lambda: (least, mix(z(2)))))
N0 = [t / t[np.unravel_index(np.abs(t).argmax(), t.shape)] for t in own]
for p, q in ((1., 0.), (1., 1.), (1., -.45), (1., -.9), (1., .3 + .8j), (.2 - 1j, 1.)): w = weights(least, p * N0[0] + q * N0[1]); r = abs(p / (p - 2 * q)); print("   p, q = %s, %s: weights %s, by p to p - 2 q: %.3f to 1" % (p, q, np.round(w / w[2], 3).tolist(), min(r, 1 / r)))
