"""Make l dearer by one and r cheaper by one: what comes back of the tilt itself, over what was put in, on five rings, if a size is how much the others go round one (B2112, section 4).
The tilt is no tone of the rule; the greatest tone of its side is in go_round_out.txt.   python3 tilt.py"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import numpy as np, go_round as g
RINGS = ('llr', 'lllr', 'lllrr', 'llrlr', 'llllr')
def line(m, eps=1e-4):
    f, st = g.fixed(m); d = np.where(np.arange(2 << m) >> m == 0, 1., -1.); new = (g.rule(f + eps*d, m, st)[0] - g.rule(f - eps*d, m, st)[0])/(2*eps); at = [g.z.places(w, m) for w in RINGS]
    return "runs of up to %2d, on %s: %s" % (m, " ".join(RINGS), " ".join("%.3f" % (new[p].sum()/d[p].sum()) for p in at))
if __name__ == "__main__":
    for m in range(6, 12): print(line(m), flush=True)
