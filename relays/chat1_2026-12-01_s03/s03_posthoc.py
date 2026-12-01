"""Post hoc, after s03_check.py's run 2 (written after its output was read): S02 read whole (orientable and
amphicheiral, by SnapPy) with S03, on D3 (with the knots' amphicheirality from s03_posthoc_knots.json) and on M6
and M7 in detail: each first class's members with their H_1 and amphicheirality. Not a condition."""
import importlib.util
import json
import pathlib
import sys

here = pathlib.Path(__file__).resolve().parent
sys.argv = ["s03_check.py"]
spec = importlib.util.spec_from_file_location("s03_check", here / "s03_check.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)
C = S.C
D = S.build()
kn = json.loads((here / "s03_posthoc_knots.json").read_text())["knots"]
amph_knot = {}
for k in kn:
    sig = next((x["signature"] for i in range(4) for x in C.load("knots_%d" % i)["knots"] if x["name"] == k["name"]),
               None)
    if sig and isinstance(k["amphicheiral"], bool):
        amph_knot[sig] = k["amphicheiral"]
D["amph"] = dict(D["amph"], **{s: a for s, a in amph_knot.items() if s not in D["amph"]})
print("knots with Mahler measure at most m004's: %d; amphicheiral among them: %s"
      % (len(kn), sorted(k["name"] for k in kn if k["amphicheiral"] is True)))
for o in ("D3", "M6", "M7"):
    r, u = S.outcome(o, D, False, extra=("orientable", "s03", "amph"))
    print("%s with S02 whole and S03: m004 first and alone %s; dense rank %s of %s; first %s; undecided kept %d"
          % (o, bool(r.get("first_alone")), r.get("dense"), r.get("size"),
             (r.get("first_objects") or r.get("first") or [])[:6], u))
mem, key, eq, tol = C.ORD["M6"]
first = [m for m in mem if m["value"] == min(x["value"] for x in mem)]
for m in sorted(first, key=lambda m: m["label"]):
    print("  M6 first value %s: %s, S03 %s, amphicheiral %s" % (m["value"], m["label"], S.s03(m, D, False),
                                                               S.amphi(m, D)))
