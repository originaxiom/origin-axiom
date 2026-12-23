#!/usr/bin/env python3
"""W-G2's input: B2036's matching of the sixteen lines with the even subsets of the five, read from main's own code as B2044 builds it. Nothing is
derived here. The generators' phases are W-G1's input file.
    python3 wg2_input.py <a checkout of main's frontier/ holding B2035 and B2036>     # writes wg2_input.json beside itself
"""
import glob
import itertools
import json
import os
import pathlib
import sys

R = sys.argv[1]
for b in ("B2036_*", "B2035_*"):
    sys.path.insert(0, glob.glob(os.path.join(R, b, "verification"))[0])
import sixteen as S6  # noqa: E402

W, orb, w0, five, mer, two, ok = S6.eight()
d = lambda i: tuple((p + q) % 2 for p, q in zip(W.label[i][0] + W.label[i][1], W.label[w0][0] + W.label[w0][1]))
add = lambda p, q: tuple((x + y) % 2 for x, y in zip(p, q))
state = {int(w0): []}
state.update({int(five[k]): [x for x in range(5) if x != k] for k in range(5)})
state.update({int(next(k for k in range(16) if d(k) == add(d(five[i]), d(five[j])))): [i, j] for i, j in itertools.combinations(range(5), 2)})
out = {"state": [state[i] for i in range(16)], "A_on_five": list(map(int, mer)), "B_on_five": list(map(int, two))}
pathlib.Path(__file__).with_name("wg2_input.json").write_text(json.dumps(out) + "\n")
print("written: the matching of 16 lines")
