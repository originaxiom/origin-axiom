"""How far may the runs of bent.py be read? A sum over all rings is finite only as long as the greatest number of the table of steps is below one. Begun a thousandth off, step after step: that number, and the three simplest rings.
Printed: the last steps at which it is still below one, and the first at which it is not.   python3 how_far.py"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import numpy as np, bent as b
def greatest(W, f):
    """the greatest number of the table of steps: a ring counts by e^-size, and one letter leads to the next"""
    w = np.exp(-f); w[:, W.dead] = 0; T = np.zeros((3*W.n, 3*W.n))
    for e in range(3): T[e*W.n + W.u, ((e + W.to) % 3)*W.n + W.v] = w[e]
    return abs(np.linalg.eigvals(T)).max()
def lines(m, K, d=.3, start=1e-3, seed=0, most=200):
    W = b.World(m); f = b.even(W, K); h = np.random.default_rng(seed).normal(size=3); f = f + start*(h - h.mean())[:, None]; last = None
    for k in range(most):
        g = greatest(W, f); now = "step %3d: %s, the greatest number %.4f" % (k, " ".join("%.3f" % W.size(f, 'lr', e) for e in range(3)), g)
        if g >= 1: return ["runs of up to %d, a meeting counts %g" % (m, K), "   last that may be read  " + last, "   from here on not       " + now]
        last = now; f = (1 - d)*f + d*K*W.crossed(f)
if __name__ == '__main__':
    for m, K in ((4, 30), (4, 10), (4, 3), (5, 10)): print("\n".join(lines(m, K)), flush=True)
