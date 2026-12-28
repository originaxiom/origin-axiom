"""K2: is the seed's selection lambda* = 1 (I = 1/4) visible in any observable of the Fibonacci Hamiltonian?
Pre-registered in ../PREREGISTRATION.md."""
import json, sys
import numpy as np

def brentq(f, a, b, tol=1e-12):
    fa, fb = f(a), f(b)
    assert fa * fb < 0, (fa, fb)
    for _ in range(200):
        m = 0.5 * (a + b); fm = f(m)
        if fa * fm <= 0: b, fb = m, fm
        else: a, fa = m, fm
        if b - a < tol: break
    return 0.5 * (a + b)

PHI = (1 + 5 ** 0.5) / 2
def fibs(kmax):
    F = [1, 1]
    while len(F) <= kmax: F.append(F[-1] + F[-2])
    return F

def bands(lam, p, q):
    # period-q approximant of v_n = lam * chi_n, chi_n = floor((n+1)p/q) - floor(n p/q)
    n = np.arange(q)
    chi = np.floor((n + 1) * p / q) - np.floor(n * p / q)
    out = []
    for ph in (0.0, np.pi):
        H = np.diag(lam * chi).astype(complex) + np.diag(np.ones(q - 1), 1) + np.diag(np.ones(q - 1), -1)
        H[q - 1, 0] += np.exp(1j * ph); H[0, q - 1] += np.exp(-1j * ph)
        out.append(np.linalg.eigvalsh(H))
    e = np.sort(np.concatenate(out))
    return e[0::2], e[1::2]

def dim_estimate(lam, F, k):
    lo1, hi1 = bands(lam, F[k - 1], F[k]); lo2, hi2 = bands(lam, F[k], F[k + 1])
    w1, w2 = hi1 - lo1, hi2 - lo2
    w1, w2 = w1[w1 > 0], w2[w2 > 0]
    f = lambda s: np.log(np.sum(w1 ** s)) - np.log(np.sum(w2 ** s))
    return brentq(f, 0.05, 1.0)

if __name__ == "__main__":
    F = fibs(17)
    grid = sorted(set(np.round(np.concatenate([np.geomspace(0.25, 3.0, 22), [1.0]]), 6)))
    rows = []
    for lam in grid:
        s = dim_estimate(lam, F, 14)            # F_14 = 610 -> F_15 = 987
        lo, hi = bands(lam, F[14], F[15])
        gaps = lo[1:] - hi[:-1]
        rows.append({"lam": float(lam), "dim": float(s), "measure": float(np.sum(hi - lo)), "max_gap": float(gaps.max())})
        print(f"lam={lam:.4f} dim={s:.5f} measure={rows[-1]['measure']:.5f} maxgap={rows[-1]['max_gap']:.5f}")
    x = np.log([r["lam"] for r in rows])
    i1 = [i for i, r in enumerate(rows) if abs(r["lam"] - 1.0) < 1e-9][0]
    verdict = {}
    for key in ("dim", "measure", "max_gap"):
        y = np.array([r[key] for r in rows])
        others = [i for i in range(len(rows)) if i != i1]
        def loo(i, pool):
            m = [j for j in pool if j != i]
            c = np.polyfit(x[m], y[m], 5)
            return y[i] - np.polyval(c, x[i])
        res_others = np.array([loo(i, others) for i in others if 0 < i < len(rows) - 1])  # interior points only
        res1 = loo(i1, others + [i1])
        rms = float(np.sqrt(np.mean(res_others ** 2)))
        verdict[key] = {"residual_at_1": float(res1), "rms_loo_others": rms,
                        "ratio": float(abs(res1) / rms), "signature": bool(abs(res1) > 3 * rms)}
    out = {"rows": rows, "verdict": verdict,
           "selection_has_signature": any(v["signature"] for v in verdict.values())}
    json.dump(out, open(sys.argv[1], "w"), indent=1)
    print(json.dumps(verdict, indent=1)); print("selection_has_signature:", out["selection_has_signature"])
