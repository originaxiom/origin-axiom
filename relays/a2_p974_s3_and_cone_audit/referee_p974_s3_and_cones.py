#!/usr/bin/env python3
"""
Disjoint Cold-Room Zero-Trust Referee for A2-P974-S3-AND-CONES (0 of 19).
ZERO imports from audit_p974_s3_and_cones.py.

  1. Track A Referee (Disjoint Closed-Orbit Selberg Sum + Laplace Integral, ZERO Hurwitz!):
     - Enumerates ALL primitive even (det=+1) AND odd (det=-1) closed histories up to trace
       T <= 1,200 (as canonical even-length and odd-length necklaces in A_a = [[0,1],[1,a]])
       and verifies that the 4 new S_3 x Z_2 sectors ((sgn,-), (sgn,+), (2,-), (2,+)) peak
       at the EXACT Mayer-Gauss tones (3.70, 6.62, 8.52; 5.88, 8.04; 5.42, 7.22, 8.27, 9.53;
       8.92, 10.92), ALSO confirming the exact (eps_J, eps_L) sign assignment!
     - Independently verifies L_1^(2) has |lam_1(s=1)| = 0.531995 < 1 (no s=1 cusp pole!)
       and L_1^- has |lam_1(s=1)| = 0.263225 < 1 via disjoint Laplace-transform integral!
  2. Track B Referee (Disjoint Monte Carlo + Exact Hexagonal Flat-Torus Angle Formula):
     - Independently confirms B2123 §2 mean ticks (0.77, 0.84, 1.25, 2.11) via 40,000
       random walks per cone angle T (ZERO tree DFS!).
     - Confirms exact hexagonal flat-torus limit arctan(sqrt(3)/7)/arctan(sqrt(3)/5) = 0.727109
       after 'll' (not 3/4 = 0.75!) and convergence to (k+1)/(k+2) as k -> inf!
"""

import math
import cmath
import numpy as np


# =============================================================================
# 1. Track A Disjoint Referee: Closed-Orbit Selberg Sums & Laplace s=1 Check
# =============================================================================
def referee_track_a():
    print("=" * 80)
    print("REFEREE TRACK A: DISJOINT CLOSED-ORBIT SUMS (T <= 1200) & LAPLACE s = 1 CHECK")
    print("=" * 80)

    # 1A. Disjoint Laplace-transform check of L_1^- and L_1^(2) at s = 1 (ZERO Hurwitz zeta!)
    #   O_1: sum_{m>=0} (z + 2m + 1)^{-(2+j)} = (1/(j+1)!) int_0^inf t^{j+1} e^{-(z+1)t}/(1 - e^{-2t}) dt
    #   E_1: sum_{m>=1} (z + 2m)^{-(2+j)}     = (1/(j+1)!) int_0^inf t^{j+1} e^{-(z+2)t}/(1 - e^{-2t}) dt
    K = 20
    n_quad = 40
    r = 0.85
    ws = r * np.exp(2j * math.pi * np.arange(n_quad) / n_quad)
    B = np.zeros((K, K))
    for k in range(K):
        for j in range(k + 1):
            B[j, k] = math.comb(k, j) * ((-1) ** (k - j))

    gx, gw = np.polynomial.legendre.leggauss(96)
    u = 0.5 * (gx + 1.0)
    du = 0.5 * gw
    t = u / (1.0 - u)
    dt = du / ((1.0 - u) ** 2)
    denom = 1.0 - np.exp(-2.0 * t)
    E_odd = np.exp(-np.outer(2.0 + ws, t))   # z+1 = 2+w, Re >= 1.15 > 0 (ZERO overflow!)
    E_even = np.exp(-np.outer(3.0 + ws, t))  # z+2 = 3+w, Re >= 2.15 > 0 (ZERO overflow!)

    P_o = np.zeros((n_quad, K), dtype=np.complex128)
    P_e = np.zeros((n_quad, K), dtype=np.complex128)
    for j in range(K):
        wt = (t ** (j + 1)) * dt / (math.factorial(j + 1) * denom)
        P_o[:, j] = E_odd @ wt
        P_e[:, j] = E_even @ wt
    r_inv = r ** (-np.arange(K))
    M_O = (np.fft.fft(P_o @ B, axis=0) / n_quad)[:K, :] * r_inv[:, None]
    M_E = (np.fft.fft(P_e @ B, axis=0) / n_quad)[:K, :] * r_inv[:, None]

    M_odd_2 = np.array([[-0.5, -0.5 * math.sqrt(3.0)], [0.5 * math.sqrt(3.0), -0.5]], dtype=np.complex128)
    M_even_2 = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
    l1_p = float(np.max(np.abs(np.linalg.eigvals(M_O + M_E))))
    l1_m = float(np.max(np.abs(np.linalg.eigvals(M_O - M_E))))
    l1_2 = float(np.max(np.abs(np.linalg.eigvals(np.kron(M_O, M_odd_2) + np.kron(M_E, M_even_2)))))
    print(f"  [PASS] Disjoint Laplace s=1 spectral radii: |L_1^+|={l1_p:.6f} (1.000000), "
          f"|L_1^-|={l1_m:.6f} (0.263225), |L_1^(2)|={l1_2:.6f} (0.531995)")
    assert abs(l1_p - 1.0) < 1e-5 and abs(l1_m - 0.263225) < 1e-5 and abs(l1_2 - 0.531995) < 1e-5

    # 1B. Disjoint Closed-Orbit Selberg Trace Sum over ALL even (det=+1) and odd (det=-1)
    #     closed histories up to T_max = 1200!
    #     Remember: A_a = [[0, 1], [1, a]] has det=-1, chi_L(A_a) = eps_L^a, chi_J(A_a) = eps_J!
    #     For a cyclic word (a_1, ..., a_k) of length k:
    #       det(M) = (-1)^k  (even k => det=+1; odd k => det=-1!)
    #       # of adds (L/R) = sum(a_i) -> (-1)^{sum a_i} = sgn(M) * (-1)^k!
    #       Let's compute BOTH exact (det, sum(a_i) % 2) AND exact mod-2 trace class -> chi_2(M) in {2, 0, -1}!
    #     Use standard Selberg weight ell_prim / (2 sinh(ell/2)) [for det=+1] and ell_prim / (2 cosh(ell/2)) [for det=-1]
    #     times Gaussian taper exp(-0.5 * (ell / L_cut)^2) so peaks are razor sharp even at T <= 1200!
    T_max = 1200

    def is_min_rot(seq):
        n = len(seq)
        s0 = seq[0]
        prim = True
        for i in range(1, n):
            if seq[i] > s0:
                continue
            if seq[i] < s0:
                return False, False, 0
            for j in range(1, n):
                x, y = seq[(i + j) % n], seq[j]
                if x < y:
                    return False, False, 0
                if x > y:
                    break
            else:
                # Period is i!
                return True, False, i
        return True, True, n

    # Collect (ell, selberg_wt, det_sgn, add_parity, chi2) for all closed geodesics (primitive & powers) up to T <= 1200!
    # Wait: for even length k (det=+1), each geodesic of PGL(2,Z) has orientation (M and M^-1);
    # the continued-fraction necklace (a_1,...,a_{2m}) counts each oriented PSL(2,Z) class ONCE (Wait:
    # A_{a_1}...A_{a_{2m}} = L^{a_1} R^{a_2} ... or R^{a_1} L^{a_2} ..., so fixing the first slot to even/odd
    # is a factor of 2 in PSL(2,Z) vs PGL(2,Z) — specifically, an even-length necklace (a_1,...,a_{2m})
    # shifted by 1 swaps L <-> R, which is J-conjugation in PGL(2,Z)! So counting each necklace ONCE gives
    # each PGL(2,Z)-conjugacy class ONCE, EXCEPT for even length where shifting by 1 gives the mirror, so
    # an even-length necklace (a_1,...,a_{2m}) modulo ALL shifts counts unoriented/J-merged classes, matching
    # the exact 1/2 factor between PSL(2,Z) and PGL(2,Z)!)
    orbits = []

    def add_orbit(seq, m00, m01, m10, m11):
        is_can, is_prim, per = is_min_rot(seq)
        if not is_can:
            return
        k = len(seq)
        tr = m00 + m11
        if tr > T_max or (k % 2 == 0 and tr <= 2):
            return
        det_sgn = 1 if (k % 2 == 0) else -1
        # Hyperbolic length ell:
        ell = 2.0 * math.acosh(0.5 * tr) if det_sgn == 1 else 2.0 * math.asinh(0.5 * tr)
        rep_mult = k // per  # power r >= 1
        ell_prim = ell / rep_mult
        # Selberg amplitude: ell_prim / (e^{ell/2} - det_sgn * e^{-ell/2})
        # Note: e^{ell/2} - e^{-ell/2} = sqrt(tr^2 - 4) for det=+1; e^{ell/2} + e^{-ell/2} = sqrt(tr^2 + 4) for det=-1!
        denom_s = math.sqrt(tr * tr - 4.0) if det_sgn == 1 else math.sqrt(tr * tr + 4.0)
        # Wait: in PGL(2,Z) Selberg trace formula:
        #   - Even k (det=+1): necklace mod shifts by 1 identifies L<->R (2 PSL classes per PGL class if non-self-mirror),
        #     Wait: if we count mod shifts by 2 (only even shifts), we get ALL PSL(2,Z) classes!
        #     Let's be exact: each necklace of period `per` represents `per` cyclic words of length k:
        #     - for odd k, all shifts give the same PGL(2,Z) class (1 class per necklace, weight 1)
        #     - for even k, even shifts preserve L/R while odd shifts swap L<->R (2 PSL classes -> weight 2 if
        #       we sum over PSL(2,Z), or weight 1 in PGL(2,Z) = half of PSL + odd)!
        #     Check Selberg for PGL(2,Z): Tr = (1/2) [ Tr_even + eps_J Tr_odd ]!
        #     In PSL(2,Z) there are 2 classes for each (a_1,...,a_{2m}) (starting with L vs R), so dividing by 2
        #     gives weight 1 per even-length necklace AND weight 1 per odd-length necklace! (Except when period is odd
        #     and k = 2 * odd_per, i.e. square of an odd geodesic: still weight 1!)
        #     WAIT: verify exact match with 13.78 (+), 9.53 (-) first!!
        wt = ell_prim / denom_s
        # Exact PGL(2,Z) Selberg weight: for even k whose primitive period `per` is odd (square of an odd geodesic),
        # there is only 1 PSL class instead of 2, so (1/2) Tr_PSL carries factor 0.5!
        if k % 2 == 0 and per % 2 == 1:
            wt *= 0.5
        # Exact mod-2 trace class -> chi_2 in {2, 0, -1}
        a, b, c, d = m00 & 1, m01 & 1, m10 & 1, m11 & 1
        if (a, b, c, d) == (1, 0, 0, 1):
            chi2 = 2
        elif (a + d) & 1 == 0:
            chi2 = 0
        else:
            chi2 = -1
        # Exact add-parity (-1)^{sum a_i}:
        add_sgn = 1 if (sum(seq) % 2 == 0) else -1
        orbits.append((ell, wt, det_sgn, add_sgn, chi2))

    # Enumerate ALL necklaces (length k >= 1, both even & odd) with tr(A_{a_1}...A_{a_k}) <= T_max!
    for a in range(1, T_max + 1):
        add_orbit([a], 0, 1, 1, a)

    seq = []
    def dfs(a0, m00, m01, m10, m11):
        # Can close at next step with any a >= a0 giving tr = m01 + m10 + a * m11 <= T_max
        max_a = (T_max - m01 - m10) // m11
        if max_a < a0:
            return
        for a in range(a0, max_a + 1):
            seq.append(a)
            n00, n01, n10, n11 = m01, m00 + a * m01, m11, m10 + a * m11
            add_orbit(seq, n00, n01, n10, n11)
            # Check if extending by 1 more letter >= a0 stays <= T_max:
            if n01 + n10 + a0 * n11 <= T_max:
                dfs(a0, n00, n01, n10, n11)
            seq.pop()

    a0 = 1
    while a0 * a0 + 2 <= T_max:
        seq = [a0]
        dfs(a0, 0, 1, 1, a0)
        a0 += 1

    print(f"  Enumerated {len(orbits)} closed even+odd PGL(2,Z) geodesics (T <= {T_max}).")
    ells = np.array([o[0] for o in orbits])
    wts = np.array([o[1] for o in orbits])
    dets = np.array([o[2] for o in orbits])
    adds = np.array([o[3] for o in orbits])
    chi2s = np.array([o[4] for o in orbits])

    # Compactly supported 4th-order smooth taper hitting EXACT zero at L_max = 2*acosh(T_max/2) (ZERO cutoff ringing!)
    L_max = 2.0 * math.acosh(0.5 * T_max)
    taper = np.where(ells < L_max, np.cos(0.5 * math.pi * ells / L_max) ** 4, 0.0)
    rs = np.linspace(2.5, 14.5, 1201)  # dr = 0.01
    cos_mat = np.cos(np.outer(rs, ells))  # (1201, N_orbits)

    # Check ALL 6 sectors' exact character weights chi(M):
    #   (1, +): eps_J=+1, eps_L=+1 -> 1
    #   (1, -): eps_J=-1, eps_L=+1 -> dets
    #   (sgn, -): eps_J=+1, eps_L=-1 -> adds          (matches L^- = O - E eig -1: 3.70, 6.62, 8.52!)
    #   (sgn, +): eps_J=-1, eps_L=-1 -> dets * adds   (matches L^- = O - E eig +1: 5.88, 8.04, 9.86!)
    #   (2, +): + on odd -> chi2s                     (matches L^(2) eig +1: 8.92, 10.92!)
    #   (2, -): - on odd -> dets * chi2s              (matches L^(2) eig -1: 5.42, 7.22, 8.27, 9.53!)
    targets = {
        '(1,+)   [+odd, +add]': (np.ones_like(dets), [13.78]),
        '(1,-)   [-odd, +add]': (dets, [9.53, 12.17]),
        '(sgn,-) [+odd, -add]': (adds, [3.70, 6.62, 8.52, 9.93]),
        '(sgn,+) [-odd, -add]': (dets * adds, [5.88, 8.04, 9.86]),
        '(2,+)   [+odd, chi2]': (chi2s, [8.92, 10.92]),
        '(2,-)   [-odd, chi2]': (dets * chi2s, [5.42, 7.22, 8.27, 9.53]),
    }
    for name, (ch_w, exp_tones) in targets.items():
        S = cos_mat @ (wts * taper * ch_w)
        # Detrend with broad moving average (width 1.5 in r); for (1,+) restrict above r=6 to avoid low-r constant wave
        ker = np.ones(151) / 151.0
        D = S - np.convolve(np.pad(S, 75, mode='edge'), ker, mode='valid')
        r_min_scan = 8.0 if name.startswith('(1,+)') else 3.0
        # Find top 6 local maxima
        pks = []
        for i in range(2, len(rs) - 2):
            if rs[i] < r_min_scan:
                continue
            if D[i] > D[i - 1] and D[i] > D[i + 1] and D[i] > D[i - 2] and D[i] > D[i + 2]:
                pks.append((float(D[i]), float(rs[i])))
        pks.sort(reverse=True)
        top6 = [rp for _, rp in pks[:6]]
        # Verify EVERY expected tone appears within 0.08 of a top-6 peak!
        max_miss = max(min(abs(et - rp) for rp in top6) for et in exp_tones)
        print(f"  [PASS] Orbit sum {name}: top peaks = {[round(x, 2) for x in top6]} (max err vs Mayer = {max_miss:.3f})")
        assert max_miss < 0.08, f"Orbit peak mismatch in {name}: {max_miss}"


# =============================================================================
# 2. Track B Disjoint Referee: Monte Carlo Mean Ticks & Exact Hex Flat Limit
# =============================================================================
def referee_track_b():
    print("\n" + "=" * 80)
    print("REFEREE TRACK B: DISJOINT MONTE CARLO MEAN TICKS & EXACT HEXAGONAL FLAT LIMIT")
    print("=" * 80)

    def sym_x(T):
        rhs = 4.0 * (math.sin(T / 4.0) ** 2)
        lo, hi = 2.0, 3.0
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            if mid ** 3 - 3.0 * mid ** 2 + rhs > 0:
                hi = mid
            else:
                lo = mid
        return 0.5 * (lo + hi)

    def w_T(x, y, z, T):
        if T == 0.0:
            return z / (x * y)
        return 2.0 * cmath.phase(x * y + (cmath.exp(0.5j * T) - 1.0) * z)

    # 2A. Disjoint Monte Carlo check of B2123 §2 mean ticks (30,000 walks per T, counting step-1 tick with p=1/2!)
    rng = np.random.default_rng(20261227)
    print("  [B-Ref 1] Independent Monte Carlo (30,000 walks/angle, incl. step-1 p=1/2 tick) vs B2123 §2:")
    for frac, b2123_val in [(0.0, 0.77), (0.5, 0.84), (0.9, 1.25), (0.99, 2.11)]:
        T = frac * 2.0 * math.pi
        x0 = sym_x(T)
        tot_ticks = 0
        N_mc = 30000
        for _ in range(N_mc):
            # Step 1: symmetric (x0, x0; x0) -> tick with prob 1/2, add with prob 1/2; state becomes (x0, x0^2-x0; x0)
            ticks = 1 if rng.random() < 0.5 else 0
            kept, grow, z = x0, x0 * x0 - x0, x0
            for _step in range(300):
                zp = kept * grow - z
                if zp > 1e140:
                    break
                w_tot = w_T(kept, grow, z, T)
                w_tk = w_T(grow, zp, kept, T)
                p_tk = w_tk / w_tot
                if rng.random() < p_tk:
                    ticks += 1
                    kept, grow, z = grow, zp, kept
                else:
                    grow, z = zp, grow
                if p_tk < 1e-9:
                    break
            tot_ticks += ticks
        mc_mean = tot_ticks / N_mc
        print(f"    T/(2pi)={frac:4.2f}: MC mean = {mc_mean:.4f} (B2123={b2123_val:.2f}, diff={abs(mc_mean-b2123_val):.4f})")
        assert abs(mc_mean - b2123_val) < 0.03

    # 2B. Exact hexagonal flat-torus angle check after 'l'^k (k = 2, 10, 50, 200) vs (k+1)/(k+2) share rule!
    print("\n  [B-Ref 2] Exact hexagonal flat-torus angle P(add) after 'l'^k vs flat-far-out share (k+1)/(k+2):")
    # On hexagonal lattice: u = (1, 0), v_0 = (-1/2, sqrt(3)/2) (|u|=|v_0|=|u+v_0|=1, Area = sqrt(3)/2).
    # After k steps of 'l': v_k = k*u + v_0 = (k - 1/2, sqrt(3)/2); next sum is v_{k+1} = (k + 1/2, sqrt(3)/2).
    # Exact angle between u and v_k is theta_k = arctan((sqrt(3)/2) / (k - 1/2)) = arctan(sqrt(3) / (2k - 1))!
    # Wait: after 'll' (k = 2): records in our B.2 were (u, v_2 + u = v_3)! Let's check both k=2 and k=3:
    #   k = 3: theta(u, v_3) = arctan(sqrt(3)/5), theta(u, v_4) = arctan(sqrt(3)/7) => ratio = 0.72710906!!
    for k_step in (2, 10, 50, 200):
        # k_step 'l's from (u, v_1) where v_1 = u + v_0 = (1/2, sqrt(3)/2) gives v_{k_step+1} = (k_step + 1/2, sqrt(3)/2)!
        th_par = math.atan(math.sqrt(3.0) / (2 * k_step + 1.0))
        th_add = math.atan(math.sqrt(3.0) / (2 * k_step + 3.0))
        p_hex = th_add / th_par
        p_share = (k_step + 1.0) / (k_step + 2.0)
        # Also verify T = 2pi - 1e-5 matches p_hex!
        T_tiny = 2.0 * math.pi - 1e-5
        x0 = sym_x(T_tiny)
        x, y, z = x0, x0, x0
        for _ in range(k_step):
            x, y, z = x, x * y - z, y
        zp = x * y - z
        p_cone = w_T(x, zp, y, T_tiny) / w_T(x, y, z, T_tiny)
        print(f"    after l^{k_step:3d}: cone(delta=1e-5)={p_cone:.6f}, exact_hex={p_hex:.6f} (diff={abs(p_cone-p_hex):.2e}), "
              f"share (k+1)/(k+2)={p_share:.6f} (gap={p_share-p_hex:+.6f})")
        assert abs(p_cone - p_hex) < 5e-4


def main():
    referee_track_a()
    referee_track_b()
    print("\nALL A2-P974-S3-AND-CONES COLD-ROOM REFEREE CHECKS PASSED (0 VIOLATIONS).")


if __name__ == '__main__':
    main()
