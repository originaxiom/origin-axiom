"""HOW_THE_FAMILIES_TURN.md: the angle, among the bendings of Q, between the corner that the force fills in the table of u and the one that it fills in the table of d.  It is the angle by which the two families that are not heavy turn into each other, if what gives mass does not count the letters and is weak beside the force, and the law has no differences.  From the_three_u_kinds/corners.json: the same pieces, once with the weights of u and once with those of d.
python3 corners_apart.py          the best computed history, L F L F L F F F, which is its own reverse
python3 corners_apart.py own      the two others that are their own reverse as well.  Run by the seat that wrote it, which took them for nothing; they are not, and are held back
python3 corners_apart.py asked    all five.  NOT RUN by anybody: the angle has no free number in it and is of a kind that people know by heart, so that to see it is to have looked.  It waits for the author's word."""
import os, sys, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", "the_three_u_kinds"), os.path.join(H, "..", "every_setting_once")]
import second_kind as K
from moved import whole, SET
word = sys.argv[1] if len(sys.argv) > 1 else ""; OWN = [("LFLFLFFF", "01"), ("FFFFFL", "11"), ("LFLFFFF", "11")]
for c in json.load(open(os.path.join(H, "..", "the_three_u_kinds", "corners.json"))):
    key = (c["run"].replace(" ", ""), c["sign"])
    if key != OWN[0] and not (word == "own" and key in OWN) and word != "asked": print("%-9s %s | not run" % key); continue
    T, p, out = np.array(c["T"]), np.linalg.norm(c["at_once_p"]), []
    for hi in (.15, .2, .29):
        for lo in c["begin"]:
            if np.sum((T >= lo * .999) & (T <= hi * 1.001)) < 3: continue
            v = []
            for col in (K.U, K.D): no, yes = K.split(c["pieces"], col); v.append(np.array([whole(T, no[:, j], yes[:, j], 0., 0., c["shortest_without"], c["shortest_with"], lo, **dict(SET, hi=hi))[0] for j in (0, 1)]))
            u, d = v; out.append((np.degrees(np.arccos(min(1, abs(u @ d) / np.linalg.norm(u) / np.linalg.norm(d)))), np.linalg.norm(u) / p, np.linalg.norm(d) / p))
    out = np.array(out); m = np.median(out, 0); print("%-9s %s | corner of u %.2f X, of d %.2f X | angle between them %.2f degrees (%.2f to %.2f with the settings)" % (*key, m[1], m[2], m[0], out[:, 0].min(), out[:, 0].max()))
