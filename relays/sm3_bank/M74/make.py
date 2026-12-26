"""M74: matrices of the records and of the turn for one closed history (from M35's solver beside M69), kept for the counts and the waves. python3 make.py DIRECTORY RUN [seed]"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, os.pardir, "M69"))
from spaces import Run, start, close
from ways import real4, ETA
nm = sys.argv[2]
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
rng = np.random.default_rng(seed)
R = Run(tuple(int(c == "F") for c in nm))
R.n = 1
s = start(R, rng)
if s is None:
    sys.exit("no start")
cur, w = close(R, s[0], s[1], 2 * np.pi)
if cur < 2 * np.pi - 1e-9 or abs(R.vol(w)) < 0.05:
    sys.exit("no space")
M, _ = R.mats(w)
U, miss = R.U(w, s[1])
g = [real4(M[1]), real4(M[2]), real4(U, True)]
np.savez(os.path.join(sys.argv[1], "gen_%s.npz" % nm), A=g[0], B=g[1], T=g[2], vol=abs(R.vol(w)))
print(nm, "volume %.6f" % abs(R.vol(w)))
