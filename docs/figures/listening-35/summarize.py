"""Listening 35's read-out (main, 2026-12-03): listen35_run.json -> listen35_summary.json, the lists the plates draw.

  near_<base>   the pairs moved eps from each special point at n = 4 (part K), one list per base
  by_<value>    the Haar pairs at n = 4 by the distance of c = tr[A, B] from each special value 4i^k (k = 0..3),
                in bands of 0.25 with at least 40 pairs: mean exponent and share above the threshold
  orders        P1: n, k and the linear map's order at each Heisenberg point
  cat_mod_n     the order of [[2, 1], [1, 1]] mod n, n = 2 to 5, computed here
    python3 -B summarize.py"""
import json, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
run = json.loads((HERE / "listen35_run.json").read_text())
THR = run["threshold"]
c = np.array([complex(a, b) for a, b in run["H"]["c"]])
e = np.array(run["H"]["exponent"])
values = {"commuting": 4, "chiral_i": 4j, "minus_one": -4, "chiral_minus_i": -4j}


def profile(d):
    rows = []
    for lo in np.arange(0, 8.0, 0.25):
        m = (d >= lo) & (d < lo + 0.25)
        if m.sum() >= 40:
            rows.append({"distance": round(float(lo + 0.125), 4), "points": int(m.sum()),
                         "mean_exponent": round(float(e[m].mean()), 5),
                         "share_positive": round(float(np.mean(e[m] > THR)), 4)})
    return rows


out = {"note": "Listening 35's read-out; data-free", "source": "listen35_run.json", "threshold": THR,
       "orders": [{"n": r["n"], "k": r["k"], "order": r["order"]} for r in run["P1"]],
       "C1": run["C1"], "C2": run["C2"],
       "haar_overall": {"points": int(len(e)), "mean_exponent": round(float(e.mean()), 5),
                        "share_positive": round(float(np.mean(e > THR)), 4)}}
for key, v in values.items():
    out["by_" + key] = profile(np.abs(c - v))
    out["haar_overall"]["min_distance_" + key] = round(float(np.abs(c - v).min()), 4)
def cat_order(n):
    """the order of [[2, 1], [1, 1]] mod n, computed"""
    M = P = [[2 % n, 1 % n], [1 % n, 1 % n]]
    for k in range(1, 500):
        if P == [[1 % n, 0], [0, 1 % n]]:
            return k
        P = [[(P[0][0] * M[0][0] + P[0][1] * M[1][0]) % n, (P[0][0] * M[0][1] + P[0][1] * M[1][1]) % n],
             [(P[1][0] * M[0][0] + P[1][1] * M[1][0]) % n, (P[1][0] * M[0][1] + P[1][1] * M[1][1]) % n]]


out["cat_mod_n"] = [{"n": n, "order": cat_order(n)} for n in range(2, 6)]
names = {"near_chiral_i": "chiral, commutator i I", "near_chiral_minus_i": "chiral, commutator -i I",
         "near_minus_one": "the -1 leaf", "near_commuting": "commuting"}
for key, name in names.items():
    out[key] = [r for r in run["K"] if r["base"].startswith(name)]
(HERE / "listen35_summary.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out["haar_overall"]))
for key in values:
    pr = out["by_" + key]
    print(key, [(r["distance"], r["mean_exponent"]) for r in pr[:3]], "...", [(r["distance"], r["mean_exponent"]) for r in pr[-2:]])
