"""Part 5: OA's own couplings. M_nu = B1636's golden coupling, M_e diagonal in the parity basis (B1641).
Usage: python3 -I m5_fit.py OUT.json"""
import sys, os, json, math, cmath, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from m4_model import thetas
from m4_fit import takagi, angles, DATA, nelder_mead, inside

def Mnu(tau):
    x, y, z = thetas(tau)                       # theta2^2, theta3^2, theta4^2
    return np.array([[0, z, y], [z, 0, x], [y, x, 0]], dtype=complex)

PERMS = list(itertools.permutations(range(3)))  # perm[alpha] = parity component carrying e, mu, tau

def obs(tau, perm, o):
    m, U = takagi(Mnu(tau))
    idx = [0, 1, 2] if o == "NO" else [1, 2, 0]
    m = m[idx]; U = U[:, idx]
    U = U[list(perm), :]                       # charged leptons diagonal: flavour alpha = component perm[alpha]
    return m, U

def chi2(p, perm, o, parts=False):
    tau = complex(p[0], p[1])
    if not inside(tau): return 1e9
    m, U = obs(tau, perm, o)
    try:
        s12, s23, s13, *_ = angles(U)
    except (ValueError, ZeroDivisionError):   # an angle exactly 0 or 90 degrees: score by the moduli alone
        a = np.abs(U) ** 2; s13 = a[0, 2]; c = max(1 - s13, 1e-300)
        s12, s23 = min(a[0, 1] / c, 1.0), min(a[1, 2] / c, 1.0)
    r = (m[1]**2 - m[0]**2) / ((m[2]**2 - m[0]**2) if o == "NO" else (m[1]**2 - m[2]**2))
    d = DATA[o]
    t = {"s12": ((s12 - d["s12"][0]) / d["s12"][1])**2, "s23": ((s23 - d["s23"][0]) / d["s23"][1])**2,
         "s13": ((s13 - d["s13"][0]) / d["s13"][1])**2, "r": ((r - d["r"][0]) / d["r"][1])**2}
    return t if parts else sum(t.values())

def predictions(p, perm, o):
    tau = complex(p[0], p[1]); m, U = obs(tau, perm, o)
    d = DATA[o]
    sc = math.sqrt(d["dm3l"] / ((m[2]**2 - m[0]**2) if o == "NO" else (m[1]**2 - m[2]**2))); mm = m * sc
    s12, s23, s13, dl, a21, a31, J = angles(U)
    return {"sin2_12": s12, "sin2_23": s23, "sin2_13": s13, "delta_over_pi": dl / math.pi, "J": J,
            "alpha21_over_pi": a21 / math.pi, "alpha31_over_pi": a31 / math.pi, "masses_eV": list(mm),
            "sum_m_eV": float(mm.sum()), "m_bb_eV": abs(sum(U[0, i]**2 * mm[i] for i in range(3)))}

def self_tests():
    phi = (1 + 5 ** 0.5) / 2
    m, _ = takagi(Mnu(1j)); m = np.sort(m)[::-1] / max(m)
    out = {"golden_at_i": float(np.abs(m - np.array([1, 1/phi, 1/phi**2])).max())}
    worst = 0
    for t in (0.1 + 1.3j, -0.3 + 1.05j, 0.45 + 2.2j):
        mm = np.sort(takagi(Mnu(t))[0]); worst = max(worst, abs(mm[2] - mm[0] - mm[1]) / mm[2])
    out["sum_rule_worst"] = worst
    # the mixing matrix is real up to phases: Jarlskog vanishes
    out["J_max"] = max(abs(angles(obs(t, (0, 1, 2), "NO")[1])[6]) for t in (0.1 + 1.3j, -0.3 + 1.05j))
    return out

if __name__ == "__main__":
    res = {"self_tests": self_tests()}; print(json.dumps(res["self_tests"]), flush=True)
    grid = [complex(re, im) for re in np.linspace(-0.5, 0.5, 41) for im in np.exp(np.linspace(math.log(0.86), math.log(4), 60))
            if inside(complex(re, im))]
    for o in ("NO", "IO"):
        table = []
        for perm in PERMS:
            vals = sorted(((chi2([t.real, t.imag], perm, o), t) for t in grid), key=lambda u: u[0])
            best = (1e18, None)
            for v0, t in vals[:12]:
                x, v = nelder_mead(lambda p: chi2(p, perm, o), [t.real, t.imag], [0.02, 0.02], iters=3000)
                if v < best[0]: best = (v, list(map(float, x)))
            table.append({"assignment_e_mu_tau": ["theta2^2", "theta3^2", "theta4^2"] and
                          [["theta2^2", "theta3^2", "theta4^2"][i] for i in perm], "chi2": best[0], "tau": best[1],
                          "terms": chi2(best[1], perm, o, parts=True), "predictions": predictions(best[1], perm, o)})
        table.sort(key=lambda r: r["chi2"])
        res[o] = table
        print(o, [(r["assignment_e_mu_tau"], round(r["chi2"], 1)) for r in table], flush=True)
        print(o, "best terms", json.dumps(table[0]["terms"]), "s12", table[0]["predictions"]["sin2_12"], flush=True)
    json.dump(res, open(sys.argv[1], "w"), indent=1, default=float)
