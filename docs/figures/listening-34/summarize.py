"""Listening 34's read-out (main, 2026-12-03): listen34_run.json -> listen34_summary.json, the lists the plates draw.

  landscape   the Haar points binned on the deltoid (square cells of side 0.25 in c), cells with at least 40 points:
              centre, points, mean exponent, share above the threshold, and a band (regular below a share of 0.1,
              chaotic above 0.9, mixed between)
  by_chiral   the Haar points by distance from the nearer chiral cusp, in steps of 0.25: mean exponent and share
  by_abelian  the same by distance from the commuting cusp c = 3
  near        the perturbed points near each cusp (part K), as run; also split by cusp (near_0minus, near_0plus,
              near_abelian), and post hoc 1's long runs (posthoc1) when its output is present
  symmetry    C3: the mean exponent of the cells above the real axis against their mirror cells
    python3 -B summarize.py"""
import json, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
run = json.loads((HERE / "listen34_run.json").read_text())
THR = run["threshold"]
c = np.array([complex(a, b) for a, b in run["H"]["c"]])
e = np.array(run["H"]["exponent"])
w = np.exp(2j * np.pi / 3)
chiral = np.array([3 * w, 3 * np.conj(w)])
d_ch = np.min(np.abs(c[:, None] - chiral[None, :]), axis=1)
d_ab = np.abs(c - 3)

S = 0.25
ix, iy = np.floor(c.real / S).astype(int), np.floor(c.imag / S).astype(int)
cells = {}
for k, (a, b) in enumerate(zip(ix, iy)):
    cells.setdefault((a, b), []).append(k)
land = []
for (a, b), ks in sorted(cells.items()):
    if len(ks) < 40:
        continue
    ee = e[ks]
    share = float(np.mean(ee > THR))
    land.append({"re": round((a + 0.5) * S, 4), "im": round((b + 0.5) * S, 4), "points": len(ks),
                 "mean_exponent": round(float(ee.mean()), 5), "share_positive": round(share, 4),
                 "band": "regular" if share < 0.1 else ("chaotic" if share > 0.9 else "mixed")})


def profile(d):
    rows = []
    for lo in np.arange(0, 5.5, 0.25):
        m = (d >= lo) & (d < lo + 0.25)
        if m.sum() >= 40:
            rows.append({"distance": round(float(lo + 0.125), 4), "points": int(m.sum()),
                         "mean_exponent": round(float(e[m].mean()), 5),
                         "share_positive": round(float(np.mean(e[m] > THR)), 4)})
    return rows


by_cell = {(r["re"], r["im"]): r for r in land}
pairs = [(r, by_cell.get((r["re"], -r["im"]))) for r in land if r["im"] > 0]
pairs = [(p, q) for p, q in pairs if q is not None]
diff = [abs(p["mean_exponent"] - q["mean_exponent"]) for p, q in pairs]
out = {
    "note": "Listening 34's read-out; data-free",
    "source": "listen34_run.json",
    "threshold": THR,
    "landscape": land,
    "by_chiral": profile(d_ch),
    "by_abelian": profile(d_ab),
    "near": run["K"],
    "symmetry": {"mirror_cell_pairs": len(pairs), "median_abs_difference": round(float(np.median(diff)), 5),
                 "max_abs_difference": round(float(np.max(diff)), 5)},
    "haar_overall": {"points": int(len(e)), "mean_exponent": round(float(e.mean()), 5),
                     "share_positive": round(float(np.mean(e > THR)), 4),
                     "min_distance_to_chiral": round(float(d_ch.min()), 4),
                     "min_distance_to_abelian": round(float(d_ab.min()), 4)},
}
for key, name in (("near_0minus", "0- (chiral"), ("near_0plus", "0+ (chiral"), ("near_abelian", "abelian")):
    out[key] = [r for r in run["K"] if r["cusp"].startswith(name)]
ph = HERE / "posthoc1_run.json"
if ph.exists():
    out["posthoc1"] = json.loads(ph.read_text())["rows"]
for band in ("regular", "mixed", "chaotic"):
    out["landscape_" + band] = [r for r in land if r["band"] == band]
(HERE / "listen34_summary.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps({k: out[k] for k in ("symmetry", "haar_overall")}))
print("cells", len(land), {b: len(out["landscape_" + b]) for b in ("regular", "mixed", "chaotic")})
