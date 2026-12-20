"""K1: does kappa != 2 obstruct exact cancellation of a vacuum-energy SUM?
Off-diagonal Fibonacci chain (bond letters A,B with hoppings 1, t; zero on-site energy) and the
supersymmetric pair built from it. Pre-registered in ../PREREGISTRATION.md."""
import json, sys
import numpy as np

def fib_word(n_letters):
    w = "A"
    while len(w) < n_letters:
        w = "".join("AB" if c == "A" else "A" for c in w)
    return w[:n_letters]

def fibs(kmax):
    F = [1, 1]
    while len(F) <= kmax:
        F.append(F[-1] + F[-2])
    return F

def site_matrix(E, t, v=0.0):
    # Psi_n = (psi_n, t_{n-1} psi_{n-1});  Psi_{n+1} = S(t_n, v_n) Psi_n ; det S = 1
    return np.array([[(E - v) / t, -1.0 / t], [t, 0.0]])

def kappa(E, tA, tB, vA=0.0, vB=0.0):
    SA, SB = site_matrix(E, tA, vA), site_matrix(E, tB, vB)
    C = SA @ SB @ np.linalg.inv(SA) @ np.linalg.inv(SB)
    return float(np.trace(C))

def periodic_jacobi(diag, off, phase):
    n = len(diag)
    H = np.diag(np.asarray(diag, dtype=complex))
    for i in range(n - 1):
        H[i, i + 1] = off[i]; H[i + 1, i] = off[i]
    H[n - 1, 0] += off[n - 1] * np.exp(1j * phase)
    H[0, n - 1] += off[n - 1] * np.exp(-1j * phase)
    return H

def bands(diag, off):
    e0 = np.linalg.eigvalsh(periodic_jacobi(diag, off, 0.0))
    e1 = np.linalg.eigvalsh(periodic_jacobi(diag, off, np.pi))
    edges = np.sort(np.concatenate([e0, e1]))
    lo, hi = edges[0::2], edges[1::2]
    return lo, hi

def run(t, kmin=8, kmax=17):
    F = fibs(kmax + 1)
    out = {"t": t, "levels": []}
    for k in range(kmin, kmax + 1):
        N = F[k]
        w = fib_word(N)
        hop = np.array([1.0 if c == "A" else t for c in w])
        lo, hi = bands(np.zeros(N), hop)
        measure = float(np.sum(hi - lo))
        # vacuum-energy residual on the open chain of N sites
        Hopen = np.diag(hop[:-1], 1) + np.diag(hop[:-1], -1)
        eps = np.linalg.eigvalsh(Hopen)
        resid = float(np.sum(eps))                       # filled sea + its particle-hole image
        rel = abs(resid) / float(np.sum(np.abs(eps)))
        # supersymmetric pair: chain on 2N sites in sublattice form, Q bidiagonal from alternating bonds
        w2 = fib_word(2 * N)
        h2 = np.array([1.0 if c == "A" else t for c in w2])
        Q = np.zeros((N, N))
        for i in range(N):
            Q[i, i] = h2[2 * i]
            if i + 1 < N:
                Q[i, i + 1] = h2[2 * i + 1]
        wb = np.linalg.eigvalsh(Q.T @ Q); wf = np.linalg.eigvalsh(Q @ Q.T)
        Eb = 0.5 * np.sum(np.sqrt(np.clip(wb, 0, None))); Ef = 0.5 * np.sum(np.sqrt(np.clip(wf, 0, None)))
        susy_rel = abs(Eb - Ef) / Eb
        # kappa at energies inside the spectrum (band midpoints, sampled)
        mids = 0.5 * (lo + hi)
        sample = mids[:: max(1, len(mids) // 50)]
        kap = np.array([kappa(E, 1.0, t) for E in sample if abs(E) > 1e-9])
        out["levels"].append({
            "k": k, "N": N, "band_measure": measure,
            "sum_eps_rel": rel, "susy_zero_point_rel": float(susy_rel),
            "kappa_min_abs_dev": float(np.min(np.abs(kap - 2.0))),
            "kappa_range": [float(kap.min()), float(kap.max())],
        })
    m = [L["band_measure"] for L in out["levels"]]
    last5 = m[-5:]
    c_i = all(L["kappa_min_abs_dev"] > 0.1 for L in out["levels"])
    c_ii = all(last5[i + 1] < last5[i] for i in range(4))
    c_iii = all(L["sum_eps_rel"] < 1e-10 and L["susy_zero_point_rel"] < 1e-10 for L in out["levels"])
    out["criteria"] = {"i_kappa_off_2": c_i, "ii_cantor_measure_shrinks": c_ii, "iii_exact_cancellation": c_iii,
                       "refutes_vacuum_reading": c_i and c_ii and c_iii}
    return out

if __name__ == "__main__":
    # sanity: diagonal Fibonacci Hamiltonian, kappa = lambda^2 + 2 at every E
    chk = [kappa(E, 1.0, 1.0, 0.0, lam) - (lam ** 2 + 2) for lam in (0.5, 1.0, 2.0) for E in (-1.3, 0.2, 2.1)]
    res = {"sanity_diag_kappa_max_err": float(np.max(np.abs(chk))),
           "control_t_equals_1": run(1.0, 8, 12), "runs": [run(t) for t in (0.5, 0.8, 1.25, 2.0)]}
    json.dump(res, open(sys.argv[1], "w"), indent=1)
    print("sanity kappa(diag) max err", res["sanity_diag_kappa_max_err"])
    c = res["control_t_equals_1"]
    print("control t=1 (periodic):", c["criteria"], "measures", [round(L["band_measure"], 4) for L in c["levels"]])
    for r in res["runs"]:
        L = r["levels"]
        print(f"t={r['t']}: measures k={L[-5]['k']}..{L[-1]['k']}:", [round(x["band_measure"], 5) for x in L[-5:]],
              "| kappa range", [round(v, 3) for v in L[-1]["kappa_range"]],
              "| max sum-eps rel", f"{max(x['sum_eps_rel'] for x in L):.1e}",
              "| max susy rel", f"{max(x['susy_zero_point_rel'] for x in L):.1e}", "|", r["criteria"])
