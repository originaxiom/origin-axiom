"""M201: the count of five_halves.py with no phase on the runs beyond the table, by the trace.   python3 further_rooms.py part of LOW TOP"""
import os, sys, time, warnings
HERE = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(HERE, "..", f)) for f in ("sm_M191_B2144", "sm_M196_P1007", "sm_M197_P1008")]
warnings.simplefilter("ignore")
import numpy as np
import shapes65 as H
part, of, LOW, TOP = map(int, sys.argv[1:5]); src = open(os.path.join(HERE, "five_halves.py")).read(); sys.argv = [sys.argv[0], "none"]; exec(compile(src[:src.index("ANY, want =")], "five_halves", "exec"))
least = lambda r: min(q[i:] + q[:i] for q in (r, r[::-1]) for i in range(len(r)))
def table(r):
    a, b, c, d = 1, 0, 0, 1
    for n in r: a, b, c, d = c, d, a + n * c, b + n * d
    return a, b, c, d
seen, todo = {}, [(n,) for n in range(1, TOP + 1)]
while todo:
    r = todo.pop(); a, b, c, d = table(r)
    if a + d > TOP: continue
    if len(r) % 2 and a + d >= LOW and (len(r) >= 5 or (len(r) == 3 and min(r) >= 2)): seen[least(r)] = a + d
    todo += [r + (n,) for n in range(1, TOP + 1) if table(r + (n,))[3] <= TOP]
t0, clean, odd, none, small, large = time.time(), 0, [], [], 0., 9e99
for r, t in sorted(seen.items(), key=lambda q: (q[1], q[0]))[part::of]:
    got = H.close(r, 0.)
    if got is None: none.append(r); continue
    R = D.Room(r, list(got[0])); n, tr, s, l = count(R, 0, 0, tuple(nine(L) for L in R.act), nine(R.T)); small, large = max(small, s), min(large, l); assert R.t == t and abs(tr - round(tr.real)) < 1e-3
    if (n, round(abs(tr.real))) == (3, 3): clean += 1
    else: odd.append((r, t, (n + round(abs(tr.real))) // 2, (n - round(abs(tr.real))) // 2))
print("traces %d to %d, part %d of %d: %d runs with three and none; others: %s; no shape: %s | greatest nought %.0e, least other %.0e (%.0f s)" % (LOW, TOP, part, of, clean, odd or "none", none or "none", small, large, time.time() - t0), flush=True)
