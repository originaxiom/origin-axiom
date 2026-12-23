"""Card W-G4, step 4 as the card has it: LIST B. The reading of level 8 from the walls alone, applied at level 16.
Doublets: the rule unchanged. Singlets: exactly two walls 1/2 apart, at twelfths, one part each. Triplet: six walls at 1/6, one part each.
The walls do not say which of the arcs holds, so for singlets and triplets the bundles of every arc are listed. python3 list_B.py"""
import json, os, contextlib, io, sys, tempfile
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); ns = {"__name__": "x", "__file__": os.path.join(tempfile.mkdtemp(), "x.py")}; sys.argv = ["x"]
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(os.path.join(HERE, "wg4_walls.py")).read(), "wg4_walls.py", "exec"), ns)
IR, member = ns["IR"], ns["member"]; out = {}; C = json.load(open(os.path.join(HERE, "list_C.json")))["bundles"]; nz = {(x[0], x[1]) for v in C.values() for x in v}; A = json.load(open(os.path.join(HERE, "list_A.json")))["bundles"]
for lv in (4, 8, 16):
    for f in "123":
        S = set(); orb = 0; good = 0
        for k, W, arcs in ns["TABLE"][lv, f]:
            one = set(W.values()) == {1}; hit = (f == "2" and len(W) == 2) or (f == "1" and len(W) == 2 and one and all(l == Fr(1, 2) and len(t) == 5 for _, l, t in arcs)) or (f == "3" and len(W) == 6 and one and all(l == Fr(1, 6) and len(t) == 1 for _, l, t in arcs))
            if not hit: continue
            orb += 1; T = [t for *_, t in arcs] if f != "2" else [ns["rule"](W)]; M = {(member(k, f, t)[0], IR[member(k, f, t)[1]]["name"]) for x in T for t in x}; S |= M; good += bool(M & nz)
        out["level %d, F = %s" % (lv, f)] = sorted(S); print("level %2d, F = %s: %3d circles with the pattern, %3d bundles; circles on which the sign rule gives a wave: %d; its bundles in the list: %d of %d" % (lv, f, orb, len(S), good, len(S & nz), sum(1 for x in nz if x[0][0] == f and x[1].split(".")[0] == str(lv))))
json.dump({"rule": "the reading from the walls alone, fitted at level 8", "bundles": out}, open(os.path.join(HERE, "list_B.json"), "w"), indent=0)
