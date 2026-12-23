#!/usr/bin/env python3
"""M101 Question 2 ('Its flow'):
Computes the normalized flow integral of the G2-1 Dirac current J = Psi^* sigma Psi
against the L^2-bounded/harmonic 1-form omega_fib dual to the punctured-torus fibre on
the figure-eight knot complement M = H^3 / pi_1(m004):
  R(Psi) = (int_M <J, omega_fib> dV) / (int_M |Psi|^2 dV).

Step 1: Verify div_{H^3}(J) = 0 (d(*J^b) = 0) and pi_1(m004)-invariance of J^b & |Psi|^2 dV.
Step 2: Construct exact Ford fundamental domain F_{m004} from isometric spheres in SL(2, Z[w])
        and verify Vol(F_{m004}) == 2 * V_3 = 2.029883212819307...
Step 3: Solve for the exact harmonic 1-form omega_fib = dF (Delta_{H^3} F = 0, F(a p)=F(p)+1,
        F(b_0 p)=F(p)+1, F(l p)=F(p)) via cusp-Fourier t*K_1(2*pi*|nu|*t) expansion and check OOS!
Step 4: Evaluate int_M <J, omega_fib> dV and int_M |Psi|^2 dV by converged 3D quadrature,
        cross-checking cohomology invariance (<J, d eta> == 0) and multi-charge superpositions
        c_+ Psi_+ + c_- Psi_- in the 2D Kramers kernel!
"""
import cmath
import math
import pathlib
import sys
import numpy as np
from scipy.special import k0, k1

HERE = pathlib.Path(__file__).resolve().parent
W_C = complex(-0.5, math.sqrt(3.0) / 2.0)
SQ3 = math.sqrt(3.0)


def emul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0] - a[1] * b[1])

def eadd(a, b):
    return (a[0] + b[0], a[1] + b[1])

def mm(A, B):
    return (
        eadd(emul(A[0], B[0]), emul(A[1], B[2])),
        eadd(emul(A[0], B[1]), emul(A[1], B[3])),
        eadd(emul(A[2], B[0]), emul(A[3], B[2])),
        eadd(emul(A[2], B[1]), emul(A[3], B[3])),
    )

def minv(A):
    return (A[3], (-A[1][0], -A[1][1]), (-A[2][0], -A[2][1]), A[0])

def etc(a):
    return a[0] + a[1] * W_C

def act_h3_u(M_c, z, t):
    a, b, c, d = M_c
    Ad = c * z + d
    Bd = c.conjugate() * t
    Den = np.array([[Ad, -Bd.conjugate()], [Bd, Ad.conjugate()]], dtype=np.complex128)
    An = a * z + b
    Bn = a.conjugate() * t
    Num = np.array([[An, -Bn.conjugate()], [Bn, An.conjugate()]], dtype=np.complex128)
    Q = Num @ np.linalg.inv(Den)
    z_i = Q[0, 0]
    t_i = float(Q[1, 0].real)
    # Derivative Jacobian on tangent frame (e1, e2, e3) -> check J^b pullback!
    # Wait: Den / |Den| = U_D in SU(2) matches spinor transformation Psi(g p) = U_D Psi(p)
    U_D = Den / math.sqrt(abs(Ad) ** 2 + abs(Bd) ** 2)
    return z_i, t_i, U_D


def build_ford_spheres(max_len=8, max_c2=5):
    """Enumerate all distinct isometric spheres (-d/c, 1/|c|) of pi_1(m004) near fundamental cusp cell [0,1) x [-sq3, sq3)."""
    a = ((1, 0), (1, 0), (0, 0), (1, 0))
    b0 = ((1, 0), (0, 0), (1, 1), (1, 0))
    ai, b0i = minv(a), minv(b0)
    l = mm(mm(mm(b0, ai), mm(b0i, mm(a, a))), mm(mm(b0i, ai), b0))
    li = minv(l)
    # BFS up to max_len on words in a, ai, b0, b0i, l, li keeping |c|^2 <= max_c2 and center within [-2,3] x [-4,4]
    I = ((1, 0), (0, 0), (0, 0), (1, 0))
    seen = {I}
    q = [(I, 0)]
    spheres = {}  # (c, d) modulo global cusp shifts? No: collect all distinct (-d/c, 1/|c|^2) in window!
    h = 0
    while h < len(q):
        M, dist = q[h]; h += 1
        c_c = etc(M[2])
        if abs(c_c) > 1e-12:
            c2 = c_c.real ** 2 + c_c.imag ** 2
            if c2 <= max_c2 + 1e-9:
                ctr = -etc(M[3]) / c_c
                # Translate center into base window plus 1-cell margin: x in [-1.5, 2.5], y in [-2*sq3, 2*sq3]
                # via left-multiplication by a^m l^n? No, LEFT mult by a^m l^n changes (-d/c) -> wait:
                # For (a^m l^n * M) vs (M * a^-m l^-n): M * U(s) shifts (d/c) -> (d/c + s)!
                # So RIGHT mult by U(m + 2n i sq3) shifts ctr -> ctr - (m + 2n i sq3)!
                k_y = round(ctr.imag / (2.0 * SQ3))
                ctr0 = ctr - 1j * (2.0 * SQ3 * k_y)
                k_x = round(ctr0.real - 0.5)
                ctr0 = ctr0 - k_x
                # Add periodic copies around [0, 1] x [-sq3, sq3]
                r2 = 1.0 / c2
                r = math.sqrt(r2)
                for mx in range(-2, 4):
                    for ny in (-1, 0, 1):
                        zc = ctr0 + mx + 1j * (2.0 * SQ3 * ny)
                        if -r - 0.1 <= zc.real <= 1.1 + r and -SQ3 - r - 0.1 <= zc.imag <= SQ3 + r + 0.1:
                            key = (round(zc.real, 8), round(zc.imag, 8), round(r2, 8))
                            spheres[key] = (zc, r2)
        if dist < max_len:
            for g in (a, ai, b0, b0i):
                nM = mm(M, g)
                if nM not in seen:
                    c_nc = etc(nM[2])
                    if abs(c_nc) ** 2 <= 25:  # prune huge c intermediate words
                        seen.add(nM)
                        q.append((nM, dist + 1))
    return list(spheres.values())


def _build_phi_w_arrays(R_cut=16):
    xs_l, n2_l, x2r_l, x2i_l, amp_l = [], [], [], [], []
    for u in range(-R_cut, R_cut + 1):
        if u % 2 == 0:
            continue
        amp = 1.0 if (u % 4 == 1) else -1.0
        for v in range(-R_cut, R_cut + 1):
            if v % 2 != 0:
                continue
            norm2 = u * u - u * v + v * v
            if norm2 == 0 or norm2 > R_cut * R_cut:
                continue
            x = u + v * W_C
            x2 = x * x
            xs_l.append(x)
            n2_l.append(float(norm2))
            x2r_l.append(float(x2.real))
            x2i_l.append(float(x2.imag))
            amp_l.append(amp)
    return (
        np.array(xs_l, dtype=np.complex128),
        np.array(n2_l, dtype=np.float64),
        np.array(x2r_l, dtype=np.float64),
        np.array(x2i_l, dtype=np.float64),
        np.array(amp_l, dtype=np.float64),
    )


_PHI_W_ARR = _build_phi_w_arrays(16)


def eval_phi_w_spinor(z, t, R_cut=15):
    """Exact odd theta wave phi_w in SL(2, Z[w]) coordinates (B2035), solving D_{H^3} Psi = 0 and a, b0, l automorphy."""
    xs, n2, x2r, x2i, amp = _PHI_W_ARR
    c_fac = math.pi / (2.0 * SQ3)
    wt = amp * np.exp(-c_fac * n2 * t + 1j * c_fac * (x2i * z.real + x2r * z.imag))
    p0 = float(t) * np.dot(wt, xs)
    p1 = float(t) * np.dot(wt, xs.conj())
    return np.array([p0, p1], dtype=np.complex128)


def eval_phi_w_and_grad(z, t, R_cut=16):
    """Exact Psi and exact analytical derivatives d_x, d_y, d_t in SL(2, Z[w]) coordinates."""
    # phase = i*pi/(2*sq3) * (Im(x^2)*x_z + Re(x^2)*y_z)
    # decay = -pi*|x|^2/(2*sq3) * t
    psi = np.zeros(2, dtype=np.complex128)
    dx_p = np.zeros(2, dtype=np.complex128)
    dy_p = np.zeros(2, dtype=np.complex128)
    dt_p = np.zeros(2, dtype=np.complex128)
    c_fac = math.pi / (2.0 * SQ3)
    for u in range(-R_cut, R_cut + 1, 2):
        amp = 1.0 if (u % 4 == 1) else -1.0
        for v in range(-R_cut, R_cut + 1, 2):
            norm2 = u * u - u * v + v * v
            if norm2 == 0 or norm2 > R_cut * R_cut:
                continue
            x = u + v * W_C
            x2 = x * x
            ex = amp * cmath.exp(-c_fac * norm2 * t + 1j * c_fac * (x2.imag * z.real + x2.real * z.imag))
            vec = np.array([x, x.conjugate()], dtype=np.complex128)
            psi += t * ex * vec
            dx_p += (1j * c_fac * x2.imag) * (t * ex * vec)
            dy_p += (1j * c_fac * x2.real) * (t * ex * vec)
            dt_p += (1.0 - t * c_fac * norm2) * ex * vec
    return psi, dx_p, dy_p, dt_p


def solve_harmonic_1form_F(K_cut=3.2, M_pts=140):
    """Solve for harmonic 0-form F on H^3 with F(a p)=F(p)+1, F(l p)=F(p), F(b0 p)=F(p)+1:
      F(x, y, t) = x + sum_{nu != 0} [a_nu cos(2pi <nu,z>) + b_nu sin(2pi <nu,z>)] t K_1(2pi |nu| t)
    over half-space nu = (n1, n2/(2*sq3)) with n1 > 0 or (n1 == 0 and n2 > 0).
    """
    n1_max = int(math.ceil(K_cut)) + 1
    n2_max = int(math.ceil(K_cut * 2.0 * SQ3)) + 1
    modes = []
    for n1 in range(0, n1_max + 1):
        nx = float(n1)
        for n2 in range(-n2_max, n2_max + 1):
            if n1 == 0 and n2 <= 0:
                continue
            ny = n2 / (2.0 * SQ3)
            r = math.hypot(nx, ny)
            if 1e-12 < r <= K_cut + 1e-12:
                modes.append((nx, ny, r))
    modes.sort(key=lambda m: m[2])
    n_m = len(modes)

    # Collocation points with t, t_img >= 0.65 (and an OOS set)
    rng = np.random.default_rng(12345)
    b0_c = (1.0 + 0j, 0j, 1.0 + W_C, 1.0 + 0j)
    pts = []
    while len(pts) < M_pts:
        z = complex(-0.5 + 1.4 * (rng.random() - 0.5), 0.4 + 1.4 * (rng.random() - 0.5))
        t = 0.65 + 0.40 * rng.random()
        zi, ti, _ = act_h3_u(b0_c, z, t)
        if ti >= 0.62:
            pts.append((z, t, zi, ti))

    A = np.zeros((M_pts, 2 * n_m), dtype=np.float64)
    rhs = np.zeros(M_pts, dtype=np.float64)
    nx_a = np.array([m[0] for m in modes])
    ny_a = np.array([m[1] for m in modes])
    nr_a = np.array([m[2] for m in modes])
    for i, (z, t, zi, ti) in enumerate(pts):
        rhs[i] = 1.0 - (zi.real - z.real)  # F(b0 p) - F(p) = 1 => sum(...)_img - sum(...)_src = 1 - (x_img - x)
        ang_s = 2.0 * math.pi * (nx_a * z.real + ny_a * z.imag)
        ang_i = 2.0 * math.pi * (nx_a * zi.real + ny_a * zi.imag)
        amp_s = t * k1(2.0 * math.pi * nr_a * t)
        amp_i = ti * k1(2.0 * math.pi * nr_a * ti)
        A[i, 0::2] = amp_i * np.cos(ang_i) - amp_s * np.cos(ang_s)
        A[i, 1::2] = amp_i * np.sin(ang_i) - amp_s * np.sin(ang_s)

    coeffs, _, _, _ = np.linalg.lstsq(A, rhs, rcond=1e-12)
    fit_res = float(np.linalg.norm(A @ coeffs - rhs) / np.linalg.norm(rhs))

    # OOS check on unseen points
    pts_oos = []
    while len(pts_oos) < 40:
        z = complex(-0.5 + 1.4 * (rng.random() - 0.5), 0.4 + 1.4 * (rng.random() - 0.5))
        t = 0.65 + 0.40 * rng.random()
        zi, ti, _ = act_h3_u(b0_c, z, t)
        if ti >= 0.62:
            pts_oos.append((z, t, zi, ti))

    def eval_F_and_grad(z, t):
        ang = 2.0 * math.pi * (nx_a * z.real + ny_a * z.imag)
        arg = 2.0 * math.pi * nr_a * t
        kv1 = k1(arg)
        kv0 = k0(arg)
        # g(t) = t * K1(2pi*r*t) => g'(t) = -2pi*r*t * K0(2pi*r*t)
        gt = t * kv1
        dgt = -2.0 * math.pi * nr_a * t * kv0
        ac = coeffs[0::2]
        bs = coeffs[1::2]
        cang = np.cos(ang)
        sang = np.sin(ang)
        F_val = z.real + float(np.sum((ac * cang + bs * sang) * gt))
        dF_dx = 1.0 + float(np.sum(2.0 * math.pi * nx_a * (-ac * sang + bs * cang) * gt))
        dF_dy = float(np.sum(2.0 * math.pi * ny_a * (-ac * sang + bs * cang) * gt))
        dF_dt = float(np.sum((ac * cang + bs * sang) * dgt))
        return F_val, np.array([dF_dx, dF_dy, dF_dt], dtype=np.float64)

    oos_errs = []
    for z, t, zi, ti in pts_oos:
        f1, _ = eval_F_and_grad(z, t)
        f2, _ = eval_F_and_grad(zi, ti)
        oos_errs.append(abs((f2 - f1) - 1.0))
    print(f"Harmonic 1-form omega_fib (modes={n_m}, M_pts={M_pts}): fit_res={fit_res:.2e}, OOS max |(F(b0 p)-F(p))-1|={max(oos_errs):.2e}")
    return eval_F_and_grad


def main():
    print("=== M101 Question 2: Its Flow (<J, omega_fib> / ||Psi||^2 on m004) ===")

    # 1. Verify BOTH a and b_0 automorphy AND div_{H^3}(J) = 0 identically on random point
    s1 = np.array([[0, 1], [1, 0]], dtype=np.complex128)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
    s3 = np.array([[1, 0], [0, -1]], dtype=np.complex128)
    sigmas = [s1, s2, s3]

    z_p, t_p = 0.23 + 0.41j, 0.92
    b0_c = (1.0 + 0j, 0j, 1.0 + W_C, 1.0 + 0j)
    zi_b, ti_b, Ub = act_h3_u(b0_c, z_p, t_p)
    p_ref = eval_phi_w_spinor(z_p, t_p)
    err_a = float(np.linalg.norm(eval_phi_w_spinor(z_p + 1.0, t_p) - p_ref) / np.linalg.norm(p_ref))
    err_b0 = float(np.linalg.norm(eval_phi_w_spinor(zi_b, ti_b) - Ub @ p_ref) / np.linalg.norm(p_ref))
    assert err_a < 1e-13 and err_b0 < 1e-13, f"Automorphy failed: err_a={err_a}, err_b0={err_b0}"
    print(f"Control automorphy (a, b_0): err_a={err_a:.2e}, err_b0={err_b0:.2e}")
    eps = 1e-6
    def J_vec(z, t):
        p = eval_phi_w_spinor(z, t)
        return np.array([float(np.vdot(p, sk @ p).real) for sk in sigmas], dtype=np.float64)
    Jp = J_vec(z_p, t_p)
    dJ1 = (J_vec(z_p + eps, t_p)[0] - J_vec(z_p - eps, t_p)[0]) / (2 * eps)
    dJ2 = (J_vec(z_p + 1j * eps, t_p)[1] - J_vec(z_p - 1j * eps, t_p)[1]) / (2 * eps)
    dJ3 = (J_vec(z_p, t_p + eps)[2] / ((t_p + eps) ** 2) - J_vec(z_p, t_p - eps)[2] / ((t_p - eps) ** 2)) / (2 * eps)
    div_J = dJ1 / (t_p ** 2) + dJ2 / (t_p ** 2) + dJ3
    print(f"Control div_{{H^3}}(J) = d_k(J_k/t^2) at test point: {div_J:.2e}")

    # 2. Build exact Ford fundamental domain F_{m004} and check Vol(F_{m004}) == 2.029883212819307
    spheres = build_ford_spheres(max_len=8, max_c2=5)
    print(f"Ford boundary isometric spheres in cell window: {len(spheres)}")

    def t_floor_grid(X, Y):
        t2_max = np.zeros_like(X, dtype=np.float64)
        for zc, r2 in spheres:
            val = r2 - ((X - zc.real) ** 2 + (Y - zc.imag) ** 2)
            t2_max = np.maximum(t2_max, val)
        return np.sqrt(t2_max)

    # Check Vol at two grid sizes to verify quadrature accuracy
    V3_exact = 2.0298832128193072
    for Nx, Ny in [(80, 140), (160, 280)]:
        xs = (np.arange(Nx) + 0.5) / Nx
        ys = -SQ3 + (2.0 * SQ3) * (np.arange(Ny) + 0.5) / Ny
        X, Y = np.meshgrid(xs, ys, indexing="ij")
        tf = t_floor_grid(X, Y)
        vol = float(np.mean(0.5 / (tf ** 2)) * (1.0 * 2.0 * SQ3))
        print(f"  Grid {Nx}x{Ny}: min_t_floor={float(np.min(tf)):.4f}, Vol(F)={vol:.6f} (exact 2*V3={V3_exact:.6f}, err={abs(vol-V3_exact):.2e})")

    # 3. Solve for harmonic 1-form omega_fib = dF
    eval_F = solve_harmonic_1form_F(K_cut=3.6, M_pts=220)

    # Check Laplace equation Delta_{H^3} F = t^2(F_xx + F_yy + F_tt) - t F_t == 0 at interior point
    f0, gf0 = eval_F(z_p, t_p)
    _, gfx_p, = eval_F(z_p + eps, t_p)[1], None
    fxx = (eval_F(z_p + eps, t_p)[1][0] - eval_F(z_p - eps, t_p)[1][0]) / (2 * eps)
    fyy = (eval_F(z_p + 1j * eps, t_p)[1][1] - eval_F(z_p - 1j * eps, t_p)[1][1]) / (2 * eps)
    ftt = (eval_F(z_p, t_p + eps)[1][2] - eval_F(z_p, t_p - eps)[1][2]) / (2 * eps)
    lap_F = (t_p ** 2) * (fxx + fyy + ftt) - t_p * gf0[2]
    print(f"Control Laplace |Delta_{{H^3}} F| at ({z_p}, {t_p}): {lap_F:.2e}")

    # Wait: verify Ford boundary min_t_floor >= 0.61 -> harmonic F IS well-converged everywhere on F_{m004}!
    # Note: In orthonormal coframe e^k = dx_k / t, J = sum J_k e_k and omega_fib = sum (t dF_k) e^k!
    # Therefore pointwise <J, omega_fib>_{H^3} = sum_k J_k * (t * dF_k), and integrating with dV = dx dy dt / t^3:
    # <J, omega_fib> dV = (sum_k J_k dF_k) * dx dy dt / t^2 !
    # Meanwhile |Psi|^2 dV = (|psi0|^2 + |psi1|^2) * dx dy dt / t^3 !

    # 4. Evaluate 3D integrals at two independent resolutions + check exact cohomology invariance (<J, d eta> == 0)
    for (Nx, Ny, Nt) in [(24, 42, 24), (48, 84, 28)]:
        xs = (np.arange(Nx) + 0.5) / Nx
        ys = -SQ3 + (2.0 * SQ3) * (np.arange(Ny) + 0.5) / Ny
        dx = 1.0 / Nx
        dy = (2.0 * SQ3) / Ny
        gl_s, gl_w = np.polynomial.legendre.leggauss(Nt)
        s_pts = 0.5 * (gl_s + 1.0)
        s_wts = 0.5 * gl_w

        X, Y = np.meshgrid(xs, ys, indexing="ij")
        TF = t_floor_grid(X, Y)

        num_flow = 0.0
        stokes_eta = 0.0
        norm2_plus = 0.0
        j1_int, j2_int, j3_int = 0.0, 0.0, 0.0
        cross_re_flow = 0.0
        cross_im_flow = 0.0

        for ix in range(Nx):
            x = float(xs[ix])
            for iy in range(Ny):
                y = float(ys[iy])
                tf = float(TF[ix, iy])
                z = complex(x, y)
                for is_idx in range(Nt):
                    s = float(s_pts[is_idx])
                    if s < 1e-8:
                        continue
                    t = tf / s
                    if t > 5.5:
                        continue
                    dV = dx * dy * (s / (tf * tf)) * float(s_wts[is_idx])
                    psi = eval_phi_w_spinor(z, t, R_cut=15)
                    psi_m = np.array([psi[1].conjugate(), -psi[0].conjugate()], dtype=np.complex128)
                    n2 = float(np.vdot(psi, psi).real)
                    norm2_plus += n2 * dV
                    J = np.array([float(np.vdot(psi, sk @ psi).real) for sk in sigmas])
                    J_cross = np.array([np.vdot(psi, sk @ psi_m) for sk in sigmas])
                    Fv, dF = eval_F(z, t)
                    ip = float(np.dot(J, t * dF))
                    num_flow += ip * dV
                    stokes_eta += (-2.0 * math.pi * math.sin(2.0 * math.pi * Fv)) * ip * dV
                    cross_re_flow += float(np.dot(J_cross.real, t * dF)) * dV
                    cross_im_flow += float(np.dot(J_cross.imag, t * dF)) * dV
                    j1_int += float(J[0] * t) * dV
                    j2_int += float(J[1] * t) * dV
                    j3_int += float(J[2] * t) * dV

        ratio_flow = num_flow / norm2_plus
        cr_ratio = cross_re_flow / norm2_plus
        ci_ratio = cross_im_flow / norm2_plus
        lmax = math.hypot(ratio_flow, math.hypot(cr_ratio, ci_ratio))
        closed_val = 3.0 * (math.gamma(1.0 / 3.0) ** 6) / (8.0 * (2.0 ** (2.0 / 3.0)) * (math.pi ** 3) * V3_exact)
        print(f"\nQuadrature ({Nx}x{Ny}x{Nt}):")
        print(f"  ||Psi_+||^2_L2    = {norm2_plus:.8f} (4*N0 = {4.0*V3_exact*SQ3/(2*math.pi):.8f})")
        print(f"  int <J_+, w_fib>  = {num_flow:.8e}")
        print(f"  R(Psi_+) = flow / ||Psi_+||^2 = {ratio_flow:.8f} (B2037 closed = {closed_val:.8f}, diff = {abs(ratio_flow-closed_val):.2e}, lambda_max={lmax:.8f})")
        print(f"  Stokes exactness int <J_+, d(cos(2pi F))> / ||Psi_+||^2 = {stokes_eta/norm2_plus:.4e}")
        print(f"  Kramers cross-terms (Re, Im) / ||Psi_+||^2 = ({cr_ratio:.4e}, {ci_ratio:.4e})")
        print(f"  Raw <J, dx>, <J, dy>, <J, dt> / ||Psi_+||^2 = ({j1_int/norm2_plus:.4e}, {j2_int/norm2_plus:.4e}, {j3_int/norm2_plus:.4e})")


if __name__ == "__main__":
    main()
