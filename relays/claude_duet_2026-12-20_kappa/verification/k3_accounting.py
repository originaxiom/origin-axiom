"""K3: the TM1 pull recomputed from published numbers (no frame of main's touched)."""
import json, sys
s13 = (0.02195, 0.00058)   # NuFIT 6.0 sin^2 theta13 (normal ordering), central and 1 sigma
juno = {"first (arXiv:2511.14593)": (0.3092, 0.0087), "second (arXiv:2609.37895)": (0.3036, 0.0064)}
tm1 = lambda s: 1 - 2 / (3 * (1 - s))
tm2 = lambda s: 1 / (3 * (1 - s))
pred1 = tm1(s13[0]); d1 = abs(tm1(s13[0] + s13[1]) - pred1)
pred2 = tm2(s13[0]); d2 = abs(tm2(s13[0] + s13[1]) - pred2)
out = {"TM1_prediction": pred1, "TM1_pred_unc_from_theta13": d1, "TM2_prediction": pred2, "pulls": {}}
for k, (v, e) in juno.items():
    out["pulls"][k] = {"TM1_sigma": (pred1 - v) / (e ** 2 + d1 ** 2) ** 0.5, "TM2_sigma": (pred2 - v) / (e ** 2 + d2 ** 2) ** 0.5}
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps(out, indent=1))
