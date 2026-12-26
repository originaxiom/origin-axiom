"""WITHOUT_THE_WAVES.md, section 3: the three masses of the d-kinds along a row, for laws whose numbers are drawn at random (size with step, step with bending, bending with bending), from the histories' own numbers that own_numbers.py makes, kept in numbers/.   python3 three_along_a_row.py"""
import json, glob
import numpy as np
rng = np.random.default_rng(5)
def load(run, sign): f = sorted(glob.glob("numbers/num_%s_%s*.json" % (run, sign)), key=lambda x: (("_l24" in x) * 4 + ("_l20" in x) * 3 + ("_l18" in x) * 2 + ("again" not in x)))[-1]; return json.load(open(f))
for tail in ("FLFFFF", "FLFLFFF"):
    for sign in ("01", "10", "11"):
        out = []
        for k in range(1, 6):
            try: r = load("L" * k + tail, sign)
            except IndexError: continue
            C, p, W = np.array(r["C"]), np.array(r["p"]), []
            for t in range(400): a, b, c = rng.normal(size=3) + 1j * rng.normal(size=3); M = np.zeros((3, 3), complex); M[0, 0] = a; M[0, 1:] = b * p; M[1:, 1:] = c * C; W.append(np.linalg.svd(M, compute_uv=False))
            out.append("k = %d: %.3f %.3f %.4f" % (k, *np.exp(np.log(np.array(W)).mean(0))))
        print("L^k %-8s sign %s | the three in the mean of the logarithm: %s" % (tail, sign, "; ".join(out)))
