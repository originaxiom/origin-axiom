"""Listening 37, P1 retested after the run (main, 2026-12-03): the guess as written, tested on theta recovered by
arccos, is ill-conditioned where theta is near 0 or pi (an error of 1e-10 in lambda becomes about 1e-5 in theta). Here
the same guess is tested in value space: does lambda2 equal 2 sqrt(5 + 4 cos(pi a / b)) for some b dividing 2N and
0 <= a <= b, to 1e-9? Reads listen37_run.json; writes p1_value_space.json.
    python3 -B p1_value_space.py"""
import json, math, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
d = json.loads((HERE / "listen37_run.json").read_text())
out = {"note": "P1 retested in value space, after the run", "levels": []}
for lev in d["levels"]:
    N = lev["N"]
    cand = {}
    for b in range(1, 2 * N + 1):
        if (2 * N) % b:
            continue
        for a in range(0, b + 1):
            if math.gcd(a, b) != 1 and not (a == 0 and b == 1):
                continue
            cand[(a, b)] = 2 * math.sqrt(5 + 4 * math.cos(math.pi * a / b))
    rows = [r for r in lev["rows"] if not r.get("left_out") and r["lambda2"] is not None and r["lambda2"] >= 2 - 1e-9]
    fits, fails, which = 0, [], collections.Counter()
    for r in rows:
        hit = [ab for ab, v in cand.items() if abs(v - r["lambda2"]) < 1e-9]
        if hit:
            fits += 1; which["%d/%d" % min(hit, key=lambda t: t[1])] += 1
        else:
            fails.append({"size": r["size"], "leaf": r["leaf"], "point": r["point"], "lambda2": r["lambda2"]})
    out["levels"].append({"N": N, "applicable": len(rows), "fit": fits, "fail": len(fails),
                          "theta_over_pi_counts": dict(sorted(which.items(), key=lambda t: -t[1])), "failures": fails})
    print(N, "applicable", len(rows), "fit", fits, "fail", len(fails), dict(sorted(which.items(), key=lambda t: -t[1])[:12]))
    print("   first failures:", [(f["size"], f["leaf"], f["point"], round(f["lambda2"], 6)) for f in fails[:10]])
(HERE / "p1_value_space.json").write_text(json.dumps(out, indent=1) + "\n")
