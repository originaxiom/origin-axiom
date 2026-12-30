"""M182, after the search: (a) the second reason in books, that every way round keeps a pairing of its own though none is kept by all; (b) one mirror against three;
(c) on a curved history, which spins can be met; (d) the nearest list with a reason, eight odd things.   python3 second_reason.py"""
import itertools
import numpy as np
s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; I2 = np.eye(2); k = lambda *m: m[0] if len(m) == 1 else np.kron(m[0], k(*m[1:]))
g4 = [1j * k(s[0], I2), k(s[1], s[0]), k(s[1], s[1]), k(s[1], s[2])]; g5 = k(s[2], I2); G = [k(g, I2) for g in g4] + [k(g5, a) for a in s]; three = G[4] @ G[5] @ G[6]
kept = lambda M: int(np.sum(abs(np.linalg.eigvals(M) - 1) < 1e-9))                                                                       # how much of the pair-maker (sixteen in all) a motion leaves alone
half = [np.kron(G[4 + (a + 1) % 3] @ G[4 + (a + 2) % 3], 1j * s[a]) for a in range(3)]; half = [h if kept(h) else -h for h in half]
print("(a) of sixteen each way round keeps: whole 16, half-turns", [kept(h) for h in half], "all half-turns together", kept((np.eye(16) + sum(half)) / 4))
# lifts of the half-turns are forced: whole ways must not touch what excludes, so each does - 1 twice on the own spin; then the turn goes with all three and is + 1 or - 1 there
for q in (1, -1): T = q * np.kron(three, I2); print("    the turn, lift %+d: keeps %d; the mirror ways keep %s" % (q, kept(T), [kept(T @ h) for h in half]))
print("(b) one mirror in place of three, done twice: %+.0f, keeps %d of sixteen; three: %+.0f, keeps %d" % ((G[4] @ G[4])[0, 0].real, kept(np.kron(G[4], I2)), (three @ three)[0, 0].real, kept(np.kron(three, I2))))
chi = lambda j, t: sum(np.cos(m * t) for m in np.arange(-j, j + 1)); th = np.linspace(.1, 6.1, 25)
def met(labels):
    """can a sum of whole spins (what gathers) be equal to spin 1/2 times these labels at every angle and after a full turn more?"""
    f = lambda t: chi(.5, t) * sum(chi(j, t) for j in labels); return bool(np.allclose([f(t) for t in th], [f(t + 2 * np.pi) for t in th]))
print("(c) matter on a curved history, spin along it times: a direction", met([1]), "| nothing", met([0]), "| the own spin", met([.5]), "| own spin and direction", met([.5, 1.5]))
# (d) eight odd things, three directions and five letters: the force all their pairs, with the three scalars; matter all even products with the own spin, its own opposite; gravity from ten directions, eight times eight
print("(d) motion      force of 120  gravity 64  matter 128   sum")
for nm, r, e in [("whole", [1, 1, 1], 1), ("half-turn +", [1, -1, -1], 1), ("half-turn -", [-1, 1, -1], -1), ("point", [-1, -1, -1], 1), ("mirror +", [-1, 1, 1], 1), ("mirror -", [1, -1, 1], -1)]:
    v = 2 + 2 * sum(r); odd = np.array([1, 1, 1, e, e] + r, float); t = 2 * odd.sum(); pairs = (t * t - 16) / 2; f, g = v * pairs, v * v
    m = 8 * 128 if nm == "whole" else 0; print("    %-12s %10d %10d %10d %8d" % (nm, f, g, m, f + g - m))
