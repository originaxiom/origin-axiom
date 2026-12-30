"""B2132, row 2628, main: on which spin does the force act?  Matter has a spin of seven directions (S, here its half in the history, 2), and beside it the label: own spin (2) times direction (3) = 1/2 and 3/2.  The step of what gives mass joins unlike labels (Y0).
The force and the motion between two meetings bring the turnings of S, t.sigma on S.  If t.sigma is put on the label's own spin instead, like labels are joined."""
import numpy as np
s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1])]; I2, I3 = np.eye(2), np.eye(3); n = np.linalg.norm
P1 = sum(np.kron(s[a] @ s[b], np.outer(I3[a], I3[b])) for a in range(3) for b in range(3)) / 3; P3 = np.eye(6) - P1
rng = np.random.default_rng(4); H = rng.normal(size=3); Y0 = sum(np.kron(H[b] * s[a] - H[a] * s[b], np.outer(I3[a], I3[b])) for a in range(3) for b in range(3))
full = lambda O: np.kron(I2, O); Q1, Q3, Y = full(P1), full(P3), full(Y0); worst = {"on S": 0., "on the label's own spin": 0.}
for _ in range(500):
    t = rng.normal(size=3); t /= n(t); ts = sum(t[a] * s[a] for a in range(3))
    for name, G in (("on S", np.kron(ts, np.eye(6))), ("on the label's own spin", full(np.kron(ts, I3)))): V = G @ Y @ G; worst[name] = max(worst[name], n(Q3 @ V @ Q3) / n(Q1 @ Y @ Q3), n(Q1 @ V @ Q1) / n(Q1 @ Y @ Q3))
for k, v in worst.items(): print("t.sigma %-24s like labels joined, beside the law's own term: at the most %.4f" % (k + ":", v if v > 1e-12 else 0.))
g = lambda j: (j * (j + 1) + 2 - .75) / (2 * j * (j + 1)); L = [np.kron(I2, np.array([[-1j * (1. if (c, a, b) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1. if (c, b, a) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else 0.) for b in range(3)] for a in range(3)])) for c in range(3)]; J = [L[c] + np.kron(s[c] / 2, I3) for c in range(3)]
print("the label's own turning, beside the turning of all: in 1/2 %.4f, in 3/2 %.4f (by hand 4/3 and 2/3)" % tuple(np.trace(P @ L[2] @ J[2]).real / np.trace(P @ J[2] @ J[2]).real for P in (P1, P3)))
