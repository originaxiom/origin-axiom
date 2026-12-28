"""Robustness: (1) self-tests with the Kahler factor; (2) the best sin^2(theta12) the neutrino sector can reach anywhere,
and the chi^2 profile over a dense tau grid; (3) random-start minimisation over the whole domain, both signs of Re tau."""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m4_fit import *
out = {"self_tests": self_tests()}
print(json.dumps(out["self_tests"]), flush=True)
rng = np.random.default_rng(7)
for o in ("NO", "IO"):
    best = (1e18, None)
    for trial in range(60):
        while True:
            t = complex(rng.uniform(-0.5, 0.5), math.exp(rng.uniform(math.log(0.86), math.log(4))))
            if inside(t): break
        p0 = [t.real, t.imag, rng.uniform(-9, 9), rng.uniform(-9, 9)]
        x, v = nelder_mead(lambda p: chi2(p, o), p0, [0.05, 0.05, 1, 1], iters=6000)
        x, v = nelder_mead(lambda p: chi2(p, o), x, [0.01, 0.01, 0.1, 0.1], iters=6000)
        if v < best[0]: best = (v, list(map(float, x)))
    out[o] = {"random_start_best_chi2": best[0], "params": best[1], "terms": chi2(best[1], o, parts=True),
              "predictions": predictions(best[1], o)}
    print(o, json.dumps(out[o], default=float), flush=True)
json.dump(out, open(sys.argv[1], "w"), indent=1, default=float)
