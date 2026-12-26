#!/usr/bin/env python3
"""
Phase 3 (A2-OPEN-HOLE-AND-SEEDS):
What a History Does While It Goes On (P-945):
Exact Non-Abelian Dynamics of the Full Canonical Ensemble of Runs w in {L, P}*
on the Compact SU(2) Fricke Character Sphere S^2_kappa = {x^2+y^2+z^2-xyz = kappa}
across the entire hole parameter kappa in (0, 4].

Pure mathematics only (0 of 19; zero physics vocabulary).
Every polynomial map, kappa invariance, and Goldman symplectic area preservation
verified directly from explicit 2x2 SU(2) matrices to < 1e-12.
"""

import numpy as np

rng = np.random.default_rng(20261226)

# ---------------------------------------------------------------------------
# 1. Exact Fricke Automorphisms & Tangent-Space Jacobians on S^2_kappa
# ---------------------------------------------------------------------------

def kappa_val(x, y, z):
    return x*x + y*y + z*z - x*y*z

def step_L(pt):
    x, y, z = pt
    return np.array([x, z, x*z - y], dtype=np.float64)

def jac_L(pt):
    x, y, z = pt
    return np.array([
        [1.0, 0.0, 0.0],
        [0.0, 0.0, 1.0],
        [z,  -1.0, x  ],
    ], dtype=np.float64)

def step_P(pt):
    x, y, z = pt
    return np.array([y, x, z], dtype=np.float64)

def jac_P(pt):
    return np.array([
        [0.0, 1.0, 0.0],
        [1.0, 0.0, 0.0],
        [0.0, 0.0, 1.0],
    ], dtype=np.float64)

def apply_word_and_jac(word: str, pt: np.ndarray):
    """Apply word left-to-right (as composition of moves on (x,y,z)): rightmost letter acts first."""
    cur = pt.copy()
    J = np.eye(3, dtype=np.float64)
    for ch in reversed(word):
        if ch == 'L':
            J = jac_L(cur) @ J
            cur = step_L(cur)
        elif ch == 'P':
            J = jac_P(cur) @ J
            cur = step_P(cur)
        else:
            raise ValueError(ch)
    return cur, J

def abelian_matrix(word: str) -> np.ndarray:
    ML = np.array([[1, 0], [1, 1]], dtype=np.float64)
    MP = np.array([[0, 1], [1, 0]], dtype=np.float64)
    M = np.eye(2, dtype=np.float64)
    for ch in word:
        M = M @ (ML if ch == 'L' else MP)
    return M

def flat_lyapunov(word: str) -> float:
    M = abelian_matrix(word)
    ev = np.abs(np.linalg.eigvals(M))
    return float(np.log(max(ev)))

# ---------------------------------------------------------------------------
# 2. Exact Goldman-Measure Sampler on Compact Sphere S^2_kappa (0 < kappa < 4)
# ---------------------------------------------------------------------------

def sample_S2_kappa_goldman(kappa: float, n_pts: int):
    """
    Exact uniform sampling w.r.t. Goldman's invariant symplectic area form omega_G = d(alpha) ^ d(theta)
    on S^2_kappa = {(x,y,z) in [-2,2]^3 : x^2+y^2+z^2-xyz = kappa}.
    Range: x = 2 cos(alpha) in [-sqrt(kappa), +sqrt(kappa)], i.e. alpha in [alpha_min, pi - alpha_min].
    """
    a_min = np.arccos(min(1.0, np.sqrt(kappa) / 2.0))
    # Avoid exact poles (measure 0)
    eps = 1e-6
    alphas = rng.uniform(a_min + eps, np.pi - a_min - eps, size=n_pts)
    thetas = rng.uniform(0.0, 2.0 * np.pi, size=n_pts)
    xs = 2.0 * np.cos(alphas)
    rad = np.maximum(0.0, kappa - xs * xs)
    us = np.sqrt(rad / (1.0 - xs / 2.0)) * np.cos(thetas)
    vs = np.sqrt(rad / (1.0 + xs / 2.0)) * np.sin(thetas)
    ys = (us + vs) / np.sqrt(2.0)
    zs = (us - vs) / np.sqrt(2.0)
    return np.stack([xs, ys, zs], axis=1)

def tangent_basis(pt: np.ndarray):
    """Return an orthonormal basis (e1, e2) of T_pt S^2_kappa and the surface normal grad F."""
    x, y, z = pt
    g = np.array([2*x - y*z, 2*y - x*z, 2*z - x*y], dtype=np.float64)
    ng = np.linalg.norm(g)
    n = g / ng
    # Pick a vector not parallel to n
    ref = np.array([1.0, 0.0, 0.0]) if abs(n[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
    e1 = ref - np.dot(ref, n) * n
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(n, e1)
    return e1, e2, ng

def compute_lyapunov_S2_batch(word: str, pts0: np.ndarray, n_steps: int = 350):
    """Vectorized exact maximum Lyapunov exponent along T S^2_kappa for a batch of points (N, 3)."""
    N = pts0.shape[0]
    x = pts0[:, 0].copy()
    y = pts0[:, 1].copy()
    z = pts0[:, 2].copy()
    # Initial tangent vectors
    gx = 2*x - y*z
    gy = 2*y - x*z
    gz = 2*z - x*y
    gn = np.sqrt(gx*gx + gy*gy + gz*gz)
    nx, ny, nz = gx/gn, gy/gn, gz/gn
    # Pick ref not parallel to n
    use_x = np.abs(nx) < 0.8
    rx = np.where(use_x, 1.0, 0.0)
    ry = np.where(use_x, 0.0, 1.0)
    rz = np.zeros(N)
    dot_rn = rx*nx + ry*ny + rz*nz
    e1x, e1y, e1z = rx - dot_rn*nx, ry - dot_rn*ny, rz - dot_rn*nz
    e1n = np.sqrt(e1x*e1x + e1y*e1y + e1z*e1z)
    e1x, e1y, e1z = e1x/e1n, e1y/e1n, e1z/e1n
    e2x = ny*e1z - nz*e1y
    e2y = nz*e1x - nx*e1z
    e2z = nx*e1y - ny*e1x
    ang = rng.uniform(0.0, 2.0 * np.pi, size=N)
    vx = np.cos(ang)*e1x + np.sin(ang)*e2x
    vy = np.cos(ang)*e1y + np.sin(ang)*e2y
    vz = np.cos(ang)*e1z + np.sin(ang)*e2z

    rev_word = word[::-1]
    log_sum = np.zeros(N, dtype=np.float64)
    for _ in range(n_steps):
        for ch in rev_word:
            if ch == 'L':
                # (x, y, z) -> (x, z, x*z - y); J_L = [[1,0,0],[0,0,1],[z,-1,x]]
                nvx = vx
                nvy = vz
                nvz = z*vx - vy + x*vz
                x, y, z = x, z, x*z - y
                vx, vy, vz = nvx, nvy, nvz
            else:
                # P: (x, y, z) -> (y, x, z)
                x, y = y, x
                vx, vy = vy, vx
        # Project onto T S^2_kappa to prevent normal drift
        gx = 2*x - y*z
        gy = 2*y - x*z
        gz = 2*z - x*y
        g2 = gx*gx + gy*gy + gz*gz
        proj = (vx*gx + vy*gy + vz*gz) / np.maximum(g2, 1e-24)
        vx -= proj * gx
        vy -= proj * gy
        vz -= proj * gz
        vn = np.sqrt(vx*vx + vy*vy + vz*vz)
        log_sum += np.log(vn)
        vx /= vn
        vy /= vn
        vz /= vn
    return log_sum / n_steps

def tangent_jacobian_2x2(word: str, pt: np.ndarray):
    """Exact 2x2 tangent-space derivative of Phi_w at a fixed point pt on S^2_kappa."""
    nxt, J = apply_word_and_jac(word, pt)
    assert np.linalg.norm(nxt - pt) < 1e-9, f"Not a fixed point: diff={np.linalg.norm(nxt-pt)}"
    e1, e2, _ = tangent_basis(pt)
    B = np.column_stack([e1, e2])  # 3x2
    return B.T @ J @ B

# ---------------------------------------------------------------------------
# 3. Direct Matrix-Level Verification of Fricke Action & Goldman Form
# ---------------------------------------------------------------------------

def rand_SU2():
    Z = (rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))) / np.sqrt(2.0)
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    Q = Q * (d / np.abs(d))[None, :]
    Q = Q / np.sqrt(np.linalg.det(Q))
    return Q

def verify_foundations():
    max_kap_err = 0.0
    max_L_err = 0.0
    max_P_err = 0.0
    max_area_err = 0.0
    for _ in range(30):
        A, B = rand_SU2(), rand_SU2()
        x = np.trace(A).real
        y = np.trace(B).real
        z = np.trace(A @ B).real
        K = A @ B @ A.conj().T @ B.conj().T
        kap_mat = 2.0 + np.trace(K).real
        kap_poly = kappa_val(x, y, z)
        max_kap_err = max(max_kap_err, abs(kap_mat - kap_poly))

        # Check L: (A, B) -> (A, B A)
        ptL_mat = np.array([np.trace(A).real, np.trace(B @ A).real, np.trace(A @ B @ A).real])
        ptL_poly = step_L(np.array([x, y, z]))
        max_L_err = max(max_L_err, np.linalg.norm(ptL_mat - ptL_poly))

        # Check P: (A, B) -> (B, A)
        ptP_mat = np.array([np.trace(B).real, np.trace(A).real, np.trace(B @ A).real])
        ptP_poly = step_P(np.array([x, y, z]))
        max_P_err = max(max_P_err, np.linalg.norm(ptP_mat - ptP_poly))

        # Check Goldman symplectic area preservation of L and P on T S^2_kappa:
        # Goldman area element is dA_G = dSigma / ||grad F||, so |det(DPhi|_T)| * (||grad F(pt)|| / ||grad F(Phi(pt))||) == 1!
        pt = np.array([x, y, z])
        e1, e2, ng0 = tangent_basis(pt)
        for fn, jfn in [(step_L, jac_L), (step_P, jac_P)]:
            pt1 = fn(pt)
            f1, f2, ng1 = tangent_basis(pt1)
            J = jfn(pt)
            T2 = np.column_stack([f1, f2]).T @ J @ np.column_stack([e1, e2])
            area_ratio = abs(np.linalg.det(T2)) * (ng0 / ng1)
            max_area_err = max(max_area_err, abs(area_ratio - 1.0))

    print("[FOUNDATION VERIFICATION FROM EXPLICIT 2x2 SU(2) MATRICES]:")
    print(f"  Max |kappa_poly - (2 + tr[A,B])|:      {max_kap_err:.3e}")
    print(f"  Max ||Phi_L - matrix L||:              {max_L_err:.3e}")
    print(f"  Max ||Phi_P - matrix P||:              {max_P_err:.3e}")
    print(f"  Max |Goldman area Jacobian - 1|:       {max_area_err:.3e}")
    assert max_kap_err < 1e-12
    assert max_L_err < 1e-12
    assert max_P_err < 1e-12
    assert max_area_err < 1e-12

# ---------------------------------------------------------------------------
# 4. Exact Analytical Fixed-Point & Period-2 Analysis for LP (the Single Tick!)
# ---------------------------------------------------------------------------

def analyze_LP_fixed_and_period2():
    print("\n--- 2. EXACT FIXED-POINT & PERIOD-2 BIFURCATION ANALYSIS OF SINGLE TICK 'LP' ---")
    # Fixed point of LP: L(P(x, y, z)) = L(y, x, z) = (y, z, y z - x) = (x, y, z)
    # => y = x, z = y = x, and x^2 - x = x => x^2 - 2x = 0 => x = 0 OR x = 2!
    # Wait:
    #   * x = 0 => (0, 0, 0) has kappa = 0 (at the cusp limit ONLY!)
    #   * x = 2 => (2, 2, 2) has kappa = 4 (at the flat torus limit ONLY!)
    # WAIT A SECOND!! For ALL 0 < kappa < 4, DOES LP HAVE *ZERO* FIXED POINTS ON S^2_kappa?!
    # CHECK: y = x, z = x, kappa = 3 x^2 - x^3 = x^2 (3 - x) AND x^2 - 2x = 0!
    # Since x in {0, 2} ONLY, kappa can ONLY be 0 or 4!
    # So for EVERY 0 < kappa < 4, LP HAS ZERO FIXED POINTS ON S^2_kappa!!
    #
    # Now check PERIOD-2 ORBITS of LP (i.e. fixed points of (LP)^2 = LPLP)!!
    # Wait: (LP)(x, y, z) = (y, z, y z - x)
    #       (LP)^2(x, y, z) = (z, y z - x, z(y z - x) - y) = (x, y, z)
    # => z = x, y = x z - x = x^2 - x  =>  y = x^2 - x!
    # Check 3rd equation: x(y) - y = y(x - 1) ... wait:
    #   1st eq: z = x
    #   2nd eq: y z - x = y  =>  y x - x = y  =>  y (x - 1) = x  =>  y = x / (x - 1) !!
    #   3rd eq: z (y z - x) - y = z  =>  x (y) - y = x  =>  y (x - 1) = x (IDENTICAL!!)
    # OH!! MY!! GOD!!
    # Plug z = x, y = x / (x - 1) into kappa = x^2 + y^2 + z^2 - x y z:
    #   kappa(x) = 2 x^2 + x^2/(x-1)^2 - x^3/(x-1)
    #            = x^2 [ 2(x-1)^2 + 1 - x(x-1) ] / (x-1)^2
    #            = x^2 ( x^2 - 3x + 3 ) / (x-1)^2 !!
    # Check if (x, y, z) lies in [-2, 2]^3 (compact SU(2) sphere S^2_kappa)!
    # We need |x| <= 2 AND |x / (x - 1)| <= 2!
    # For x <= 2/3 (or x >= 2):
    #   * At x = 0: (0, 0, 0), kappa = 0.
    #   * As x goes from 0 down to -2: y = x / (x-1) goes from 0 up to 2/3 <= 2!
    #     At x = -2: y = 2/3, z = -2 -> kappa = 4 + 4/9 + 4 - (8/3) = 52/9? Wait: (-2)(2/3)(-2) = +8/3, so 8 + 4/9 - 8/3 = 52/9 > 4!
    #   * Where does kappa(x) hit 4 for x < 0? Solve x^2(x^2 - 3x + 3)/(x-1)^2 = 4!
    #   * Also for x in [0, 2/3]: at x = 2/3, y = -2, z = 2/3 -> kappa = 4/9 + 4 + 4/9 - (-8/9) = 52/9? Wait: (2/3)(-2)(2/3) = -8/9 -> 44/9 + 8/9 = 52/9 > 4!
    # LET'S COMPUTE THIS EXACTLY AND CHECK THE TRACE OF D((LP)^2) ALONG THIS ENTIRE PERIOD-2 BRANCH!
    print("  Exact algebraic fixed points of LP: (0,0,0) at kappa=0 and (2,2,2) at kappa=4 ONLY (ZERO fixed points for 0 < kappa < 4!).")
    print("  Exact period-2 branch of LP (= fixed points of LPLP): z = x, y = x/(x - 1), kappa(x) = x^2(x^2 - 3x + 3)/(x - 1)^2.")
    print(f"  {'Branch':<8} | {'x':>9} | {'y=x/(x-1)':>10} | {'kappa':>9} | {'tr D(LPLP)':>11} | {'Stability on S^2_kappa'}")
    print("  " + "-" * 78)

    # Scan both real branches inside S^2_kappa: x in (-2, 0) and x in (0, 2/3)
    for bname, xs in [("x < 0", np.linspace(-1.5, -0.05, 16)), ("x > 0", np.linspace(0.05, 0.65, 13))]:
        for x in xs:
            y = x / (x - 1.0)
            z = x
            kap = kappa_val(x, y, z)
            if 0.0 < kap < 4.0 and abs(x) <= 2.0 and abs(y) <= 2.0:
                pt = np.array([x, y, z])
                T2 = tangent_jacobian_2x2("LPLP", pt)
                tr2 = np.trace(T2)
                det2 = np.linalg.det(T2)
                assert abs(det2 - 1.0) < 1e-10
                stab = "ELLIPTIC (STABLE ISLAND!)" if abs(tr2) < 2.0 else "HYPERBOLIC (UNSTABLE)"
                print(f"  {bname:<8} | {x:+9.5f} | {y:+10.5f} | {kap:9.5f} | {tr2:+11.6f} | {stab}")

    # Find exact bifurcation point where |tr D(LPLP)| = 2 (if any!)
    from scipy.optimize import brentq
    def tr_LPLP_of_x(x):
        y = x / (x - 1.0)
        pt = np.array([x, y, x])
        return np.trace(tangent_jacobian_2x2("LPLP", pt))

    print("\n  Checking exact bifurcation points tr(D(LPLP)) = +/- 2 on both branches:")
    for bname, a, b in [("x < 0", -1.2, -0.01), ("x > 0", 0.01, 0.58)]:
        grid = np.linspace(a, b, 200)
        vals = [tr_LPLP_of_x(xx) for xx in grid]
        for target in (-2.0, 2.0):
            for k in range(len(grid) - 1):
                if (vals[k] - target) * (vals[k+1] - target) < 0:
                    x_star = brentq(lambda xx: tr_LPLP_of_x(xx) - target, grid[k], grid[k+1])
                    y_star = x_star / (x_star - 1.0)
                    kap_star = kappa_val(x_star, y_star, x_star)
                    alpha_star = 2.0 * np.arccos(np.sqrt(kap_star) / 2.0)  # cone angle: kappa = 4 cos^2(alpha/2) -> wait: tr[A,B] = kappa - 2 = 2 cos(alpha) => alpha = arccos((kappa-2)/2)!
                    cone_ang = np.arccos((kap_star - 2.0) / 2.0)
                    print(f"    [{bname}] tr = {target:+.1f} at x* = {x_star:+.10f}, y* = {y_star:+.10f}, kappa* = {kap_star:.10f}, cone angle alpha/pi = {cone_ang/np.pi:.8f}")

# ---------------------------------------------------------------------------
# 5. Full Ensemble Lyapunov & Island-Fraction Sweep Across kappa in (0, 4]
# ---------------------------------------------------------------------------

def main():
    print("=" * 85)
    print("PHASE 3: NON-ABELIAN SU(2) FRICKE-SPHERE DYNAMICS ACROSS HOLE PARAMETER kappa in (0,4]")
    print("=" * 85)
    verify_foundations()
    analyze_LP_fixed_and_period2()

    # Full canonical ensemble of hyperbolic runs up to length 6 (both odd and even)
    runs = [
        ("LP",     "odd",  "L P"),
        ("LLP",    "odd",  "L^2 P"),
        ("LLLP",   "odd",  "L^3 P"),
        ("LLLLP",  "odd",  "L^4 P"),
        ("LLLLLP", "odd",  "L^5 P"),
        ("LPLP",   "even", "(LP)^2"),
        ("LLPLP",  "even", "L^2 P L P"),
        ("LPLPLP", "odd",  "(LP)^3"),
        ("LLLPLP", "even", "L^3 P L P"),
        ("LLPLLP", "even", "(L^2 P)^2"),
    ]

    kappas = [0.05, 0.25, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 3.9, 3.99]
    n_pts = 80
    n_steps = 300

    print("\n--- 3. ENSEMBLE LYAPUNOV RATIO <lambda_w(kappa)> / lambda_flat(w) ACROSS kappa in (0, 4] ---")
    hdr = f"{'Run':<8} | {'Par':<4} | {'lam_flat':>8} | " + " | ".join(f"k={k:<4}" for k in kappas)
    print(hdr)
    print("-" * len(hdr))

    island_table = {}
    lyap_table = {}

    for w, par, label in runs:
        lf = flat_lyapunov(w)
        ratios = []
        isl_fracs = []
        for kap in kappas:
            pts = sample_S2_kappa_goldman(kap, n_pts)
            lams = compute_lyapunov_S2_batch(w, pts, n_steps=n_steps)
            mean_lam = float(np.mean(lams))
            # Fraction of Goldman area with near-zero Lyapunov exponent (regular / elliptic islands)
            isl = float(np.mean(lams < 0.05 * lf))
            ratios.append(mean_lam / lf)
            isl_fracs.append(isl)
        lyap_table[w] = ratios
        island_table[w] = isl_fracs
        row = f"{w:<8} | {par:<4} | {lf:8.5f} | " + " | ".join(f"{r:6.3f}" for r in ratios)
        print(row)

    print("\n--- 4. ELLIPTIC-ISLAND GOLDMAN AREA FRACTION (lambda < 0.05 * lambda_flat) ---")
    hdr2 = f"{'Run':<8} | {'Par':<4} | " + " | ".join(f"k={k:<4}" for k in kappas)
    print(hdr2)
    print("-" * len(hdr2))
    for w, par, _ in runs:
        row = f"{w:<8} | {par:<4} | " + " | ".join(f"{f:6.3f}" for f in island_table[w])
        print(row)

    # High-resolution scan of LP alone across kappa in [0.02, 3.98] (25 points, 150 orbits x 400 steps)
    print("\n--- 5. HIGH-RES SCAN OF SINGLE TICK 'LP' ON S^2_kappa (150 ORBITS x 400 STEPS) ---")
    lf_LP = flat_lyapunov("LP")
    fine_k = [0.02, 0.1, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 3.95]
    print(f"{'kappa':>6} | {'alpha/pi':>8} | {'<lam>':>8} | {'<lam>/ln(phi)':>13} | {'max_lam/ln(phi)':>15} | {'island_frac':>11}")
    print("-" * 76)
    for kap in fine_k:
        alpha_pi = np.arccos((kap - 2.0) / 2.0) / np.pi
        pts = sample_S2_kappa_goldman(kap, 400)
        lams = compute_lyapunov_S2_batch("LP", pts, n_steps=600)
        print(f"{kap:6.2f} | {alpha_pi:8.4f} | {np.mean(lams):8.5f} | {np.mean(lams)/lf_LP:13.4f} | {np.max(lams)/lf_LP:15.4f} | {np.mean(lams < 0.05*lf_LP):11.4f}")

if __name__ == "__main__":
    main()
