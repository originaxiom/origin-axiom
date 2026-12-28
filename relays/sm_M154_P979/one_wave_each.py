"""M154, the two answers: how many light waves has a letter for each sign that a history keeps?  With a direction: closed steps, counted here by how well the best solutions close (one_alone.solve).  Without: the constant, for no sign; for a sign c = - c leaves none.     python3 one_wave_each.py RUN ..."""
import os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", "sm_thoughts_2026-12-24"), os.path.join(H, "..", "sm_M146_P952")]
from at_the_points import O, R
for run in sys.argv[1:] or list(O.FOUND):
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = R.clean(O.cell(run, X, sg)); out = []
    for chi in ((0, 0), (0, 1), (1, 0), (1, 1)):
        if O.after(run, chi) != chi: continue
        d = O.solve(D, chi, 0, 13)[1]; steps = int(np.sum(d < 0.02)); still = int(chi == (0, 0)); out.append("%s: steps %d (closing to %.0e, the next to %.0e), standing still %d, together %d" % ("none" if still else "%d%d" % chi, steps, d[0], d[1], still, steps + still))
    print("%-9s " % run + " | ".join(out), flush=True)
