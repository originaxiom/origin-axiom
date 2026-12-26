"""M138: can a label's own turning, that starts as the space's own, come to rest in the three signs, flat?  Only if the two are of one class.  Both go through spin one half; the turn gives a and b back up to signs, and for a run that keeps all three signs these two signs do not depend on how a and b are lifted.
For the space: from its even shape (one_alone.py, the shapes of WITHOUT_THE_WAVES.md; three ticks by hand).  For the signs: a -> i, b -> j.   python3 same_class.py"""
import sys, json, glob, os
sys.path[:0] = ["../sm_thoughts_2026-12-24", "../sm_thoughts_2026-12-24/without_the_waves"]
import numpy as np, one_alone as O
from pairs import told
from same_class_signs import signs
shapes = {r: O.FOUND[r] for r in O.FOUND}; shapes.update({os.path.basename(f)[6:-5]: (lambda d: ([complex(*z) for z in d[0]], tuple(d[1])))(json.load(open(f))) for f in glob.glob("../sm_thoughts_2026-12-24/without_the_waves/shape_*.json")})
for r in sorted(shapes, key=len):
    if len(told(r)[0]) != 3: continue
    X, sg = shapes[r]; X, off = O.polish(r, np.array(X), sg); G, A, B, A1, B1 = O.turn(r, X, sg); inv = np.linalg.inv(G); s = tuple(int(round((np.trace(P1 @ G @ np.linalg.inv(P.conj()) @ inv) / 2).real)) for P1, P in ((A1, A), (B1, B))); print("%-12s the space's own: %s | the three signs: %s | one class: %s   (shape to %.0e)" % (r, s, signs(r), s == signs(r), off))
print("three ticks  the three signs:", signs("FFF"), "(there the two are one and the same)")
