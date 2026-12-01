#!/usr/bin/env python3
r"""Cold-Room Independent Zero-Trust Referee for Locked Roadmap Step 5C (C05 & C06, 0 of 19):
Audits relays/a2_step5c_frame_c_end_and_weight_audit/a2_step5c_frame_c_end_and_weight_audit_decisive.py
from first principles with completely disjoint numerical primitives (Guardrail 6):

  - ZERO import of the producer script; pure stdlib + mpmath only; ZERO AST float literals; ZERO RNG.
  - ODE / Lame uniformization (U1): Classical explicit 4th-order Runge-Kutta (RK4, with Richardson
    extrapolation at symmetric/generic cusps) + alternate Weierstrass wp via e_2 and (theta_3/theta_1)^2
    + Eisenstein E_4/E_6 Laurent expansion for Frobenius series + different matching radius zs = (1/25) z0/|z0|
    (with matching-radius invariance check against (1/18) z0/|z0|) + deeper BFS depth 7 vs 6 + explicit
    Wronskian, parabolicity, and Fuchsian reality checks.
  - Exact 2D horoball norm (U2): Direct B1656 bil(x, y, z, tau) integrand |P_s(z)/R_s|^2 (NOT Szego K_sz!)
    integrated by an independent 2D Clenshaw-Curtis quadrature rule with Newton-solved Frobenius horocycle
    radii at both ell = 2 and ell = 1 for BOTH channels s = 'i' and s = 'k'.
  - Modular forms, Epstein zeta & SVD (U1/U2/U3): 28-digit mp.svd_c (replacing 6x6 Jordan-Wielandt eighe),
    Euler pentagonal theorem for eta(tau), Jacobi triple product for theta_2(0; tau), and 2D Ewald
    Mellin theta-splitting for the twisted Epstein constant c_s (no digamma/Chowla-Selberg).
  - Adversarial out-of-sample checks:
      * Bottom-arc corner vs smooth L_ell at BOTH theta = 80 deg AND adversarial theta = 70 deg;
      * Independent continuation of c_*(-1/tau_a) from tau = i (verifying c_*(-1/tau) = tau^2 c_*(tau));
      * Live 28-digit Frame C sweeps across ell, trunc/T90, gamma, and exact iso-slope (L, 1/2) vs (2L, 1)
        at BOTH tau_0 = 23/100 + (137/100)i (L_0 = 5/2) AND adversarial tau_1 = -17/100 + (161/100)i (L_1 = 27/10);
      * Jacobian [dF/dL, dF/dgamma] computed at different FD step h = 1/200 (and cross-checked at h = 1/400),
        reporting angle plus normalized, log-scaled, and raw singular-value ratios via mp.svd_c;
      * Deterministic Cayley-transform unitary basis-scrambling test (Guardrail 3) at gamma = 1 and ell = 1
        plus negative control with mismatched left unitaries.
"""
import ast
import pathlib
import sys
import time
from fractions import Fraction as Fr

import mpmath as mp

HALF = Fr(1, 2)
CHARGES = {"s1": (1, -4), "s2": (1, 2)}
QUAT_KEYS = ("1", "i", "j", "k")


def q2m(q: Fr) -> mp.mpf:
    return mp.mpf(q.numerator) / mp.mpf(q.denominator)


def verify_hygiene_self():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = [
        (n.lineno, n.value)
        for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    ]
    assert not floats, f"AST float literals found in referee: {floats}"
    forbidden = {"random", "secrets", "numpy", "scipy", "sympy"}
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names:
                root = a.name.split(".")[0]
                assert root not in forbidden, f"Forbidden import: {a.name}"
                assert "decisive" not in a.name, f"Producer import forbidden: {a.name}"
        elif isinstance(n, ast.ImportFrom):
            mod = n.module or ""
            root = mod.split(".")[0]
            assert root not in forbidden, f"Forbidden import-from: {mod}"
            assert "decisive" not in mod, f"Producer import forbidden: {mod}"


# ============================================================================
# 1. Disjoint Modular Forms & 2D Ewald Twisted Epstein Zeta
# ============================================================================
def eta_pentagonal(tau):
    """Dedekind eta(tau) via Euler's Pentagonal Number Theorem."""
    I = mp.mpc(0, 1)
    y = mp.im(tau)
    q2 = mp.exp(2 * I * mp.pi * tau)
    # Need |q2|^(k(3k-1)/2) < 10^-(dps+6) => 3*pi*y*k^2 > (dps+6)*ln(10)
    k_max = int(mp.ceil(mp.sqrt((mp.mp.dps + 6) * mp.log(10) / (mp.pi * y)))) + 6
    terms = [mp.mpf(1)]
    for k in range(1, k_max + 1):
        sgn = -1 if (k % 2 == 1) else 1
        p1 = k * (3 * k - 1) // 2
        p2 = k * (3 * k + 1) // 2
        terms.append(sgn * (q2 ** p1 + q2 ** p2))
    return mp.exp(I * mp.pi * tau / 12) * mp.fsum(terms)


def theta2_jtp(tau):
    """Jacobi theta_2(0; tau) via Jacobi Triple Product 2 q^(1/4) prod (1 - q^2m)(1 + q^2m)^2."""
    I = mp.mpc(0, 1)
    y = mp.im(tau)
    q2 = mp.exp(2 * I * mp.pi * tau)
    m_max = int(mp.ceil((mp.mp.dps + 6) * mp.log(10) / (2 * mp.pi * y))) + 6
    prod = mp.mpf(1)
    qm = q2
    for _ in range(1, m_max + 1):
        prod *= (1 - qm) * ((1 + qm) ** 2)
        qm *= q2
    return 2 * mp.exp(I * mp.pi * tau / 4) * prod


def theta3_jtp(tau):
    """Jacobi theta_3(0; tau) via Jacobi Triple Product prod (1 - q^2m)(1 + q^(2m-1))^2."""
    I = mp.mpc(0, 1)
    y = mp.im(tau)
    q = mp.exp(I * mp.pi * tau)
    q2 = q * q
    m_max = int(mp.ceil((mp.mp.dps + 6) * mp.log(10) / (2 * mp.pi * y))) + 6
    prod = mp.mpf(1)
    q_odd = q
    q_ev = q2
    for _ in range(1, m_max + 1):
        prod *= (1 - q_ev) * ((1 + q_odd) ** 2)
        q_odd *= q2
        q_ev *= q2
    return prod


def theta4_jtp(tau):
    """Jacobi theta_4(0; tau) via Jacobi Triple Product prod (1 - q^2m)(1 - q^(2m-1))^2."""
    I = mp.mpc(0, 1)
    y = mp.im(tau)
    q = mp.exp(I * mp.pi * tau)
    q2 = q * q
    m_max = int(mp.ceil((mp.mp.dps + 6) * mp.log(10) / (2 * mp.pi * y))) + 6
    prod = mp.mpf(1)
    q_odd = q
    q_ev = q2
    for _ in range(1, m_max + 1):
        prod *= (1 - q_ev) * ((1 - q_odd) ** 2)
        q_odd *= q2
        q_ev *= q2
    return prod


def _divisor_power_sum(k: int, n: int) -> int:
    return sum(d ** k for d in range(1, n + 1) if n % d == 0)


def g2_g3_eisenstein(tau):
    """Weierstrass invariants g2, g3 from Eisenstein q-series E_4, E_6."""
    I = mp.mpc(0, 1)
    y = mp.im(tau)
    q2 = mp.exp(2 * I * mp.pi * tau)
    n_max = int(mp.ceil((mp.mp.dps + 8) * mp.log(10) / (2 * mp.pi * y))) + 6
    e4_terms = [mp.mpf(1)]
    e6_terms = [mp.mpf(1)]
    qn = q2
    for n in range(1, n_max + 1):
        e4_terms.append(240 * _divisor_power_sum(3, n) * qn)
        e6_terms.append(-504 * _divisor_power_sum(5, n) * qn)
        qn *= q2
    E4 = mp.fsum(e4_terms)
    E6 = mp.fsum(e6_terms)
    g2 = (4 * (mp.pi ** 4) / 3) * E4
    g3 = (8 * (mp.pi ** 6) / 27) * E6
    return g2, g3


def ewald_dual_table(tau):
    """Precompute tau-dependent E_1(mu_{p,q}) table for 2D Ewald twisted Epstein zeta."""
    x, y = mp.re(tau), mp.im(tau)
    cut = (mp.mp.dps + 6) * mp.log(10)
    m_lim = int(mp.ceil(mp.sqrt(cut / (mp.pi * y)))) + 2
    n_rad = int(mp.ceil(mp.sqrt(cut * y / mp.pi))) + 2
    dual_entries = []
    for q_idx in range(-m_lim, m_lim + 1):
        p_c = int(mp.nint(q_idx * x))
        for p_idx in range(p_c - n_rad, p_c + n_rad + 1):
            if p_idx == 0 and q_idx == 0:
                continue
            d_re = q_idx * x - p_idx
            d_im = q_idx * y
            mu = (mp.pi / y) * (d_re * d_re + d_im * d_im)
            if mu < cut:
                dual_entries.append((p_idx, q_idx, mp.e1(mu)))
    return x, y, cut, m_lim, n_rad, dual_entries


def c_s_ewald(al_fr: Fr, be_fr: Fr, tau_table) -> mp.mpf:
    """Twisted Epstein finite constant c_s(al, be; tau) via 2D Ewald Mellin theta-splitting."""
    x, y, cut, m_lim, n_rad, dual_entries = tau_table
    al = q2m(al_fr % 1)
    be = q2m(be_fr % 1)
    s1_terms = []
    for m in range(-m_lim, m_lim + 1):
        ma = m + al
        n_c = int(mp.nint(-(ma * x + be)))
        for n in range(n_c - n_rad, n_c + n_rad + 1):
            d_re = ma * x + n + be
            d_im = ma * y
            lam = (mp.pi / y) * (d_re * d_re + d_im * d_im)
            if lam < cut:
                s1_terms.append(mp.exp(-lam) / lam)
    s2_terms = []
    for p_idx, q_idx, e1_val in dual_entries:
        s2_terms.append(mp.cos(2 * mp.pi * (p_idx * al + q_idx * be)) * e1_val)
    return mp.pi * (mp.fsum(s1_terms) + mp.fsum(s2_terms) + mp.log(y) - mp.euler - mp.log(mp.pi))


# ============================================================================
# 2. Disjoint RK4 Lame Uniformization with Alternate wp(z) = e2 + (pi t2 t4 t3(pi z)/t1(pi z))^2
# ============================================================================
def wp_e2_setup(tau):
    I = mp.mpc(0, 1)
    q = mp.exp(I * mp.pi * tau)
    t20 = theta2_jtp(tau)
    t40 = theta4_jtp(tau)
    e2 = (mp.pi ** 2 / 3) * (t20 ** 4 - t40 ** 4)
    pref = (mp.pi * t20 * t40) ** 2
    return q, e2, pref


def wp_e2_eval(z, tau, q, e2, pref):
    z = z - mp.nint(mp.im(z) / mp.im(tau)) * tau
    z = z - mp.nint(mp.re(z))
    x = mp.pi * z
    return pref * (mp.jtheta(3, x, q) / mp.jtheta(1, x, q)) ** 2 + e2


def rk4_fundamental_matrix(tau, c_acc, zf, dzf, nsteps: int, wp_ctx=None):
    """Classical explicit 4th-order Runge-Kutta for M' = [[0, z'], [-z' Q(z), 0]] M, M(0)=I."""
    q, e2, pref = wp_ctx if wp_ctx is not None else wp_e2_setup(tau)
    h = mp.mpf(1) / nsteps
    h2 = h / 2
    h6 = h / 6

    def eval_A(s):
        z = zf(s)
        dz = dzf(s)
        Q = wp_e2_eval(z, tau, q, e2, pref) / 4 + c_acc
        return dz, -dz * Q

    M00, M01, M10, M11 = mp.mpf(1), mp.mpf(0), mp.mpf(0), mp.mpf(1)
    d0, q0 = eval_A(mp.mpf(0))
    for k in range(nsteps):
        dm, qm = eval_A((k + mp.mpf(1) / 2) * h)
        d1, q1 = eval_A((k + 1) * h)
        k1_00, k1_01 = d0 * M10, d0 * M11
        k1_10, k1_11 = q0 * M00, q0 * M01
        k2_00, k2_01 = dm * (M10 + h2 * k1_10), dm * (M11 + h2 * k1_11)
        k2_10, k2_11 = qm * (M00 + h2 * k1_00), qm * (M01 + h2 * k1_01)
        k3_00, k3_01 = dm * (M10 + h2 * k2_10), dm * (M11 + h2 * k2_11)
        k3_10, k3_11 = qm * (M00 + h2 * k2_00), qm * (M01 + h2 * k2_01)
        k4_00, k4_01 = d1 * (M10 + h * k3_10), d1 * (M11 + h * k3_11)
        k4_10, k4_11 = q1 * (M00 + h * k3_00), q1 * (M01 + h * k3_01)
        M00 += h6 * (k1_00 + 2 * k2_00 + 2 * k3_00 + k4_00)
        M01 += h6 * (k1_01 + 2 * k2_01 + 2 * k3_01 + k4_01)
        M10 += h6 * (k1_10 + 2 * k2_10 + 2 * k3_10 + k4_10)
        M11 += h6 * (k1_11 + 2 * k2_11 + 2 * k3_11 + k4_11)
        d0, q0 = d1, q1
    return mp.matrix([[M00, M01], [M10, M11]])


def rk4_richardson(tau, c_acc, zf, dzf, n_coarse: int, wp_ctx=None):
    """Richardson-extrapolated RK4: (16 * RK4(2n) - RK4(n)) / 15 -> 5th-order accuracy."""
    M1 = rk4_fundamental_matrix(tau, c_acc, zf, dzf, n_coarse, wp_ctx)
    M2 = rk4_fundamental_matrix(tau, c_acc, zf, dzf, 2 * n_coarse, wp_ctx)
    return (16 * M2 - M1) / 15


def mobius_from_transition(T):
    A = mp.matrix([[T[1, 1], T[0, 1]], [T[1, 0], T[0, 0]]])
    return A / mp.sqrt(A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0])


def solve_accessory_rk4(tau, c_init, nsteps: int = 64, use_rich: bool = False):
    I = mp.mpc(0, 1)
    z0 = (1 + tau) / 2
    wp_ctx = wp_e2_setup(tau)

    def integ(zf, dzf, c_val):
        if use_rich:
            return rk4_richardson(tau, c_val, zf, dzf, nsteps, wp_ctx)
        return rk4_fundamental_matrix(tau, c_val, zf, dzf, nsteps, wp_ctx)

    def resid(c_val):
        Ta = integ(lambda s: z0 + s, lambda s: mp.mpf(1), c_val)
        Tb = integ(lambda s: z0 + s * tau, lambda s: tau, c_val)
        Aa, Ab = mobius_from_transition(Ta), mobius_from_transition(Tb)
        return mp.im(Aa[0, 0] + Aa[1, 1]), mp.im(Ab[0, 0] + Ab[1, 1])

    c_val = c_init
    h = mp.mpf(10) ** (-7)
    tol = mp.mpf(10) ** (-13)
    for _ in range(14):
        f1, f2 = resid(c_val)
        if max(abs(f1), abs(f2)) < tol:
            break
        g1r, g2r = resid(c_val + h)
        g1i, g2i = resid(c_val + I * h)
        J00, J10 = (g1r - f1) / h, (g2r - f2) / h
        J01, J11 = (g1i - f1) / h, (g2i - f2) / h
        det = J00 * J11 - J01 * J10
        dc_re = (-f1 * J11 + f2 * J01) / det
        dc_im = (-J00 * f2 + J10 * f1) / det
        c_val = c_val + dc_re + I * dc_im
    return c_val


def continue_accessory_rk4(tau_tgt, tau_src, c_src, n_seg: int = 4, nsteps: int = 48):
    c_cur = c_src
    for k in range(1, n_seg + 1):
        tk = tau_src + (tau_tgt - tau_src) * k / n_seg
        c_cur = solve_accessory_rk4(tk, c_cur, nsteps=nsteps, use_rich=False)
    return c_cur


def frobenius_eisenstein(tau, c_acc, m_max: int = 48):
    """Frobenius basis (alpha_m, beta_m) at z=0 using Eisenstein-series g2, g3."""
    g2, g3 = g2_g3_eisenstein(tau)
    a_wp = {1: g2 / 20, 2: g3 / 28}
    for n in range(3, m_max // 2 + 3):
        a_wp[n] = (mp.mpf(3) / ((2 * n + 3) * (n - 2))) * mp.fsum(
            a_wp[m] * a_wp[n - 1 - m] for m in range(1, n - 1)
        )
    Q = [mp.mpf(0)] * (m_max + 1)
    Q[0] = c_acc
    for n in range(1, m_max // 2 + 1):
        if 2 * n <= m_max:
            Q[2 * n] = a_wp[n] / 4
    al = [mp.mpf(0)] * (m_max + 1)
    be = [mp.mpf(0)] * (m_max + 1)
    al[0] = mp.mpf(1)
    for m in range(1, m_max + 1):
        al[m] = -mp.fsum(Q[j] * al[m - 2 - j] for j in range(0, m - 1)) / (m * m)
        be[m] = -(2 * m * al[m] + mp.fsum(Q[j] * be[m - 2 - j] for j in range(0, m - 1))) / (m * m)
    return al, be, a_wp


def cusp_geometry_rk4(
    tau,
    c_acc,
    nsteps: int = 80,
    use_rich: bool = False,
    bfs_depth: int = 6,
    zs_frac: Fr = Fr(1, 25),
):
    I = mp.mpc(0, 1)
    z0 = (1 + tau) / 2
    wp_ctx = wp_e2_setup(tau)

    def integ(zf, dzf, mult: int = 1):
        ns = nsteps * mult
        if use_rich:
            return rk4_richardson(tau, c_acc, zf, dzf, ns, wp_ctx)
        return rk4_fundamental_matrix(tau, c_acc, zf, dzf, ns, wp_ctx)

    Ta = integ(lambda s: z0 + s, lambda s: mp.mpf(1))
    Tb = integ(lambda s: z0 + s * tau, lambda s: tau)
    wronsk_err = max(
        abs(Ta[0, 0] * Ta[1, 1] - Ta[0, 1] * Ta[1, 0] - 1),
        abs(Tb[0, 0] * Tb[1, 1] - Tb[0, 1] * Tb[1, 0] - 1),
    )
    Aa, Ab = mobius_from_transition(Ta), mobius_from_transition(Tb)
    P = (Ab ** (-1)) * (Aa ** (-1)) * Ab * Aa
    parab_err = abs(P[0, 0] + P[1, 1] + 2)

    def fixed_pts(M):
        a, b, cc, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
        disc = mp.sqrt((a - d) ** 2 + 4 * b * cc)
        return (a - d + disc) / (2 * cc), (a - d - disc) / (2 * cc)

    p1, p2 = fixed_pts(P)
    p = (p1 + p2) / 2
    f1, f2 = fixed_pts(Aa)
    g = mp.matrix([[1, -f1], [1, -p]])
    sc = (g[0, 0] * f2 + g[0, 1]) / (g[1, 0] * f2 + g[1, 1])
    g = mp.matrix([[1 / sc, -f1 / sc], [1, -p]])
    g = g / mp.sqrt(g[0, 0] * g[1, 1] - g[0, 1] * g[1, 0])
    if mp.im(g[0, 1] / g[1, 1]) < 0:
        g = mp.matrix([[I, 0], [0, -I]]) * g
    gi = g ** (-1)
    Ra = g * Aa * gi
    Rb = g * Ab * gi
    # Check Fuchsian reality up to overall sign
    fuchs_im_err = max(
        max(abs(mp.im(Ra[r, c])) for r in range(2) for c in range(2)),
        max(abs(mp.im(Rb[r, c])) for r in range(2) for c in range(2)),
    )
    RP = g * P * gi
    RP = RP / RP[0, 0]
    lam = abs(mp.re(RP[0, 1]))
    gens = [Ra, Rb, Ra ** (-1), Rb ** (-1)]
    inv = {0: 2, 1: 3, 2: 0, 3: 1}
    best_c = mp.inf
    frontier = [(mp.eye(2), -1)]
    cut = mp.mpf(10) ** (-6)
    for _ in range(bfs_depth):
        nxt = []
        for M, last in frontier:
            for k in range(4):
                if last >= 0 and inv[k] == last:
                    continue
                N = M * gens[k]
                cv = abs(N[1, 0])
                if cv > cut * max(mp.mpf(1), abs(N[0, 0])) and cv < best_c:
                    best_c = cv
                nxt.append((N, k))
        frontier = nxt
    h_max = mp.mpf(1) / best_c

    zs = q2m(zs_frac) * z0 / abs(z0)
    alpha = mp.log(zs / z0)
    Tz = integ(lambda s: z0 * mp.exp(s * alpha), lambda s: alpha * z0 * mp.exp(s * alpha), mult=2)
    wronsk_err = max(wronsk_err, abs(Tz[0, 0] * Tz[1, 1] - Tz[0, 1] * Tz[1, 0] - 1))
    al, be, _ = frobenius_eisenstein(tau, c_acc, m_max=48)
    w_zs = Tz[0, 1] / Tz[0, 0]
    u_zs = (g[0, 0] * w_zs + g[0, 1]) / (g[1, 0] * w_zs + g[1, 1])
    g_loc = mp.fsum(be[m] * (zs ** m) for m in range(len(al))) / mp.fsum(
        al[m] * (zs ** m) for m in range(len(al))
    )
    im_B = mp.im(u_zs) + (lam / (2 * mp.pi)) * (mp.log(abs(zs)) + mp.re(g_loc))
    L_max = (2 * mp.pi / lam) * (h_max - im_B)
    L_2 = mp.pi - (2 * mp.pi / lam) * im_B
    A_cusp = lam / h_max
    return {
        "L_max": L_max,
        "L_2": L_2,
        "A_cusp": A_cusp,
        "al": al,
        "be": be,
        "wronsk_err": wronsk_err,
        "parab_err": parab_err,
        "fuchs_im_err": fuchs_im_err,
    }


# ============================================================================
# 3. Direct B1656 bil(x, y, z, tau) + 2D Clenshaw-Curtis Quadrature (U2)
# ============================================================================
def clenshaw_curtis_nodes_weights(N: int):
    """Exact Clenshaw-Curtis quadrature on [-1, 1] for even N (N+1 nodes)."""
    assert N % 2 == 0 and N >= 2
    nodes = [mp.cos(mp.pi * j / N) for j in range(N + 1)]
    weights = []
    half_n = N // 2
    for j in range(N + 1):
        c_j = mp.mpf(1) if (j == 0 or j == N) else mp.mpf(2)
        s_terms = []
        for k in range(1, half_n + 1):
            b_k = mp.mpf(1) if k == half_n else mp.mpf(2)
            s_terms.append((b_k / (4 * k * k - 1)) * mp.cos(2 * mp.pi * j * k / N))
        weights.append((c_j / N) * (1 - mp.fsum(s_terms)))
    return nodes, weights


def horocycle_radius_newton(al, be, L_h, th):
    """Solve -s - Re(B(z)/A(z)) = L_h for s = ln(r) via Newton's method."""
    I = mp.mpc(0, 1)
    eith = mp.exp(I * th)
    s = -L_h
    for _ in range(20):
        z = mp.exp(s) * eith
        A = mp.mpf(0)
        B = mp.mpf(0)
        Ap = mp.mpf(0)
        Bp = mp.mpf(0)
        zp = mp.mpf(1)
        for m in range(len(al)):
            if m > 0:
                Ap += m * al[m] * zp_prev
                Bp += m * be[m] * zp_prev
            A += al[m] * zp
            B += be[m] * zp
            zp_prev = zp
            zp = zp * z
        g_loc = B / A
        dg_ds = z * (Bp * A - B * Ap) / (A * A)
        f_val = -s - mp.re(g_loc) - L_h
        if abs(f_val) < mp.mpf(10) ** (-19):
            break
        df_ds = -1 - mp.re(dg_ds)
        s = s - f_val / df_ds
    # Final residual assertion
    z_fin = mp.exp(s) * eith
    g_fin = mp.fsum(be[m] * (z_fin ** m) for m in range(len(al))) / mp.fsum(
        al[m] * (z_fin ** m) for m in range(len(al))
    )
    assert abs(-s - mp.re(g_fin) - L_h) < mp.mpf(10) ** (-17)
    return mp.exp(s)


def _th_char(a, b, t):
    I = mp.mpc(0, 1)
    q = mp.exp(I * mp.pi * t)
    return mp.exp(I * mp.pi * a * a * t + 2 * I * mp.pi * a * b) * mp.jtheta(3, mp.pi * (a * t + b), q)


def _th_char_u(a, b, u, T2, q2):
    I = mp.mpc(0, 1)
    return mp.exp(I * mp.pi * a * a * T2 + 2 * I * mp.pi * a * (u + b)) * mp.jtheta(
        3, mp.pi * (u + a * T2 + b), q2
    )


def eval_b1656_bil(ax, bx, ay, by, z, tau, q_t, q_2t):
    """Direct B1656 bilinear matrix M_bil(x, y, z, tau)."""
    I = mp.mpc(0, 1)
    T2 = 2 * tau
    t1z = mp.jtheta(1, mp.pi * z, q_t)
    t1zt = mp.jtheta(1, mp.pi * (z + tau), q_t)
    den_b = I * mp.exp(-I * mp.pi * tau / 2 - I * mp.pi * z) * t1z
    X0 = _th_char_u(ax, bx, z, T2, q_2t)
    X1 = _th_char_u(ax, bx, z + tau, T2, q_2t)
    Y0 = _th_char_u(ay, by, z, T2, q_2t)
    Y1 = _th_char_u(ay, by, z + tau, T2, q_2t)
    eb_x = mp.exp(I * mp.pi * bx)
    eb_y = mp.exp(I * mp.pi * by)
    return (
        X0 * Y0 / t1z,
        eb_y * X0 * Y1 / den_b,
        eb_x * X1 * Y0 / den_b,
        eb_x * eb_y * X1 * Y1 / t1zt,
    )


def exact_2d_horoball_norm_bil_cc(al_f, be_f, L_h, ax, bx, ay, by, EC_map, R_map, nth: int, ns: int):
    """Exact 2D Dirichlet-cell-minus-horoball integral directly from B1656 bil() via Clenshaw-Curtis."""
    I = mp.mpc(0, 1)
    tau = mp.mpc(0, 1)
    q_t = mp.exp(I * mp.pi * tau)
    q_2t = mp.exp(2 * I * mp.pi * tau)
    x_th, w_th_base = clenshaw_curtis_nodes_weights(nth)
    x_s, w_s_base = clenshaw_curtis_nodes_weights(ns)
    totals = {s: mp.mpf(0) for s in R_map}
    min_margin = mp.inf
    for qk in range(4):
        a_ang = -mp.pi / 4 + qk * mp.pi / 2
        b_ang = mp.pi / 4 + qk * mp.pi / 2
        half_ang = (b_ang - a_ang) / 2
        mid_ang = (b_ang + a_ang) / 2
        for xi, wi in zip(x_th, w_th_base):
            th = half_ang * xi + mid_ang
            w_th = half_ang * wi
            rmax = mp.mpf(1) / (2 * mp.cos(th - qk * mp.pi / 2))
            rh = horocycle_radius_newton(al_f, be_f, L_h, th)
            if rmax - rh < min_margin:
                min_margin = rmax - rh
            slo, shi = mp.log(rh), mp.log(rmax)
            half_s = (shi - slo) / 2
            mid_s = (shi + slo) / 2
            eith = mp.exp(I * th)
            for sj, wj in zip(x_s, w_s_base):
                s_val = half_s * sj + mid_s
                w_sval = half_s * wj
                r = mp.exp(s_val)
                z = r * eith
                m00, m01, m10, m11 = eval_b1656_bil(ax, bx, ay, by, z, tau, q_t, q_2t)
                wt_jac = w_th * w_sval * (r * r)
                for ch, EC in EC_map.items():
                    P_val = EC[0, 0] * m00 + EC[0, 1] * m01 + EC[1, 0] * m10 + EC[1, 1] * m11
                    ratio = P_val / R_map[ch]
                    totals[ch] += wt_jac * (abs(ratio) ** 2)
    return totals, min_margin


# ============================================================================
# 4. Disjoint 28-Digit Frame C Primitives (mp.svd_c, Euler eta, JTP theta_2, Ewald c_s)
# ============================================================================
def build_quat_algebra():
    I = mp.mpc(0, 1)
    QI = mp.matrix([[I, 0], [0, -I]])
    QJ = mp.matrix([[0, 1], [-1, 0]])
    QK = QI * QJ
    EPS = QJ
    UNITS = {"1": mp.eye(2), "i": QI, "j": QJ, "k": QK}
    G = mp.zeros(4, 4)
    for r_i, t_k in enumerate(QUAT_KEYS):
        EC = EPS * UNITS[t_k]
        for c_i, s_k in enumerate(QUAT_KEYS):
            U = UNITS[s_k]
            G[r_i, c_i] = mp.fsum(EC[m, n] * U[m, n] for m in range(2) for n in range(2))
    Gi = G ** (-1)
    ED = {}
    for a_i, k_a in enumerate(QUAT_KEYS):
        M = mp.zeros(2, 2)
        for b_i, k_b in enumerate(QUAT_KEYS):
            M += Gi[b_i, a_i] * UNITS[k_b]
        ED[k_a] = M
    BLOCKS = [QJ, QI, QK]
    return I, QI, QJ, QK, EPS, UNITS, ED, BLOCKS


def higgs_dr_disjoint(tau):
    I = mp.mpc(0, 1)
    t2 = theta2_jtp(tau)
    t3 = theta3_jtp(tau)
    t4 = theta4_jtp(tau)
    eta3 = eta_pentagonal(tau) ** 3
    a, b, c = t2 ** 4, t3 ** 4, t4 ** 4
    return [
        -(t2 ** 2) * (b + c) / (24 * eta3),
        (t4 ** 2) * (a + b) / (24 * eta3),
        I * (t3 ** 2) * (a - c) / (24 * eta3),
    ]


def build_pairs12():
    seen = set()
    pairs = []
    for a in range(5):
        for b in range(5):
            if (a, b) == (0, 0):
                continue
            p = (Fr(a, 5), Fr(b, 5))
            if p not in seen:
                pairs.append(p)
                seen.add(p)
                seen.add(((-p[0]) % 1, (-p[1]) % 1))
    assert len(pairs) == 12
    return pairs


def is_odd_half_char(c):
    return (c[0] - HALF) % 1 == 0 and (c[1] - HALF) % 1 == 0


def precompute_channels_disjoint(tau, pairs12):
    I = mp.mpc(0, 1)
    t1p = 2 * mp.pi * (eta_pentagonal(tau) ** 3)
    q_th = mp.exp(I * mp.pi * tau)
    ew_tab = ewald_dual_table(tau)
    data = {}
    for p in pairs12:
        a_fr, b_fr = p
        sec_map = {}
        for sec in ("s1", "s2"):
            ql, qr = CHARGES[sec]
            x = (ql * a_fr, 2 * ql * b_fr)
            yy = (qr * a_fr, 2 * qr * b_fr)
            ap, am = x[0] + yy[0], x[0] - yy[0]
            bp, bm = (x[1] + yy[1]) / 2, (x[1] - yy[1]) / 2
            e = mp.exp(-2 * I * mp.pi * q2m(x[0]))
            kap = {"1": -I * e, "i": mp.mpf(-1), "j": -e, "k": I}
            cs = {"1": (ap + HALF, bp + HALF), "i": (ap + HALF, bp), "j": (ap, bp + HALF), "k": (ap, bp)}
            ds = {"1": (am + HALF, bm + HALF), "i": (am + HALF, bm), "j": (am, bm + HALF), "k": (am, bm)}
            ch_list = []
            for s in QUAT_KEYS:
                if is_odd_half_char(cs[s]) or is_odd_half_char(ds[s]):
                    continue
                R = (
                    kap[s]
                    * _th_char(q2m(cs[s][0]), q2m(cs[s][1]), tau)
                    * _th_char(q2m(ds[s][0]), q2m(ds[s][1]), tau)
                    / t1p
                )
                al_fr, be_fr = cs[s][0] - HALF, cs[s][1] - HALF
                z_w = q2m(al_fr) * tau + q2m(be_fr)
                xz = mp.pi * z_w
                a0 = 2 * I * mp.pi * q2m(al_fr) + mp.pi * mp.jtheta(1, xz, q_th, 1) / mp.jtheta(1, xz, q_th)
                c_s = c_s_ewald(al_fr, be_fr, ew_tab)
                ch_list.append((s, R, c_s, abs(a0) ** 2))
            sec_map[sec] = ch_list
        data[p] = sec_map
    return data


def build_B_blocks(c3_vec, ctx, conj_read: bool):
    _, QI, QJ, QK, EPS, _, _, BLOCKS = ctx
    S_mat = c3_vec[0] * QI + c3_vec[1] * QJ + c3_vec[2] * QK
    if conj_read:
        S_mat = EPS * S_mat.conjugate() * EPS.T
    return [[Ca.T * EPS * S_mat * Cb for Cb in BLOCKS] for Ca in BLOCKS]


def contract_Y(B_blocks, Mw):
    Y = mp.zeros(3, 3)
    for i_a in range(3):
        for i_b in range(3):
            B_ab = B_blocks[i_a][i_b]
            Y[i_a, i_b] = (
                B_ab[0, 0] * Mw[0, 0]
                + B_ab[0, 1] * Mw[0, 1]
                + B_ab[1, 0] * Mw[1, 0]
                + B_ab[1, 1] * Mw[1, 1]
            )
    return Y


def svd_mp_ascending(Y):
    """Independent SVD via mp.svd_c, returned in ascending order (small, mid, large)."""
    U_desc, S_desc, _ = mp.svd_c(Y)
    assert S_desc[0] >= S_desc[1] >= S_desc[2] >= 0
    sv_asc = [S_desc[2], S_desc[1], S_desc[0]]
    U_asc = mp.zeros(3, 3)
    for r in range(3):
        U_asc[r, 0] = U_desc[r, 2]
        U_asc[r, 1] = U_desc[r, 1]
        U_asc[r, 2] = U_desc[r, 0]
    return sv_asc, U_asc


def eval_frame_c_7vec(ch_data, pairs12, B1, B2, L_val, gamma_val, ctx, mode="t90", scramble=None):
    """Evaluate 7-vector of Frame C using mp.svd_c; optional unitary scrambling (U_L1, U_L2, U_R1, U_R2)."""
    _, _, _, _, _, _, ED, _ = ctx
    out = [mp.mpf(0)] * 7
    e2L = mp.exp(-2 * L_val)
    for p in pairs12:
        Ys = {}
        for sec, Bblk in (("s1", B1), ("s2", B2)):
            Mw = mp.zeros(2, 2)
            for s, R, c_s, a0_sq in ch_data[p][sec]:
                arg = 2 * mp.pi * L_val + c_s
                if mode == "t90":
                    arg = arg - mp.pi * a0_sq * e2L
                assert arg > 0, f"Non-positive norm arg={arg} at L={L_val}"
                Mw += ((arg ** gamma_val) * R) * ED[s]
            Ys[sec] = contract_Y(Bblk, Mw)
        Y1, Y2 = Ys["s1"], Ys["s2"]
        if scramble is not None:
            UL1, UL2, UR1, UR2 = scramble
            Y1 = UL1 * Y1 * UR1.H
            Y2 = UL2 * Y2 * UR2.H
        sv1, U1 = svd_mp_ascending(Y1)
        sv2, U2 = svd_mp_ascending(Y2)
        V = U1.H * U2
        v7 = [
            sv1[1] / sv1[2],
            sv1[0] / sv1[2],
            sv2[1] / sv2[2],
            sv2[0] / sv2[2],
            abs(V[0, 1]),
            abs(V[1, 2]),
            abs(V[0, 2]),
        ]
        for m in range(7):
            out[m] += v7[m] / 12
    return out


def max_diff(v1, v2):
    return max(abs(a - b) for a, b in zip(v1, v2))


def cayley_unitary_3x3(diag_ints, off_re_im):
    """Deterministic U(3) matrix via Cayley transform (I - i H)(I + i H)^(-1) of rational Hermitian H."""
    I = mp.mpc(0, 1)
    H = mp.zeros(3, 3)
    for k in range(3):
        H[k, k] = q2m(diag_ints[k])
    pairs = ((0, 1), (0, 2), (1, 2))
    for (r, c), (re_q, im_q) in zip(pairs, off_re_im):
        val = q2m(re_q) + I * q2m(im_q)
        H[r, c] = val
        H[c, r] = mp.conj(val)
    I3 = mp.eye(3)
    U = (I3 - I * H) * ((I3 + I * H) ** (-1))
    u_err = mp.mnorm(U.H * U - I3, "inf")
    assert u_err < mp.mpf(10) ** (-25), f"Unitarity error: {u_err}"
    return U


# ============================================================================
# 5. Main Cold-Room Referee Verification Suite
# ============================================================================
def run_referee():
    t_start = time.monotonic()
    verify_hygiene_self()

    # ------------------------------------------------------------------
    # 0. Disjoint Primitive Cross-Checks at 28 dps
    # ------------------------------------------------------------------
    mp.mp.dps = 28
    I = mp.mpc(0, 1)
    tau_chk = mp.mpc(q2m(Fr(23, 100)), q2m(Fr(137, 100)))
    q_chk = mp.exp(I * mp.pi * tau_chk)
    q2_chk = mp.exp(2 * I * mp.pi * tau_chk)

    eta_err = abs(eta_pentagonal(tau_chk) - mp.exp(I * mp.pi * tau_chk / 12) * mp.qp(q2_chk))
    th2_err = abs(theta2_jtp(tau_chk) - mp.jtheta(2, 0, q_chk))
    th3_err = abs(theta3_jtp(tau_chk) - mp.jtheta(3, 0, q_chk))
    th4_err = abs(theta4_jtp(tau_chk) - mp.jtheta(4, 0, q_chk))
    assert max(eta_err, th2_err, th3_err, th4_err) < mp.mpf(10) ** (-25)

    # Check wp_e2 against Laurent expansion 1/z^2 + sum a_n z^(2n) from Eisenstein E4/E6
    q_w, e2_w, pref_w = wp_e2_setup(tau_chk)
    _, _, a_wp_chk = frobenius_eisenstein(tau_chk, mp.mpf(0), m_max=40)
    z_small = mp.mpc(q2m(Fr(1, 30)), q2m(Fr(1, 25)))
    wp_direct = wp_e2_eval(z_small, tau_chk, q_w, e2_w, pref_w)
    wp_laurent = 1 / (z_small ** 2) + mp.fsum(a_wp_chk[n] * (z_small ** (2 * n)) for n in range(1, 21))
    wp_laurent_err = abs(wp_direct - wp_laurent)
    assert wp_laurent_err < mp.mpf(10) ** (-22), f"wp Laurent mismatch: {wp_laurent_err}"

    # Check 2D Ewald Epstein modular covariance: c_s(al, be; -1/tau) + 2 pi ln|tau| == c_s(be, -al; tau)
    ew_0 = ewald_dual_table(tau_chk)
    ew_S = ewald_dual_table(-1 / tau_chk)
    ew_cov_1 = abs(
        c_s_ewald(Fr(1, 5), Fr(2, 5), ew_S) + 2 * mp.pi * mp.log(abs(tau_chk)) - c_s_ewald(Fr(2, 5), Fr(-1, 5), ew_0)
    )
    ew_cov_0 = abs(
        c_s_ewald(Fr(0, 1), Fr(2, 5), ew_S) + 2 * mp.pi * mp.log(abs(tau_chk)) - c_s_ewald(Fr(2, 5), Fr(0, 1), ew_0)
    )
    assert max(ew_cov_1, ew_cov_0) < mp.mpf(10) ** (-25)

    # ------------------------------------------------------------------
    # 1. U1 (C05): Independent RK4 + e2-wp Lame Uniformization & Arc Checks
    # ------------------------------------------------------------------
    mp.mp.dps = 24
    tau_i = mp.mpc(0, 1)
    tau_om = mp.mpc(q2m(Fr(1, 2)), mp.sqrt(3) / 2)

    g_i = cusp_geometry_rk4(tau_i, mp.mpc(0, 0), nsteps=64, use_rich=True, bfs_depth=7, zs_frac=Fr(1, 25))
    g_i_alt = cusp_geometry_rk4(tau_i, mp.mpc(0, 0), nsteps=64, use_rich=True, bfs_depth=6, zs_frac=Fr(1, 18))
    g_om = cusp_geometry_rk4(tau_om, mp.mpc(0, 0), nsteps=64, use_rich=True, bfs_depth=7, zs_frac=Fr(1, 25))

    zs_indep_err = abs(g_i["L_2"] - g_i_alt["L_2"])
    bfs7_vs_6_err = abs(g_i["A_cusp"] - g_i_alt["A_cusp"])
    assert zs_indep_err < mp.mpf(10) ** (-11), f"Matching-radius sensitivity: {zs_indep_err}"
    assert bfs7_vs_6_err < mp.mpf(10) ** (-14), f"BFS depth 7 vs 6 mismatch: {bfs7_vs_6_err}"

    Ac_i, Lm_i, L2_i = g_i["A_cusp"], g_i["L_max"], g_i["L_2"]
    Ac_om, Lm_om, L2_om = g_om["A_cusp"], g_om["L_max"], g_om["L_2"]
    assert abs(Ac_i - 4 * mp.sqrt(2)) < mp.mpf(10) ** (-10), f"Ac_i err: {abs(Ac_i - 4*mp.sqrt(2))}"
    assert abs(Ac_om - 6) < mp.mpf(10) ** (-10), f"Ac_om err: {abs(Ac_om - 6)}"
    assert max(g_i["wronsk_err"], g_om["wronsk_err"]) < mp.mpf(10) ** (-10)
    assert max(g_i["parab_err"], g_om["parab_err"]) < mp.mpf(10) ** (-10)
    assert max(g_i["fuchs_im_err"], g_om["fuchs_im_err"]) < mp.mpf(10) ** (-10)

    id_err = max(
        abs((L2_i - Lm_i) - mp.pi * (1 - 2 / Ac_i)),
        abs((L2_om - Lm_om) - mp.pi * (1 - 2 / Ac_om)),
    )
    assert id_err < mp.mpf(10) ** (-20)

    # Generic modulus tau_a = 1/4 + (3/2)i: INDEPENDENT continuation to BOTH tau_a AND -1/tau_a
    tau_a = mp.mpc(q2m(Fr(1, 4)), q2m(Fr(3, 2)))
    tau_aS = -1 / tau_a
    tau_aM = -mp.conj(tau_a)
    c_a = continue_accessory_rk4(tau_a, tau_i, mp.mpc(0, 0), n_seg=4, nsteps=48)
    c_a = solve_accessory_rk4(tau_a, c_a, nsteps=64, use_rich=True)
    # Independent continuation from tau_i to tau_aS WITHOUT injecting tau_a^2 * c_a!
    c_aS_indep = continue_accessory_rk4(tau_aS, tau_i, mp.mpc(0, 0), n_seg=4, nsteps=56)
    c_aS_indep = solve_accessory_rk4(tau_aS, c_aS_indep, nsteps=64, use_rich=True)
    c_cov_err = abs(c_aS_indep - (tau_a ** 2) * c_a)
    assert c_cov_err < mp.mpf(10) ** (-8), f"Accessory covariance err: {c_cov_err}"

    c_aM = continue_accessory_rk4(tau_aM, tau_i, mp.mpc(0, 0), n_seg=4, nsteps=48)
    c_aM = solve_accessory_rk4(tau_aM, c_aM, nsteps=64, use_rich=True)

    g_a = cusp_geometry_rk4(tau_a, c_a, nsteps=64, use_rich=True, bfs_depth=7, zs_frac=Fr(1, 25))
    g_aS = cusp_geometry_rk4(tau_aS, c_aS_indep, nsteps=64, use_rich=True, bfs_depth=7, zs_frac=Fr(1, 25))
    g_aM = cusp_geometry_rk4(tau_aM, c_aM, nsteps=64, use_rich=True, bfs_depth=7, zs_frac=Fr(1, 25))
    assert max(g_a["fuchs_im_err"], g_aS["fuchs_im_err"], g_aM["fuchs_im_err"]) < mp.mpf(10) ** (-8)

    cov_S_err = abs(g_aS["L_2"] - (g_a["L_2"] + mp.log(abs(tau_a))))
    cov_M_err = abs(g_aM["L_2"] - g_a["L_2"])
    cov_end_err = max(cov_S_err, cov_M_err)
    assert cov_end_err < mp.mpf(10) ** (-9), f"End covariance err: {cov_end_err}"

    # Bottom-arc corner vs smooth L_ell at BOTH theta = 80 deg AND adversarial theta = 70 deg
    C_const = mp.euler + mp.log(mp.pi)

    def eval_arc_at_deg(deg_int: int):
        th_tgt = mp.pi * deg_int / 180
        # Track along |tau|=1 from 90 deg to deg_int for guaranteed branch continuity
        c_base = mp.mpc(0, 0)
        n_ang = 2 if deg_int < 80 else 1
        for step in range(1, n_ang + 1):
            th_s = mp.pi / 2 + (th_tgt - mp.pi / 2) * step / n_ang
            tau_s = mp.cos(th_s) + I * mp.sin(th_s)
            c_base = solve_accessory_rk4(tau_s, c_base, nsteps=56, use_rich=False)
        c_cur = c_base
        arc_lm = {}
        arc_l2 = {}
        for dr_num in (0, 1, 2, 4):
            r = mp.mpf(1) + mp.mpf(dr_num) / 100
            tau_r = r * (mp.cos(th_tgt) + I * mp.sin(th_tgt))
            c_cur = solve_accessory_rk4(tau_r, c_cur, nsteps=72, use_rich=False)
            gr = cusp_geometry_rk4(tau_r, c_cur, nsteps=96, use_rich=False, bfs_depth=6, zs_frac=Fr(1, 25))
            sh = mp.log(mp.im(tau_r)) / 2 - C_const
            arc_lm[dr_num] = gr["L_max"] + sh
            arc_l2[dr_num] = gr["L_2"] + sh
        r_lm_21 = (arc_lm[2] - arc_lm[0]) / (arc_lm[1] - arc_lm[0])
        r_lm_42 = (arc_lm[4] - arc_lm[0]) / (arc_lm[2] - arc_lm[0])
        r_l2_21 = (arc_l2[2] - arc_l2[0]) / (arc_l2[1] - arc_l2[0])
        r_l2_42 = (arc_l2[4] - arc_l2[0]) / (arc_l2[2] - arc_l2[0])
        for ell_fr in (Fr(1, 2), Fr(1, 1), Fr(2, 1), Fr(3, 1)):
            shift_ell = 2 * mp.pi * (q2m(Fr(1, 1) / ell_fr) - mp.mpf(1) / 2)
            d1 = (arc_l2[1] + shift_ell) - (arc_l2[0] + shift_ell)
            d2 = (arc_l2[2] + shift_ell) - (arc_l2[0] + shift_ell)
            assert abs(d2 / d1 - r_l2_21) < mp.mpf(10) ** (-18)
        return r_lm_21, r_lm_42, r_l2_21, r_l2_42

    arc80 = eval_arc_at_deg(80)
    arc70 = eval_arc_at_deg(70)
    assert abs(arc80[0] - 2) < mp.mpf(3) / 100 and abs(arc80[1] - 2) < mp.mpf(3) / 100
    assert abs(arc80[2] - 4) < mp.mpf(6) / 100 and abs(arc80[3] - 4) < mp.mpf(1) / 10
    assert abs(arc70[0] - 2) < mp.mpf(5) / 100 and abs(arc70[1] - 2) < mp.mpf(6) / 100
    assert abs(arc70[2] - 4) < mp.mpf(15) / 100 and abs(arc70[3] - 4) < mp.mpf(25) / 100

    # ------------------------------------------------------------------
    # 2. U2 (C06 Layer 1): Direct B1656 bil() 2D Clenshaw-Curtis for s='i' AND s='k'
    # ------------------------------------------------------------------
    mp.mp.dps = 28
    ctx = build_quat_algebra()
    _, QI, QJ, QK, EPS, UNITS, _, _ = ctx
    q_i = mp.exp(I * mp.pi * tau_i)
    q_2i = mp.exp(2 * I * mp.pi * tau_i)
    t1p_i = 2 * mp.pi * (eta_pentagonal(tau_i) ** 3)

    a_p, b_p = Fr(1, 5), Fr(2, 5)
    ql, qr = CHARGES["s1"]
    x_tw = (ql * a_p, 2 * ql * b_p)
    y_tw = (qr * a_p, 2 * qr * b_p)
    ap, am = x_tw[0] + y_tw[0], x_tw[0] - y_tw[0]
    bp, bm = (x_tw[1] + y_tw[1]) / 2, (x_tw[1] - y_tw[1]) / 2
    e_tw = mp.exp(-2 * I * mp.pi * q2m(x_tw[0]))
    kap_tw = {"1": -I * e_tw, "i": mp.mpf(-1), "j": -e_tw, "k": I}
    cs_tw = {"1": (ap + HALF, bp + HALF), "i": (ap + HALF, bp), "j": (ap, bp + HALF), "k": (ap, bp)}
    ds_tw = {"1": (am + HALF, bm + HALF), "i": (am + HALF, bm), "j": (am, bm + HALF), "k": (am, bm)}
    ax_m, bx_m = q2m(x_tw[0]), q2m(x_tw[1])
    ay_m, by_m = q2m(y_tw[0]), q2m(y_tw[1])

    R_map_all = {}
    EC_map_all = {}
    for s in ("i", "j", "k"):
        EC_map_all[s] = EPS * UNITS[s]
        R_map_all[s] = (
            kap_tw[s]
            * _th_char(q2m(cs_tw[s][0]), q2m(cs_tw[s][1]), tau_i)
            * _th_char(q2m(ds_tw[s][0]), q2m(ds_tw[s][1]), tau_i)
            / t1p_i
        )

    # Pointwise Szego check at producer z1 AND adversarial z2
    szego_err = mp.mpf(0)
    for z_pt in (
        mp.mpc(q2m(Fr(17, 100)), q2m(Fr(23, 100))),
        mp.mpc(q2m(Fr(-11, 100)), q2m(Fr(31, 100))),
    ):
        m00, m01, m10, m11 = eval_b1656_bil(ax_m, bx_m, ay_m, by_m, z_pt, tau_i, q_i, q_2i)
        t1z = mp.jtheta(1, mp.pi * z_pt, q_i)
        for s in ("i", "j", "k"):
            EC = EC_map_all[s]
            Ps = EC[0, 0] * m00 + EC[0, 1] * m01 + EC[1, 0] * m10 + EC[1, 1] * m11
            al_s, be_s = cs_tw[s][0] - HALF, cs_tw[s][1] - HALF
            w_s = q2m(al_s) * tau_i + q2m(be_s)
            K_sz = (
                mp.exp(2 * I * mp.pi * q2m(al_s) * z_pt)
                * t1p_i
                * mp.jtheta(1, mp.pi * (z_pt + w_s), q_i)
                / (t1z * mp.jtheta(1, mp.pi * w_s, q_i))
            )
            szego_err = max(szego_err, abs(Ps / R_map_all[s] - K_sz))
    assert szego_err < mp.mpf(10) ** (-24), f"Szego err: {szego_err}"

    # Independent Ewald c_s and a0 for s in ('i', 'k') at tau = i
    ew_i = ewald_dual_table(tau_i)
    chan_analyt = {}
    for s in ("i", "k"):
        al_s, be_s = cs_tw[s][0] - HALF, cs_tw[s][1] - HALF
        w_s = q2m(al_s) * tau_i + q2m(be_s)
        a0_s = 2 * I * mp.pi * q2m(al_s) + mp.pi * mp.jtheta(1, mp.pi * w_s, q_i, 1) / mp.jtheta(1, mp.pi * w_s, q_i)
        c_s_val = c_s_ewald(al_s, be_s, ew_i)
        chan_analyt[s] = (c_s_val, abs(a0_s) ** 2)

    # Exact 2D Clenshaw-Curtis quadrature directly from B1656 bil() for BOTH s='i' and s='k'
    EC_ik = {"i": EC_map_all["i"], "k": EC_map_all["k"]}
    R_ik = {"i": R_map_all["i"], "k": R_map_all["k"]}
    mp.mp.dps = 20
    L1_i = L2_i + mp.pi
    N_ex_2_map, marg_2 = exact_2d_horoball_norm_bil_cc(
        g_i["al"], g_i["be"], L2_i, ax_m, bx_m, ay_m, by_m, EC_ik, R_ik, nth=20, ns=24
    )
    N_ex_1_map, marg_1 = exact_2d_horoball_norm_bil_cc(
        g_i["al"], g_i["be"], L1_i, ax_m, bx_m, ay_m, by_m, EC_ik, R_ik, nth=24, ns=34
    )
    mp.mp.dps = 28

    u2_res = {}
    for s in ("i", "k"):
        c_s_val, a0_sq = chan_analyt[s]
        N_tr_2 = 2 * mp.pi * L2_i + c_s_val
        N_t90_2 = N_tr_2 - mp.pi * a0_sq * mp.exp(-2 * L2_i)
        N_tr_1 = 2 * mp.pi * L1_i + c_s_val
        N_t90_1 = N_tr_1 - mp.pi * a0_sq * mp.exp(-2 * L1_i)
        u2_res[s] = {
            "rel_tr_2": abs(N_tr_2 / N_ex_2_map[s] - 1),
            "rel_t90_2": abs(N_t90_2 / N_ex_2_map[s] - 1),
            "rel_tr_1": abs(N_tr_1 / N_ex_1_map[s] - 1),
            "rel_t90_1": abs(N_t90_1 / N_ex_1_map[s] - 1),
        }
        t90_2_lim = mp.mpf(10) ** (-5) if s == "i" else 2 * (mp.mpf(10) ** (-5))
        assert u2_res[s]["rel_t90_2"] < t90_2_lim
        assert u2_res[s]["rel_tr_2"] > 200 * u2_res[s]["rel_t90_2"]
        assert u2_res[s]["rel_tr_1"] < u2_res[s]["rel_tr_2"] / 400
        assert u2_res[s]["rel_t90_1"] < mp.mpf(10) ** (-9)
    assert marg_2 > mp.mpf(4) / 10 and marg_1 > marg_2

    # ------------------------------------------------------------------
    # 3. U1/U2/U3 Live 28-Digit Frame C Suite at BOTH tau_0 AND Adversarial tau_1
    # ------------------------------------------------------------------
    pairs12 = build_pairs12()

    def run_frame_c_suite(tau_base, L_base, check_h400: bool):
        tau_T = tau_base + 1
        tau_S = -1 / tau_base
        dL_S = mp.log(abs(tau_base))
        ch0 = precompute_channels_disjoint(tau_base, pairs12)
        chT = precompute_channels_disjoint(tau_T, pairs12)
        chS = precompute_channels_disjoint(tau_S, pairs12)
        DR0, DRT, DRS = higgs_dr_disjoint(tau_base), higgs_dr_disjoint(tau_T), higgs_dr_disjoint(tau_S)
        B1_0, B2_0 = build_B_blocks(DR0, ctx, True), build_B_blocks(DR0, ctx, False)
        B1_T, B2_T = build_B_blocks(DRT, ctx, True), build_B_blocks(DRT, ctx, False)
        B1_S, B2_S = build_B_blocks(DRS, ctx, True), build_B_blocks(DRS, ctx, False)

        def eval_mod(L_v, gam_v, mode="t90"):
            v0 = eval_frame_c_7vec(ch0, pairs12, B1_0, B2_0, L_v, gam_v, ctx, mode)
            vT = eval_frame_c_7vec(chT, pairs12, B1_T, B2_T, L_v, gam_v, ctx, mode)
            vS = eval_frame_c_7vec(chS, pairs12, B1_S, B2_S, L_v + dL_S, gam_v, ctx, mode)
            return v0, max(max_diff(v0, vT), max_diff(v0, vS))

        # C05 sweep ell in {1/2, 1, 2, 3}
        vecs = {}
        c05_err = mp.mpf(0)
        for ell_fr in (Fr(1, 2), Fr(1, 1), Fr(2, 1), Fr(3, 1)):
            L_ell = L_base + 2 * mp.pi * (q2m(Fr(1, 1) / ell_fr) - mp.mpf(1) / 2)
            v_e, e_e = eval_mod(L_ell, q2m(HALF), "t90")
            vecs[ell_fr] = v_e
            c05_err = max(c05_err, e_e)
        assert c05_err < mp.mpf(10) ** (-23), f"C05 mod err: {c05_err}"
        v_base = vecs[Fr(2, 1)]
        sep_2_1 = max_diff(v_base, vecs[Fr(1, 1)])
        sep_2_3 = max_diff(v_base, vecs[Fr(3, 1)])
        sep_2_h = max_diff(v_base, vecs[Fr(1, 2)])

        # C06 Layer 1: trunc vs t90 at ell=2 and ell=1
        v_tr2, err_tr2 = eval_mod(L_base, q2m(HALF), "trunc")
        v_tr1, _ = eval_mod(L_base + mp.pi, q2m(HALF), "trunc")
        assert err_tr2 < mp.mpf(10) ** (-23)
        sep_tr_2 = max_diff(v_base, v_tr2)
        sep_tr_1 = max_diff(vecs[Fr(1, 1)], v_tr1)

        # C06 Layer 2: gamma in {0, 1/2, 1}
        v_g0, err_g0 = eval_mod(L_base, mp.mpf(0), "t90")
        v_g1, err_g1 = eval_mod(L_base, mp.mpf(1), "t90")
        c06_err = max(err_g0, err_g1)
        assert c06_err < mp.mpf(10) ** (-23)
        sep_g0 = max_diff(v_base, v_g0)
        sep_g1 = max_diff(v_base, v_g1)

        # Roadmap Rule 5 Jacobian at DIFFERENT FD step h = 1/200
        def compute_jac(h_fd):
            vLp = eval_frame_c_7vec(ch0, pairs12, B1_0, B2_0, L_base + h_fd, q2m(HALF), ctx, "t90")
            vLm = eval_frame_c_7vec(ch0, pairs12, B1_0, B2_0, L_base - h_fd, q2m(HALF), ctx, "t90")
            vgp = eval_frame_c_7vec(ch0, pairs12, B1_0, B2_0, L_base, q2m(HALF) + h_fd, ctx, "t90")
            vgm = eval_frame_c_7vec(ch0, pairs12, B1_0, B2_0, L_base, q2m(HALF) - h_fd, ctx, "t90")
            tL = [(vLp[m] - vLm[m]) / (2 * h_fd) for m in range(7)]
            tg = [(vgp[m] - vgm[m]) / (2 * h_fd) for m in range(7)]
            nL = mp.sqrt(mp.fsum(a * a for a in tL))
            ng = mp.sqrt(mp.fsum(b * b for b in tg))
            cos_a = abs(mp.fsum(a * b for a, b in zip(tL, tg))) / (nL * ng)
            ang = mp.acos(min(mp.mpf(1), cos_a)) * 180 / mp.pi
            # Build 7x2 matrices for exact SVD ratios: raw, log-scaled [L*dL, g*dg], unit-normalized
            J_raw = mp.matrix([[tL[m], tg[m]] for m in range(7)])
            J_log = mp.matrix([[L_base * tL[m], q2m(HALF) * tg[m]] for m in range(7)])
            J_nrm = mp.matrix([[tL[m] / nL, tg[m] / ng] for m in range(7)])
            _, S_raw, _ = mp.svd_c(J_raw)
            _, S_log, _ = mp.svd_c(J_log)
            _, S_nrm, _ = mp.svd_c(J_nrm)
            return cos_a, ang, S_nrm[1] / S_nrm[0], S_log[1] / S_log[0], S_raw[1] / S_raw[0]

        cos_200, ang_200, sv_nrm, sv_log, sv_raw = compute_jac(q2m(Fr(1, 200)))
        ang_lim = ang_200
        ang_rich_err = mp.mpf(0)
        if check_h400:
            _, ang_400, _, _, _ = compute_jac(q2m(Fr(1, 400)))
            _, ang_lim, _, _, _ = compute_jac(q2m(Fr(1, 10000)))
            # Richardson O(h^2) extrapolation: (4*ang(h/2) - ang(h))/3 must hit infinitesimal limit < 1e-5 deg
            ang_rich = (4 * ang_400 - ang_200) / 3
            ang_rich_err = abs(ang_rich - ang_lim)
            assert ang_rich_err < mp.mpf(1) / 100000

        # Exact finite iso-slope pair: (L_base, 1/2) vs (2*L_base, 1)
        v_iso, err_iso = eval_mod(2 * L_base, mp.mpf(1), "t90")
        assert err_iso < mp.mpf(10) ** (-23)
        sep_iso = max_diff(v_base, v_iso)

        return {
            "ch0": ch0,
            "B1_0": B1_0,
            "B2_0": B2_0,
            "v_base": v_base,
            "v_ell1": vecs[Fr(1, 1)],
            "v_g1": v_g1,
            "c05_err": c05_err,
            "sep_2_1": sep_2_1,
            "sep_2_3": sep_2_3,
            "sep_2_h": sep_2_h,
            "sep_tr_2": sep_tr_2,
            "sep_tr_1": sep_tr_1,
            "c06_err": c06_err,
            "sep_g0": sep_g0,
            "sep_g1": sep_g1,
            "cos_ang": cos_200,
            "ang_deg": ang_200,
            "ang_lim": ang_lim,
            "ang_rich_err": ang_rich_err,
            "sv_nrm": sv_nrm,
            "sv_log": sv_log,
            "sv_raw": sv_raw,
            "err_iso": err_iso,
            "sep_iso": sep_iso,
        }

    tau_0 = mp.mpc(q2m(Fr(23, 100)), q2m(Fr(137, 100)))
    L_0 = q2m(Fr(5, 2))
    res0 = run_frame_c_suite(tau_0, L_0, check_h400=True)

    tau_1 = mp.mpc(q2m(Fr(-17, 100)), q2m(Fr(161, 100)))
    L_1 = q2m(Fr(27, 10))
    res1 = run_frame_c_suite(tau_1, L_1, check_h400=False)

    assert res0["sep_2_1"] > mp.mpf(8) / 100 and res0["sep_2_3"] > mp.mpf(5) / 100
    assert res0["sep_g0"] > mp.mpf(19) / 100 and res0["sep_g1"] > mp.mpf(12) / 100
    assert res0["cos_ang"] > mp.mpf(99) / 100 and res0["ang_deg"] > mp.mpf(2)
    assert res0["sv_nrm"] > mp.mpf(15) / 1000 and res0["sv_log"] > mp.mpf(15) / 1000
    assert res0["sep_iso"] > mp.mpf(5) / 1000

    assert res1["sep_2_1"] > mp.mpf(5) / 100 and res1["sep_2_3"] > mp.mpf(4) / 100
    assert res1["sep_g0"] > mp.mpf(10) / 100 and res1["sep_g1"] > mp.mpf(8) / 100
    assert res1["ang_deg"] > mp.mpf(1) and res1["sep_iso"] > mp.mpf(5) / 1000

    # ------------------------------------------------------------------
    # 4. Guardrail 3: Deterministic Unitary Basis-Scrambling Test at gamma=1 & ell=1
    # ------------------------------------------------------------------
    U_L = cayley_unitary_3x3(
        (Fr(1, 3), Fr(-2, 5), Fr(3, 7)),
        ((Fr(1, 2), Fr(-1, 3)), (Fr(-1, 4), Fr(2, 5)), (Fr(3, 8), Fr(1, 7))),
    )
    U_L_alt = cayley_unitary_3x3(
        (Fr(-1, 2), Fr(3, 4), Fr(-1, 5)),
        ((Fr(2, 3), Fr(1, 5)), (Fr(1, 7), Fr(-3, 5)), (Fr(-1, 3), Fr(2, 7))),
    )
    U_R1 = cayley_unitary_3x3(
        (Fr(2, 7), Fr(1, 4), Fr(-3, 5)),
        ((Fr(-2, 5), Fr(3, 4)), (Fr(1, 3), Fr(1, 6)), (Fr(-1, 2), Fr(-2, 9))),
    )
    U_R2 = cayley_unitary_3x3(
        (Fr(-3, 8), Fr(2, 3), Fr(1, 9)),
        ((Fr(3, 5), Fr(-1, 2)), (Fr(-2, 7), Fr(4, 9)), (Fr(1, 4), Fr(-3, 7))),
    )

    v0_g1_scr = eval_frame_c_7vec(
        res0["ch0"], pairs12, res0["B1_0"], res0["B2_0"], L_0, mp.mpf(1), ctx, "t90", (U_L, U_L, U_R1, U_R2)
    )
    v0_ell1_scr = eval_frame_c_7vec(
        res0["ch0"], pairs12, res0["B1_0"], res0["B2_0"], L_0 + mp.pi, q2m(HALF), ctx, "t90", (U_L, U_L, U_R1, U_R2)
    )
    v1_g1_scr = eval_frame_c_7vec(
        res1["ch0"], pairs12, res1["B1_0"], res1["B2_0"], L_1, mp.mpf(1), ctx, "t90", (U_L, U_L, U_R1, U_R2)
    )
    scr_err_g1 = max_diff(res0["v_g1"], v0_g1_scr)
    scr_err_ell1 = max_diff(res0["v_ell1"], v0_ell1_scr)
    scr_err_t1_g1 = max_diff(res1["v_g1"], v1_g1_scr)
    scr_max_err = max(scr_err_g1, scr_err_ell1, scr_err_t1_g1)
    assert scr_max_err < mp.mpf(10) ** (-24), f"Unitary scrambling err: {scr_max_err}"

    # Negative control: mismatched left unitaries (U_L != U_L_alt) preserve SV ratios but break mixings
    v0_badL = eval_frame_c_7vec(
        res0["ch0"], pairs12, res0["B1_0"], res0["B2_0"], L_0, mp.mpf(1), ctx, "t90", (U_L, U_L_alt, U_R1, U_R2)
    )
    badL_sv_err = max_diff(res0["v_g1"][:4], v0_badL[:4])
    badL_mix_shift = max_diff(res0["v_g1"][4:], v0_badL[4:])
    assert badL_sv_err < mp.mpf(10) ** (-24) and badL_mix_shift > mp.mpf(5) / 100

    elapsed = time.monotonic() - t_start

    # ------------------------------------------------------------------
    # 5. Structured Referee Output
    # ------------------------------------------------------------------
    print(f"REF PRIMITIVES: eta_err={mp.nstr(eta_err, 4)} th2_err={mp.nstr(th2_err, 4)} wp_laurent_err={mp.nstr(wp_laurent_err, 4)} ewald_cov_err={mp.nstr(max(ew_cov_1, ew_cov_0), 4)}")
    print(f"REF U1(cusps): Ac_i={mp.nstr(Ac_i, 12)} Ac_om={mp.nstr(Ac_om, 12)} Lm_i={mp.nstr(Lm_i, 10)} L2_i={mp.nstr(L2_i, 10)} Lm_om={mp.nstr(Lm_om, 10)} L2_om={mp.nstr(L2_om, 10)} id_err={mp.nstr(id_err, 4)}")
    print(f"REF U1(cov): c_cov_err={mp.nstr(c_cov_err, 4)} cov_S_err={mp.nstr(cov_S_err, 4)} cov_M_err={mp.nstr(cov_M_err, 4)} zs_indep_err={mp.nstr(zs_indep_err, 4)} bfs7_diff={mp.nstr(bfs7_vs_6_err, 4)}")
    print(f"REF U1(arc80): Lmax=({mp.nstr(arc80[0], 6)},{mp.nstr(arc80[1], 6)}) Lell=({mp.nstr(arc80[2], 6)},{mp.nstr(arc80[3], 6)})")
    print(f"REF U1(arc70): Lmax=({mp.nstr(arc70[0], 6)},{mp.nstr(arc70[1], 6)}) Lell=({mp.nstr(arc70[2], 6)},{mp.nstr(arc70[3], 6)})")
    print(f"REF U2(bil-s=i): szego_err={mp.nstr(szego_err, 4)} rel_tr_2={mp.nstr(u2_res['i']['rel_tr_2'], 6)} rel_t90_2={mp.nstr(u2_res['i']['rel_t90_2'], 6)} rel_tr_1={mp.nstr(u2_res['i']['rel_tr_1'], 6)} rel_t90_1={mp.nstr(u2_res['i']['rel_t90_1'], 6)}")
    print(f"REF U2(bil-s=k): rel_tr_2={mp.nstr(u2_res['k']['rel_tr_2'], 6)} rel_t90_2={mp.nstr(u2_res['k']['rel_t90_2'], 6)} rel_tr_1={mp.nstr(u2_res['k']['rel_tr_1'], 6)} rel_t90_1={mp.nstr(u2_res['k']['rel_t90_1'], 6)}")
    print(f"REF FC(tau0): c05_err={mp.nstr(res0['c05_err'], 4)} sep_2_1={mp.nstr(res0['sep_2_1'], 6)} sep_2_3={mp.nstr(res0['sep_2_3'], 6)} sep_2_h={mp.nstr(res0['sep_2_h'], 6)} tr_vs_t90_2={mp.nstr(res0['sep_tr_2'], 6)} tr_vs_t90_1={mp.nstr(res0['sep_tr_1'], 6)}")
    print(f"REF U3(tau0): c06_err={mp.nstr(res0['c06_err'], 4)} sep_g0={mp.nstr(res0['sep_g0'], 6)} sep_g1={mp.nstr(res0['sep_g1'], 6)} ang_h200={mp.nstr(res0['ang_deg'], 6)} ang_lim={mp.nstr(res0['ang_lim'], 6)} rich_err={mp.nstr(res0['ang_rich_err'], 4)} sv_nrm={mp.nstr(res0['sv_nrm'], 6)} sv_log={mp.nstr(res0['sv_log'], 6)} sv_raw={mp.nstr(res0['sv_raw'], 6)} sep_iso={mp.nstr(res0['sep_iso'], 6)}")
    print(f"REF FC(tau1): c05_err={mp.nstr(res1['c05_err'], 4)} sep_2_1={mp.nstr(res1['sep_2_1'], 6)} sep_2_3={mp.nstr(res1['sep_2_3'], 6)} sep_2_h={mp.nstr(res1['sep_2_h'], 6)} tr_vs_t90_2={mp.nstr(res1['sep_tr_2'], 6)}")
    print(f"REF U3(tau1): c06_err={mp.nstr(res1['c06_err'], 4)} sep_g0={mp.nstr(res1['sep_g0'], 6)} sep_g1={mp.nstr(res1['sep_g1'], 6)} ang_deg={mp.nstr(res1['ang_deg'], 6)} sv_nrm={mp.nstr(res1['sv_nrm'], 6)} sv_log={mp.nstr(res1['sv_log'], 6)} sv_raw={mp.nstr(res1['sv_raw'], 6)} sep_iso={mp.nstr(res1['sep_iso'], 6)}")
    print(f"REF SCRAMBLE: g1_t0={mp.nstr(scr_err_g1, 4)} ell1_t0={mp.nstr(scr_err_ell1, 4)} g1_t1={mp.nstr(scr_err_t1_g1, 4)} neg_sv={mp.nstr(badL_sv_err, 4)} neg_mix={mp.nstr(badL_mix_shift, 5)}")
    print(f"REF VERDICT: ALL_CHECKS_PASSED | elapsed_s={elapsed:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(run_referee())
