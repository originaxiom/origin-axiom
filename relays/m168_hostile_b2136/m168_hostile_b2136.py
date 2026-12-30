#!/usr/bin/env python3
"""
Card M168: Independent hostile audit of B2136 (BKL / Mixmaster gravity as a
history in time).

Tests:
  T1. Exact 1..4-step cylinder probability comparison: B2136 Farey measure
      p_alpha(u|w) = alpha * w^alpha / (u+w)^{alpha+1} at alpha=1 vs B2123
      Markov chain, and failure of both B2123 matching AND Markovianity for
      alpha != 1 (and Gauss measure).
  T2. Infinite-measure divergence of du dw / (u+w)^2 on (0,inf)^2, intermittency
      in gravity_writes.py's reversed-Euclid count, and forward-vs-backward
      time arrow in exact vacuum Bianchi IX Einstein ODE.
  T3. Hostile audit of B2136 Section 3:
      - T3a: 4D force fields (3 magnetic fluxes) + minimally coupled scalar
        (curv=1, flux=1 or 10, scal=0.05; and flat+flux+scal) — do 4D gauge
        fields restore BKL bounces against a scalar?
      - T3b: Exact volume & proper-time decade collapse per BKL bounce in
        Bianchi IX ODE (how many bounces fit in 60 decades above Planck time?).
      - T3c: Phase-space non-closure (V -> 0), Lyapunov instability of periodic
        rhythms, and orientation-reversal parity mismatch (#adds vs #exchanges).
      - T3d: Independent verification of radiation, dust, and flat+3 fluxes.

Strict compliance: 0 of 19; Guardrail 2 (0 bools/NaNs/Infs in JSON); Guardrail 6
(independent ODE & quadrature derivations, never importing B2136 scripts).
"""

from __future__ import annotations

import itertools
import json
import math
import random
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
from scipy.integrate import solve_ivp

OUT_DIR = Path(__file__).resolve().parent


# ---------------------------------------------------------------------------
# T1: Multi-step exact cylinder comparison (B2136 Farey vs B2123 Markov)
# ---------------------------------------------------------------------------
def cylinder_interval(word: str) -> Tuple[float, float]:
    """
    Forward letters:
      'L': r -> r+s, w -> w+1, forward u_1 = u_0 - 1 (u_0 in (1, inf)), inverse u_0 = u_1 + 1
      'R': s -> s+r, w -> w/(1+w), forward u_1 = u_0/(1-u_0) (u_0 in (0, 1)), inverse u_0 = u_1/(1+u_1)
    Returns exact interval (a, b) subset of (0, inf) for u_0 producing prefix `word`.
    """
    a, b = 0.0, float("inf")
    for ch in reversed(word):
        if ch == "L":
            a = a + 1.0
            b = float("inf") if math.isinf(b) else b + 1.0
        elif ch == "R":
            a = a / (1.0 + a)
            b = 1.0 if math.isinf(b) else b / (1.0 + b)
        else:
            raise ValueError(ch)
    return a, b


def farey_alpha_prob(word: str, w0: float, alpha: float) -> float:
    """Exact integral of p_alpha(u|w0) = alpha * w0^alpha / (u + w0)^(alpha+1) over cylinder(word)."""
    a, b = cylinder_interval(word)
    term_a = (w0 / (a + w0)) ** alpha
    term_b = 0.0 if math.isinf(b) else (w0 / (b + w0)) ** alpha
    return float(term_a - term_b)


def b2123_markov_prob(word: str, w0: float) -> float:
    """Exact B2123 Markov chain probability starting from ratio w0 = r/s."""
    w = w0
    prob = 1.0
    for ch in word:
        if ch == "L":
            prob *= w / (1.0 + w)
            w = w + 1.0
        else:
            prob *= 1.0 / (1.0 + w)
            w = w / (1.0 + w)
    return float(prob)


def test_t1_multistep_b2136_vs_b2123() -> Dict[str, object]:
    w_list = [0.37, 1.0, 2.718281828459045]
    alpha_results = {}
    for alpha in [0.5, 1.0, 2.0]:
        max_diff_by_len = {}
        max_markov_violation = 0.0
        for m in range(1, 5):
            words = ["".join(p) for p in itertools.product("LR", repeat=m)]
            md = 0.0
            for w0 in w_list:
                # Verify probabilities sum to 1
                tot = sum(farey_alpha_prob(wd, w0, alpha) for wd in words)
                assert abs(tot - 1.0) < 1e-13
                for wd in words:
                    p_f = farey_alpha_prob(wd, w0, alpha)
                    p_m = b2123_markov_prob(wd, w0)
                    md = max(md, abs(p_f - p_m))
            max_diff_by_len[f"len_{m}"] = float(md)
        # Test exact 2-step Markov consistency: P(L1 L2 | w0) vs P(L1 | w0) * P(L2 | w1)
        for w0 in w_list:
            for L1, w1 in [("L", w0 + 1.0), ("R", w0 / (1.0 + w0))]:
                for L2 in ("L", "R"):
                    p_joint = farey_alpha_prob(L1 + L2, w0, alpha)
                    p_prod = farey_alpha_prob(L1, w0, alpha) * farey_alpha_prob(L2, w1, alpha)
                    max_markov_violation = max(max_markov_violation, abs(p_joint - p_prod))
        alpha_results[f"alpha_{alpha}"] = {
            "max_abs_diff_vs_B2123": max_diff_by_len,
            "max_2step_markov_violation": float(max_markov_violation),
        }

    # Also test Gauss-like density p_G(u) = 1 / (ln(2) * (1+u)^2) on (0,1)? On (0,inf), 1/(1+u)^2 is w0=1 fixed (independent of w0)!
    # For fixed w0-independent density p(u) = 1/(1+u)^2: P('L'|w0) = 1/2 regardless of w0 != w0/(1+w0)!
    gauss_max_err = max(abs(0.5 - w0 / (1.0 + w0)) for w0 in w_list)

    return {
        "w0_tested": w_list,
        "alpha_scan": alpha_results,
        "w_independent_cauchy_pareto_max_err_vs_B2123": float(gauss_max_err),
    }


# ---------------------------------------------------------------------------
# T2a: Infinite measure divergence & intermittency of reversed-Euclid run
# ---------------------------------------------------------------------------
def test_t2a_infinite_measure_and_intermittency() -> Dict[str, object]:
    # Exact box integral int_{1/R}^R int_{1/R}^R du dw / (u+w)^2 = ln((R + 1/R)^2 / 4)
    boxes = []
    for R in [10.0, 100.0, 1000.0, 1e6]:
        exact_val = math.log(((R + 1.0 / R) ** 2) / 4.0)
        asymp = 2.0 * math.log(R) - math.log(4.0)
        boxes.append({"R": R, "exact_box_mass": exact_val, "asymp_2lnR_minus_ln4": asymp})

    # Replicate reversed-Euclid on uniform integers in [1, 10^6000]^2 across 5 seeds (9000 steps)
    extreme_fracs = []
    for seed in [5, 11, 23, 37, 51]:
        rng = random.Random(seed)
        N = 10 ** 6000
        r, s = rng.randrange(1, N), rng.randrange(1, N)
        letters = []
        while r and s and len(letters) < 9000:
            if r > s:
                letters.append("r")
                r -= s
            else:
                letters.append("s")
                s -= r
        letters.reverse()
        x, y = 1, 1
        n_ext = 0
        for ch in letters:
            sh = x / (x + y)
            if sh < 0.1 or sh >= 0.9:
                n_ext += 1
            if ch == "r":
                x += y
            else:
                y += x
        extreme_fracs.append(n_ext / len(letters))

    return {
        "box_integrals_diverging_like_2lnR": boxes,
        "reversed_euclid_extreme_bin_fraction_5seeds": [round(v, 4) for v in extreme_fracs],
        "mean_extreme_bin_fraction": round(float(np.mean(extreme_fracs)), 4),
        "uniform_reference_extreme_fraction": 0.2,
    }


# ---------------------------------------------------------------------------
# Independent Bianchi IX / I Einstein ODE integrator (BKL time dtau = dt / V)
# ---------------------------------------------------------------------------
# Metric: ds^2 = -dt^2 + sum_i e^{2 x_i} (omega^i)^2, V = e^{x_1+x_2+x_3}.
# Hamiltonian constraint in BKL time tau (with ' = d/dtau = V d/dt):
#   H = -(v1 v2 + v2 v3 + v3 v1) + W(x) = 0,
# where:
#   W_curv = (curv/4) * (e^{4x1} + e^{4x2} + e^{4x3} - 2 e^{2x1+2x2} - 2 e^{2x2+2x3} - 2 e^{2x3+2x1})
#   W_flux = flux * (e^{2x1} + e^{2x2} + e^{2x3})   (3 mutually orthogonal U(1) magnetic fluxes)
#   W_rad  = 3 * rad * e^{2(x1+x2+x3)/3}             (radiation rho ~ V^{-4/3}, V^2 rho ~ V^{2/3})
#   W_dust = 2 * dust * e^{x1+x2+x3}                 (dust rho ~ V^{-1}, V^2 rho ~ V)
#   W_scal = scal                                     (minimally coupled massless scalar: pi_phi^2/2 = const)
# Equations of motion: x_i'' = sum_j G^{ij} dW/dx_j with G^{ij} = (1/2) - delta_{ij}.
def bkl_potential(x: np.ndarray, curv: float, flux: float, rad: float, dust: float, scal: float) -> float:
    e2 = np.exp(np.clip(2.0 * x, -600.0, 60.0))
    V = float(np.sum(x))
    w_c = 0.25 * curv * (float(np.sum(e2 ** 2)) - 2.0 * (e2[0] * e2[1] + e2[1] * e2[2] + e2[2] * e2[0]))
    w_f = flux * float(np.sum(e2))
    w_r = 3.0 * rad * math.exp(min(max(2.0 * V / 3.0, -600.0), 60.0))
    w_d = 2.0 * dust * math.exp(min(max(V, -600.0), 60.0))
    return float(w_c + w_f + w_r + w_d + scal)


def bkl_rhs(tau: float, y: np.ndarray, curv: float, flux: float, rad: float, dust: float) -> np.ndarray:
    x = y[:3]
    v = y[3:6]
    e2 = np.exp(np.clip(2.0 * x, -600.0, 60.0))
    V = float(np.sum(x))
    # dW/dx_i
    g_c = curv * np.array(
        [
            e2[0] ** 2 - e2[0] * (e2[1] + e2[2]),
            e2[1] ** 2 - e2[1] * (e2[0] + e2[2]),
            e2[2] ** 2 - e2[2] * (e2[0] + e2[1]),
        ]
    )
    g_f = 2.0 * flux * e2
    g_r = 2.0 * rad * math.exp(min(max(2.0 * V / 3.0, -600.0), 60.0)) * np.ones(3)
    g_d = 2.0 * dust * math.exp(min(max(V, -600.0), 60.0)) * np.ones(3)
    grad_W = g_c + g_f + g_r + g_d
    # Inverse metric G^{ij} = 1/2 - delta_{ij}: (G^{-1} g)_i = 0.5*sum(g) - g_i
    # Check: for W = +e^{4x0}/4, g = (e^{4x0}, 0, 0), a_0 = +0.5*e^{4x0} - e^{4x0} = -0.5*e^{4x0} (repulsive!)
    a = 0.5 * float(np.sum(grad_W)) - grad_W
    return np.concatenate([v, a])


def bkl_hamiltonian(y: np.ndarray, curv: float, flux: float, rad: float, dust: float, scal: float) -> float:
    x, v = y[:3], y[3:6]
    kin = -(v[0] * v[1] + v[1] * v[2] + v[2] * v[0])
    return float(kin + bkl_potential(x, curv, flux, rad, dust, scal))


def integrate_bkl(
    u0: float,
    curv: float = 1.0,
    flux: float = 0.0,
    rad: float = 0.0,
    dust: float = 0.0,
    scal: float = 0.0,
    direction: int = -1,  # -1 = backward into singularity (V -> 0), +1 = forward (V growing)
    max_epochs: int = 8,
    max_steps: int = 350,
    x0_init: Tuple[float, float, float] = (-4.5, -7.0, -9.0),
) -> Dict[str, object]:
    """
    Independent Bianchi IX/I ODE integrator.
    direction = -1: v starts near -p (since sum(p)=1, sum(v) = -1 < 0 => V = e^{sum x} shrinks!).
    direction = +1: v starts near +p (sum(v) = +1 > 0 => V grows away from singularity!).
    """
    p = np.array([-u0, 1.0 + u0, u0 * (1.0 + u0)]) / (1.0 + u0 + u0 * u0)
    x = np.array(x0_init, dtype=float)
    v = float(direction) * p.copy()
    # Solve exact Hamiltonian constraint -(v0 v1 + v2 (v0 + v1)) + W = 0 => v2 = (W - v0 v1)/(v0 + v1)
    W0 = bkl_potential(x, curv, flux, rad, dust, scal)
    v[2] = (W0 - v[0] * v[1]) / (v[0] + v[1])
    y = np.concatenate([x, v])
    h0 = abs(bkl_hamiltonian(y, curv, flux, rad, dust, scal)) / float(np.max(np.abs(v)) ** 2)
    assert h0 < 1e-12

    epochs: List[Dict[str, float]] = []
    ended_all_same_sign = 0
    recollapsed = 0
    max_rel_H = h0
    prev_vsum = float(np.sum(y[3:6]))

    for _ in range(max_steps):
        rate = y[3:6]
        mx = float(np.max(np.abs(rate)))
        if mx < 1e-12 or mx > 1e8 or np.max(y[:3]) > 12.0:
            break
        # Adaptive step toward next wall (where a growing x_i approaches 0)
        wall_times = [max(-y[i] / rate[i], 0.0) * 0.3 for i in range(3) if rate[i] > 0]
        dt = min(wall_times + [10.0 / mx]) + 0.15 / mx
        sol = solve_ivp(
            bkl_rhs, (0.0, dt), y, args=(curv, flux, rad, dust), method="DOP853", rtol=1e-11, atol=1e-13
        )
        if not sol.success:
            break
        y = sol.y[:, -1]
        v_now = y[3:6]
        rel_H = abs(bkl_hamiltonian(y, curv, flux, rad, dust, scal)) / max(float(np.max(np.abs(v_now)) ** 2), 1e-30)
        max_rel_H = max(max_rel_H, rel_H)

        # Detect turnaround (volume velocity changing sign from expansion to contraction)
        vsum = float(np.sum(v_now))
        if direction == +1 and prev_vsum > 0.0 and vsum <= 0.0:
            recollapsed = 1
            break
        prev_vsum = vsum

        # Check if we are in a free Kasner epoch (negligible acceleration)
        acc = bkl_rhs(0.0, y, curv, flux, rad, dust)[3:6]
        if float(np.max(np.abs(acc))) < 1e-9 * float(np.max(np.abs(v_now)) ** 2):
            q = np.sort(v_now / np.sum(v_now))
            # Check if all three exponents have the same sign (all > 0): permanently ends BKL bounces!
            if q[0] > 1e-6:
                ended_all_same_sign = 1
                epochs.append(
                    {
                        "u": float(q[2] / q[1]),
                        "p_min": float(q[0]),
                        "log10_V": float(np.sum(y[:3]) / math.log(10.0)),
                    }
                )
                break
            uu = float(q[2] / q[1])
            if (not epochs) or abs(uu - epochs[-1]["u"]) > 1e-4:
                epochs.append(
                    {
                        "u": uu,
                        "p_min": float(q[0]),
                        "log10_V": float(np.sum(y[:3]) / math.log(10.0)),
                    }
                )
                if len(epochs) >= max_epochs:
                    break

    # Verify BKL rule match across recorded Kasner epochs
    bkl_step = lambda u: u - 1.0 if u >= 2.0 else 1.0 / (u - 1.0)
    max_rule_err = 0.0
    if len(epochs) >= 2:
        # Exclude terminal all-positive-exponent epoch from Kasner-rule check
        n_check = len(epochs) - (1 if ended_all_same_sign else 0)
        for i in range(n_check - 1):
            pred = bkl_step(epochs[i]["u"])
            max_rule_err = max(max_rule_err, abs(epochs[i + 1]["u"] - pred))

    return {
        "n_epochs": len(epochs),
        "n_bounces": max(len(epochs) - 1, 0),
        "ended_all_exponents_positive": ended_all_same_sign,
        "forward_recollapsed": recollapsed,
        "max_rel_hamiltonian_err": float(max_rel_H),
        "max_bkl_rule_err": float(max_rule_err),
        "epochs": epochs,
    }


# ---------------------------------------------------------------------------
# T3c: Closing, Lyapunov instability, and orientation-parity mismatch
# ---------------------------------------------------------------------------
def test_t3c_closing_lyapunov_and_parity() -> Dict[str, object]:
    bkl_step = lambda u: u - 1.0 if u >= 2.0 else 1.0 / (u - 1.0)

    # Check periodic words: [1] (F), [2] (LF), [3] (LLF), [1,1,1] (FFF), [2,1,1] (LFFF), [1,1,2] (FFLF), [2,2,1,1,1], [1,2] (even!)
    words = [
        ("F", [1]),
        ("LF", [2]),
        ("LLF", [3]),
        ("FFF", [1, 1, 1]),
        ("LFFF", [2, 1, 1]),
        ("FFLF", [1, 1, 2]),
        ("LFLFLFFF", [2, 2, 1, 1, 1]),
        ("FLF (even!)", [1, 2]),
    ]
    rows = []
    n_parity_mismatches = 0
    for label, ks in words:
        # Exact periodic continued fraction u = [k_1, k_2, ...] + 1 (since BKL u in (1, inf) has u-1 = [0; k_1, ...])
        # Wait: let's compute the exact fixed point of one period of the BKL map on u in (1, inf)!
        # An era of k steps reduces u by k-1 adds then inverts: u -> 1/(u - k).
        # So periodic CF u = k_1 + 1/(k_2 + 1/(... + 1/u))!
        K = (ks * 100)[:100]
        val = 1.5
        for a in reversed(K):
            val = a + 1.0 / val
        u_star = val
        # Apply total_turns = sum(ks) BKL steps and check return + Lyapunov growth of eps = 1e-12
        total_turns = sum(ks)
        u_curr = u_star
        u_pert = u_star + 1e-12
        for _ in range(total_turns):
            u_curr = bkl_step(u_curr)
            u_pert = bkl_step(u_pert)
        return_err = abs(u_curr - u_star)
        lyap_1period = abs(u_pert - u_curr) / 1e-12
        # Repeat for 10 bounces
        u_a, u_b = u_star, u_star + 1e-12
        for _ in range(10):
            u_a = bkl_step(u_a)
            u_b = bkl_step(u_b)
        amp_10 = abs(u_b - u_a) / 1e-12

        arg_exchanges_odd = len(ks) % 2
        bkl_turns_odd = total_turns % 2
        parity_match = 1 if (arg_exchanges_odd == bkl_turns_odd) else 0
        if parity_match == 0:
            n_parity_mismatches += 1
        rows.append(
            {
                "word": label,
                "ks": ks,
                "u_star": round(u_star, 6),
                "arg_exchanges": len(ks),
                "arg_odd_history": arg_exchanges_odd,
                "bkl_turns_per_period": total_turns,
                "bkl_odd_det_minus1": bkl_turns_odd,
                "parity_agrees": parity_match,
                "period_return_err": float(return_err),
                "lyapunov_amp_1period": float(lyap_1period),
                "lyapunov_amp_10bounces": float(amp_10),
            }
        )
    return {
        "n_words_checked": len(words),
        "n_parity_mismatches": n_parity_mismatches,
        "words": rows,
    }


def main() -> None:
    t1 = test_t1_multistep_b2136_vs_b2123()
    t2a = test_t2a_infinite_measure_and_intermittency()

    # T2b + T3b: Backward vs forward time arrow in vacuum Bianchi IX ODE
    u_test = 3.7182818
    ode_back = integrate_bkl(u_test, curv=1.0, direction=-1, max_epochs=10, max_steps=600)
    ode_fwd = integrate_bkl(u_test, curv=1.0, direction=+1, max_epochs=10, max_steps=600)

    # T3a & T3d: Exact ODE regimes including the decisive hostile test: 4D force fields + scalar!
    ode_rad = integrate_bkl(u_test, curv=1.0, rad=1.0, direction=-1, max_epochs=7)
    ode_dust = integrate_bkl(u_test, curv=1.0, dust=1.0, direction=-1, max_epochs=7)
    ode_flat_flux = integrate_bkl(u_test, curv=0.0, flux=1.0, direction=-1, max_epochs=6)
    ode_curv_scal = integrate_bkl(u_test, curv=1.0, scal=0.05, direction=-1, max_epochs=8)
    # HOSTILE TESTS: does adding 3 orthogonal 4D force fields restore bounces against a scalar?
    ode_curv_flux1_scal = integrate_bkl(u_test, curv=1.0, flux=1.0, scal=0.05, direction=-1, max_epochs=8)
    ode_curv_flux10_scal = integrate_bkl(u_test, curv=1.0, flux=10.0, scal=0.05, direction=-1, max_epochs=8)
    ode_flat_flux1_scal = integrate_bkl(u_test, curv=0.0, flux=1.0, scal=0.05, direction=-1, max_epochs=8)

    # T3b: Measure volume-decade growth along vacuum Bianchi IX bounces
    log10V_seq = [e["log10_V"] for e in ode_back["epochs"]]
    # Note: in BKL time, log10(V_n / V_0) grows exponentially with bounce count n!
    decade_drops = [round(log10V_seq[0] - v, 3) for v in log10V_seq]

    t3c = test_t3c_closing_lyapunov_and_parity()

    results = {
        "card": "M168",
        "target": "B2136",
        "seat": "agy-exp",
        "data_used_of_19": 0,
        "T1_multistep_b2136_vs_b2123": t1,
        "T2a_infinite_measure_and_intermittency": t2a,
        "T2b_time_arrow_ode": {
            "backward_into_singularity": ode_back,
            "forward_away_from_singularity": ode_fwd,
        },
        "T3a_4d_force_fields_plus_scalar_ode": {
            "curv_only_plus_scal005": ode_curv_scal,
            "curv_plus_flux1_plus_scal005": ode_curv_flux1_scal,
            "curv_plus_flux10_plus_scal005": ode_curv_flux10_scal,
            "flat_plus_flux1_plus_scal005": ode_flat_flux1_scal,
        },
        "T3b_volume_decade_drops_per_bounce": {
            "log10_V_by_epoch": [round(v, 3) for v in log10V_seq],
            "cumulative_decade_drop_from_epoch0": decade_drops,
        },
        "T3c_closing_lyapunov_and_parity": t3c,
        "T3d_fairness_controls_ode": {
            "curv_plus_radiation": ode_rad,
            "curv_plus_dust": ode_dust,
            "flat_plus_3flux_no_scalar": ode_flat_flux,
        },
    }

    # Guardrail 2 audit: zero booleans/NaNs/Infs
    def check_clean(obj, path="root"):
        if isinstance(obj, bool):
            raise AssertionError(f"Boolean literal at {path}")
        if isinstance(obj, float) and (math.isnan(obj) or math.isinf(obj)):
            raise AssertionError(f"NaN/Inf at {path}")
        if isinstance(obj, dict):
            for k, v in obj.items():
                check_clean(v, f"{path}.{k}")
        elif isinstance(obj, list):
            for i, v in enumerate(obj):
                check_clean(v, f"{path}[{i}]")

    check_clean(results)

    out_json = OUT_DIR / "m168_hostile_b2136_results.json"
    out_json.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")

    # Emit plate-data/1 JSON: (1) cumulative log10(V_0/V) decade drop per BKL bounce in vacuum Bianchi IX
    # vs. (2) B2136 cylinder error vs B2123 across alpha! Better: show cumulative volume decade drop per bounce
    # (exact Bianchi IX ODE) right beside the Planck-horizon benchmark (60 decades = age of universe to Planck time)!
    plate_obj = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "script": "relays/m168_hostile_b2136/m168_hostile_b2136.py",
        },
        "x": {
            "label": "BKL bounce index n along vacuum Bianchi IX ODE (u0 = 3.71828)"
        },
        "y": {
            "label": "Cumulative volume drop log10(V_0 / V_n) in orders of magnitude"
        },
        "series": [
            {
                "name": "Vacuum Bianchi IX ODE: cumulative log10(V_0 / V_n)",
                "points": [[i, decade_drops[i]] for i in range(len(decade_drops))],
            },
            {
                "name": "Macroscopic-to-Planck reference (180 volume decades ~ 60 time decades)",
                "points": [[i, 180.0] for i in range(len(decade_drops))],
            },
        ],
    }
    check_clean(plate_obj)
    out_plate = OUT_DIR / "plate_m168_bkl_volume_collapse.json"
    out_plate.write_text(json.dumps(plate_obj, indent=2) + "\n", encoding="utf-8")

    # Concise report printout
    print("=== CARD M168 HOSTILE AUDIT OF B2136 ===")
    print("T1. Multi-step cylinder diff vs B2123 (lengths 1..4):")
    for k, v in t1["alpha_scan"].items():
        print(f"   {k}: max_diff={v['max_abs_diff_vs_B2123']}, 2step_markov_viol={v['max_2step_markov_violation']:.3e}")
    print(f"T2a. Infinite measure box mass (R=10..1e6): {[round(b['exact_box_mass'], 2) for b in t2a['box_integrals_diverging_like_2lnR']]}")
    print(f"     Reversed-Euclid extreme-bin (<0.1 or >=0.9) share (5 seeds): {t2a['reversed_euclid_extreme_bin_fraction_5seeds']} (mean {t2a['mean_extreme_bin_fraction']})")
    print(
        f"T2b. Time arrow ODE (u0={u_test}): backward bounces={ode_back['n_bounces']} (rule_err={ode_back['max_bkl_rule_err']:.1e}), "
        f"forward bounces={ode_fwd['n_bounces']}, forward_recollapsed={ode_fwd['forward_recollapsed']}"
    )
    print(f"T3b. Cumulative log10(V_0/V_n) across vacuum bounces: {decade_drops}")
    print("T3a. 4D force fields + minimally coupled scalar (scal=0.05):")
    for name, res in results["T3a_4d_force_fields_plus_scalar_ode"].items():
        print(
            f"   {name:30s}: bounces={res['n_bounces']}, ended_all_pos={res['ended_all_exponents_positive']}, "
            f"max_rel_H={res['max_rel_hamiltonian_err']:.1e}"
        )
    print("T3d. Fairness controls (no scalar):")
    for name, res in results["T3d_fairness_controls_ode"].items():
        print(f"   {name:30s}: bounces={res['n_bounces']}, rule_err={res['max_bkl_rule_err']:.1e}")
    print(
        f"T3c. Closing/parity: {t3c['n_parity_mismatches']}/{t3c['n_words_checked']} parity mismatches (#adds vs #exchanges); "
        f"10-bounce Lyapunov amps: {[round(r['lyapunov_amp_10bounces'], 1) for r in t3c['words'][:5]]}"
    )
    print(f"Saved: {out_json} and {out_plate}")


if __name__ == "__main__":
    main()
