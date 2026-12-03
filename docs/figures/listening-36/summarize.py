"""Listening 36's read-out (main, 2026-12-03): listen36_run.json (and Listening 35's run for n = 2, 3, 5) ->
listen36_summary.json, the lists the plates draw.

  orders      the linear map's order at every Heisenberg point, n = 2 to 8 (n = 2, 3, 5 from Listening 35's run)
  cat_mod_n   the order of [[2, 1], [1, 1]] mod n, n = 2 to 8, computed here
  near_<b>    the pairs moved eps from each base at n = 6 (part K), one list per base
  slope       the mean exponent over eps at the chiral pair, n = 3, 4 and 6, at eps = 0.2 and 0.4
    python3 -B summarize.py"""
import json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
run = json.loads((HERE / "listen36_run.json").read_text())
r35 = json.loads((HERE.parent / "listening-35" / "listen35_run.json").read_text())
r34 = json.loads((HERE.parent / "listening-34" / "listen34_run.json").read_text())


def cat_order(n):
    M = [[2 % n, 1 % n], [1 % n, 1 % n]]
    P = M
    for k in range(1, 500):
        if P == [[1 % n, 0], [0, 1 % n]]:
            return k
        P = [[(P[0][0] * M[0][0] + P[0][1] * M[1][0]) % n, (P[0][0] * M[0][1] + P[0][1] * M[1][1]) % n],
             [(P[1][0] * M[0][0] + P[1][1] * M[1][0]) % n, (P[1][0] * M[0][1] + P[1][1] * M[1][1]) % n]]


orders = [{"n": r["n"], "k": r["k"], "order": r["order"], "run": "listening-35"} for r in r35["P1"] if r["n"] in (2, 3, 5)]
orders += [{"n": r["n"], "k": r["k"], "order": r["order"], "run": "listening-36"} for r in run["P1"]]
out = {"note": "Listening 36's read-out; data-free", "sources": ["listen36_run.json", "../listening-35/listen35_run.json",
       "../listening-34/listen34_run.json"], "orders": sorted(orders, key=lambda r: (r["n"], r["k"])),
       "cat_mod_n": [{"n": n, "order": cat_order(n)} for n in range(2, 9)],
       "C1": run["C1"], "C2": run["C2"], "P4": run["P4"]}
keys = {"near_chiral_z1": "chiral z^1", "near_chiral_z5": "chiral z^5", "near_z2": "z^2 leaf", "near_z4": "z^4 leaf",
        "near_z3": "z^3 leaf", "near_commuting": "commuting"}
for k, name in keys.items():
    out[k] = [r for r in run["K"] if r["base"].startswith(name)]


def slope(rows, eps):
    vals = [r["mean_exponent"] / r["eps"] for r in rows if r["eps"] == eps]
    return sum(vals) / len(vals)


ch3 = [r for r in r34["K"] if r["cusp"].startswith("0")]
ch4 = [r for r in r35["K"] if r["base"].startswith("chiral")]
ch6 = out["near_chiral_z1"] + out["near_chiral_z5"]
out["slope"] = [{"n": n, "eps": e, "mean_over_eps": round(slope(rows, e), 4)}
                for n, rows in ((3, ch3), (4, ch4), (6, ch6)) for e in (0.2, 0.4)]
out["slope_at_0p2"] = [r for r in out["slope"] if r["eps"] == 0.2]
out["slope_at_0p4"] = [r for r in out["slope"] if r["eps"] == 0.4]
(HERE / "listen36_summary.json").write_text(json.dumps(out, indent=1) + "\n")
print(out["slope"])
print(all(r["order"] == {c["n"]: c["order"] for c in out["cat_mod_n"]}[r["n"]] for r in out["orders"]), len(out["orders"]))
