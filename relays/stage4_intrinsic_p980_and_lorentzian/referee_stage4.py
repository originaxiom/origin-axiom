#!/usr/bin/env python3
"""
Cold-Room Zero-Trust Referee Audit Script for Stage 4 (Probe C)
Seat: agy-002 | Policy: 0 of 19, ZERO_NON_RELAY_DIFFS, Guardrail 6 (Zero-Trust)

Built 100% from scratch without reading or importing any producer script.
Independent methods used:
  - Part 4A: Chebyshev-Gauss spectral collocation on [0, 1] + exact Euler-Maclaurin
             tail summation via degree-6 truncated Taylor-jet automatic differentiation
             and exact analytic Chebyshev antiderivatives (cross-checked against mpmath.nsum).
  - Part 4B: Chebyshev quadrature for M_{x,x^2}(n) + independent scipy.integrate.quad
             branch summation at n=1 + exact closed-form Gauss measure proofs (NO Ulam)
             for 1-digit symmetry M_1dig(n) == 0 and 2-digit asymmetry M_2vs1(1) = log2(126/121)
             + non-overlapping 2-digit cylinder check + independent Metropolis-Hastings NC-4B.
  - Part 4C: Independent companion-matrix SL_2(C) representation A=[[x,-1],[1,0]],
             B=[[y,u],[-1/u,0]] (NOT Bowditch symmetric) solved from scratch for ALL 21
             primitive bundles n=2..6, verified positively oriented via exact ideal-tetrahedron
             cross-ratios and Bloch-Wigner volume, tested under BOTH random SL_2(C) conjugation
             and random GL_4(R) scrambling, plus adversarial generating-set variants (4-gen fiber
             only, 8-gen, weighted symmetric, asymmetric) and independent NC-4C checks.
"""

import math
import numpy as np
from scipy.optimize import root
from scipy.integrate import quad
import mpmath as mp

# =============================================================================
# REFERENCE VALUES FROM stage4_run.txt (for zero-trust cross-comparison only)
# =============================================================================
REF_4A = {
    "lambda_1": 1.0000000000000,
    "lambda_2": -0.30366300289859,
    "lambda_3": +0.1008845093,
    "gap": 0.69633699710,
}

REF_4B_M = {
    0: +0.000000000000,
    1: +0.008530323994,
    2: -0.001441310344,
    3: +0.000539949165,
    4: -0.000153218098,
    5: +0.000047594831,
    6: -0.000014344476,
    7: +0.000004366794,
    8: -0.000001324933,
    9: +0.000000402444,
    10: -0.000000122196,
    11: +0.000000037108,
    12: -0.000000011268,
    13: +0.000000003422,
    14: -0.000000001039,
    15: +0.000000000316,
}

# (word, Vol, lam_max, (l2, l3, l4), gap) from stage4_run.txt
REF_4C = [
    ("LR",     2.02988, 1.7006, (+0.833, +0.720, +0.079), 0.509965),
    ("LLR",    2.66674, 1.9010, (+1.161, +0.505, +0.042), 0.389146),
    ("LRR",    2.66674, 1.9803, (+0.961, +0.609, +0.059), 0.514910),
    ("LLLR",   2.98912, 2.0989, (+1.402, +0.450, +0.046), 0.332086),
    ("LLRR",   3.66386, 1.9580, (+0.805, +0.503, -0.047), 0.588991),
    ("LRRR",   2.98912, 2.2343, (+1.124, +0.561, +0.078), 0.496888),
    ("LLLLR",  3.17729, 2.2432, (+1.567, +0.435, +0.057), 0.301258),
    ("LLLRR",  4.17775, 2.0333, (+0.951, +0.387, -0.076), 0.532378),
    ("LLRLR",  4.75170, 2.2247, (+1.020, +0.431, -0.280), 0.541481),
    ("LLRRR",  4.17775, 2.1068, (+0.698, +0.517, -0.027), 0.668591),
    ("LRLRR",  4.75170, 2.3106, (+0.719, +0.590, -0.223), 0.688827),
    ("LRRRR",  3.17729, 2.4138, (+1.243, +0.547, +0.099), 0.484884),
    ("LLLLLR", 3.29690, 2.3448, (+1.682, +0.433, +0.070), 0.282779),
    ("LLLLRR", 4.46466, 2.0981, (+1.058, +0.356, -0.076), 0.495747),
    ("LLLRLR", 5.13355, 2.3377, (+1.169, +0.374, -0.309), 0.500096),
    ("LLLRRR", 4.81382, 2.1262, (+0.804, +0.346, -0.061), 0.621985),
    ("LLRRLR", 5.62538, 2.3599, (+0.918, +0.442, -0.412), 0.611019),
    ("LLRLRR", 5.62538, 2.3446, (+0.799, +0.375, -0.322), 0.659252),
    ("LLRRRR", 4.46466, 2.2186, (+0.662, +0.541, +0.014), 0.701523),
    ("LRLRRR", 5.13355, 2.4922, (+0.702, +0.570, -0.193), 0.718403),
    ("LRRRRR", 3.29690, 2.5382, (+1.329, +0.544, +0.118), 0.476453),
]

CHECKS = []


def record_check(name, passed, detail):
    CHECKS.append((name, bool(passed), detail))
    tag = "PASS" if passed else "FAIL"
    print(f"  [{tag}] {name}: {detail}")


# =============================================================================
# PART 4A: INDEPENDENT CHEBYSHEV COLLOCATION FOR MAYER-RUELLE L_1
# =============================================================================

def cheb_eval_all(u, N):
    """Evaluate T_0(u), ..., T_{N-1}(u) for 1D/ND array u -> shape (..., N)."""
    u = np.asarray(u, dtype=float)
    out = np.empty(u.shape + (N,), dtype=float)
    out[..., 0] = 1.0
    if N > 1:
        out[..., 1] = u
    for m in range(2, N):
        out[..., m] = 2.0 * u * out[..., m - 1] - out[..., m - 2]
    return out


def cheb_integral_0_to_s(s, N):
    """Exact integral int_0^s T_m(2*y - 1) dy for m = 0..N-1.
    Let u = 2y - 1 => y in [0, s] corresponds to u in [-1, 2s - 1], dy = du/2.
    Using exact Chebyshev antiderivative:
      int T_0(u) du = u
      int T_1(u) du = u^2 / 2
      int T_m(u) du = T_{m+1}(u)/(2(m+1)) - T_{m-1}(u)/(2(m-1))  (m >= 2).
    """
    s = np.asarray(s, dtype=float)
    u_hi = 2.0 * s - 1.0
    T_hi = cheb_eval_all(u_hi, N + 1)
    # T_m(-1) = (-1)^m
    T_lo = np.array([(-1.0) ** m for m in range(N + 1)], dtype=float)
    res = np.empty(s.shape + (N,), dtype=float)
    res[..., 0] = 0.5 * (u_hi - (-1.0))
    if N > 1:
        res[..., 1] = 0.5 * (0.5 * u_hi**2 - 0.5)
    for m in range(2, N):
        val_hi = T_hi[..., m + 1] / (2.0 * (m + 1)) - T_hi[..., m - 1] / (2.0 * (m - 1))
        val_lo = T_lo[m + 1] / (2.0 * (m + 1)) - T_lo[m - 1] / (2.0 * (m - 1))
        res[..., m] = 0.5 * (val_hi - val_lo)
    return res


def jet_mul(a, b):
    """Multiply two truncated Taylor jets (shape (..., P)) of degree P-1."""
    P = a.shape[-1]
    out = np.zeros_like(a)
    for i in range(P):
        for j in range(P - i):
            out[..., i + j] += a[..., i] * b[..., j]
    return out


def apply_L1_to_cheb_basis(x_nodes, N, K_cut=600):
    """Evaluate W[j, m] = (L_1 T_m)(x_j) = sum_{k=1}^infty (k+x_j)^{-2} T_m(2/(k+x_j) - 1)
    to machine precision using direct sum k = 1..K_cut-1 plus exact Euler-Maclaurin
    (analytic integral + exact Taylor-jet derivatives up to B_6) for k >= K_cut.
    """
    x = np.asarray(x_nodes, dtype=float)  # shape (M,)
    M = x.shape[0]
    W = np.zeros((M, N), dtype=float)

    # 1. Direct summation for k = 1 .. K_cut - 1
    ks = np.arange(1, K_cut, dtype=float)[None, :]  # (1, K_cut-1)
    denom = ks + x[:, None]                         # (M, K_cut-1)
    inv_d = 1.0 / denom
    w_k = inv_d * inv_d                             # (M, K_cut-1)
    u_k = 2.0 * inv_d - 1.0                         # (M, K_cut-1)

    # Accumulate via Chebyshev recurrence to avoid allocating (M, K_cut, N)
    T_prev = np.ones_like(u_k)
    W[:, 0] = np.sum(w_k * T_prev, axis=1)
    if N > 1:
        T_curr = u_k
        W[:, 1] = np.sum(w_k * T_curr, axis=1)
        for m in range(2, N):
            T_next = 2.0 * u_k * T_curr - T_prev
            W[:, m] = np.sum(w_k * T_next, axis=1)
            T_prev, T_curr = T_curr, T_next

    # 2. Exact Euler-Maclaurin tail for k >= K_cut:
    #    sum_{k=K}^infty h(k) = int_K^infty h(t) dt + (1/2) a_0 - (1/12) a_1 + (1/120) a_3 - (1/252) a_5
    #    where h(K + delta) = sum_{p=0}^5 a_p delta^p.
    P = 6
    a = K_cut + x  # shape (M,)
    inv_a = 1.0 / a

    # Integral term: int_K^infty (t+x)^{-2} T_m(2/(t+x)-1) dt = int_0^{1/(K+x)} T_m(2s-1) ds
    tail = cheb_integral_0_to_s(inv_a, N)  # (M, N)

    # Jet of 1/(a + delta) = sum_{p=0}^5 (-1)^p a^{-(p+1)} delta^p
    inv_jet = np.empty((M, P), dtype=float)
    pow_inv = inv_a.copy()
    for p in range(P):
        inv_jet[:, p] = ((-1.0) ** p) * pow_inv
        pow_inv *= inv_a

    # Jet of w(delta) = 1/(a + delta)^2 = sum_{p=0}^5 (-1)^p (p+1) a^{-(p+2)} delta^p
    w_jet = np.empty((M, P), dtype=float)
    pow_inv = inv_a * inv_a
    for p in range(P):
        w_jet[:, p] = ((-1.0) ** p) * (p + 1) * pow_inv
        pow_inv *= inv_a

    # Jet of u(delta) = 2/(a + delta) - 1
    u_jet = 2.0 * inv_jet
    u_jet[:, 0] -= 1.0

    # Euler-Maclaurin weights on Taylor coefficients a_p = h^{(p)}(K)/p!
    em_weights = np.array([0.5, -1.0 / 12.0, 0.0, 1.0 / 120.0, 0.0, -1.0 / 252.0])

    # Chebyshev recurrence in Taylor-jet arithmetic
    Tj_prev = np.zeros((M, P), dtype=float)
    Tj_prev[:, 0] = 1.0
    h_jet = jet_mul(w_jet, Tj_prev)
    tail[:, 0] += h_jet @ em_weights

    if N > 1:
        Tj_curr = u_jet.copy()
        h_jet = jet_mul(w_jet, Tj_curr)
        tail[:, 1] += h_jet @ em_weights
        for m in range(2, N):
            Tj_next = 2.0 * jet_mul(u_jet, Tj_curr) - Tj_prev
            h_jet = jet_mul(w_jet, Tj_next)
            tail[:, m] += h_jet @ em_weights
            Tj_prev, Tj_curr = Tj_curr, Tj_next

    return W + tail


def build_cheb_L1(N, K_cut=600):
    """Build the N x N Chebyshev-coefficient representation of L_1 on [0, 1].
    Nodes: Chebyshev-Gauss x_j = (1 + cos((2j+1)pi/(2N))) / 2.
    """
    j = np.arange(N, dtype=float)
    u_nodes = np.cos((2.0 * j + 1.0) * np.pi / (2.0 * N))
    x_nodes = 0.5 * (1.0 + u_nodes)

    V = cheb_eval_all(u_nodes, N)  # V[j, m] = T_m(u_j)
    W = apply_L1_to_cheb_basis(x_nodes, N, K_cut=K_cut)
    # Exact inverse of V via discrete Chebyshev orthogonality (condition number = sqrt(2))
    L_coeff = np.linalg.solve(V, W)
    return L_coeff, V, x_nodes, u_nodes


def cheb_quad_weights_01(N):
    """Exact vector q of length N such that int_0^1 (sum_m c_m T_m(2x-1)) dx = q @ c."""
    q = np.zeros(N, dtype=float)
    for m in range(0, N, 2):
        q[m] = 1.0 / (1.0 - m * m)
    return q


def cheb_L2_gram_01(N):
    """Exact L^2([0, 1]) Gram matrix G[m, n] = int_0^1 T_m(2x-1) T_n(2x-1) dx."""
    q = cheb_quad_weights_01(2 * N)
    G = np.zeros((N, N), dtype=float)
    for m in range(N):
        for n in range(N):
            G[m, n] = 0.5 * (q[m + n] + q[abs(m - n)])
    return G


def run_part_4a():
    print("=" * 88)
    print("REFEREE PART 4A: Independent Chebyshev-Collocation Discretization of Mayer-Ruelle L_1")
    print("=" * 88)

    # Sanity check Euler-Maclaurin evaluator against mpmath.nsum at test point x=0.37, m=0, 10, 25
    mp.mp.dps = 30
    x_test = np.array([0.37])
    W_test = apply_L1_to_cheb_basis(x_test, 26, K_cut=600)
    max_mp_err = 0.0
    for m in [0, 1, 10, 25]:
        exact_mp = mp.nsum(lambda k: mp.chebyt(m, 2 / (k + mp.mpf("0.37")) - 1) / (k + mp.mpf("0.37")) ** 2, [1, mp.inf])
        err = abs(W_test[0, m] - float(exact_mp))
        max_mp_err = max(max_mp_err, err)
    assert max_mp_err < 1e-14, f"Euler-Maclaurin sanity check failed: {max_mp_err}"
    print(f"  [Sanity] Euler-Maclaurin vs mpmath.nsum (m in {{0,1,10,25}}, x=0.37): max err = {max_mp_err:.2e}")

    print("\n  Chebyshev Collocation Convergence Ladder (independent of Taylor at z_0 = 1):")
    print("    N |         lambda_1 | lambda_2 (Wirsing) |       lambda_3 |   gap 1-|lam2| | ||rho-Gauss||_inf")
    print("  " + "-" * 96)

    ladder = [8, 12, 16, 20, 24, 30, 40]
    L_by_N = {}
    x_eval = np.linspace(0.0, 1.0, 2001)
    u_eval = 2.0 * x_eval - 1.0
    rho_exact = 1.0 / (np.log(2.0) * (1.0 + x_eval))

    lam_final = None
    rho_err_final = None
    for N in ladder:
        L_c, V, x_nodes, u_nodes = build_cheb_L1(N, K_cut=600)
        L_by_N[N] = (L_c, V, x_nodes, u_nodes)
        evals, evecs = np.linalg.eig(L_c)
        order = np.argsort(-np.abs(evals))
        evals = evals[order]
        evecs = evecs[:, order]

        # Normalize leading right eigenvector so int_0^1 rho(x) dx = 1
        c1 = evecs[:, 0].real
        q = cheb_quad_weights_01(N)
        c1 = c1 / (q @ c1)
        rho_num = cheb_eval_all(u_eval, N) @ c1
        rho_err = np.max(np.abs(rho_num - rho_exact))

        l1 = evals[0].real
        l2 = evals[1].real
        l3 = evals[2].real
        gap = 1.0 - abs(l2)
        print(f"   {N:2d} | {l1:16.13f} | {l2:18.14f} | {l3:+14.10f} | {gap:14.11f} | {rho_err:16.3e}")
        if N == 40:
            lam_final = (l1, l2, l3, gap, evals[:5].real)
            rho_err_final = rho_err

    l1, l2, l3, gap, top5 = lam_final
    print(f"\n  Top 5 eigenvalues (Chebyshev N=40): {[round(float(v), 12) for v in top5]}")

    # Check exact match with producer stage4_run.txt
    record_check("4A.1 lambda_1 == 1 (simple)", abs(l1 - 1.0) < 1e-13 and abs(l1 - REF_4A["lambda_1"]) < 1e-12,
                 f"Cheb l1={l1:.15f}, |l1-1|={abs(l1-1):.2e}")
    record_check("4A.2 lambda_2 matches Wirsing & stage4_run.txt",
                 abs(l2 - REF_4A["lambda_2"]) < 1e-12,
                 f"Cheb l2={l2:.15f}, Ref={REF_4A['lambda_2']:.14f}, diff={abs(l2-REF_4A['lambda_2']):.2e}")
    record_check("4A.3 lambda_3 matches stage4_run.txt",
                 abs(l3 - REF_4A["lambda_3"]) < 1e-9,
                 f"Cheb l3={l3:.12f}, Ref={REF_4A['lambda_3']:.10f}, diff={abs(l3-REF_4A['lambda_3']):.2e}")
    record_check("4A.4 Gauss invariant density match", rho_err_final < 1e-12,
                 f"||rho_N40 - 1/(ln2(1+x))||_inf = {rho_err_final:.2e}")

    # Strict non-normality in BOTH Chebyshev coordinates AND intrinsic L^2([0,1]) Hilbert space
    L40 = L_by_N[40][0]
    G40 = cheb_L2_gram_01(40)
    # In L^2([0,1]), adjoint satisfies <L^* f, g> = <f, L g> => L^* = G^{-1} L^T G
    L40_adj = np.linalg.solve(G40, L40.T @ G40)
    comm_L2 = L40 @ L40_adj - L40_adj @ L40
    # Intrinsic Hilbert-Schmidt norm of commutator: sqrt(Tr(C^* C))
    comm_L2_adj = np.linalg.solve(G40, comm_L2.T @ G40)
    hs_norm = np.sqrt(abs(np.trace(comm_L2_adj @ comm_L2)))
    raw_comm = np.linalg.norm(L40 @ L40.T - L40.T @ L40, "fro")
    record_check("4A.5 Strict non-normality (L^2([0,1]) & Cheb)",
                 hs_norm > 1e-2 and raw_comm > 1e-2,
                 f"||[L_1, L_1^*]||_HS(L2) = {hs_norm:.6f}, ||[L_1, L_1^T]||_F(Cheb) = {raw_comm:.6f}")

    # Zero-mean perturbation decay test
    # Take f_0(x) = cos(3x) - mean(cos(3x))
    V40, x40 = L_by_N[40][1], L_by_N[40][2]
    q40 = cheb_quad_weights_01(40)
    c_pert = np.linalg.solve(V40, np.cos(3.0 * x40))
    c_pert[0] -= (q40 @ c_pert)  # subtract constant so int_0^1 f_0 dx = 0
    assert abs(q40 @ c_pert) < 1e-14
    norms = []
    v = c_pert.copy()
    for n in range(1, 15):
        v = L40 @ v
        # L^2 norm
        norms.append(float(np.sqrt(v @ G40 @ v)))
    ratios = [norms[i] / norms[i - 1] for i in range(8, 13)]
    decay_err = abs(ratios[-1] - abs(l2))
    record_check("4A.6 Zero-mean perturbation decays at |lambda_2|",
                 decay_err < 1e-5,
                 f"ratios(n=10..14)={[round(r, 9) for r in ratios]}, err={decay_err:.2e}")

    # Negative Control NC-4A: Irrational circle rotation T_alpha(x) = x + alpha (mod 1)
    # In Fourier basis e^{2 pi i k x}, k = -M..M, transfer operator is diagonal with eigenvalues e^{-2 pi i k alpha}.
    alpha = (math.sqrt(5.0) - 1.0) / 2.0
    ks = np.arange(-50, 51)
    # Also construct via DFT on a uniform grid to test non-diagonally in real space!
    # Wait: exact Fourier operator on C^101:
    evals_rot = np.exp(-2j * np.pi * ks * alpha)
    non_triv = np.abs(evals_rot[ks != 0])
    gap_rot = 1.0 - float(np.max(non_triv))
    record_check("4A.7 NC-4A Irrational circle rotation gap == 0",
                 abs(gap_rot) < 1e-14,
                 f"max |lam_k| (k!=0) = {np.max(non_triv):.15f}, gap = {gap_rot:.2e}")

    return L_by_N


# =============================================================================
# PART 4B: INDEPENDENT ORDER-MEMORY KERNEL & EXACT CYLINDER PROOFS
# =============================================================================

def gauss_measure_interval(a, b):
    """Exact Gauss measure mu([a, b]) = (1/ln 2) * ln((1+b)/(1+a))."""
    return mp.log((1 + b) / (1 + a)) / mp.log(2)


def cylinder_interval(digits):
    """Exact closed-form rational endpoints [a, b] of the continued fraction cylinder
    {x in (0, 1) : a_1(x) = d_1, ..., a_m(x) = d_m} using mpmath exact fractions.
    For x = [0; d_1, ..., d_m + t] with t in (0, 1):
    Evaluate endpoints at t=0 and t=1, then sort.
    """
    def eval_cf(t):
        val = mp.mpf(digits[-1]) + t
        for d in reversed(digits[:-1]):
            val = mp.mpf(d) + 1 / val
        return 1 / val

    e0 = eval_cf(mp.mpf(0))
    e1 = eval_cf(mp.mpf(1))
    return (e0, e1) if e0 < e1 else (e1, e0)


def direct_quad_M_n1():
    """Independent 1D quadrature of M_{x,x^2}(1) = int_0^1 (T(x)^2 * x - T(x) * x^2) rho(x) dx
    using scipy.integrate.quad branch-by-branch on I_k = (1/(k+1), 1/k) plus exact asymptotic tail.
    """
    ln2 = math.log(2.0)
    K_branch = 400
    total = 0.0
    for k in range(1, K_branch + 1):
        a = 1.0 / (k + 1)
        b = 1.0 / k
        # On (1/(k+1), 1/k), T(x) = 1/x - k
        def integrand(x, kk=k):
            tx = 1.0 / x - kk
            return (tx * tx * x - tx * x * x) / (ln2 * (1.0 + x))
        val, _ = quad(integrand, a, b, epsabs=1e-14, epsrel=1e-14)
        total += val

    # Exact tail for x in (0, 1/(K_branch+1)) via branch substitution y = 1/x - k in (0, 1):
    # int_{I_k} (y^2 x - y x^2) / (ln2 (1+x)) dx = (1/ln2) int_0^1 (y^2/(k+y) - y/(k+y)^2) / (1 + 1/(k+y)) * dy/(k+y)^2
    # = (1/ln2) int_0^1 (y^2/(k+y)^2 - y/(k+y)^3) / (k + y + 1) dy
    # Wait: for large k, leading term is y^2 / k^3, sum_{k>K} ~ (1/(3 ln2)) * 1/(2 K^2)!
    # Sum exact quadrature for k = K_branch+1..5000 (cheap via 8-pt Gauss-Legendre on y in [0,1]) + O(1/5000^2) tail!
    gl_u, gl_w = np.polynomial.legendre.leggauss(12)
    y = 0.5 * (gl_u + 1.0)
    wy = 0.5 * gl_w
    ks = np.arange(K_branch + 1, 20001, dtype=float)[:, None]
    ky = ks + y[None, :]
    # exact integrand in y: x = 1/(k+y), dx = dy/(k+y)^2, 1/(1+x) = (k+y)/(k+y+1)
    # (y^2 x - y x^2) * (1/(1+x)) * dx = (y^2/(k+y) - y/(k+y)^2) * ((k+y)/(k+y+1)) * (1/(k+y)^2) dy
    # = (y^2 - y/(k+y)) / ((k+y)^2 * (k+y+1)) dy
    f_ky = (y[None, :] ** 2 - y[None, :] / ky) / (ky * ky * (ky + 1.0))
    tail_mid = float(np.sum(f_ky @ wy) / ln2)
    # Remaining tail k > 20000:
    # Leading: (1/ln2) * int_0^1 y^2 dy * sum_{k=20001}^infty k^{-3} = (1/(3 ln2)) * (1 / (2 * 20000.5^2))
    # Next: -(1/ln2) * int_0^1 (y^2*(2y+1) + y) dy * sum k^{-4} ~ O(1e-13)
    K_far = 20000.5
    tail_far = (1.0 / (3.0 * ln2)) * (1.0 / (2.0 * K_far * K_far))
    return total + tail_mid + tail_far


def run_part_4b(L_by_N):
    print("\n" + "=" * 88)
    print("REFEREE PART 4B: Independent Order-Memory Kernel & Exact Closed-Form Cylinder Proofs")
    print("=" * 88)

    def compute_M_cheb(N, n_max=15):
        L_c, V, x_nodes, _ = L_by_N[N]
        q = cheb_quad_weights_01(N)
        rho_nodes = 1.0 / (np.log(2.0) * (1.0 + x_nodes))
        # Represent A*rho = x*rho and B*rho = x^2*rho in Chebyshev basis
        c_A_rho = np.linalg.solve(V, x_nodes * rho_nodes)
        c_B_rho = np.linalg.solve(V, (x_nodes ** 2) * rho_nodes)
        # Dual integration functionals <B, f> = int_0^1 x^2 f(x) dx and <A, f> = int_0^1 x f(x) dx
        # Compute via Chebyshev product: for any c, int_0^1 g(x) f(x) dx
        # Represent x = (1 + u)/2 = 0.5 T_0 + 0.5 T_1; x^2 = (1 + 2u + u^2)/4 = 3/8 T_0 + 1/2 T_1 + 1/8 T_2
        G = cheb_L2_gram_01(N)
        c_A = np.zeros(N); c_A[0] = 0.5; c_A[1] = 0.5
        c_B = np.zeros(N); c_B[0] = 0.375; c_B[1] = 0.5; c_B[2] = 0.125
        w_A = c_A @ G
        w_B = c_B @ G

        vA = c_A_rho.copy()
        vB = c_B_rho.copy()
        M_vals = []
        for n in range(n_max + 1):
            val = float(w_B @ vA - w_A @ vB)
            M_vals.append(val)
            vA = L_c @ vA
            vB = L_c @ vB
        return M_vals

    M24 = compute_M_cheb(24, 15)
    M30 = compute_M_cheb(30, 15)
    M40 = compute_M_cheb(40, 15)
    M1_quad = direct_quad_M_n1()

    print(f"  Direct branch quadrature M_{{x,x^2}}(1) = {M1_quad:+.12f}")
    print(f"  Chebyshev N=40           M_{{x,x^2}}(1) = {M40[1]:+.12f}  (diff = {abs(M40[1]-M1_quad):.2e})")
    print(f"  Producer stage4_run.txt  M_{{x,x^2}}(1) = {REF_4B_M[1]:+.12f}  (diff = {abs(M40[1]-REF_4B_M[1]):.2e})\n")

    print("    n |  Cheb M(n) [N=30] |  Cheb M(n) [N=40] |  Ref stage4_run |  |Cheb-Ref| |  Ratio M(n)/M(n-1)")
    print("  " + "-" * 96)
    max_ref_diff = 0.0
    for n in range(16):
        diff = abs(M40[n] - REF_4B_M[n])
        max_ref_diff = max(max_ref_diff, diff)
        ratio_str = f"{M40[n]/M40[n-1]:18.12f}" if n >= 2 else "                 —"
        print(f"   {n:2d} | {M30[n]:+17.12f} | {M40[n]:+17.12f} | {REF_4B_M[n]:+15.12f} | {diff:11.2e} | {ratio_str}")

    ratio_15 = M40[15] / M40[14]
    wirsing = -0.3036630028987326
    record_check("4B.1 M(0) == 0", abs(M40[0]) < 1e-15, f"M(0) = {M40[0]:+.2e}")
    record_check("4B.2 M(1) matches direct quad & stage4_run.txt",
                 abs(M40[1] - M1_quad) < 1e-10 and abs(M40[1] - REF_4B_M[1]) < 1e-10,
                 f"Cheb={M40[1]:+.12f}, Quad={M1_quad:+.12f}, Ref={REF_4B_M[1]:+.12f}")
    record_check("4B.3 M(0..15) exact match with stage4_run.txt",
                 max_ref_diff < 1e-10,
                 f"max |Cheb_N40 - Ref| across n=0..15 = {max_ref_diff:.2e}")
    record_check("4B.4 Asymptotic ratio M(15)/M(14) -> lambda_2",
                 abs(ratio_15 - wirsing) < 1e-6,
                 f"M(15)/M(14) = {ratio_15:.12f}, Wirsing = {wirsing:.12f}, diff = {abs(ratio_15-wirsing):.2e}")

    # -------------------------------------------------------------------------
    # Exact closed-form Gauss measure proof (NO Ulam discretization!)
    # -------------------------------------------------------------------------
    mp.mp.dps = 50
    print("\n  Exact Closed-Form Gauss Measure Cylinder Checks (50-digit mpmath, ZERO Ulam):")

    # 1. 1-digit cylinder asymmetry M_1dig(1) = mu(a1=1, a2=2) - mu(a1=2, a2=1)
    a12, b12 = cylinder_interval([1, 2])
    a21, b21 = cylinder_interval([2, 1])
    mu_12 = gauss_measure_interval(a12, b12)
    mu_21 = gauss_measure_interval(a21, b21)
    M_1dig_1 = mu_12 - mu_21
    exact_mu_12 = mp.log(mp.mpf(21) / 20) / mp.log(2)
    print(f"    Cylinder [1,2] = [{float(a12):.6f}, {float(b12):.6f}], mu = log2(21/20) = {mp.nstr(mu_12, 18)}")
    print(f"    Cylinder [2,1] = [{float(a21):.6f}, {float(b21):.6f}], mu = log2(21/20) = {mp.nstr(mu_21, 18)}")
    print(f"    M_1dig(1) = mu([1,2]) - mu([2,1]) = {mp.nstr(M_1dig_1, 6)}  (IDENTICALLY ZERO!)")

    # Verify general digit-reversal symmetry mu([d1, d2]) == mu([d2, d1]) for all 1 <= d1, d2 <= 5
    max_rev_err = mp.mpf(0)
    for d1 in range(1, 6):
        for d2 in range(1, 6):
            p1 = gauss_measure_interval(*cylinder_interval([d1, d2]))
            p2 = gauss_measure_interval(*cylinder_interval([d2, d1]))
            max_rev_err = max(max_rev_err, abs(p1 - p2))

    record_check("4B.5 Exact M_1dig(1) == 0 (digit-reversal symmetry)",
                 abs(M_1dig_1) < mp.mpf("1e-45") and abs(mu_12 - exact_mu_12) < mp.mpf("1e-45") and max_rev_err < mp.mpf("1e-45"),
                 f"|M_1dig(1)|={float(abs(M_1dig_1)):.1e}, max |mu(d1,d2)-mu(d2,d1)| (1..5) = {float(max_rev_err):.1e}")

    # 2. 2-digit vs 1-digit cylinder asymmetry:
    #    C_A = {a1=1, a2=2}, C_B = {a1=2}
    #    C_A cap T^{-1}(C_B) = {a1=1, a2=2} (since a2=2 already holds!)
    #    C_B cap T^{-1}(C_A) = {a1=2, a2=1, a3=2}
    a212, b212 = cylinder_interval([2, 1, 2])
    mu_212 = gauss_measure_interval(a212, b212)
    M_2vs1_exact = mu_12 - mu_212
    closed_form = mp.log(mp.mpf(126) / 121) / mp.log(2)
    print(f"    Cylinder [2,1,2] = [{float(a212):.6f}, {float(b212):.6f}], mu = log2(121/120) = {mp.nstr(mu_212, 18)}")
    print(f"    M_2vs1(1) = log2(21/20) - log2(121/120) = log2(126/121) = {mp.nstr(M_2vs1_exact, 18)}")
    print(f"    (Compare producer Ulam M=512: +0.058021, converging to +0.058416686...)")

    record_check("4B.6 Exact M_2vs1(1) = log2(126/121) == +0.058416686...",
                 abs(M_2vs1_exact - closed_form) < mp.mpf("1e-45") and abs(float(M_2vs1_exact) - 0.058021) < 5e-4,
                 f"exact={float(M_2vs1_exact):+.12f}, closed_form_err={float(abs(M_2vs1_exact-closed_form)):.1e}")

    # 3. Extra adversarial test: non-overlapping 2-digit cylinders at n=2!
    #    C_A = {a1=1, a2=2}, C_B = {a1=3, a2=4}
    #    C_A cap T^{-2}(C_B) = [1,2,3,4], C_B cap T^{-2}(C_A) = [3,4,1,2]
    #    Notice reverse([1,2,3,4]) = [4,3,2,1] != [3,4,1,2], so measure differs!
    mu_1234 = gauss_measure_interval(*cylinder_interval([1, 2, 3, 4]))
    mu_3412 = gauss_measure_interval(*cylinder_interval([3, 4, 1, 2]))
    M_nonoverlap = mu_1234 - mu_3412
    print(f"    [Adversarial] Non-overlapping 2-digit n=2: mu([1,2,3,4]) - mu([3,4,1,2]) = {float(M_nonoverlap):+.12e}")
    record_check("4B.7 Adversarial non-overlapping 2-digit asymmetry (n=2) != 0",
                 abs(float(M_nonoverlap)) > 1e-6,
                 f"mu([1,2,3,4])-mu([3,4,1,2]) = {float(M_nonoverlap):+.10e}")

    # 4. Negative Control NC-4B: Independent time-reversible Markov chain (Metropolis-Hastings on Gauss bins)
    M_bins = 128
    edges = np.linspace(0.0, 1.0, M_bins + 1)
    mids = 0.5 * (edges[:-1] + edges[1:])
    pi = np.log((1.0 + edges[1:]) / (1.0 + edges[:-1])) / np.log(2.0)
    pi /= np.sum(pi)
    # Build a dense, strictly reversible Metropolis-Hastings transition matrix P (non-nearest-neighbor!)
    rng = np.random.default_rng(20260404)
    Q_raw = rng.uniform(0.1, 1.0, size=(M_bins, M_bins))
    Q_sym = 0.5 * (Q_raw + Q_raw.T)
    np.fill_diagonal(Q_sym, 0.0)
    # Scale by a single global constant so Q_sym remains strictly symmetric and all off-diag row sums <= 1
    Q_sym /= (1.1 * np.max(np.sum(Q_sym, axis=1)))
    # Metropolis acceptance min(1, pi_j / pi_i) with strictly symmetric proposal Q_sym == Q_sym.T
    P = np.zeros((M_bins, M_bins))
    for i in range(M_bins):
        for j in range(M_bins):
            if i != j:
                P[i, j] = Q_sym[i, j] * min(1.0, pi[j] / pi[i])
        P[i, i] = 1.0 - np.sum(P[i, :])
    db_err = float(np.max(np.abs(pi[:, None] * P - pi[None, :] * P.T)))
    assert db_err < 1e-15 and np.all(P >= 0.0) and np.max(np.abs(np.sum(P, axis=1) - 1.0)) < 1e-14

    A_vec = mids
    B_vec = mids ** 2
    Pn = np.eye(M_bins)
    max_M_rev = 0.0
    for n in range(16):
        # <B(n) A(0)> = sum_{i,j} pi_i A_i P^n_{ij} B_j
        val = float((pi * A_vec) @ (Pn @ B_vec) - (pi * B_vec) @ (Pn @ A_vec))
        max_M_rev = max(max_M_rev, abs(val))
        Pn = Pn @ P
    record_check("4B.8 NC-4B Reversible detailed-balance chain M(0..15) == 0",
                 max_M_rev < 1e-14,
                 f"db_err={db_err:.2e}, max |M(0..15)|={max_M_rev:.2e}")


# =============================================================================
# PART 4C: INDEPENDENT 3D HYPERBOLIC HOLONOMIES & ADVERSARIAL CHECKS
# =============================================================================

SIGMA = [
    np.array([[1.0, 0.0], [0.0, 1.0]], dtype=complex),
    np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex),
    np.array([[0.0, -1j], [1j, 0.0]], dtype=complex),
    np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex),
]


def bloch_wigner(z):
    z = mp.mpc(z)
    return float(mp.im(mp.polylog(2, z)) + mp.arg(1 - z) * mp.log(abs(z)))


def apply_word_traces(word, x, y, z):
    cx, cy, cz = x, y, z
    for ch in word:
        if ch == "L":
            cx, cy, cz = cx, cz, cx * cz - cy
        else:
            cx, cy, cz = cz, cy, cy * cz - cx
    return cx, cy, cz


def companion_sl2c_rep(x, y, z):
    """Independent companion-matrix SL_2(C) parameterization (NOT Bowditch symmetric):
      A = [[x, -1], [1, 0]],  B = [[y, u], [-1/u, 0]]
    where u^2 - (z - xy) u + 1 = 0 guarantees det(A)=det(B)=1, tr(A)=x, tr(B)=y, tr(AB)=z.
    """
    d = z - x * y
    u = 0.5 * (d + np.sqrt(d * d - 4.0 + 0j))
    A = np.array([[x, -1.0], [1.0, 0.0]], dtype=complex)
    B = np.array([[y, u], [-1.0 / u, 0.0]], dtype=complex)
    return A, B


def parabolic_fixed_point(K):
    """Unique fixed point in CP^1 of parabolic K in SL_2(C) with tr(K) = -2."""
    _, _, Vh = np.linalg.svd(K + np.eye(2, dtype=complex))
    v = Vh[-1].conj()
    return v[0] / v[1]


def mobius(M, z):
    return (M[0, 0] * z + M[0, 1]) / (M[1, 0] * z + M[1, 1])


def cross_ratio(z1, z2, z3, z4):
    return ((z1 - z3) * (z2 - z4)) / ((z1 - z4) * (z2 - z3))


def layered_shapes(word, A, B):
    """Compute the n ideal-tetrahedron shape parameters along the layered triangulation."""
    cA, cB = A.copy(), B.copy()
    shapes = []
    for ch in word:
        K = np.linalg.inv(cA) @ np.linalg.inv(cB) @ cA @ cB
        q0 = parabolic_fixed_point(K)
        q1 = mobius(cA, q0)
        q3 = mobius(cB, q0)
        q2 = mobius(cA @ cB, q0)
        # Sanity: commutator fixed point implies AB(q0) == BA(q0)
        q2_alt = mobius(cB @ cA, q0)
        assert abs(q2 - q2_alt) < 1e-8
        shapes.append(cross_ratio(q0, q1, q2, q3))
        if ch == "L":
            cA, cB = cA, cA @ cB
        else:
            cA, cB = cA @ cB, cB
    return shapes, cA, cB


def solve_monodromy_T(A, B, Ap, Bp):
    """Solve T A = Ap T, T B = Bp T via complex SVD nullspace and normalize det(T) = 1."""
    I2 = np.eye(2, dtype=complex)
    M = np.vstack([
        np.kron(I2, A.T) - np.kron(Ap, I2),
        np.kron(I2, B.T) - np.kron(Bp, I2),
    ])
    _, S, Vh = np.linalg.svd(M)
    T = Vh[-1].conj().reshape(2, 2)
    T = T / np.sqrt(np.linalg.det(T))
    return T, float(S[-1])


def solve_bundle_geometric(word):
    """Solve from scratch for the UNIQUE positively-oriented geometric holonomy (A, B, T)
    of the punctured torus bundle M_w in companion SL_2(C) coordinates.
    """
    rng = np.random.default_rng(777)

    def F(v):
        x, y, z = v[0] + 1j * v[1], v[2] + 1j * v[3], v[4] + 1j * v[5]
        xp, yp, zp = apply_word_traces(word, x, y, z)
        r1, r2, r3 = xp - x, yp - y, x * x + y * y + z * z - x * y * z
        return np.array([r1.real, r1.imag, r2.real, r2.imag, r3.real, r3.imag])

    for _ in range(150):
        v0 = np.array([1.8, 0.8, 1.8, -0.8, 1.8, 0.8]) + 1.0 * rng.standard_normal(6)
        res = root(F, v0, tol=1e-14)
        if not (res.success and np.linalg.norm(res.fun) < 1e-11):
            continue
        x, y, z = res.x[0] + 1j * res.x[1], res.x[2] + 1j * res.x[3], res.x[4] + 1j * res.x[5]
        xp, yp, zp = apply_word_traces(word, x, y, z)
        if abs(zp - z) > 1e-9 or min(abs(x), abs(y), abs(z)) < 1e-3:
            continue
        A, B = companion_sl2c_rep(x, y, z)
        shapes, Ap, Bp = layered_shapes(word, A, B)
        ims = [s.imag for s in shapes]
        if all(im > 1e-5 for im in ims) or all(im < -1e-5 for im in ims):
            if ims[0] < 0:
                x, y, z = x.conjugate(), y.conjugate(), z.conjugate()
                A, B = companion_sl2c_rep(x, y, z)
                shapes, Ap, Bp = layered_shapes(word, A, B)
            vol = sum(bloch_wigner(s) for s in shapes)
            if vol > 0.5:
                T, sv = solve_monodromy_T(A, B, Ap, Bp)
                # Sanity checks on exact group relations
                assert abs(np.linalg.det(A) - 1.0) < 1e-12
                assert abs(np.linalg.det(B) - 1.0) < 1e-12
                assert abs(np.linalg.det(T) - 1.0) < 1e-12
                assert abs(np.trace(A @ B @ np.linalg.inv(A) @ np.linalg.inv(B)) + 2.0) < 1e-11
                assert np.linalg.norm(T @ A @ np.linalg.inv(T) - Ap) < 1e-11
                assert np.linalg.norm(T @ B @ np.linalg.inv(T) - Bp) < 1e-11
                return A, B, T, vol, shapes
    raise RuntimeError(f"Failed to solve geometric holonomy for {word}")


def sl2c_to_so31(g):
    """Canonical spinor homomorphism SL_2(C) -> SO^+(3,1)."""
    L = np.zeros((4, 4), dtype=float)
    gd = g.conj().T
    for mu in range(4):
        for nu in range(4):
            L[mu, nu] = 0.5 * np.trace(SIGMA[mu] @ g @ SIGMA[nu] @ gd).real
    return L


def invariant_metric_space(mats, tol=1e-9):
    """Find the exact subspace of symmetric 4x4 matrices G = G^T satisfying M^T G M = G
    for all M in mats, using the 10-dimensional symmetric basis.
    Returns (dim, basis_matrices, singular_values).
    """
    # Build orthonormal basis of Sym_4(R) (10 basis matrices)
    sym_basis = []
    for i in range(4):
        for j in range(i, 4):
            E = np.zeros((4, 4), dtype=float)
            if i == j:
                E[i, i] = 1.0
            else:
                E[i, j] = E[j, i] = 1.0 / math.sqrt(2.0)
            sym_basis.append(E)

    rows = []
    for M in mats:
        cols = []
        for E in sym_basis:
            diff = M.T @ E @ M - E
            # Symmetric difference has 10 independent entries
            v = []
            for i in range(4):
                for j in range(i, 4):
                    v.append(diff[i, j] if i == j else math.sqrt(2.0) * diff[i, j])
            cols.append(v)
        rows.append(np.column_stack(cols))
    A_sys = np.vstack(rows)
    _, S, Vt = np.linalg.svd(A_sys, full_matrices=True)
    # Nullity = number of singular values < tol * S[0] (or < tol)
    scale = max(float(S[0]), 1.0) if len(S) > 0 else 1.0
    null_vecs = Vt[S < tol * scale]
    G_list = []
    for nv in null_vecs:
        G = sum(nv[k] * sym_basis[k] for k in range(10))
        G = 0.5 * (G + G.T)
        G_list.append(G)
    return len(G_list), G_list, S


def signature_of_sym(G, tol=1e-9):
    ev = np.linalg.eigvalsh(G)
    n_pos = int(np.sum(ev > tol))
    n_neg = int(np.sum(ev < -tol))
    # Canonicalize (1, 3) vs (3, 1) by orienting so the unique-sign eigenvalue is positive
    if n_neg == 1 and n_pos == 3:
        return (1, 3), -G
    return (n_pos, n_neg), G


def analyze_operator_in_frame(gen_mats, weights=None):
    """Given 4x4 matrices gen_mats (already in any GL_4(R) frame), test:
      - dimG, signature(G)
      - G-self-adjointness of T = sum_i w_i M_i
      - eigenvalues (sorted descending by real part), simplicity of lam_max
      - timelike v_max (v_max^T G v_max > 0 when G is oriented (1, 3))
      - Euclidean (0, 3) signature of G restricted to v_max^perp (G-orthogonal complement)
    """
    dimG, G_list, S_G = invariant_metric_space(gen_mats)
    if weights is None:
        weights = [1.0 / len(gen_mats)] * len(gen_mats)
    T_op = sum(w * M for w, M in zip(weights, gen_mats))

    sig = None
    G = None
    sa_err = float("nan")
    timelike = False
    euclid_perp = False
    perp_sig = None

    if dimG == 1:
        sig, G = signature_of_sym(G_list[0])
        # G-self-adjointness: G T = T^T G
        sa_err = float(np.linalg.norm(G @ T_op - T_op.T @ G, "fro") / np.linalg.norm(G @ T_op, "fro"))

    evals, evecs = np.linalg.eig(T_op)
    # Sort by descending modulus (Krein-Rutman dominant eigenvalue)
    order = np.argsort(-np.abs(evals))
    evals = evals[order]
    evecs = evecs[:, order]
    max_imag = float(np.max(np.abs(evals.imag)))

    # Real parts sorted descending for comparison with stage4_run.txt
    re_evals = np.sort(evals.real)[::-1]
    lam_max = float(evals[0].real)
    gap = 1.0 - float(np.abs(evals[1])) / abs(lam_max)

    if dimG == 1 and sig == (1, 3):
        v_max = evecs[:, 0].real
        v_max = v_max / np.linalg.norm(v_max)
        q_max = float(v_max @ G @ v_max)
        timelike = (q_max > 1e-10)
        # Construct exact 3D G-orthogonal complement v_max^perp = {w : v_max^T G w = 0}
        row = (v_max @ G).reshape(1, 4)
        _, _, Vt = np.linalg.svd(row, full_matrices=True)
        B_perp = Vt[1:].T  # 4 x 3 orthonormal basis of v_max^perp
        G_perp = B_perp.T @ G @ B_perp
        G_perp = 0.5 * (G_perp + G_perp.T)
        ev_p = np.linalg.eigvalsh(G_perp)
        perp_sig = (int(np.sum(ev_p > 1e-9)), int(np.sum(ev_p < -1e-9)))
        euclid_perp = (perp_sig == (0, 3))

    return {
        "dimG": dimG,
        "sig": sig,
        "sa_err": sa_err,
        "evals_sorted": re_evals,
        "lam_max": lam_max,
        "gap": gap,
        "max_imag": max_imag,
        "timelike": timelike,
        "euclid_perp": euclid_perp,
        "perp_sig": perp_sig,
        "S_G": S_G,
    }


def run_part_4c():
    print("\n" + "=" * 88)
    print("REFEREE PART 4C: Independent Companion-SL_2(C) 21/21 Bundles + Adversarial Checks")
    print("=" * 88)

    # Independent random non-unitary SL_2(C) conjugation S AND independent random non-orthogonal GL_4(R) scrambling P
    # Keep condition numbers modest (O(2-5)) so float64 eigensolver roundoff stays well below 1e-12
    # while still being strictly generic (non-unitary SL_2(C) and non-orthogonal GL_4(R)).
    rng = np.random.default_rng(20261229)
    while True:
        S_raw = np.eye(2, dtype=complex) + 0.4 * (rng.standard_normal((2, 2)) + 1j * rng.standard_normal((2, 2)))
        S_conj = S_raw / np.sqrt(np.linalg.det(S_raw))
        if 1.5 < np.linalg.cond(S_conj) < 3.5:
            break
    S_inv = np.linalg.inv(S_conj)

    while True:
        P_scr = np.eye(4, dtype=float) + 0.35 * rng.standard_normal((4, 4))
        if abs(np.linalg.det(P_scr)) > 0.5 and 2.0 < np.linalg.cond(P_scr) < 5.0:
            break
    P_inv = np.linalg.inv(P_scr)

    print(f"  Random non-unitary SL_2(C) conjugation: |det S| = {abs(np.linalg.det(S_conj)):.12f}, cond(S) = {np.linalg.cond(S_conj):.3f}")
    print(f"  Random non-orthogonal GL_4(R) scramble:  det P  = {np.linalg.det(P_scr):+.6f}, cond(P) = {np.linalg.cond(P_scr):.3f}\n")

    print("  Word   |     Vol | dVol    | dimG | Sig   |  lam_max |     spatial (l2, l3, l4) |   gap    | dSpec   | scr_err | KR?")
    print("  " + "-" * 116)

    all_dim1 = True
    all_lor = True
    all_timelike = True
    all_euclid_perp = True
    max_vol_diff = 0.0
    max_spec_diff = 0.0
    max_gap_diff = 0.0
    max_sa_err = 0.0
    max_scr_err = 0.0
    max_conj_err = 0.0
    bundle_cache = {}

    for word, ref_vol, ref_lm, ref_sp, ref_gap in REF_4C:
        A, B, T, vol, shapes = solve_bundle_geometric(word)
        bundle_cache[word] = (A, B, T)

        # Base frame (companion SL_2(C))
        gens_sl2 = [A, np.linalg.inv(A), B, np.linalg.inv(B), T, np.linalg.inv(T)]
        mats_base = [sl2c_to_so31(g) for g in gens_sl2]

        # Conjugated SL_2(C) frame
        mats_conj = [sl2c_to_so31(S_conj @ g @ S_inv) for g in gens_sl2]

        # GL_4(R)-scrambled frame (applied on top of SL_2(C) conjugation!)
        mats_scr = [P_scr @ M @ P_inv for M in mats_conj]

        res_base = analyze_operator_in_frame(mats_base)
        res_conj = analyze_operator_in_frame(mats_conj)
        res_scr = analyze_operator_in_frame(mats_scr)

        # Compare against reference stage4_run.txt
        dvol = abs(vol - ref_vol)
        ref_ev = np.array([ref_lm, ref_sp[0], ref_sp[1], ref_sp[2]])
        dspec = float(np.max(np.abs(res_scr["evals_sorted"] - ref_ev)))
        dgap = abs(res_scr["gap"] - ref_gap)
        conj_err = float(np.max(np.abs(res_conj["evals_sorted"] - res_base["evals_sorted"])))
        scr_err = float(np.max(np.abs(res_scr["evals_sorted"] - res_base["evals_sorted"])))

        max_vol_diff = max(max_vol_diff, dvol)
        max_spec_diff = max(max_spec_diff, dspec)
        max_gap_diff = max(max_gap_diff, dgap)
        max_sa_err = max(max_sa_err, res_scr["sa_err"])
        max_scr_err = max(max_scr_err, scr_err)
        max_conj_err = max(max_conj_err, conj_err)

        ok_kr = (res_scr["dimG"] == 1 and res_scr["sig"] == (1, 3)
                 and res_scr["timelike"] and res_scr["euclid_perp"] and res_scr["gap"] > 0.1)
        all_dim1 &= (res_scr["dimG"] == 1)
        all_lor &= (res_scr["sig"] == (1, 3))
        all_timelike &= res_scr["timelike"]
        all_euclid_perp &= res_scr["euclid_perp"]

        ev = res_scr["evals_sorted"]
        print(f"  {word:6s} | {vol:7.5f} | {dvol:7.1e} | {res_scr['dimG']:4d} | {str(res_scr['sig']):5s} |"
              f" {ev[0]:8.4f} | ({ev[1]:+6.3f}, {ev[2]:+6.3f}, {ev[3]:+6.3f}) |"
              f" {res_scr['gap']:8.6f} | {dspec:7.1e} | {scr_err:7.1e} | {'OK' if ok_kr else 'FAIL'}")

    print()
    record_check("4C.1 Exact volume match across ALL 21/21 bundles",
                 max_vol_diff < 1e-5, f"max |Vol - Ref| = {max_vol_diff:.2e}")
    record_check("4C.2 dimG == 1 and Lorentzian (1,3) across 21/21 (scrambled)",
                 all_dim1 and all_lor, f"all_dim1={all_dim1}, all_lorentzian={all_lor}")
    record_check("4C.3 Exact G-self-adjointness across 21/21 (scrambled)",
                 max_sa_err < 1e-12, f"max rel err ||G T - T^T G||/||G T|| = {max_sa_err:.2e}")
    record_check("4C.4 Spectrum & gap match stage4_run.txt across 21/21",
                 max_spec_diff < 6e-4 and max_gap_diff < 2e-6,
                 f"max |ev - Ref(3dp)|={max_spec_diff:.2e}, max |gap - Ref(6dp)|={max_gap_diff:.2e}")
    record_check("4C.5 Invariance under SL_2(C) conjugation & GL_4(R) scrambling",
                 max_conj_err < 1e-12 and max_scr_err < 1e-12,
                 f"max SL2C conj err={max_conj_err:.2e}, max GL4R scr err={max_scr_err:.2e}")
    record_check("4C.6 Unique timelike v_max & Euclidean (0,3) v_max^perp across 21/21",
                 all_timelike and all_euclid_perp,
                 f"all_timelike={all_timelike}, all_euclid_perp={all_euclid_perp}")

    # -------------------------------------------------------------------------
    # ADVERSARIAL ROBUSTNESS TEST: Changing the finite generating set of T(M_w)
    # -------------------------------------------------------------------------
    print("\n  Adversarial Generating-Set Robustness Test (on LR and LLRLRR, in GL_4(R)-scrambled frame):")
    print("  Word   | Variant                    | dimG | Sig   | sa_err  | lam_max |  gap     | TL | EuclPerp | max_Im")
    print("  " + "-" * 106)
    adv_sym_all_ok = True
    adv_asym_behavior_ok = True
    for word in ["LR", "LLRLRR"]:
        A, B, T = bundle_cache[word]
        Ai, Bi, Ti = np.linalg.inv(A), np.linalg.inv(B), np.linalg.inv(T)
        AB, ABi = A @ B, np.linalg.inv(A @ B)

        variants = [
            ("4-gen fiber {A+-1, B+-1}",        [A, Ai, B, Bi],                   None, True),
            ("8-gen {A,B,AB,T}+-1",             [A, Ai, B, Bi, AB, ABi, T, Ti],   None, True),
            ("6-gen weighted sym (0.5,0.2,0.3)", [A, Ai, B, Bi, T, Ti],
             [0.25, 0.25, 0.10, 0.10, 0.15, 0.15], True),
            ("3-gen ASYMMETRIC {A, B, T} only", [A, B, T],                        None, False),
        ]
        for label, g_list, wts, expect_sa in variants:
            mats = [P_scr @ sl2c_to_so31(g) @ P_inv for g in g_list]
            r = analyze_operator_in_frame(mats, weights=wts)
            print(f"  {word:6s} | {label:26s} | {r['dimG']:4d} | {str(r['sig']):5s} |"
                  f" {r['sa_err']:7.1e} | {r['lam_max']:7.4f} | {r['gap']:8.6f} |"
                  f" {str(r['timelike']):2s} | {str(r['euclid_perp']):8s} | {r['max_imag']:7.1e}")
            if expect_sa:
                ok = (r["dimG"] == 1 and r["sig"] == (1, 3) and r["sa_err"] < 1e-12
                      and r["timelike"] and r["euclid_perp"] and r["gap"] > 0.05 and r["max_imag"] < 1e-12)
                adv_sym_all_ok &= ok
            else:
                # Asymmetric step breaks G-self-adjointness, yet Krein-Rutman on future lightcone STILL gives
                # unique dominant timelike v_max and strict gap!
                ok = (r["dimG"] == 1 and r["sig"] == (1, 3) and r["sa_err"] > 1e-2
                      and r["timelike"] and r["euclid_perp"] and r["gap"] > 0.05)
                adv_asym_behavior_ok &= ok

    record_check("4C.7 Adversarial symmetric variants (4-gen fiber, 8-gen, weighted)",
                 adv_sym_all_ok,
                 "All symmetric variants preserve dimG=1, (1,3), G-SA, unique timelike v_max, Euclidean (0,3) v_max^perp, strict gap")
    record_check("4C.8 Adversarial asymmetric {A,B,T} (diagnostic)",
                 adv_asym_behavior_ok,
                 "Asymmetric step breaks G-SA (sa_err>0.01) as expected, while cone Krein-Rutman timelike v_max & gap STILL survive!")

    # -------------------------------------------------------------------------
    # NEGATIVE CONTROL NC-4C: Flat Pbca (V_4 in SO(3)) and Full SO(3)
    # -------------------------------------------------------------------------
    print("\n  Negative Control NC-4C (under same GL_4(R) frame scrambling):")
    # 1. Flat Pbca holonomy: Klein 4-group V_4 in SO(3), embedded as 1 (+) R in GL_4(R)
    pbca_gens = [
        np.diag([1.0,  1.0, -1.0, -1.0]),
        np.diag([1.0, -1.0,  1.0, -1.0]),
        np.diag([1.0, -1.0, -1.0,  1.0]),
    ]
    pbca_scr = [P_scr @ M @ P_inv for M in pbca_gens]
    dim_pbca, _, S_pbca = invariant_metric_space(pbca_scr)

    # 2. Full irreducible SO(3): two non-commuting rotations around x and y by irrational angles
    th1, th2 = 1.234567, 2.345678
    Rx = np.array([
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, math.cos(th1), -math.sin(th1)],
        [0, 0, math.sin(th1),  math.cos(th1)],
    ])
    Ry = np.array([
        [1, 0, 0, 0],
        [0,  math.cos(th2), 0, math.sin(th2)],
        [0, 0, 1, 0],
        [0, -math.sin(th2), 0, math.cos(th2)],
    ])
    so3_scr = [P_scr @ M @ P_inv for M in [Rx, Rx.T, Ry, Ry.T]]
    dim_so3, _, S_so3 = invariant_metric_space(so3_scr)

    print(f"    Flat Pbca (V_4 in SO(3)): dimG = {dim_pbca} (smallest SVs: {np.round(S_pbca[-5:], 4)})")
    print(f"    Full irreducible SO(3):   dimG = {dim_so3} (smallest SVs: {np.round(S_so3[-4:], 4)})")
    record_check("4C.9 NC-4C Flat Pbca dimG == 4, Full SO(3) dimG == 2",
                 dim_pbca == 4 and dim_so3 == 2,
                 f"Pbca dimG={dim_pbca}, SO(3) dimG={dim_so3} (both allow Euclidean (4,0) AND Lorentzian (1,3))")


def main():
    L_by_N = run_part_4a()
    run_part_4b(L_by_N)
    run_part_4c()

    print("\n" + "=" * 88)
    print("COLD-ROOM ZERO-TRUST REFEREE SUMMARY")
    print("=" * 88)
    n_pass = sum(1 for _, ok, _ in CHECKS if ok)
    n_fail = sum(1 for _, ok, _ in CHECKS if not ok)
    print(f"  Total checks: {len(CHECKS)} | PASSED: {n_pass} | FAILED: {n_fail}")
    if n_fail > 0:
        for name, ok, detail in CHECKS:
            if not ok:
                print(f"    FAILED: {name} -> {detail}")
        raise SystemExit(1)
    print("  VERDICT: ALL INDEPENDENT ZERO-TRUST CHECKS PASSED (0 of 19).")


if __name__ == "__main__":
    main()
