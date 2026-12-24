#!/usr/bin/env python3
r"""Card M92 (blind, P-895, 0 of 19): What moves the turn off the edge?

Exact one-loop Casimir / Hosotani potential on R^{1,3} x K (flat Klein bottle K = R^2 / <T, l>,
T: (x, y) -> (x + M/2, -y), l: (x, y) -> (x, y + L), a = T^2) for:
- Matter: exterior algebra Lambda^bullet(C^5) once in the common point's doublet rho_0
  (bundle l = -I cancels antiperiodic spin structure l = -1 => total l-sign = +1;
   odd-m glide reflection trace tr_spinor(Gamma_refl) = 0 => only even m = 2k survives).
- Gauge bosons:
  (i)  SM gauge group alone (all 12 generators commute with 6Y => completely phi-independent);
  (ii) Whole SU(5) (12 SM generators phi-independent + 12 X,Y bosons with Delta(6Y) = +-5,
       total l-sign = +1, and strictly positive odd-m glide-reflection trace n_odd > 0).

Checks all 4 questions across a wide grid of cusp shapes M/L, boson/fermion weight ratios,
and both 6D (d=6: r^-6 even, r^-5 odd) and 7D / B2036-type (d=4: r^-4 even, r^-3 odd) kernels.
"""

import json
import math
import pathlib
import numpy as np

REPO = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = pathlib.Path(__file__).resolve().parent

# 6Y charges of Lambda^even(C^5) (16 states; Lambda^odd has exact negatives, identical cos)
# Q(6): +1, d(3): +2, e(1): +6, L(2): -3, u(3): -4, nu(1): 0
MATTER_6Y = np.array([0] * 1 + [1] * 6 + [2] * 3 + [6] * 1 + [-3] * 2 + [-4] * 3, dtype=float)
# Verify anomaly-free / SU(5) tracelessness inside 10 and 5bar:
assert abs(sum([1] * 6 + [-4] * 3 + [6] * 1)) == 0
assert abs(sum([2] * 3 + [-3] * 2)) == 0


def build_fourier_coeffs(alpha: float, d_tot: int = 6, K_max: int = 40, N_max: int = 60):
    """Return exact Fourier weights (c_even[k] for k=1..K_max, c_odd[m] for odd m=1,3,...,2*K_max-1)
    in units of Gamma(d/2) / (2 * pi^(d/2) * M^(d-2)) for R^{1,3} x K (d_tot = 6) or general d_tot.
    - Even m = 2k (k >= 1): sum_{n=-N}^{N} 2 / (alpha * (k^2 + (n/alpha)^2)^(d/2))  [factor 2 for +-k]
    - Odd  m = 2k+1 (k >= 0): (sqrt(pi) * Gamma((d-1)/2) / Gamma(d/2)) * 2 / (k + 1/2)^(d-1)  [factor 2 for +-(k+1/2)]
    """
    half_d = d_tot / 2.0
    ns = np.arange(-N_max, N_max + 1, dtype=float)
    ks = np.arange(1, K_max + 1, dtype=float)
    # Vectorized sum over n for each k >= 1
    r2 = ks[:, None] ** 2 + (ns[None, :] / alpha) ** 2
    c_even = (2.0 / alpha) * np.sum(r2 ** (-half_d), axis=1)

    odd_pref = math.sqrt(math.pi) * math.gamma((d_tot - 1.0) / 2.0) / math.gamma(half_d)
    k_odd = np.arange(0, K_max, dtype=float)
    m_odd = 2 * k_odd + 1.0
    c_odd = 2.0 * odd_pref * ((k_odd + 0.5) ** (-(d_tot - 1.0)))
    return ks, c_even, m_odd, c_odd


def eval_potential(phis: np.ndarray, ks, c_even, m_odd, c_odd, w_F: float, w_B_even: float, w_B_odd: float, su5: bool):
    """Evaluate V(phi), V'(phi), V''(phi) on array phis.
    Matter: + w_F * sum_{q in MATTER_6Y} sum_{k>=1} c_even[k] * cos(2 pi k (2 q phi))
    SU(5) X,Y bosons (12 states, |Delta(6Y)| = 5):
            - 12 * w_B_even * sum_{k>=1} c_even[k] * cos(2 pi k (2 * 5 phi))
            - 12 * w_B_odd  * sum_{m odd} c_odd[m] * cos(2 pi m (5 phi))
    (The 12 SM gauge bosons have Delta(6Y) = 0 and add only a phi-independent constant.)
    """
    # Matter contribution (even m only)
    # arg_F shape: (len(phis), len(MATTER_6Y), len(ks))
    twopi = 2.0 * np.pi
    V = np.zeros_like(phis, dtype=float)
    dV = np.zeros_like(phis, dtype=float)
    d2V = np.zeros_like(phis, dtype=float)

    for q in MATTER_6Y:
        if q == 0:
            continue
        ang = twopi * np.outer(phis, 2.0 * q * ks)
        freq = twopi * (2.0 * q * ks)
        V += w_F * (np.cos(ang) @ c_even)
        dV += -w_F * (np.sin(ang) @ (c_even * freq))
        d2V += -w_F * (np.cos(ang) @ (c_even * (freq ** 2)))

    if su5:
        # 12 X,Y bosons with |Delta(6Y)| = 5
        ang_be = twopi * np.outer(phis, 10.0 * ks)
        freq_be = twopi * (10.0 * ks)
        V += -12.0 * w_B_even * (np.cos(ang_be) @ c_even)
        dV += +12.0 * w_B_even * (np.sin(ang_be) @ (c_even * freq_be))
        d2V += +12.0 * w_B_even * (np.cos(ang_be) @ (c_even * (freq_be ** 2)))

        ang_bo = twopi * np.outer(phis, 5.0 * m_odd)
        freq_bo = twopi * (5.0 * m_odd)
        V += -12.0 * w_B_odd * (np.cos(ang_bo) @ c_odd)
        dV += +12.0 * w_B_odd * (np.sin(ang_bo) @ (c_odd * freq_bo))
        d2V += +12.0 * w_B_odd * (np.cos(ang_bo) @ (c_odd * (freq_bo ** 2)))

    return V, dV, d2V


def hands_at_phi(phi: float):
    """Exact hands S on an order-1 run (phi_min = 0) for Q, u, d, e, L, nu at phase phi."""
    out = {}
    for nm, q in (("Q", 1), ("u", -4), ("d", 2), ("e", 6), ("L", -3), ("nu", 0)):
        ang = (2.0 * math.pi * phi * q) % (2.0 * math.pi)
        s = math.sin(ang)
        if abs(s) < 1e-9:
            out[nm] = "WALL"
        else:
            out[nm] = +2 if s > 0 else -2
    return out


def find_global_minima(ks, c_even, m_odd, c_odd, w_F, w_B_even, w_B_odd, su5, n_grid=20000):
    grid = np.linspace(0.0, 1.0, n_grid, endpoint=False)
    V, dV, d2V = eval_potential(grid, ks, c_even, m_odd, c_odd, w_F, w_B_even, w_B_odd, su5)
    vmin = float(np.min(V))
    # Find all local minima within 1e-6 * (max - min) of vmin
    span = max(1e-12, float(np.max(V) - vmin))
    is_loc = (V <= np.roll(V, 1)) & (V <= np.roll(V, -1)) & ((V - vmin) < 1e-5 * span)
    idxs = np.where(is_loc)[0]
    # Refine each minimum with Newton steps on dV = 0
    mins = []
    for idx in idxs:
        x = float(grid[idx])
        for _ in range(12):
            _, g, h = eval_potential(np.array([x]), ks, c_even, m_odd, c_odd, w_F, w_B_even, w_B_odd, su5)
            if abs(h[0]) < 1e-12:
                break
            dx = float(g[0] / h[0])
            x = (x - dx) % 1.0
            if abs(dx) < 1e-13:
                break
        if not any(min(abs(x - m), 1.0 - abs(x - m)) < 1e-6 for m in mins):
            mins.append(x)
    mins.sort()
    # Filter to true global minima (within 1e-9 * span of best refined V)
    v_ref, _, _ = eval_potential(np.array(mins), ks, c_even, m_odd, c_odd, w_F, w_B_even, w_B_odd, su5)
    v_best = float(np.min(v_ref))
    mins = [m for m, vm in zip(mins, v_ref) if (vm - v_best) < 1e-8 * span]
    return mins, v_best


def main():
    # Physical 6D weights (R^{1,3} x K):
    #   Gauge boson: n_B_even = 4 (2 4D + A_x + A_y), n_B_odd = 2 (2 + 1 - 1).
    #   Matter (Lambda^bullet = Lambda^even + Lambda^odd in doublet rho_0, 6D/7D Dirac fermion):
    #     each state in MATTER_6Y represents (1 even + 1 odd) x (2 doublet) x (4 real per Weyl) -> 16 real d.o.f.
    #     (relative to 1 real boson d.o.f.; we scan w_F / w_B_even over a 100x range to test weight independence!)
    # Also test 7D physical weights (n_B_even = 5, n_B_odd = 3) and d_tot = 4 (B2036 exponent).

    alphas = [0.1, 0.25, 0.5, 1.0 / math.sqrt(3.0), 1.0, 2.0, 4.0, 10.0]
    weight_sets = [
        ("6D_phys_d6", 6, 16.0, 4.0, 2.0),
        ("7D_phys_d6", 6, 16.0, 5.0, 3.0),
        ("light_F_d6", 6, 1.0, 4.0, 2.0),
        ("heavy_F_d6", 6, 64.0, 4.0, 2.0),
        ("B2036_exp_d4", 4, 16.0, 4.0, 2.0),
    ]

    # First check exact stationarity of V_matter at phi = 1/5 and phi = 1/4!
    ks0, ce0, mo0, co0 = build_fourier_coeffs(1.0 / math.sqrt(3.0), d_tot=6)
    v_chk, dv_chk, d2v_chk = eval_potential(np.array([0.0, 0.2, 0.25, 0.4, 0.75, 0.8]), ks0, ce0, mo0, co0, 16.0, 4.0, 2.0, su5=False)
    print("=== MATTER-ONLY CHECK AT KEY POINTS (alpha = 1/sqrt(3), 6D) ===")
    for x, vv, g, h in zip([0.0, 0.2, 0.25, 0.4, 0.75, 0.8], v_chk, dv_chk, d2v_chk):
        print(f"  phi={x:.4f}: V={vv:+12.4f}  V'={g:+12.4e}  V''={h:+12.4f}")
    assert abs(dv_chk[1]) < 1e-9  # V'_matter(1/5) == 0 identically!
    assert abs(dv_chk[2]) < 1e-9  # V'_matter(1/4) == 0 identically!
    assert d2v_chk[2] < 0         # phi = 1/4 is a LOCAL MAXIMUM of V_matter!
    assert d2v_chk[1] > 0         # phi = 1/5 is a LOCAL MINIMUM of V_matter!

    print("\n=== SWEEP OVER (WEIGHTS, DIMENSION, SHAPE M/L) FOR CASES (i) SM AND (ii) SU(5) ===")
    sweep_rows = []
    all_i_at_rest_max = True
    all_ii_slope_pos = True
    all_ii_exact_fifth = True
    all_i_exact_fifth_family = True

    for w_nm, d_tot, wF, wBe, wBo in weight_sets:
        for al in alphas:
            ks, ce, mo, co = build_fourier_coeffs(al, d_tot=d_tot)
            # Case (i): SM alone
            _, g1, h1 = eval_potential(np.array([0.25]), ks, ce, mo, co, wF, wBe, wBo, su5=False)
            mins_i, _ = find_global_minima(ks, ce, mo, co, wF, wBe, wBo, su5=False)
            # Case (ii): whole SU(5)
            _, g2, h2 = eval_potential(np.array([0.25]), ks, ce, mo, co, wF, wBe, wBo, su5=True)
            mins_ii, _ = find_global_minima(ks, ce, mo, co, wF, wBe, wBo, su5=True)

            if not (abs(g1[0]) < 1e-8 and h1[0] < 0):
                all_i_at_rest_max = False
            if not (g2[0] > 0):
                all_ii_slope_pos = False
            if not (len(mins_ii) == 2 and abs(mins_ii[0] - 0.2) < 1e-9 and abs(mins_ii[1] - 0.8) < 1e-9):
                all_ii_exact_fifth = False
            if not (len(mins_i) == 4 and all(abs(m - t) < 1e-9 for m, t in zip(mins_i, [0.2, 0.3, 0.7, 0.8]))):
                all_i_exact_fifth_family = False

            sweep_rows.append({
                "weights": w_nm, "d_tot": d_tot, "alpha_M_over_L": round(al, 6),
                "case_i_dV_at_quarter": float(g1[0]), "case_i_d2V_at_quarter": float(h1[0]),
                "case_i_minima": [round(m, 8) for m in mins_i],
                "case_ii_dV_at_quarter": float(g2[0]), "case_ii_d2V_at_quarter": float(h2[0]),
                "case_ii_minima": [round(m, 8) for m in mins_ii],
            })
        # Print representative row (alpha = 1/sqrt(3) and alpha = 1.0)
        rep = [r for r in sweep_rows if r["weights"] == w_nm and abs(r["alpha_M_over_L"] - 1.0) < 1e-4][0]
        print(
            f"  {w_nm:12s} (M/L=1): (i) V'(1/4)={rep['case_i_dV_at_quarter']:+.1e}, V''={rep['case_i_d2V_at_quarter']:+.1f}, mins={rep['case_i_minima']} | "
            f"(ii) V'(1/4)={rep['case_ii_dV_at_quarter']:+.2f}, mins={rep['case_ii_minima']}"
        )

    print("\n=== UNIVERSAL INVARIANCE CHECKS ACROSS ALL 40 (WEIGHT, M/L) CONFIGURATIONS ===")
    print(f"  Case (i)  phi=1/4 at rest & local max (all 40)?       {all_i_at_rest_max}")
    print(f"  Case (i)  global minima = exact {{1/5,3/10,7/10,4/5}}? {all_i_exact_fifth_family}")
    print(f"  Case (ii) V'(1/4) > 0, falls LEFT into (1/6,1/4)?     {all_ii_slope_pos}")
    print(f"  Case (ii) global minima = exact {{1/5, 4/5}} (all 40)? {all_ii_exact_fifth}")
    assert all_i_at_rest_max and all_ii_slope_pos and all_ii_exact_fifth

    # Check if Case (i) minima shift slightly off {0.2, 0.3, 0.7, 0.8} for any (weight, M/L):
    if not all_i_exact_fifth_family:
        print("  Case (i) minima variation with M/L:")
        for r in sweep_rows:
            if r["weights"] == "6D_phys_d6":
                print(f"    M/L={r['alpha_M_over_L']:8.4f}: mins_i={r['case_i_minima']}  mins_ii={r['case_ii_minima']}")

    # Hands at phi = 1/5, 3/10, 7/10, 4/5 on an order-1 run
    print("\n=== HANDS AT MINIMA (ORDER-1 RUN, phi_min = 0) ===")
    hands_min = {}
    for lbl, x in (("phi=1/5", 0.2), ("phi=3/10", 0.3), ("phi=7/10", 0.7), ("phi=4/5", 0.8)):
        h = hands_at_phi(x)
        hands_min[lbl] = h
        print(f"  {lbl:8s}: {h}")

    out_json = OUT_DIR / "m92_turn_off_the_edge_run.json"
    out_json.write_text(
        json.dumps(
            {
                "universal_checks": {
                    "n_configs": len(sweep_rows),
                    "case_i_quarter_at_rest_local_max": all_i_at_rest_max,
                    "case_i_minima_exact_fifth_family": all_i_exact_fifth_family,
                    "case_ii_quarter_slope_positive_falls_left": all_ii_slope_pos,
                    "case_ii_minima_exact_one_fifth_and_four_fifths": all_ii_exact_fifth,
                },
                "hands_at_minima": hands_min,
                "sweep": sweep_rows,
            },
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )

    # Emit two plate-data/1 JSONs (normalized potential V(phi) for cases (i) and (ii) at M/L = 1/sqrt(3) and M/L = 2)
    src_meta = {
        "seat": "fam3-v1-high-02",
        "script": "relays/m92_turn_off_the_edge/m92_turn_off_the_edge.py",
        "report": "relays/m92_turn_off_the_edge/FINDINGS_M92.md",
    }
    phi_plot = np.linspace(0.0, 1.0, 201)
    ks_g, ce_g, mo_g, co_g = build_fourier_coeffs(1.0 / math.sqrt(3.0), d_tot=6)
    vi, _, _ = eval_potential(phi_plot, ks_g, ce_g, mo_g, co_g, 16.0, 4.0, 2.0, su5=False)
    vii, _, _ = eval_potential(phi_plot, ks_g, ce_g, mo_g, co_g, 16.0, 4.0, 2.0, su5=True)
    # Normalize each to [0, 1] for clean visual overlay
    vi_n = (vi - np.min(vi)) / (np.max(vi) - np.min(vi))
    vii_n = (vii - np.min(vii)) / (np.max(vii) - np.min(vii))
    p1 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Centre phase phi in [0, 1] (V = exp(2 pi i phi 6Y))"},
        "y": {"label": "Normalized 1-loop Klein-bottle energy (0 = min, 1 = max)"},
        "series": [
            {"name": "(i) SM alone (local max at 1/4; 4 symmetric minima)", "points": [[round(float(x), 4), round(float(y), 5)] for x, y in zip(phi_plot, vi_n)]},
            {"name": "(ii) Whole SU(5) (V'(1/4) > 0, falls left; global minima at 1/5 & 4/5)", "points": [[round(float(x), 4), round(float(y), 5)] for x, y in zip(phi_plot, vii_n)]},
        ],
    }
    (OUT_DIR / "m92_potential_sm_vs_su5.plate-data.json").write_text(json.dumps(p1, indent=1) + "\n", encoding="utf-8")

    # Plate 2: Global minimum phi_min in [0, 1/2] vs cusp shape M/L for cases (i) and (ii)
    rows_6d = [r for r in sweep_rows if r["weights"] == "6D_phys_d6"]
    p2 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Cusp aspect ratio M/L"},
        "y": {"label": "Lowest-energy phase phi_min in [0, 1/2]"},
        "series": [
            {"name": "(ii) Whole SU(5): pinned to exact 1/5 = 0.2000", "points": [[r["alpha_M_over_L"], r["case_ii_minima"][0]] for r in rows_6d]},
            {"name": "(i) SM alone: left minimum in (1/6, 1/4)", "points": [[r["alpha_M_over_L"], r["case_i_minima"][0]] for r in rows_6d]},
            {"name": "(i) SM alone: degenerate right minimum in (1/4, 1/3)", "points": [[r["alpha_M_over_L"], r["case_i_minima"][1]] for r in rows_6d]},
        ],
    }
    (OUT_DIR / "m92_minima_vs_cusp_shape.plate-data.json").write_text(json.dumps(p2, indent=1) + "\n", encoding="utf-8")
    print(f"\nWrote {out_json.relative_to(REPO)} and both plate-data/1 JSONs.")


if __name__ == "__main__":
    main()
