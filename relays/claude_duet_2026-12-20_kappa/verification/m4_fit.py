"""Part 4 fit: the S4 (level-4) Weinberg-operator lepton model picked by the pre-registered weight rule.
Usage: python3 -I m4_fit.py OUT.json"""
import sys, os, json, math, cmath, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from m4_build import multiplets, evaluate, SING, tensor_invariants_sym, tensor_invariants_e
from m4_model import thetas

T0 = time.time()
M2, M4 = multiplets(2), multiplets(4)
by = lambda L, k, r: [m for m in L if m["rep"] == r][0]
Y2d, Y2t = by(M2, 2, "2"), by(M2, 2, "3'")
Y4t, Y4tp = by(M4, 4, "3"), by(M4, 4, "3'")
rL = (Y4t["S"], Y4t["T"])                       # L ~ 3 (L ~ 3' gives the same model)
rep = lambda m: (m["S"], m["T"])
CW = tensor_invariants_sym(rep(Y2d), rL)[0]     # Weinberg: (Y2_2 L L)_1, the only symmetric invariant at weight 2
C1 = tensor_invariants_e(SING["1'"], rL, rep(Y2t))[0][0]   # E1^c ~ 1', weight-2 3'
C2 = tensor_invariants_e(SING["1"], rL, rep(Y4t))[0][0]    # E2^c ~ 1,  weight-4 3
C3 = tensor_invariants_e(SING["1'"], rL, rep(Y4tp))[0][0]  # E3^c ~ 1', weight-4 3'

def matrices(tau, b, c):
    th = thetas(tau)
    y2d, y2t, y4t, y4tp = (evaluate(m, tau, th) for m in (Y2d, Y2t, Y4t, Y4tp))
    # minimal Kahler potential: canonical fields carry (2 Im tau)^(k/2); L has k=1, E^c have k = 1, 3, 3.
    # The common factors drop out of every ratio; the relative factor (2 Im tau) on rows 2, 3 matters only for
    # what b, c mean, not for the fit (b, c are free), but it is needed for exact modular invariance.
    h = 2 * tau.imag
    Mn = np.einsum("yab,y->ab", CW, y2d) * h
    Me = np.array([C1 @ y2t * h ** 0.5, b * (C2 @ y4t) * h ** 1.5, c * (C3 @ y4tp) * h ** 1.5]) * h ** 0.5
    return Mn, Me

def takagi(M):
    w, V = np.linalg.eigh(M.conj().T @ M)       # ascending
    D = V.T @ M @ V
    V = V @ np.diag(np.exp(-0.5j * np.angle(np.diag(D))))
    return np.sqrt(np.abs(w)), V

def observables(tau, b, c, ordering):
    Mn, Me = matrices(tau, b, c)
    we, Ue = np.linalg.eigh(Me.conj().T @ Me)
    me = np.sqrt(np.abs(we))
    mn, Un = takagi(Mn)
    if ordering == "NO": perm = [0, 1, 2]
    else: perm = [1, 2, 0]                      # m3 lightest
    m = mn[perm]; Un = Un[:, perm]
    U = Ue.conj().T @ Un
    return me, m, U

def angles(U):
    s13sq = abs(U[0, 2]) ** 2
    s12sq = abs(U[0, 1]) ** 2 / (1 - s13sq); s23sq = abs(U[1, 2]) ** 2 / (1 - s13sq)
    s12, c12, s23, c23, s13, c13 = (math.sqrt(s12sq), math.sqrt(1 - s12sq), math.sqrt(s23sq), math.sqrt(1 - s23sq),
                                    math.sqrt(s13sq), math.sqrt(1 - s13sq))
    J = (U[0, 0] * U[1, 1] * U[0, 1].conjugate() * U[1, 0].conjugate()).imag
    den = c12 * s12 * c23 * s23 * c13 ** 2 * s13
    sd = J / den
    cd = (abs(U[1, 0]) ** 2 - s12sq * c23 ** 2 - c12 ** 2 * s23sq * s13sq) / (2 * s12 * c12 * s23 * c23 * s13)
    d = math.atan2(sd, cd) % (2 * math.pi)
    a21 = (2 * (cmath.phase(U[0, 1]) - cmath.phase(U[0, 0]))) % (2 * math.pi)
    a31 = (2 * (cmath.phase(U[0, 2]) - cmath.phase(U[0, 0]) + d)) % (2 * math.pi)
    return s12sq, s23sq, s13sq, d, a21, a31, J

DATA = {"NO": dict(s12=(0.307, 0.0115), s23=(0.561, 0.0135), s13=(0.02195, 0.00056), dm21=7.49e-5, sdm21=0.19e-5,
                   dm3l=2.534e-3, sdm3l=0.024e-3),
        "IO": dict(s12=(0.308, 0.0115), s23=(0.562, 0.0135), s13=(0.02224, 0.000565), dm21=7.49e-5, sdm21=0.19e-5,
                   dm3l=2.510e-3, sdm3l=0.0245e-3)}
for o in DATA:
    d = DATA[o]; r = d["dm21"] / d["dm3l"]
    d["r"] = (r, r * math.hypot(d["sdm21"] / d["dm21"], d["sdm3l"] / d["dm3l"]))
EMU, MUTAU = (0.0048363, 0.03 * 0.0048363), (0.059465, 0.03 * 0.059465)

def inside(tau):
    return abs(tau.real) <= 0.5 and abs(tau) >= 1 and tau.imag <= 4

def chi2(p, o, parts=False):
    tau = complex(p[0], p[1])
    if not inside(tau): return 1e9
    b, c = math.exp(p[2]), math.exp(p[3])
    me, m, U = observables(tau, b, c, o)
    if me[2] == 0 or me[1] == 0: return 1e9
    d = DATA[o]
    s12, s23, s13, *_ = angles(U)
    if o == "NO": r = (m[1] ** 2 - m[0] ** 2) / (m[2] ** 2 - m[0] ** 2)
    else: r = (m[1] ** 2 - m[0] ** 2) / (m[1] ** 2 - m[2] ** 2)
    terms = {"s12": ((s12 - d["s12"][0]) / d["s12"][1]) ** 2, "s23": ((s23 - d["s23"][0]) / d["s23"][1]) ** 2,
             "s13": ((s13 - d["s13"][0]) / d["s13"][1]) ** 2, "r": ((r - d["r"][0]) / d["r"][1]) ** 2,
             "emu": ((me[0] / me[1] - EMU[0]) / EMU[1]) ** 2, "mutau": ((me[1] / me[2] - MUTAU[0]) / MUTAU[1]) ** 2}
    return terms if parts else sum(terms.values())

def predictions(p, o):
    tau = complex(p[0], p[1]); b, c = math.exp(p[2]), math.exp(p[3])
    me, m, U = observables(tau, b, c, o)
    d = DATA[o]
    if o == "NO": scale = math.sqrt(d["dm3l"] / (m[2] ** 2 - m[0] ** 2))
    else: scale = math.sqrt(d["dm3l"] / (m[1] ** 2 - m[2] ** 2))
    mm = m * scale
    s12, s23, s13, dl, a21, a31, J = angles(U)
    mbb = abs(sum(U[0, i] ** 2 * mm[i] for i in range(3)))
    if o == "NO": r = (m[1] ** 2 - m[0] ** 2) / (m[2] ** 2 - m[0] ** 2)
    else: r = (m[1] ** 2 - m[0] ** 2) / (m[1] ** 2 - m[2] ** 2)
    return {"sin2_12": s12, "sin2_23": s23, "sin2_13": s13, "r": r, "delta_over_pi": dl / math.pi,
            "alpha21_over_pi": a21 / math.pi, "alpha31_over_pi": a31 / math.pi, "J": J,
            "m1_eV": mm[0], "m2_eV": mm[1], "m3_eV": mm[2], "m_lightest_eV": float(min(mm)), "sum_m_eV": float(mm.sum()),
            "m_bb_eV": mbb, "me_over_mmu": me[0] / me[1], "mmu_over_mtau": me[1] / me[2]}

def nelder_mead(f, x0, step, iters=3000, tol=1e-10):
    n = len(x0); pts = [np.array(x0, float)]
    for i in range(n):
        x = np.array(x0, float); x[i] += step[i]; pts.append(x)
    vals = [f(x) for x in pts]
    for _ in range(iters):
        idx = np.argsort(vals); pts = [pts[i] for i in idx]; vals = [vals[i] for i in idx]
        if abs(vals[-1] - vals[0]) < tol * (1 + abs(vals[0])) and max(np.abs(p - pts[0]).max() for p in pts) < 1e-9: break
        cen = sum(pts[:-1]) / n
        xr = cen + (cen - pts[-1]); fr = f(xr)
        if fr < vals[0]:
            xe = cen + 2 * (cen - pts[-1]); fe = f(xe)
            if fe < fr: pts[-1], vals[-1] = xe, fe
            else: pts[-1], vals[-1] = xr, fr
        elif fr < vals[-2]: pts[-1], vals[-1] = xr, fr
        else:
            xc = cen + 0.5 * (pts[-1] - cen); fc = f(xc)
            if fc < vals[-1]: pts[-1], vals[-1] = xc, fc
            else:
                pts = [pts[0]] + [pts[0] + 0.5 * (p - pts[0]) for p in pts[1:]]
                vals = [vals[0]] + [f(p) for p in pts[1:]]
    i = int(np.argmin(vals)); return pts[i], vals[i]

def self_tests():
    out = {}
    # 1. modular invariance of observables: tau, tau+1, -1/tau must give identical physics
    tau = complex(0.13, 1.21); b, c = 3.7, 0.21
    base = observables(tau, b, c, "NO")
    for name, t2, fac in (("T", tau + 1, 1), ("S", -1 / tau, None)):
        me, m, U = observables(t2, b, c, "NO")
        a = angles(base[2]); a2 = angles(U)
        out["invariance_" + name] = float(max(abs(a[i] - a2[i]) for i in (0, 1, 2, 6)) +
                                          np.abs(base[0] / base[0][2] - me / me[2]).max() + np.abs(base[1] / base[1][2] - m / m[2]).max())
    # 2. angle and phase extraction on a constructed PMNS matrix
    s12, s23, s13, dl, a21, a31 = 0.31, 0.55, 0.022, 1.3 * math.pi, 0.4 * math.pi, 1.1 * math.pi
    c12, c23, c13 = (math.sqrt(1 - x) for x in (s12, s23, s13)); S12, S23, S13 = (math.sqrt(x) for x in (s12, s23, s13))
    e = cmath.exp(1j * dl)
    V = np.array([[c12 * c13, S12 * c13, S13 / e],
                  [-S12 * c23 - c12 * S23 * S13 * e, c12 * c23 - S12 * S23 * S13 * e, S23 * c13],
                  [S12 * S23 - c12 * c23 * S13 * e, -c12 * S23 - S12 * c23 * S13 * e, c23 * c13]])
    P = np.diag([1, cmath.exp(0.5j * a21), cmath.exp(0.5j * a31)]); L = np.diag(np.exp(1j * np.array([0.3, -1.1, 2.0])))
    got = angles(L @ V @ P)
    want = (s12, s23, s13, dl, a21, a31)
    out["extraction"] = float(max(abs(((got[i] - want[i] + math.pi) % (2 * math.pi)) - math.pi) for i in range(6)))
    # 3. couplings real in the CP basis, and CP: tau -> -conj(tau) conjugates the mixing matrix (delta -> -delta)
    out["CW_imag"] = float(np.abs(CW.imag).max()); out["Ce_imag"] = float(max(np.abs(C.imag).max() for C in (C1, C2, C3)))
    a = angles(observables(tau, b, c, "NO")[2]); a2 = angles(observables(-tau.conjugate(), b, c, "NO")[2])
    out["cp_mirror_delta_sum_mod_2pi"] = float(abs(((a[3] + a2[3] + math.pi) % (2 * math.pi)) - math.pi))
    out["rank_Me_generic"] = int(np.linalg.matrix_rank(matrices(tau, b, c)[1]))
    return out

def fit(o, rng):
    # stage 1: grid over tau, charged ratios fitted first from several starts
    grid = []
    for re in np.linspace(0, 0.5, 21):          # Re tau >= 0; the Re tau < 0 mirror has delta -> -delta
        for im in np.exp(np.linspace(math.log(0.87), math.log(4), 34)):
            tau = complex(re, im)
            if not inside(tau): continue
            grid.append(tau)
    cand = []
    for tau in grid:
        best = None
        for lb in (-6, -2, 2, 6):
            for lc in (-6, -2, 2, 6):
                fe = lambda q: (lambda t: t["emu"] + t["mutau"])(chi2([tau.real, tau.imag, q[0], q[1]], o, parts=True)) \
                    if inside(tau) else 1e9
                x, v = nelder_mead(fe, [lb, lc], [1, 1], iters=400, tol=1e-8)
                full = chi2([tau.real, tau.imag, x[0], x[1]], o)
                if best is None or full < best[0]: best = (full, [tau.real, tau.imag, x[0], x[1]])
        cand.append(best)
    cand.sort(key=lambda t: t[0])
    # stage 2: full 4-parameter minimisation from the best grid points
    results = []
    for v0, p0 in cand[:40]:
        x, v = nelder_mead(lambda p: chi2(p, o), p0, [0.02, 0.02, 0.3, 0.3], iters=4000)
        x, v = nelder_mead(lambda p: chi2(p, o), x, [0.005, 0.005, 0.05, 0.05], iters=4000)
        results.append((v, list(map(float, x))))
    results.sort(key=lambda t: t[0])
    return results, cand[:10]

def bands(o, pbest, chimin, rng, nsteps=60000):
    """Metropolis walk at temperature 2 around the minimum; record predictions at points within dchi2 <= 1 and <= 4."""
    keys = ["delta_over_pi", "alpha21_over_pi", "alpha31_over_pi", "m_lightest_eV", "sum_m_eV", "m_bb_eV", "sin2_23",
            "sin2_12", "sin2_13", "re_tau", "im_tau"]
    rng_ = {1: {}, 4: {}}
    x = np.array(pbest); fx = chimin; step = np.array([0.003, 0.003, 0.03, 0.03]); acc = 0
    for i in range(nsteps):
        y = x + step * rng.normal(size=4); fy = chi2(y, o)
        if fy < 1e8 and (fy <= fx or rng.random() < math.exp(-(fy - fx) / 4.0)):
            x, fx = y, fy; acc += 1
        dc = fx - chimin
        if dc <= 4:
            pr = predictions(x, o); pr["re_tau"] = x[0]; pr["im_tau"] = x[1]
            for lev in (1, 4):
                if dc <= lev:
                    for k in keys:
                        lo, hi = rng_[lev].get(k, (math.inf, -math.inf))
                        rng_[lev][k] = (min(lo, pr[k]), max(hi, pr[k]))
        if i % 2000 == 1999:                   # adapt step to ~30% acceptance
            a = acc / 2000; step *= (1.3 if a > 0.35 else 0.75 if a < 0.2 else 1.0); acc = 0
    return {f"dchi2_le_{lev}": {k: list(map(float, v)) for k, v in rng_[lev].items()} for lev in (1, 4)}

if __name__ == "__main__":
    rng = np.random.default_rng(20261220)
    res = {"self_tests": self_tests(), "model": {
        "L": "3, weight 1 (3' is equivalent)", "Weinberg": "(Y2_2 L L)_1 only: the weight-2 triplet's symmetric coupling vanishes",
        "E_c": "1' with Y(2)_3', 1 with Y(4)_3, 1' with Y(4)_3' (weights 2,4,4 total)",
        "free_shape_parameters": ["Re tau", "Im tau", "beta/alpha", "gamma/alpha"], "observables_fitted": 6, "dof": 2}}
    print(json.dumps(res["self_tests"]), flush=True)
    for o in ("NO", "IO"):
        results, grid_best = fit(o, rng)
        v, p = results[0]
        entry = {"chi2_min": v, "best_params": {"re_tau": p[0], "im_tau": p[1], "beta_over_alpha": math.exp(p[2]),
                 "gamma_over_alpha": math.exp(p[3])}, "chi2_terms": chi2(p, o, parts=True), "predictions": predictions(p, o),
                 "other_local_minima": [(r[0], r[1]) for r in results[1:8]]}
        print(o, json.dumps({"chi2": v, "p": p, "terms": entry["chi2_terms"]}), flush=True)
        if v < 30: entry["bands"] = bands(o, p, v, rng)
        res[o] = entry
    res["seconds"] = time.time() - T0
    json.dump(res, open(sys.argv[1], "w"), indent=1, default=float)
