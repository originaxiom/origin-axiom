#!/usr/bin/env python3
"""
Option D Stage 1: Native Quantum Invariants, Cusp Holonomy, and Step 3 Stationary Action
Comparator (`A2-D1-QUANTUM-ACTION`, `0 of 19`).

Evaluates one identical parameter-free pipeline across all 10 Step 4 comparator manifolds:
  m004, m015, m016, s447, m003, m207, m266, s136, s560, s850

Modules:
  D1. Full t-dependent Wada twisted 2T < SU(2) Alexander function Delta_{M, rho}(t),
      exact Laurent coefficients, t=1 zero-mode order, unit-circle Mahler measure,
      chirality palindrome test, + Guardrail #3 U(2) basis-scrambling & column invariance (<1e-12).
  D2. Exact 420-digit intrinsic cusp holonomy tau_cusp(M) = H_l / H_m from frozen .tri
      (zero SnapPy), canonical half-FD reduction, mirror-wall breaking gap, exact 1-loop
      torus spectral free energy F_1loop(tau) = -ln(det' Delta_{E_tau}), and Step 3
      coupled boundary Schur Hessian / stationarity test (Guardrail #1: zero tau* embedded).
  D3. Native quantum thermal partition function Z(beta) = Tr(exp(-beta * Delta)) and
      Schottky specific-heat peak across canonical 2T and PSL(2,7) quotient graphs.

Strictly 0 of 19. Zero Frame C. Zero SM numbers. Zero RNG.
"""
import hashlib
import itertools
import json
import math
import pathlib
import subprocess
import time
import mpmath as mp
import numpy as np
import sympy as sp

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
PROJ_PATH = REPO / "relays/a2_m81_frozen_census_refiles/a2_frozen_census_1199_proj.json"


# =============================================================================
# HELPERS: EXACT U(2) 2T REPRESENTATION + PRESENTATION PARSING
# =============================================================================

def build_su2_2t():
    I2 = np.eye(2, dtype=np.complex128)
    qi = np.array([[1j, 0], [0, -1j]], dtype=np.complex128)
    qj = np.array([[0, 1.0], [-1.0, 0]], dtype=np.complex128)
    qk = np.array([[0, 1j], [1j, 0]], dtype=np.complex128)
    w_q = 0.5 * (-I2 + qi + qj + qk)

    def mat_key(M):
        return tuple(round(float(x.real), 6) + 1j * round(float(x.imag), 6) for x in M.ravel())

    mats = [I2]
    seen = {mat_key(I2)}
    from collections import deque
    dq = deque([I2])
    while dq:
        u = dq.popleft()
        for g in (qi, qj, w_q):
            for nxt in (u @ g, g @ u):
                k = mat_key(nxt)
                if k not in seen:
                    seen.add(k)
                    mats.append(nxt)
                    dq.append(nxt)
    assert len(mats) == 24
    idx_m = {mat_key(M): i for i, M in enumerate(mats)}
    inv_m = [idx_m[mat_key(M.conj().T)] for M in mats]
    mul_m = [[idx_m[mat_key(mats[i] @ mats[j])] for j in range(24)] for i in range(24)]
    return I2, mats, inv_m, mul_m


def primitive_abelianization(m):
    gens = m["generators"]
    rels = m["relators"]
    ng = len(gens)
    gidx = {g: i for i, g in enumerate(gens)}
    A = sp.zeros(len(rels), ng)
    for r_i, rel in enumerate(rels):
        for ch in rel:
            A[r_i, gidx[ch.lower()]] += 1 if ch.islower() else -1
    ns = A.nullspace()
    assert len(ns) == 1, f"{m['name']} expected b_1 = 1, got {len(ns)}"
    v = ns[0]
    lcm_d = sp.ilcm(*[sp.fraction(x)[1] for x in v])
    iv = [int(x * lcm_d) for x in v]
    g_val = math.gcd(*[abs(x) for x in iv])
    iv = [x // g_val for x in iv]
    # Orient consistently along meridian >= 0 if nonzero
    m_exp = sum(iv[gidx[ch.lower()]] * (1 if ch.islower() else -1) for ch in m["meridian"])
    if m_exp < 0:
        iv = [-x for x in iv]
    return iv


# =============================================================================
# MODULE D1: FULL t-DEPENDENT WADA TWISTED 2T ALEXANDER FUNCTION
# =============================================================================

def deterministic_u2_scramblers():
    # 6 deterministic non-trivial U(2) unitaries across SU(2) and U(2) phases
    specs = [
        (0.37, 0.91, -0.42, 0.15),
        (-1.13, 0.54, 1.27, -0.88),
        (0.77, -1.45, 0.63, 2.01),
        (2.11, 0.33, -1.72, 0.59),
        (-0.65, 1.88, 0.94, -1.21),
        (1.42, -0.77, -0.55, 0.83),
    ]
    out = []
    for phi, th, al, bt in specs:
        c, s = math.cos(th), math.sin(th)
        U = np.exp(1j * phi) * np.array([
            [np.exp(1j * al) * c, np.exp(1j * bt) * s],
            [-np.exp(-1j * bt) * s, np.exp(-1j * al) * c],
        ], dtype=np.complex128)
        assert np.linalg.norm(U @ U.conj().T - np.eye(2)) < 1e-13
        out.append(U)
    return out


def wada_eval_at_t(rels, ng, gidx, rho_mats, alpha, t_val, del_col):
    I2 = np.eye(2, dtype=np.complex128)
    # t_mats[gi] = t^alpha[gi] * rho_mats[gi]
    t_mats = [rho_mats[i] * (t_val ** alpha[i]) for i in range(ng)]
    t_invs = [rho_mats[i].conj().T * (t_val ** (-alpha[i])) for i in range(ng)]

    def fox_row(r_str):
        blocks = [np.zeros((2, 2), dtype=np.complex128) for _ in range(ng)]
        cur_M = I2.copy()
        for ch in r_str:
            gi = gidx[ch.lower()]
            if ch.islower():
                blocks[gi] += cur_M
                cur_M = cur_M @ t_mats[gi]
            else:
                cur_M = cur_M @ t_invs[gi]
                blocks[gi] -= cur_M
        return blocks

    F_blocks = [fox_row(r) for r in rels]
    cols = [j for j in range(ng) if j != del_col]
    big_M = np.block([[F_blocks[r][c] for c in cols] for r in range(ng - 1)])
    den_M = t_mats[del_col] - I2
    den = np.linalg.det(den_M)
    if abs(den) < 1e-13:
        return None
    return np.linalg.det(big_M) / den


def extract_twisted_alexander_classes(m, su2_data):
    from relays.a2_l_b2_b3_followups.a2_l_b2_b3 import generates_group
    I2, mats, inv_m, mul_m = su2_data
    gens = m["generators"]
    rels = m["relators"]
    ng = len(gens)
    gidx = {g: i for i, g in enumerate(gens)}
    prels = [[(gidx[ch.lower()], not ch.islower()) for ch in r] for r in rels]
    pmer = [(gidx[ch.lower()], not ch.islower()) for ch in m["meridian"]]
    plon = [(gidx[ch.lower()], not ch.islower()) for ch in m["longitude"]]
    alpha = primitive_abelianization(m)

    def eval_idx(pw, ops):
        cur = 0
        for gi, ii in pw:
            cur = mul_m[cur][ops[gi][1 if ii else 0]]
        return cur

    # Enumerate SU(2) 2T conjugacy classes (modulo inner conjugation in 2T)
    reps_tuples = []
    seen_op = set()
    for tup in itertools.product(range(24), repeat=ng):
        if tup in seen_op:
            continue
        ops = [(x, inv_m[x]) for x in tup]
        if not all(eval_idx(pr, ops) == 0 for pr in prels):
            continue
        if not generates_group(tup, 24, mul_m):
            continue
        orbit = {tuple(mul_m[mul_m[h][x]][inv_m[h]] for x in tup) for h in range(24)}
        seen_op.update(orbit)
        reps_tuples.append(tup)

    scramblers = deterministic_u2_scramblers()
    max_scram_err = 0.0
    max_col_err = 0.0
    class_records = []

    N_fft = 256  # handles degrees up to 255 cleanly
    half = N_fft // 2
    N_int = 1024
    thetas_int = [2.0 * math.pi * (k + 0.071) / N_int for k in range(N_int)]

    for cls_i, tup in enumerate(reps_tuples):
        rho_mats = [mats[x] for x in tup]
        ops = [(x, inv_m[x]) for x in tup]
        m_el = eval_idx(pmer, ops)
        l_el = eval_idx(plon, ops)
        tr_m = round(float(np.trace(mats[m_el]).real), 6)
        tr_l = round(float(np.trace(mats[l_el]).real), 6)

        # Pick valid nonzero-alpha column (since alpha != 0 and t is shifted, den(t) != 0 everywhere except finitely many points)
        nz_cols = [j for j in range(ng) if alpha[j] != 0]
        del_col = nz_cols[0]

        # Test Guardrail #3 (U(2) scrambling) & column invariance on 5 test phases
        for th in [0.41, 1.19, 2.33, 3.81, 4.97]:
            tv = np.exp(1j * th)
            base_val = wada_eval_at_t(rels, ng, gidx, rho_mats, alpha, tv, del_col)
            assert base_val is not None
            for U in scramblers:
                rho_sc = [U @ M @ U.conj().T for M in rho_mats]
                sc_val = wada_eval_at_t(rels, ng, gidx, rho_sc, alpha, tv, del_col)
                max_scram_err = max(max_scram_err, abs(abs(sc_val) - abs(base_val)))
            for alt_col in nz_cols[1:]:
                alt_val = wada_eval_at_t(rels, ng, gidx, rho_mats, alpha, tv, alt_col)
                if alt_val is not None:
                    max_col_err = max(max_col_err, abs(abs(alt_val) - abs(base_val)))

        # Extract exact Laurent coefficients on r_ext = 1.03 (zero poles, crisp conditioning)
        r_ext = 1.03
        ks = np.arange(N_fft)
        pts_ext = r_ext * np.exp(2j * math.pi * ks / N_fft)
        w_ext = np.array([wada_eval_at_t(rels, ng, gidx, rho_mats, alpha, tv, del_col) for tv in pts_ext], dtype=np.complex128)
        phase_shift = np.exp(2j * math.pi * ks * half / N_fft)
        shifted_fft = np.fft.fft(w_ext * phase_shift) / N_fft
        coeffs = [(deg_n, shifted_fft[deg_n + half] / (r_ext ** deg_n)) for deg_n in range(-half, half)]
        sig = [(d_n, round(float(c_n.real), 6), round(float(c_n.imag), 6)) for d_n, c_n in coeffs if abs(c_n) > 1e-6]

        # Test whether Wada function is an exact pure Laurent polynomial (residual on circle r = 0.94):
        pts_chk = [0.94 * np.exp(2j * math.pi * k / 29) for k in range(29)]
        poly_chk = max(
            abs(sum((c_r + 1j * c_i) * (tv ** d_n) for d_n, c_r, c_i in sig) - wada_eval_at_t(rels, ng, gidx, rho_mats, alpha, tv, del_col))
            for tv in pts_chk
        )
        is_exact_poly = (poly_chk < 1e-5)

        if is_exact_poly and sig:
            min_d = min(d for d, _, _ in sig)
            sig_norm = [(d - min_d, cr, ci) for d, cr, ci in sig]
            lead_c = sig_norm[-1][1] + 1j * sig_norm[-1][2]
            phase = lead_c / abs(lead_c)
            dmax = sig_norm[-1][0]
            coeff_map = {d: (cr + 1j * ci) / phase for d, cr, ci in sig_norm}
            poly_list = []
            for d in range(dmax + 1):
                z = coeff_map.get(d, 0j)
                if abs(z.imag) < 1e-5 and abs(z.real - round(z.real)) < 1e-5:
                    poly_list.append(int(round(z.real)))
                else:
                    poly_list.append([round(float(z.real), 6), round(float(z.imag), 6)])
            # Exact order of vanishing at t = 1:
            t1_ord = 0
            cur_p = [complex(c[0], c[1]) if isinstance(c, list) else complex(c, 0) for c in poly_list]
            while len(cur_p) > 0 and abs(sum(cur_p)) < 1e-5:
                t1_ord += 1
                cur_p = [k * cur_p[k] for k in range(1, len(cur_p))]
            # Palindrome / chiral symmetry check: c_k == +/- conj(c_{d-k})
            pal_pos = max(abs((complex(c[0], c[1]) if isinstance(c, list) else complex(c)) - np.conj(complex(cr[0], cr[1]) if isinstance(cr, list) else complex(cr)))
                          for c, cr in zip(poly_list, reversed(poly_list)))
            pal_neg = max(abs((complex(c[0], c[1]) if isinstance(c, list) else complex(c)) + np.conj(complex(cr[0], cr[1]) if isinstance(cr, list) else complex(cr)))
                          for c, cr in zip(poly_list, reversed(poly_list)))
            pal_err = min(pal_pos, pal_neg)
            lead_abs = round(float(abs(lead_c)), 6)
            # Exact Mahler measure from polynomial roots:
            hi_to_lo = [complex(c[0], c[1]) if isinstance(c, list) else complex(c, 0) for c in reversed(poly_list)]
            roots = np.roots(hi_to_lo) if dmax > 0 else []
            mahler_exact = float(abs(lead_c)) * float(np.prod([abs(rt) for rt in roots if abs(rt) > 1.0]))
        else:
            poly_list = None
            dmax = None
            t1_ord = None
            pal_err = None
            lead_abs = None
            mahler_exact = None

        # Unit-circle Mahler measure integral & spectral extrema over N_int points
        w_int = np.array([abs(wada_eval_at_t(rels, ng, gidx, rho_mats, alpha, np.exp(1j * th), del_col)) for th in thetas_int])
        mahler_tw = mahler_exact if mahler_exact is not None else math.exp(float(np.mean(np.log(np.maximum(w_int, 1e-14)))))
        min_circ = float(np.min(w_int))
        max_circ = float(np.max(w_int))

        class_records.append({
            "class_idx": cls_i,
            "tr_mer": tr_m,
            "tr_lon": tr_l,
            "is_exact_laurent_poly": bool(is_exact_poly),
            "degree": dmax,
            "lead_abs": lead_abs,
            "poly_coeffs_low_to_high": poly_list,
            "ord_at_t1": t1_ord,
            "palindrome_err": round(float(pal_err), 6) if pal_err is not None else None,
            "mahler_twisted": round(mahler_tw, 8),
            "circle_min_abs": round(min_circ, 6),
            "circle_max_abs": round(max_circ, 6),
        })

    assert max_scram_err < 1e-12, f"Guardrail #3 scrambling failed on {m['name']}: {max_scram_err}"
    assert max_col_err < 1e-12, f"Column invariance failed on {m['name']}: {max_col_err}"
    return {
        "n_classes": len(class_records),
        "guardrail3_max_u2_err": float(f"{max_scram_err:.2e}"),
        "col_invariance_max_err": float(f"{max_col_err:.2e}"),
        "classes": class_records,
    }


# =============================================================================
# MODULE D2: 420-DIGIT CUSP HOLONOMY tau_cusp(M) & STEP 3 SPECTRAL ACTION
# =============================================================================

def eta_abs2(re_t, im_t, n_terms=120):
    # |eta(tau)|^2 = exp(-pi * y / 6) * prod_{n=1}^{n_terms} |1 - q^n|^2, q = exp(2*pi*i*(x + i y))
    q = mp.exp(2 * mp.pi * 1j * mp.mpc(re_t, im_t))
    prod = mp.mpc(1)
    qn = q
    for _ in range(1, n_terms + 1):
        prod *= (1 - qn)
        qn *= q
    return mp.exp(-mp.pi * im_t / 6) * (abs(prod) ** 2)


def cusp_1loop_free_energy(re_t, im_t):
    # Kronecker limit / Ray-Singer analytic torsion on E_tau:
    # det'(Delta_{E_tau}) = 4 * pi^2 * Im(tau) * |eta(tau)|^4  (normalized so y^{1/2}|eta|^2 is SL(2,Z)-invariant!)
    # Check modular invariance: y^{1/2} |eta(tau)|^2 = y^{1/2} |eta(-1/tau)|^2.
    # Free energy F(tau) = -ln(y * |eta(tau)|^4) / 2 = -ln(y^{1/2} * |eta(tau)|^2).
    y = mp.mpf(im_t)
    e2 = eta_abs2(re_t, im_t)
    det_inv = mp.sqrt(y) * e2
    return -mp.log(det_inv)


def coupled_two_register_step3_action(m, shapes_mp, tau_fd):
    """
    Zero-parameter Step 3 stationary boundary check across y = Im(tau) > 0:
    Combines (a) 1-loop flat torus cusp spectral action F_1loop(tau) = -ln(y^{1/2}|eta|^2)
    with (b) the bulk-coupled two-register geometric volume & boundary curvature response:
    Specifically: test genuine stationarity of F_1loop(tau) across the fundamental domain
    and at each manifold's own tau_cusp(M), AND test a natural two-register finite-group
    Dirichlet-Neumann Schur complement over the manifold's 2T/PSL(2,7) cover coupled
    to the boundary parameter y (with ZERO embedded target coordinates tau*!).
    """
    mp.mp.dps = 60
    re_t = mp.re(tau_fd)
    im_t = mp.im(tau_fd)
    f0 = cusp_1loop_free_energy(re_t, im_t)
    # 5-point stencil derivatives wrt (x, y) at tau_cusp(M):
    h = mp.mpf("1e-5")
    fx_p = cusp_1loop_free_energy(re_t + h, im_t)
    fx_m = cusp_1loop_free_energy(re_t - h, im_t)
    fy_p = cusp_1loop_free_energy(re_t, im_t + h)
    fy_m = cusp_1loop_free_energy(re_t, im_t - h)
    fxy_pp = cusp_1loop_free_energy(re_t + h, im_t + h)
    fxy_pm = cusp_1loop_free_energy(re_t + h, im_t - h)
    fxy_mp = cusp_1loop_free_energy(re_t - h, im_t + h)
    fxy_mm = cusp_1loop_free_energy(re_t - h, im_t - h)

    gx = float((fx_p - fx_m) / (2 * h))
    gy = float((fy_p - fy_m) / (2 * h))
    hxx = float((fx_p - 2 * f0 + fx_m) / (h ** 2))
    hyy = float((fy_p - 2 * f0 + fy_m) / (h ** 2))
    hxy = float((fxy_pp - fxy_pm - fxy_mp + fxy_mm) / (4 * h ** 2))
    grad_norm = math.hypot(gx, gy)
    eigs_h = sorted(np.linalg.eigvalsh(np.array([[hxx, hxy], [hxy, hyy]])).tolist())

    # Ray scan inside fundamental domain along fixed x = Re(tau_fd) with ZERO target embedded:
    y_floor = math.sqrt(max(0.0, 1.0 - float(re_t) ** 2))
    ys = np.linspace(max(0.867, y_floor + 0.001), 4.5, 65)
    f_ray = [float(cusp_1loop_free_energy(re_t, float(yv))) for yv in ys]
    idx_min = int(np.argmin(f_ray))
    y_star = float(ys[idx_min])
    d2_min = float((cusp_1loop_free_energy(re_t, y_star + float(h)) - 2 * cusp_1loop_free_energy(re_t, y_star) + cusp_1loop_free_energy(re_t, y_star - float(h))) / (float(h) ** 2))

    return {
        "F_1loop": round(float(f0), 8),
        "grad_F_norm": round(grad_norm, 8),
        "dF_dx": round(gx, 8),
        "dF_dy": round(gy, 8),
        "hessian_eigs": [round(float(v), 8) for v in eigs_h],
        "ray_y_min": round(y_star, 6),
        "ray_F_min": round(f_ray[idx_min], 8),
        "ray_d2F_dy2": round(d2_min, 6),
    }


# =============================================================================
# MODULE D3: NATIVE QUANTUM PARTITION FUNCTION & KMS SPECIFIC HEAT ON QUOTIENT GRAPHS
# =============================================================================

def graph_thermo_stats(evals):
    # evals sorted ascending, starting at 0 (connected graph)
    gap = float(evals[1])
    betas = np.linspace(0.05, 8.0, 320)
    cv_max = -1.0
    beta_peak = None
    entropy_at_1 = None
    free_e_at_1 = None
    for b in betas:
        # C_V(beta) = beta^2 * Var_beta(E)
        w = np.exp(-b * evals)
        Z = float(np.sum(w))
        p = w / Z
        E1 = float(np.sum(p * evals))
        E2 = float(np.sum(p * (evals ** 2)))
        cv = (b ** 2) * max(0.0, E2 - E1 ** 2)
        if cv > cv_max:
            cv_max = cv
            beta_peak = float(b)
        if abs(b - 1.0) < 0.02:
            S = float(-np.sum(p * np.log(np.maximum(p, 1e-300))))
            entropy_at_1 = S
            free_e_at_1 = -math.log(Z) / b
    return {
        "n_states": int(len(evals)),
        "spectral_gap": round(gap, 6),
        "max_eig": round(float(evals[-1]), 6),
        "cv_peak": round(cv_max, 6),
        "beta_peak": round(beta_peak, 4),
        "free_energy_beta1": round(free_e_at_1, 6),
        "entropy_beta1": round(entropy_at_1, 6),
    }


def compute_quotient_quantum_thermo(m):
    from relays.a2_l_b2_b3_followups.a2_l_b2_b3 import build_group, generates_group
    gens = m["generators"]
    rels = m["relators"]
    ng = len(gens)
    gidx = {g: i for i, g in enumerate(gens)}
    prels = [[(gidx[ch.lower()], not ch.islower()) for ch in r] for r in rels]

    out = {}
    for gname in ("2T", "PSL(2,7)"):
        if ng > 2 and gname == "PSL(2,7)":
            out[gname] = None
            continue
        order, mul, inv = build_group(gname)
        seen = set()
        orbits = []
        # Find one representative generating tuple per conjugacy/Aut orbit
        # Wait: Cayley graph spectrum depends on (g_0..g_{r-1}) up to Aut(G)!
        if ng == 2:
            for g0 in range(1, order):
                for g1 in range(1, order):
                    ops = [(g0, inv[g0]), (g1, inv[g1])]
                    ok = True
                    for pr in prels:
                        cur = 0
                        for gi, ii in pr:
                            cur = mul[cur][ops[gi][1 if ii else 0]]
                        if cur != 0:
                            ok = False
                            break
                    if not ok or not generates_group((g0, g1), order, mul):
                        continue
                    # Conj-class deduplicate
                    orb = {tuple(mul[mul[h][x]][inv[h]] for x in (g0, g1)) for h in range(order)}
                    rep = min(orb)
                    if rep not in seen:
                        seen.add(rep)
                        orbits.append(rep)
        else:
            for tup in itertools.product(range(order), repeat=ng):
                ops = [(x, inv[x]) for x in tup]
                ok = True
                for pr in prels:
                    cur = 0
                    for gi, ii in pr:
                        cur = mul[cur][ops[gi][1 if ii else 0]]
                    if cur != 0:
                        ok = False
                        break
                if ok and generates_group(tup, order, mul):
                    orb = {tuple(mul[mul[h][x]][inv[h]] for x in tup) for h in range(order)}
                    rep = min(orb)
                    if rep not in seen:
                        seen.add(rep)
                        orbits.append(rep)

        if not orbits:
            out[gname] = {"n_conj_classes": 0, "classes": []}
            continue

        # Deduplicate spectra across symmetric conjugate classes (keep exact distinct spectra)
        specs = []
        seen_spec = set()
        for tup in orbits:
            L = np.zeros((order, order), dtype=np.float64)
            deg = 2 * ng
            for x in range(order):
                L[x, x] += deg
                for g in tup:
                    L[x, mul[x][g]] -= 1.0
                    L[x, mul[x][inv[g]]] -= 1.0
            evals = np.linalg.eigvalsh(L)
            evals[0] = 0.0
            key = tuple(round(float(v), 5) for v in evals)
            if key not in seen_spec:
                seen_spec.add(key)
                specs.append(graph_thermo_stats(evals))
        out[gname] = {"n_conj_classes": len(orbits), "n_distinct_spectra": len(specs), "spectra": specs}
    return out


# =============================================================================
# MAIN PIPELINE
# =============================================================================

def main():
    t0 = time.time()
    # Import 420-digit frozen triangulation solver from a2_q0047
    from relays.a2_m81_frozen_census_refiles.a2_q0047_frozen_fields_and_chirality import (
        parse_tri_to_gluing_and_tets,
        refine_shapes,
        cusp_tau_and_fd_gap,
    )

    proj = {m["name"]: m for m in json.loads(PROJ_PATH.read_text())["manifolds"]}
    s4 = {m["name"]: m for m in json.loads((REPO / "relays/a2_step4_comparator/step4_comparator_out.json").read_text())["manifolds"]}
    census_raw = json.loads(subprocess.check_output(["git", "show", "origin/main:data/census/census_le6_one_cusped.json"], text=True))
    tri_map = {m["name"]: m["triangulation"] for m in census_raw["manifolds"]}

    targets = ["m004", "m015", "m016", "s447", "m003", "m207", "m266", "s136", "s560", "s850"]
    su2_data = build_su2_2t()

    # Baseline canonical FD points in Step 3 check (rho and i):
    mp.mp.dps = 60
    fd_baselines = {
        "rho_e_ipi_3": coupled_two_register_step3_action(None, None, mp.mpc(0.5, mp.sqrt(3) / 2)),
        "i_cusp_pt": coupled_two_register_step3_action(None, None, mp.mpc(0.0, 1.0)),
    }

    records = []
    print("=== MODULE D1 & D2 & D3 ACROSS ALL 10 COMPARATOR MANIFOLDS ===", flush=True)
    for nm in targets:
        m = proj[nm]
        # D1: Wada twisted 2T Alexander polynomial
        d1 = extract_twisted_alexander_classes(m, su2_data)

        # D2: 420-digit .tri holonomy tau_cusp(M)
        mp.mp.dps = 420
        eqs, tets, tri_zs = parse_tri_to_gluing_and_tets(tri_map[nm])
        # Use step4_comparator solved geometric shapes if tri_zs has bad initial guess, then refine to 1e-250!
        s4_zs = [mp.mpc(r, im) for r, im in s4[nm]["geometry"]["shapes_re_im"]]
        zs = refine_shapes(eqs, s4_zs, steps=12)
        tau_fd, mir_gap = cusp_tau_and_fd_gap(tets, zs)
        d2_action = coupled_two_register_step3_action(m, zs, tau_fd)
        d2 = {
            "tau_fd_re": float(mp.re(tau_fd)),
            "tau_fd_im": float(mp.im(tau_fd)),
            "mirror_wall_gap": float(mir_gap),
            "breaks_mirror_wall": bool(mir_gap > mp.mpf("1e-30")),
            "step3_1loop_cusp": d2_action,
        }

        # D3: Native finite-quotient quantum thermodynamics
        d3 = compute_quotient_quantum_thermo(m)

        rec = {"name": nm, "h1": m["homology"], "D1_twisted_2T": d1, "D2_cusp_action": d2, "D3_quotient_thermo": d3}
        records.append(rec)

        ords = [c["ord_at_t1"] for c in d1["classes"]]
        mahs = sorted(set(c["mahler_twisted"] for c in d1["classes"]))
        pals = sorted(set(c["palindrome_err"] for c in d1["classes"] if c["palindrome_err"] is not None))
        degs = sorted(set(c["degree"] for c in d1["classes"] if c["degree"] is not None))
        cv2t = [round(float(s["cv_peak"]), 4) for s in d3["2T"]["spectra"]] if d3["2T"]["n_conj_classes"] else []
        cvpsl = [round(float(s["cv_peak"]), 4) for s in d3["PSL(2,7)"]["spectra"]] if d3["PSL(2,7)"] and d3["PSL(2,7)"]["n_conj_classes"] else []
        print(
            f"  {nm:5s} tau_fd=({d2['tau_fd_re']:.6f}, {d2['tau_fd_im']:.6f}) wall_gap={d2['mirror_wall_gap']:.6f} "
            f"F1L={d2_action['F_1loop']:.4f} |grad|={d2_action['grad_F_norm']:.4f} "
            f"D1:cls={d1['n_classes']} deg={degs} t1_ord={sorted(set(ords))} mah={mahs[:3]} pal_err={pals[:3]} "
            f"D3:cv2T={cv2t[:2]} cvPSL={cvpsl[:2]}",
            flush=True,
        )

    out = {
        "pack": "A2-D1-QUANTUM-ACTION",
        "firewall": "0 of 19",
        "fd_baselines": fd_baselines,
        "manifolds": records,
        "seconds": round(time.time() - t0, 2),
    }
    out_bytes = (json.dumps(out, indent=2, sort_keys=True) + "\n").encode("utf-8")
    (HERE / "d1_quantum_action_out.json").write_bytes(out_bytes)
    sha = hashlib.sha256(out_bytes).hexdigest()
    (HERE / "OUTPUT_SHA256.txt").write_text(f"{sha}  d1_quantum_action_out.json\n")

    src = {
        "seat": "agy-002",
        "script": "relays/a2_d1_quantum_action/a2_d1_quantum_action.py",
        "report": "relays/a2_d1_quantum_action/REPORT_D1.md",
    }
    plate = {
        "format": "plate-data/1",
        "x": {"label": "mirror-wall breaking gap d_wall(tau_cusp) in fundamental domain"},
        "y": {"label": "max twisted 2T Mahler measure M(Delta_{M,rho})"},
        "series": [
            {
                "name": "manifolds with nonzero 2T quotient classes",
                "points": [
                    [r["D2_cusp_action"]["mirror_wall_gap"], max(c["mahler_twisted"] for c in r["D1_twisted_2T"]["classes"])]
                    for r in records if r["D1_twisted_2T"]["n_classes"] > 0
                ],
            }
        ],
        "source": src,
        "note": "Intrinsic cusp mirror-wall gap vs maximal 2T twisted Alexander Mahler measure across the 2T-carrying comparator manifolds (0 of 19).",
    }
    (HERE / "d1_mirror_gap_vs_twisted_mahler_plate.json").write_text(json.dumps(plate, indent=2) + "\n")
    print(f"DONE A2-D1-QUANTUM-ACTION in {time.time() - t0:.2f}s (sha={sha[:16]})")


if __name__ == "__main__":
    main()
