"""M208, question 1: the lengths held even, size and weights left free. The energy with the weights solved for (at a fixed strength of gravity in the four), u = e^(2A):
    f(k) = the stationary value of  - 3 (slope of u)^2 + (6 - k r) u u  over the room, with the mean of u one; r what goes round (how_uneven.py), k its strength over (size)^5.
A place of rest beside four flat ones is where h = k^(2/5) f(k) is level: a hill of h is a top, a hollow of h is a valley.
Near a way of length l what goes round is 857.9 k / l^7 = c / l^7; a way shorter than some 1.1 c^(1/7) has lost its hold (the_short_way.py).   python3 size_and_weights.py rows ... [--halved=1]"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "sm_M207_B2134"))
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
import how_uneven as H
src = open(H.__file__).read(); body = src[src.index("def room(r):"):src.index("    mean = lambda f:")].replace("def room(r):", "def even(r):") + "    return Y, K, lump, vol, r0, shortest\n"; exec(compile(body, "even", "exec"), H.__dict__)
def run(r):
    t0 = time.time(); Y, K, lump, vol, r0, short = H.even(r); m = (lump * r0).sum() / vol; ks = np.exp(np.linspace(np.log(1e-5 / m), np.log(max(3e6 / m, 60 / np.median(r0))), 190))                  # far enough that also the places where little goes round feel it; f, least = [], []
    for k in ks:
        u = sla.spsolve((-3 * K + sp.diags(lump * (6 - k * r0))).tocsc(), lump); s = (lump * u).sum(); f.append(vol / s); least.append((u / s).min())
    # in the deep of a fading the pieces overshoot by a hundredth, so a little below nought is let pass
    f, least = np.array(f), np.array(least); h = ks ** .4 * f; good = (least > -.05) & (f > 0); last = len(ks) if good.all() else int(np.argmin(good)); x = np.log(ks[:last]); hills = [i for i in range(1, last - 1) if h[i] > h[i - 1] and h[i] >= h[i + 1]]; hollows = [i for i in range(1, last - 1) if h[i] < h[i - 1] and h[i] <= h[i + 1]]; slope = -np.gradient(np.log(np.maximum(f[:last], 1e-300)), x); i = hills[0] if hills else last - 1
    print("%-15s shortest %.2f | hills %d, hollows %d | at the hill: %.2f of the curving left, pull felt %.3f of what it is with even weights; steepest fall of f before it %.2f, after it %s (a hollow asks for less than 0.40 again) | shortest way in parts of 1.1 c^(1/7): %.2f (%.0f s)" % (",".join(map(str, r)), short, len(hills), len(hollows), f[i] / 6, (6 - f[i]) / (ks[i] * m), slope[:i + 1].max(), "%.2f at the least" % slope[i + 1:].min() if last > i + 2 else "-", short / 1.1 / (857.9 * ks[i]) ** (1 / 7), time.time() - t0), flush=True)
for a in sys.argv[1:]:
    if a[0] != "-": run(tuple(int(c) for c in a.split(",")))
