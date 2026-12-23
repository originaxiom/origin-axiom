#!/usr/bin/env python3
"""W-G1's input: the two generators on the sixteen lines, read from main's own code (B2035 waves.py, B2036 sixteen.py) as B2044 reads
them, and written as (image line, power of zeta_8). Nothing is derived here.
    python3 wg1_input.py <a checkout of main's frontier/ holding B2035 and B2036>     # writes wg1_input.json beside itself
"""
import glob
import json
import os
import pathlib
import sys

R = sys.argv[1]
for b in ("B2036_*", "B2035_*"):
    sys.path.insert(0, glob.glob(os.path.join(R, b, "verification"))[0])
import sixteen as S6  # noqa: E402
import waves as WV  # noqa: E402

W, orb, w0, five, mer, two, ok = S6.eight()
a_o, b_o = WV.figure_eight(W)
act = lambda odd, even: [list(map(int, W.line_of((odd if W.parity[i] < 0 else even)(W.lines[i])))) for i in range(16)]
out = {"wave": int(w0), "odd": [i for i in range(16) if W.parity[i] < 0], "A": act(a_o, lambda v: W.u((1, 0), v)), "B": act(b_o, lambda v: W.low((1, -1), v, 1))}
pathlib.Path(__file__).with_name("wg1_input.json").write_text(json.dumps(out) + "\n")
print("written: two generators on 16 lines")
