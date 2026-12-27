"""EVERY_SETTING_ONCE.md, second part: the squares at the two points with more and more partial waves, the mean over the cell by the rule.     python3 at_the_points_further.py RUN ..."""
import sys
import numpy as np
from at_the_points_moved import study, O
for run in sys.argv[1:]:
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = O.cell(run, X, sg); L = (17, 19, 21, 23); res = [study(D, run, l, 1, 2e-3) for l in L]
    for i, (chi, _, _) in enumerate(res[0]): print("%-9s %d%d | D with %s partial waves: %s | e beside d: %s" % (run, *chi, ", ".join(map(str, L)), " ".join("%+.3f" % x[i][1] for x in res), " ".join("%+.3f" % x[i][2] for x in res)), flush=True)
