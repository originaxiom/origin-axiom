"""WHERE_THE_SIGN_IS_HEARD.md, section 2: what comes back turned at a special point, for one wave of the force going out and in on a leg. Four directions of the world and n that the turn takes to their opposites.
The part that grows with the logarithm of the shortest length: a4 for the motion in the world, a3 for the motion along the history. Only the difference is felt. Checked against the known case n = 1.   python3 at_a_turned_point.py"""
import itertools, sys
import numpy as np
BAD = "--control" in sys.argv
def gammas(d):
    s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; g = [s[0], s[1], s[2]]
    while len(g) < d: g = [np.kron(x, s[0]) for x in g] + [np.kron(np.eye(len(g[0])), s[1]), np.kron(np.eye(len(g[0])), s[2])]
    return np.array(g[:d])
# directions in the four of the world that average every fifth power exactly (the corners of the 24-cell)
Q24 = np.array([v for v in itertools.product((-1, 0, 1), repeat=4) if sum(map(abs, v)) == 2]) / np.sqrt(2.)
def logs(n, xi, rng):
    d = 4 + n; G = gammas(d); R = np.diag([1.] * 4 + [1. if BAD else -1.] * n); sl = lambda v: np.einsum("m,mab->ab", v, G)
    def loop(p, kin, kout):
        # p: four of the world; the wave of matter has (p - q, (kin + kout)/2) along the history, that of the force (q, (kin - kout)/2): so it is when the one goes straight and the other turned
        out = 0
        for q in Q24:
            f = np.concatenate([p - q, (kin + kout) / 2]); a = np.concatenate([q, (kin - kout) / 2]); D = (R - (1 - xi) * np.outer(a, R @ a) / (a @ a)) / (a @ a); out = out + np.einsum("mab,bc,ncd,mn->ad", G, sl(f), G, D) / (f @ f)
        return out / len(Q24)
    h = 1e-4; p, k = rng.normal(size=4), rng.normal(size=n); z4, zn = np.zeros(4), np.zeros(n); A = (loop(h * p, zn, zn) - loop(-h * p, zn, zn)) / (2 * h); B = (loop(z4, h * k, h * k) - loop(z4, -h * k, -h * k)) / (2 * h); C = (loop(z4, h * k, -h * k) - loop(z4, -h * k, h * k)) / (2 * h)
    P, K = sl(np.concatenate([p, zn])), sl(np.concatenate([z4, k])); a4, a3 = (np.trace(A @ P) / np.trace(P @ P)).real, (np.trace(B @ K) / np.trace(K @ K)).real
    return a4, a3, np.abs(A - a4 * P).max() + np.abs(B - a3 * K).max() + np.abs(C).max()
rng = np.random.default_rng(1); ok = []
for n, want in ((1, 4.5), (3, 3.5)):
    r = [logs(n, xi, rng) for xi in (1., 0., 2.7)]
    for xi, (a4, a3, off) in zip((1., 0., 2.7), r): print("n = %d, the force's wave written with %.1f: a4 %+.4f, a3 %+.4f, a4 - a3 %+.4f, anything else %.0e" % (n, xi, a4, a3, a4 - a3, off))
    ok += [all(abs(abs(x[0] - x[1]) - want) < 1e-5 for x in r)]
print("so on a leg, by the logarithm of (shortest length over size) squared, a strength over 4 pi, the leg's number C and the square of the wave at the point beside its mean: 1/2 x 1/2 x 1/2^n x (a4 - a3), that is %.6f for n = 1 and %.6f = 7/64 for n = 3" % (4.5 / 8, 3.5 / 32))
print("known for n = 1 (from memory: Cheng, Matchev and Schmaltz, 2002): a heavy wave's mass is off by 9/4 C at the two ends together. By the same reckoning: 1/2 x (1/4 x 4.5) x (2 + 2) = %.4f" % (.5 * .25 * 4.5 * 4)); sys.exit(0 if all(ok) else 1)
