"""Listening 37's read-out (main, 2026-12-03): listen37_run.json and p1_value_space.json -> listen37_summary.json.
  scatter_<N>_<form|other>  (size, lambda2) for each orbit read, split by whether lambda2 has B2015's form in value
                            space (p1_value_space.py)
  facts                     the counts the RESULTS cite, computed here
    python3 -B summarize.py"""
import json, math, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
run = json.loads((HERE / "listen37_run.json").read_text())
p1 = {lev["N"]: lev for lev in json.loads((HERE / "p1_value_space.json").read_text())["levels"]}
out = {"note": "Listening 37's read-out; data-free", "sources": ["listen37_run.json", "p1_value_space.json"], "facts": {}}
for lev in run["levels"]:
    N = lev["N"]; rows = [r for r in lev["rows"] if not r.get("left_out")]
    fails = {(f["size"], f["leaf"], tuple(f["point"])) for f in p1[N]["failures"]}
    form, other = [], []
    for r in rows:
        if r["lambda2"] is None:
            continue
        pt = {"size": r["size"], "lambda2": r["lambda2"]}
        (other if (r["size"], r["leaf"], tuple(r["point"])) in fails or r["lambda2"] < 2 - 1e-9 else form).append(pt)
    out["scatter_%d_form" % N] = form; out["scatter_%d_other" % N] = other
    cls = collections.defaultdict(list)
    for r in rows:
        cls[r["spectrum_key"]].append(r)
    l2_48 = sorted({r["lambda2"] for r in rows if r["size"] == 48})
    out["facts"][str(N)] = {
        "orbits": lev["orbits"], "read": len(rows), "left_out": len(lev["rows"]) - len(rows),
        "C0": all(r["size"] == r["bfs_size"] for r in rows),
        "C1": all(r["symmetric"] and r["six_regular"] and r["mult_6"] == 1 for r in rows), "C2": lev["C2"],
        "P1_value_space": {k: p1[N][k] for k in ("applicable", "fit", "fail")},
        "lambda2_below_2": sum(1 for r in rows if r["lambda2"] is not None and r["lambda2"] < 2 - 1e-9),
        "lambda2_equal_4": sum(1 for r in rows if r["lambda2"] is not None and abs(r["lambda2"] - 4) < 1e-9),
        "distinct_spectra": len(cls), "classes_crossing_leaves": sum(1 for v in cls.values() if len({r["leaf"] for r in v}) > 1),
        "largest_class": max(len(v) for v in cls.values()),
        "minus6_leaf_0_mod_3": sum(1 for r in rows if r["mult_minus6"] > 0 and r["leaf"] % 3 == 0),
        "minus6_other_leaves": sum(1 for r in rows if r["mult_minus6"] > 0 and r["leaf"] % 3 != 0),
        "leaf_0_mod_3_without_minus6": sum(1 for r in rows if r["leaf"] % 3 == 0 and r["mult_minus6"] == 0),
        "ramanujan": [sum(1 for r in rows if r["ramanujan"]), sum(1 for r in rows if r["ramanujan"] is not None)],
        "size48_lambda2": l2_48, "size48_minus_1_plus_sqrt17": [abs(x - (1 + math.sqrt(17))) for x in l2_48],
        "size48_leaves": len({r["leaf"] for r in rows if r["size"] == 48}),
        "size48_spectra": len({r["spectrum_key"] for r in rows if r["size"] == 48})}
(HERE / "listen37_summary.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out["facts"], indent=0)[:3000])
