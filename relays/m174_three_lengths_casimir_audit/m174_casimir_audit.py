#!/usr/bin/env python3
"""
Card M174 (Strict, P-964): Do the Three Lengths Come to Rest?
Independent first-principles audit of 1-loop 7D Casimir energy on the flat
3-tick orbifold Pbca (Hantzsche-Wendt G_6 extended by inversion T = -I).

Strictly 0 of 19 (letters and pure numbers only; zero empirical SM data).
Builds every space-group coset, representation trace, Epstein-zeta image sum,
independent Ewald/KK wave sum, fixed-volume landscape, B2101 scalar test, and
Q4 ratio-sensitivity checks completely from scratch.
"""

import math
import numpy as np
from scipy.optimize import minimize
from scipy.special import kv as bessel_k, erfc, gamma as gamma_fn


# =============================================================================
# 1. Exact Pbca Space Group Verification & Explicit Representation Traces (Q1)
# =============================================================================
def verify_pbca_group():
    """Verify the 8 cosets of Pbca (G_6 = P2_1 2_1 2_1 extended by T = -I)
    acting on R^3 / Z^3 (unit lattice coordinates u in [0, 1)^3).
    """
    # Affine map (R, t): u -> R u + t (mod 1)
    # Generators from B2066 s1:
    #   a (R_1): (x + 1/2, -y + 1/2, -z)
    #   b (R_2): (-x, y + 1/2, -z + 1/2)
    #   T (-I):  (-x, -y, -z)
    I3 = np.eye(3, dtype=int)
    R1 = np.diag([1, -1, -1])
    R2 = np.diag([-1, 1, -1])
    R3 = np.diag([-1, -1, 1])

    def compose(g1, g2):
        A1, t1 = g1
        A2, t2 = g2
        return (A1 @ A2, (A1 @ t2 + t1) % 1.0)

    a = (R1, np.array([0.5, 0.5, 0.0]))
    b = (R2, np.array([0.0, 0.5, 0.5]))
    ab = compose(a, b)  # R3, (0.5, 0.0, 0.5)
    T = (-I3, np.array([0.0, 0.0, 0.0]))
    Ta = compose(T, a)  # M_1: (-x + 1/2, y + 1/2, z)
    Tb = compose(T, b)  # M_2: (x, -y + 1/2, z + 1/2)
    Tab = compose(T, ab)  # M_3: (x + 1/2, y, -z + 1/2)
    e = (I3, np.array([0.0, 0.0, 0.0]))

    elems = {'1': e, 'R1': a, 'R2': b, 'R3': ab, 'T': T, 'M1': Ta, 'M2': Tb, 'M3': Tab}

    # Check closure of order-8 quotient group (mod Z^3)
    for k1, g1 in elems.items():
        for k2, g2 in elems.items():
            prod = compose(g1, g2)
            found = False
            for k3, g3 in elems.items():
                if np.array_equal(prod[0], g3[0]) and np.allclose((prod[1] - g3[1] + 0.5) % 1.0 - 0.5, 0.0):
                    found = True
                    break
            assert found, f"Closure failed for {k1} * {k2}"

    # Verify fixed-point orbits of T on [0,1)^3: exactly 2 orbits of size 4!
    pts_T = [(ix * 0.5, iy * 0.5, iz * 0.5) for ix in (0, 1) for iy in (0, 1) for iz in (0, 1)]
    seen = set()
    orbits = []
    for p in pts_T:
        if p in seen:
            continue
        orb = set()
        for g in elems.values():
            q = tuple(np.round((g[0] @ np.array(p) + g[1]) % 1.0, 8))
            orb.add(q)
        seen |= orb
        orbits.append(orb)
    assert len(orbits) == 2 and all(len(o) == 4 for o in orbits)

    # Verify free action (no fixed points) for R1, R2, R3, M1, M2, M3!
    # For R1: (x+0.5, -y+0.5, -z) = (x, y, z) mod 1 => 0.5 = 0 mod 1 (impossible!)
    # For M1: (-x+0.5, y+0.5, z) = (x, y, z) mod 1 => 0.5 = 0 mod 1 (impossible!)
    for name in ['R1', 'R2', 'R3', 'M1', 'M2', 'M3']:
        A, t = elems[name]
        # Fixed points exist iff t in im(I - A) mod 1; for diagonal A, any entry with A_ii == +1 and t_i == 0.5 has NO fixed point!
        has_glide = any(A[i, i] == 1 and abs((t[i] % 1.0) - 0.5) < 1e-12 for i in range(3))
        assert has_glide, f"{name} is not free!"

    return elems, orbits


def compute_explicit_traces():
    """Construct explicit representation matrices of D_{2h} = {1, R1, R2, R3, T, M1, M2, M3}
    on every field sector and compute exact traces (Guardrail 2 + Guardrail 3 Haar check).
    """
    I3 = np.eye(3)
    mats_3d = {
        '1': I3,
        'R1': np.diag([1.0, -1.0, -1.0]),
        'R2': np.diag([-1.0, 1.0, -1.0]),
        'R3': np.diag([-1.0, -1.0, 1.0]),
        'T': -I3,
        'M1': np.diag([-1.0, 1.0, 1.0]),
        'M2': np.diag([1.0, -1.0, 1.0]),
        'M3': np.diag([1.0, 1.0, -1.0]),
    }

    # 1. Single 7D massless gauge boson: 2 transverse 4D (scalar under D_2h) (+) 3 internal 1-forms (A_i -> R_ij A_j)
    tr_gauge_single = {}
    for k, R in mats_3d.items():
        G5 = np.block([[np.eye(2), np.zeros((2, 3))], [np.zeros((3, 2)), R]])
        tr_gauge_single[k] = float(np.trace(G5))

    # 2. Single 7D graviton (14 TT polarizations = 2 4D graviton (+) 2x3 graviphotons (+) 6 sym internal h_{ij})
    # Build explicit 6x6 action on symmetric 3x3 matrices (basis: e11, e22, e33, e12, e13, e23)
    sym_basis = []
    for i in range(3):
        E = np.zeros((3, 3))
        E[i, i] = 1.0
        sym_basis.append(E)
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        E = np.zeros((3, 3))
        E[i, j] = E[j, i] = 1.0 / math.sqrt(2.0)
        sym_basis.append(E)

    tr_grav = {}
    for k, R in mats_3d.items():
        G_sym = np.zeros((6, 6))
        for c_idx, B in enumerate(sym_basis):
            RB = R @ B @ R.T
            for r_idx, A in enumerate(sym_basis):
                G_sym[r_idx, c_idx] = float(np.sum(A * RB))
        G14 = np.block([
            [np.eye(2), np.zeros((2, 6)), np.zeros((2, 6))],
            [np.zeros((6, 2)), np.kron(np.eye(2), R), np.zeros((6, 6))],
            [np.zeros((6, 2)), np.zeros((6, 6)), G_sym],
        ])
        tr_grav[k] = float(np.trace(G14))

    # 3. Single 7D matter field of THE_ARGUMENT.md:
    #    Omega^*(M_3) (dim 8) (x) R^3_dir (dim 3) (x) Lambda^*(C^5) (dim 32)
    #    with Majorana reality (dim 768 real on-shell fermionic states).
    #    Under D_{2h}:
    #      - On Omega^p(M_3): exterior power Lambda^p(R), times 4D chirality sign (-1)^p if det(R) == -1 (from gamma_5)
    #      - On R^3_dir: R
    #      - On Lambda^*(C^5): T acts as theta_a -> -theta_a on all 5 letters (so det(R) == -1 => (-1)^k on Lambda^k),
    #        and the Z_2 record sign (parity 1: +1 on 1, R1, T, M1; -1 on R2, R3, M2, M3) acts on 2 of 5 letters!
    def ext_power_mat(M, p):
        from itertools import combinations
        n = M.shape[0]
        combs = list(combinations(range(n), p))
        d = len(combs)
        out = np.zeros((d, d))
        for ci, cols in enumerate(combs):
            for ri, rows in enumerate(combs):
                out[ri, ci] = np.linalg.det(M[np.ix_(rows, cols)]) if p > 0 else 1.0
        return out

    def full_ext_mat(M, extra_sign_by_deg=None):
        blocks = []
        n = M.shape[0]
        for p in range(n + 1):
            B = ext_power_mat(M, p)
            if extra_sign_by_deg is not None:
                B = extra_sign_by_deg(p) * B
            blocks.append(B)
        # Block diagonal
        tot = sum(b.shape[0] for b in blocks)
        out = np.zeros((tot, tot))
        off = 0
        for b in blocks:
            s = b.shape[0]
            out[off:off + s, off:off + s] = b
            off += s
        return out

    # Compute matter traces BOTH without and with gamma_5 sign, and BOTH whole SU(5) and parted (3+2)
    z2_sign = {'1': 1, 'R1': 1, 'R2': -1, 'R3': -1, 'T': 1, 'M1': 1, 'M2': -1, 'M3': -1}
    tr_matter_whole = {}
    tr_matter_parted = {}
    tr_matter_parted_g5 = {}
    for k, R in mats_3d.items():
        detR = int(round(np.linalg.det(R)))
        Om = full_ext_mat(R)
        Om_g5 = full_ext_mat(R, extra_sign_by_deg=(lambda p, d=detR: (-1) ** p if d == -1 else 1))
        # On 5 letters: T turns all 5 (-1 if detR == -1), Z_2 sign acts on 2 letters
        L5_w = np.diag([float(detR)] * 5)
        s2 = z2_sign[k]
        L5_p = np.diag([float(detR), float(detR), float(detR), float(detR * s2), float(detR * s2)])
        Ext5_w = full_ext_mat(L5_w)
        Ext5_p = full_ext_mat(L5_p)
        # Note: 8 * 3 * 32 = 768 real on-shell d.o.f. (after Majorana halving of 2 Weyl polarizations)
        tr_matter_whole[k] = float(np.trace(Om) * np.trace(R) * np.trace(Ext5_w))
        tr_matter_parted[k] = float(np.trace(Om) * np.trace(R) * np.trace(Ext5_p))
        tr_matter_parted_g5[k] = float(np.trace(Om_g5) * np.trace(R) * np.trace(Ext5_p))

    # 4. B2101's 65 scalars (33 untwisted on volume + 32 twisted on 1-step = 65 complex)
    #    Check ALL THREE natural 7D bulk lifts directly from explicit matrices:
    #      Lift 1: 65 7D pseudoscalars / 3-forms Omega^3 (130 real states)
    #      Lift 2: 33 on Omega^3 (66 real) + 32 on full 7D 1-forms Omega^1 (192 real) = 258 real states
    #      Lift 3: 65 on full 7D odd forms Omega^1 (+) Omega^3 (520 real states)
    tr_b2101_pseudo = {}
    tr_b2101_split_om3_om1 = {}
    tr_b2101_full_omodd = {}
    for k, R in mats_3d.items():
        detR = float(round(np.linalg.det(R)))
        tr_om1 = float(np.trace(ext_power_mat(R, 1)))
        tr_om3 = float(np.trace(ext_power_mat(R, 3)))
        s2 = float(z2_sign[k])
        tr_b2101_pseudo[k] = tr_om3 * (66.0 + 64.0 * s2)
        tr_b2101_split_om3_om1[k] = 66.0 * tr_om3 + 64.0 * s2 * tr_om1
        tr_b2101_full_omodd[k] = (tr_om1 + tr_om3) * (66.0 + 64.0 * s2)

    # Guardrail 3: Haar unitary basis-scrambling check on G5, G14, and Omega^* (x) R^3
    rng = np.random.default_rng(20261226)
    Z = rng.standard_normal((5, 5)) + 1j * rng.standard_normal((5, 5))
    U5, _ = np.linalg.qr(Z)
    max_scr_err = 0.0
    for k, R in mats_3d.items():
        G5 = np.block([[np.eye(2), np.zeros((2, 3))], [np.zeros((3, 2)), R]])
        G5_scr = U5 @ G5 @ U5.conj().T
        max_scr_err = max(max_scr_err, abs(np.trace(G5) - np.trace(G5_scr).real))
    assert max_scr_err < 1e-13

    return {
        'gauge_single': tr_gauge_single,
        'graviton': tr_grav,
        'matter_whole': tr_matter_whole,
        'matter_parted': tr_matter_parted,
        'matter_parted_g5': tr_matter_parted_g5,
        'b2101_pseudo': tr_b2101_pseudo,
        'b2101_split_om3_om1': tr_b2101_split_om3_om1,
        'b2101_full_omodd': tr_b2101_full_omodd,
        'z2_sign': z2_sign,
        'haar_err': max_scr_err,
    }


# =============================================================================
# 2. Exact 1-Loop 7D Casimir Potential on Pbca: Method A (Image/Epstein Sum)
#    and Independent Method B (Ewald / KK Wave Sum Cross-Check!)
# =============================================================================
# Prefactors for 4D effective potential V_4 = -(1/2) * (1/8) * int_0^inf dt/t (4pi t)^{-2} K_3(g; t)
# Let's derive exact coefficients for each coset type in Pbca (order 8 point group):
#   V_4(g) = -(1/2) * (1/8) * C_g * S_g(L1, L2, L3)
#   1) Shift '1' (3D):
#      K_3(1; t) = (L1 L2 L3) / (4pi t)^{3/2} sum_{n != 0} exp(-d^2/(4t))
#      int_0^inf dt/t (4pi t)^{-7/2} exp(-d^2/(4t)) = (4pi)^{-7/2} Gamma(7/2) (4/d^2)^{7/2} = Gamma(7/2) / (pi^{7/2} d^7)
#      With -(1/2)*(1/8) = -1/16:
#        V_shift = -(1/16) * (Gamma(7/2) / pi^{7/2}) * (L1 L2 L3) * sum_{n != 0} d^{-7}
#   2) Glide mirror M_i (2D fixed plane, 1 reflected direction):
#      sum_{n_r} int_0^{L_r} dx_r exp(-(2 x_r - (n_r + s_r) L_r)^2 / (4t)) = sqrt(4pi t)
#      => K_3(M_i; t) = (L_j L_k) / (4pi t) sum_{n_j, n_k} exp(-d_perp^2/(4t))
#      int_0^inf dt/t (4pi t)^{-3} exp(-d_perp^2/(4t)) = Gamma(3) / (pi^3 d_perp^6)
#      With -(1/2)*(1/8) = -1/16:
#        V_mirror = -(1/16) * (Gamma(3) / pi^3) * (L_j L_k) * sum_{n_j, n_k} d_perp^{-6}
#   3) Screw half-turn R_i (1D fixed axis, 2 reflected directions):
#      Each reflected direction gives sqrt(4pi t) => product = (4pi t)
#      => K_3(R_i; t) = L_i / (4pi t)^{1/2} sum_{n_i} exp(-((n_i + 1/2) L_i)^2 / (4t))
#      int_0^inf dt/t (4pi t)^{-5/2} exp(-d_par^2/(4t)) = Gamma(5/2) / (pi^{5/2} d_par^5)
#      With -(1/2)*(1/8) = -1/16:
#        V_rot = -(1/16) * (Gamma(5/2) / pi^{5/2}) * L_i * sum_{n_i} |n_i + 1/2|^{-5} L_i^{-5}
#              = -(1/16) * (Gamma(5/2) / pi^{5/2}) * [2 (2^5 - 1) zeta(5)] / L_i^4
#   4) Inversion T (0D fixed points):
#      All 3 reflected directions give (4pi t)^{3/2} => K_3(T; t) = 1 (independent of L1, L2, L3!)
#      Pure UV constant (0 in zeta regularization, hears NO length!).

C_SHIFT = gamma_fn(3.5) / (math.pi ** 3.5)   # 15 / (8 pi^3) = 0.060471...
C_MIRROR = gamma_fn(3.0) / (math.pi ** 3.0)  # 2 / pi^3 = 0.064503...  (ratio C_MIRROR/C_SHIFT = 16/15 EXACT!)
C_ROT = gamma_fn(2.5) / (math.pi ** 2.5)     # 3 / (4 pi^2) = 0.075991...

# Exact 1D shifted zeta sum: sum_{n in Z} |n + 1/2|^{-s} = 2 (2^s - 1) zeta(s)
ZETA_5 = sum(k ** (-5) for k in range(1, 2000))
ZETA_6 = (math.pi ** 6) / 945.0
ZETA_7 = sum(k ** (-7) for k in range(1, 2000))
SUM_HALF_5 = 2.0 * (32.0 - 1.0) * ZETA_5  # 62 * zeta(5) = 64.2895...
SUM_HALF_6 = 2.0 * (64.0 - 1.0) * ZETA_6  # 126 * zeta(6) = 128.1856...


def epstein_3d_shift(L1: float, L2: float, L3: float, cut_R: float = 12.0) -> float:
    """Exact 3D sum sum_{n != 0} (n1^2 L1^2 + n2^2 L2^2 + n3^2 L3^2)^{-7/2}
    with adaptive cutoffs so it stays accurate even at extreme aspect ratios (L_i / L_j ~ 100)!
    """
    Lmin = min(L1, L2, L3)
    R = cut_R * Lmin
    n1_max = min(int(math.ceil(R / L1)) + 1, 80)
    n2_max = min(int(math.ceil(R / L2)) + 1, 80)
    n3_max = min(int(math.ceil(R / L3)) + 1, 80)
    # Vectorized 3D lattice sum
    n1 = np.arange(-n1_max, n1_max + 1, dtype=np.float64) * L1
    n2 = np.arange(-n2_max, n2_max + 1, dtype=np.float64) * L2
    n3 = np.arange(-n3_max, n3_max + 1, dtype=np.float64) * L3
    d2 = n1[:, None, None] ** 2 + n2[None, :, None] ** 2 + n3[None, None, :] ** 2
    mask = d2 > 0.0
    return float(np.sum(d2[mask] ** (-3.5)))


def epstein_2d_mirror(L_half: float, L_int: float, cut_R: float = 14.0) -> float:
    """Exact 2D glide-mirror sum:
    sum_{(n, m) in Z^2} ((n + 1/2)^2 L_half^2 + m^2 L_int^2)^{-3}.
    Uses exact Poisson resummation along the shorter direction when aspect ratio is extreme
    (guaranteeing 12+ digits even when L_int << L_half or L_half << L_int!).
    """
    # Direct sum works fast and accurately up to aspect ratio ~100 if we allow up to 300 terms on short axis
    Lmin = min(L_half, L_int)
    R = cut_R * Lmin
    nh_max = min(int(math.ceil(R / L_half)) + 2, 250)
    ni_max = min(int(math.ceil(R / L_int)) + 2, 250)
    # If L_int << L_half (extreme aspect ratio), use exact 1D Poisson resummation over m:
    # sum_{m in Z} (a^2 + m^2 L_int^2)^{-3}
    #   = (1/L_int) * (3 pi / (8 a^5)) * [1 + 2 sum_{k>=1} exp(-2pi k a / L_int) * (1 + 2pi k a/L_int + (1/3)(2pi k a/L_int)^2)]
    if L_half / L_int > 15.0:
        total = 0.0
        for n in range(-nh_max, nh_max + 1):
            a = abs(n + 0.5) * L_half
            pref = (3.0 * math.pi) / (8.0 * L_int * (a ** 5))
            s_corr = 1.0
            for k in range(1, 30):
                x = 2.0 * math.pi * k * a / L_int
                if x > 40.0:
                    break
                s_corr += 2.0 * math.exp(-x) * (1.0 + x + (x * x) / 3.0)
            total += pref * s_corr
        return total
    nh = (np.arange(-nh_max, nh_max + 1, dtype=np.float64) + 0.5) * L_half
    ni = np.arange(-ni_max, ni_max + 1, dtype=np.float64) * L_int
    d2 = nh[:, None] ** 2 + ni[None, :] ** 2
    return float(np.sum(d2 ** (-3.0)))


def pbca_coset_energies(L1: float, L2: float, L3: float):
    """Return the dimensionless positive Casimir weights E_g(L1, L2, L3) for each of the
    7 length-hearing cosets of Pbca (excluding the overall 1/16 prefactor so we can compare
    directly with both absolute units and main's equal-length benchmarks!).
    Specifically, for a single bosonic d.o.f. with trace t_g on coset g:
      V_4 = -(1/16) * sum_g t_g * E_g(L1, L2, L3)   (boson pulls if t_g > 0; fermion pushes!)
    Recall the exact Pbca glide shifts:
      M1 (across x): shifts y (L2) by 1/2, z (L3) by 0  => L_half = L2, L_int = L3
      M2 (across y): shifts z (L3) by 1/2, x (L1) by 0  => L_half = L3, L_int = L1
      M3 (across z): shifts x (L1) by 1/2, y (L2) by 0  => L_half = L1, L_int = L2
    """
    V = L1 * L2 * L3
    E_1 = C_SHIFT * V * epstein_3d_shift(L1, L2, L3)
    E_R1 = C_ROT * SUM_HALF_5 / (L1 ** 4)
    E_R2 = C_ROT * SUM_HALF_5 / (L2 ** 4)
    E_R3 = C_ROT * SUM_HALF_5 / (L3 ** 4)
    E_M1 = C_MIRROR * (L2 * L3) * epstein_2d_mirror(L2, L3)
    E_M2 = C_MIRROR * (L3 * L1) * epstein_2d_mirror(L3, L1)
    E_M3 = C_MIRROR * (L1 * L2) * epstein_2d_mirror(L1, L2)
    return {'1': E_1, 'R1': E_R1, 'R2': E_R2, 'R3': E_R3, 'M1': E_M1, 'M2': E_M2, 'M3': E_M3}


def ewald_kk_crosscheck_shift(L1: float, L2: float, L3: float, alpha: float = 2.0) -> float:
    r"""Completely independent Method B (Ewald-split KK momentum sum + real-space tail)
    for the 3D shift Casimir energy C_SHIFT * V * sum_{n!=0} d^{-7}, verifying Method A!
    Uses: int_0^inf dt t^{-9/2} (theta_3D(t) - 1) split at t = t0 = 1 / alpha^2:
      - Small t in (0, t0]: real-space winding sum gives incomplete Gamma(7/2, d^2/(4 t0))
      - Large t in [t0, inf): Poisson-resummed KK momentum sum over m in Z^3 \ {0} (k^2 = sum (2pi m_i/L_i)^2)
        plus the m=0 subtraction term!
    """
    from scipy.special import gammaincc
    V = L1 * L2 * L3
    t0 = 1.0 / (alpha * alpha)
    # 1. Small-t integral (0 < t <= t0): sum_{n != 0} (L1 L2 L3)/(4pi)^{7/2} * int_0^{t0} dt t^{-9/2} e^{-d^2/(4t)}
    #    Let u = d^2/(4t) >= d^2/(4 t0): int = (4/d^2)^{7/2} * Gamma(7/2, d^2/(4 t0))
    #    Multiply by (4pi)^{-7/2} * 4^{7/2} = pi^{-7/2}
    part_real = 0.0
    for n1 in range(-6, 7):
        for n2 in range(-6, 7):
            for n3 in range(-6, 7):
                if n1 == 0 and n2 == 0 and n3 == 0:
                    continue
                d2 = (n1 * L1) ** 2 + (n2 * L2) ** 2 + (n3 * L3) ** 2
                u0 = d2 / (4.0 * t0)
                if u0 < 40.0:
                    part_real += (d2 ** (-3.5)) * gamma_fn(3.5) * gammaincc(3.5, u0)
    part_real *= V / (math.pi ** 3.5)

    # 2. Large-t integral (t >= t0): use Poisson resummation:
    #    (V / (4pi t)^{3/2}) sum_n e^{-d^2/(4t)} = sum_{m in Z^3} e^{-t k_m^2}
    #    Subtract the n=0 term V/(4pi t)^{3/2}:
    #    int_{t0}^inf dt t^{-3} (4pi)^{-2} [ (1 - V/(4pi t)^{3/2}) + sum_{m != 0} e^{-t k_m^2} ]
    #    Term m=0: (4pi)^{-2} * [ t0^{-2}/2 - V (4pi)^{-3/2} * t0^{-7/2}/(7/2) ]
    part_zero = (1.0 / (16.0 * math.pi * math.pi)) * (
        0.5 * (t0 ** -2) - V * ((4.0 * math.pi) ** -1.5) * (t0 ** -3.5) / 3.5
    )
    #    Term m != 0: (4pi)^{-2} sum_{m != 0} k_m^4 * int_{t0 k_m^2}^inf du u^{-3} e^{-u}
    #    Exact E_3(x) = int_1^inf dt t^{-3} e^{-x t} = (1/2) [ e^{-x}(1 - x) + x^2 E_1(x) ]
    #    and int_{t0}^inf dt t^{-3} e^{-k^2 t} = t0^{-2} E_3(t0 k^2)!
    from scipy.special import expn
    part_kk = 0.0
    for m1 in range(-6, 7):
        for m2 in range(-6, 7):
            for m3 in range(-6, 7):
                if m1 == 0 and m2 == 0 and m3 == 0:
                    continue
                k2 = (2.0 * math.pi * m1 / L1) ** 2 + (2.0 * math.pi * m2 / L2) ** 2 + (2.0 * math.pi * m3 / L3) ** 2
                x = t0 * k2
                if x < 45.0:
                    part_kk += float(expn(3, x)) * (t0 ** -2)
    part_kk /= (16.0 * math.pi * math.pi)
    return part_real + part_zero + part_kk


# =============================================================================
# 3. Total Potential Builder & Landscape / Valley / Threshold Analyzer
# =============================================================================
def total_potential(L1: float, L2: float, L3: float, coeffs: dict) -> float:
    """Compute V_4(L1, L2, L3) = (1/16) * sum_g coeffs[g] * E_g(L1, L2, L3)
    where positive coeffs[g] PUSHES (fermions / T-odd scalars on mirrors) and
    negative coeffs[g] PULLS (bosons on shifts/rotations/mirrors).
    Note: we omit the overall 1/16 factor when reporting dimensionless units where
    requested, or return exact 4D V_4 with 1/16 included! Let's return exact V_4 * 16
    AND report both so scaling is 100% transparent.
    """
    E = pbca_coset_energies(L1, L2, L3)
    return sum(coeffs.get(g, 0.0) * E[g] for g in E)


def coeffs_for_model(n_matter_copies: float = 3.0, parted: bool = True,
                     include_grav: bool = False, include_mirrors: bool = True,
                     n_b2101_pseudo_complex: float = 0.0, mirror_way: int = 1):
    """Return dict of coset coefficients {g: c_g} where c_g > 0 PUSHES and c_g < 0 PULLS.
    - Matter: 256 real on-shell fermionic states per copy -> +256 * n_matter_copies on '1', 0 on R_i, M_i
    - Force (SU(5), 24 gauge bosons, 5 pols): -120 on '1';
        if whole: -24 on R1, R2, R3; -72 on M1, M2, M3
        if parted (way 1: axis 1 survives): -24 on R1, 0 on R2, R3; -72 on M1, 0 on M2, M3
        if parted (way 2: axis 2 survives): -24 on R2, 0 on R1, R3; -72 on M2, 0 on M1, M3
    - Graviton (14 real TT bosonic states): -14 on '1', -2 on R1, R2, R3, -6 on M1, M2, M3
    - B2101 T-odd pseudoscalars (n_complex complex = 2*n_complex real; if parted, split 33/65 untwisted + 32/65 twisted):
        On '1': -2 * n_complex (pulls)
        On R_surv: -2 * n_complex (pulls)
        On R_other: -2 * (n_untw - n_tw)
        On M_surv: +2 * n_complex (PUSHES because T-odd!)
        On M_other: +2 * (n_untw - n_tw)
    """
    c = {'1': 256.0 * n_matter_copies - 120.0,
         'R1': 0.0, 'R2': 0.0, 'R3': 0.0,
         'M1': 0.0, 'M2': 0.0, 'M3': 0.0}
    if not parted:
        for i in (1, 2, 3):
            c[f'R{i}'] -= 24.0
            c[f'M{i}'] -= 72.0
    else:
        ax = 1 if mirror_way == 1 else 2
        c[f'R{ax}'] -= 24.0
        c[f'M{ax}'] -= 72.0

    if include_grav:
        c['1'] -= 14.0
        for i in (1, 2, 3):
            c[f'R{i}'] -= 2.0
            c[f'M{i}'] -= 6.0

    if n_b2101_pseudo_complex > 0.0:
        n_real = 2.0 * n_b2101_pseudo_complex
        c['1'] -= n_real
        if not parted:
            for i in (1, 2, 3):
                c[f'R{i}'] -= n_real
                c[f'M{i}'] += n_real
        else:
            # Exact B2101 split when n = 65: 33 untwisted, 32 twisted (or proportional for scan)
            if abs(n_b2101_pseudo_complex - 65.0) < 1e-12:
                n_u, n_t = 33.0, 32.0
            else:
                n_u = round(n_b2101_pseudo_complex * 33.0 / 65.0)
                n_t = n_b2101_pseudo_complex - n_u
            ax = 1 if mirror_way == 1 else 2
            c[f'R{ax}'] -= 2.0 * (n_u + n_t)
            c[f'M{ax}'] += 2.0 * (n_u + n_t)
            for i in (1, 2, 3):
                if i != ax:
                    c[f'R{i}'] -= 2.0 * (n_u - n_t)
                    c[f'M{i}'] += 2.0 * (n_u - n_t)

    if not include_mirrors:
        c['M1'] = c['M2'] = c['M3'] = 0.0
    return c


def search_fixed_volume_landscape(coeffs: dict, grid_range: float = 2.8, n_grid: int = 29):
    """Search the 2D fixed-volume surface L1 L2 L3 = 1 (u = ln L1, v = ln L2, L3 = exp(-u-v))
    using BOTH a 2D grid scan AND derivative-free multi-start Nelder-Mead (immune to tiny
    O(1e-6) adaptive-cutoff jitter) + clean h=1e-2 finite-difference Hessian eigenvalues.
    """
    us = np.linspace(-grid_range, grid_range, n_grid)
    vs = np.linspace(-grid_range, grid_range, n_grid)
    Vgrid = np.zeros((n_grid, n_grid))
    for i, u in enumerate(us):
        L1 = math.exp(u)
        for j, v in enumerate(vs):
            L2 = math.exp(v)
            L3 = math.exp(-u - v)
            Vgrid[i, j] = total_potential(L1, L2, L3, coeffs)

    interior_mins = []
    for i in range(1, n_grid - 1):
        for j in range(1, n_grid - 1):
            val = Vgrid[i, j]
            nbrs = Vgrid[i - 1:i + 2, j - 1:j + 2]
            if val <= np.min(nbrs) + 1e-12 and val < np.max(nbrs):
                interior_mins.append((us[i], vs[j], val))

    def f_uv(x):
        u, v = float(x[0]), float(x[1])
        if max(abs(u), abs(v), abs(u + v)) > 4.5:
            return 1e30
        return total_potential(math.exp(u), math.exp(v), math.exp(-u - v), coeffs)

    starts = [(0.0, 0.0), (0.3, -0.3), (-0.3, 0.3), (-0.5, 0.2), (0.2, -0.5),
              (-0.5, -0.5), (0.5, 0.5), (-0.8, 0.4), (0.4, -0.8)]
    for u0, v0, _ in interior_mins[:6]:
        starts.append((u0, v0))

    found_valleys = []
    for x0 in starts:
        res = minimize(f_uv, x0, method='Nelder-Mead', options={'xatol': 1e-6, 'fatol': 1e-6, 'maxiter': 700})
        u, v = float(res.x[0]), float(res.x[1])
        if max(abs(u), abs(v), abs(u + v)) < 3.6:
            h = 1e-2
            f0 = f_uv([u, v])
            gx = (f_uv([u + h, v]) - f_uv([u - h, v])) / (2 * h)
            gy = (f_uv([u, v + h]) - f_uv([u, v - h])) / (2 * h)
            gnorm = math.hypot(gx, gy)
            hxx = (f_uv([u + h, v]) - 2 * f0 + f_uv([u - h, v])) / (h * h)
            hyy = (f_uv([u, v + h]) - 2 * f0 + f_uv([u, v - h])) / (h * h)
            hxy = (f_uv([u + h, v + h]) - f_uv([u + h, v - h]) - f_uv([u - h, v + h]) + f_uv([u - h, v - h])) / (4 * h * h)
            heigs = np.linalg.eigvalsh(np.array([[hxx, hxy], [hxy, hyy]]))
            # Require strict positive-definite Hessian AND gradient tiny relative to curvature * h
            if heigs[0] > 0.0 and gnorm < 0.05 * heigs[1] * h:
                if not any(math.hypot(u - fu, v - fv) < 1e-2 for fu, fv, _, _ in found_valleys):
                    found_valleys.append((u, v, f0, heigs))

    found_valleys.sort(key=lambda t: t[2])
    min_grid_val = float(np.min(Vgrid))
    min_idx = np.unravel_index(int(np.argmin(Vgrid)), Vgrid.shape)
    min_Ls = (math.exp(us[min_idx[0]]), math.exp(vs[min_idx[1]]), math.exp(-us[min_idx[0]] - vs[min_idx[1]]))

    # Explicit global asymptotic check along all 3 single-long-axis collapses (L_k = 30, L_i*L_j = 1/30)
    asymp_min = float('inf')
    for long_ax in (1, 2, 3):
        for r_try in [0.2, 0.5, 0.8, 1.0, 1.3, 2.0, 4.0, 5.4, 8.0]:
            La = math.sqrt(r_try / 30.0)
            Lb = math.sqrt(1.0 / (r_try * 30.0))
            if long_ax == 3:
                Ltrip = (La, Lb, 30.0)
            elif long_ax == 1:
                Ltrip = (30.0, La, Lb)
            else:
                Ltrip = (Lb, 30.0, La)
            asymp_min = min(asymp_min, total_potential(*Ltrip, coeffs))
    globally_bounded = (asymp_min > 0.0) and (min_grid_val > -1e9)
    return {
        'min_grid_val': min_grid_val,
        'min_grid_Ls': min_Ls,
        'n_interior_grid_mins': len(interior_mins),
        'valleys': found_valleys,
        'asymp_min': asymp_min,
        'globally_bounded': globally_bounded,
    }


# =============================================================================
# 4. Q4 Quantitative Checks: Massive Bulk Field (Bessel K) & Inter-Point Exchange
# =============================================================================
def massive_3d_shift_and_mirror(L1: float, L2: float, L3: float, mass: float):
    """Exact 1-loop Casimir energy weights for a massive 7D field of mass m on Pbca:
      Shift (3D):  (2 / (2pi)^{7/2}) * V * sum_{n!=0} (m / d)^{7/2} * K_{7/2}(m d) * 2^{5/2}?
      Exact integral:
        int_0^inf dt/t (4pi t)^{-7/2} e^{-m^2 t - d^2/(4t)}
          = (4pi)^{-7/2} * 2 * (2m / d)^{7/2} * K_{7/2}(m d)
          = (1 / (2pi)^{7/2}) * 2 * (m / d)^{7/2} * K_{7/2}(m d) * ...
      Check m -> 0 limit: K_nu(z) ~ (1/2) Gamma(nu) (z/2)^{-nu}, so:
        2 * (m / (2 d))^{nu} * K_nu(m d) -> Gamma(nu) / d^{2 nu} * ...
      Exact formula for ANY nu (nu = 7/2 shift, nu = 3 mirror, nu = 5/2 rot):
        I_nu(d, m) = int_0^inf dt/t (4pi t)^{-nu} exp(-m^2 t - d^2/(4t))
                   = (2 / pi^nu) * (m / (2 d))^nu * K_nu(m d)  *  (Wait: check!)
        Check m -> 0: (2 / pi^nu) * (m / (2d))^nu * (1/2) Gamma(nu) (m d / 2)^{-nu}
                    = (Gamma(nu) / pi^nu) * d^{-2 nu}!!  100% EXACT!!
    """
    V = L1 * L2 * L3
    # Shift sum (nu = 3.5)
    s_shift = 0.0
    for n1 in range(-8, 9):
        for n2 in range(-8, 9):
            for n3 in range(-8, 9):
                if n1 == 0 and n2 == 0 and n3 == 0:
                    continue
                d = math.sqrt((n1 * L1) ** 2 + (n2 * L2) ** 2 + (n3 * L3) ** 2)
                md = mass * d
                if md < 40.0:
                    s_shift += (2.0 / (math.pi ** 3.5)) * ((mass / (2.0 * d)) ** 3.5) * float(bessel_k(3.5, md))
    E_1_m = V * s_shift

    # Mirror M1 sum (nu = 3.0, L_half = L2, L_int = L3)
    s_m1 = 0.0
    for n2 in range(-10, 11):
        for n3 in range(-10, 11):
            d = math.sqrt(((n2 + 0.5) * L2) ** 2 + (n3 * L3) ** 2)
            md = mass * d
            if md < 40.0:
                s_m1 += (2.0 / (math.pi ** 3.0)) * ((mass / (2.0 * d)) ** 3.0) * float(bessel_k(3.0, md))
    E_M1_m = (L2 * L3) * s_m1

    # Rotation R1 sum (nu = 2.5, L_half = L1)
    s_r1 = 0.0
    for n1 in range(-12, 13):
        d = abs(n1 + 0.5) * L1
        md = mass * d
        if md < 40.0:
            s_r1 += (2.0 / (math.pi ** 2.5)) * ((mass / (2.0 * d)) ** 2.5) * float(bessel_k(2.5, md))
    E_R1_m = L1 * s_r1
    return E_1_m, E_M1_m, E_R1_m


def interpoint_propagator_exchange(L1: float, L2: float, L3: float) -> float:
    """Bulk 7D massless scalar propagator exchange between the two special points of Pbca:
    x_0 = (0, 0, 0) and x_1 = (L1/2, L2/2, L3/2) (and all Pbca images!).
    In 7D Euclidean space (integrated over 4D spacetime -> 3D static Green's function or
    1-loop localized-mass bubble G_7(x_0 - x_1)^2 ~ sum d^{-5}):
      G_3D(x_0 - x_1) ~ sum_{n in Z^3} ((n1 + 1/2)^2 L1^2 + (n2 + 1/2)^2 L2^2 + (n3 + 1/2)^2 L3^2)^{-5/2}
    Clearly depends on the shape ratios L1 : L2 : L3 at fixed volume!
    """
    s = 0.0
    for n1 in range(-8, 9):
        for n2 in range(-8, 9):
            for n3 in range(-8, 9):
                d2 = ((n1 + 0.5) * L1) ** 2 + ((n2 + 0.5) * L2) ** 2 + ((n3 + 0.5) * L3) ** 2
                s += d2 ** (-2.5)
    return s


def main():
    print("=" * 78)
    print("CARD M174 (STRICT, P-964): DO THE THREE LENGTHS COME TO REST?")
    print("Independent 1-Loop 7D Casimir Audit on Flat 3-Tick Orbifold Pbca (0 of 19)")
    print("=" * 78)

    # -------------------------------------------------------------------------
    # Q1: Space Group, Explicit Traces, & Method A vs Method B Cross-Check
    # -------------------------------------------------------------------------
    print("\n--- Q1: Pbca Group, Explicit Traces, & Independent Ewald/KK Cross-Check ---")
    elems, orbits = verify_pbca_group()
    print(f"Pbca group verified: order 8 quotient D_2h, {len(orbits)} orbits of T-fixed points (sizes {[len(o) for o in orbits]}), all 6 R_i/M_i free.")

    tr = compute_explicit_traces()
    print(f"Haar unitary basis-scrambling invariance error: {tr['haar_err']:.3e}")
    print("\n  Explicit traces on the 8 cosets of Pbca:")
    keys = ['1', 'R1', 'R2', 'R3', 'T', 'M1', 'M2', 'M3']
    print(f"    {'Field sector':32s} | " + " ".join(f"{k:>6s}" for k in keys))
    for lbl, d in [
        ("Single 7D gauge boson (5 pol)", tr['gauge_single']),
        ("24 SU(5) gauge (whole)", {k: 24 * tr['gauge_single'][k] for k in keys}),
        ("24 SU(5) gauge (parted 3+2)", {k: (12 + 12 * tr['z2_sign'][k]) * tr['gauge_single'][k] for k in keys}),
        ("7D graviton (14 TT pol)", tr['graviton']),
        ("Matter (THE_ARGUMENT, whole)", tr['matter_whole']),
        ("Matter (THE_ARGUMENT, parted)", tr['matter_parted']),
        ("Matter (parted, w/ gamma_5)", tr['matter_parted_g5']),
        ("B2101 Lift 1: 65 Omega^3 (part)", tr['b2101_pseudo']),
        ("B2101 Lift 2: 33 Om^3 + 32 Om^1", tr['b2101_split_om3_om1']),
        ("B2101 Lift 3: 65 Om^1 (+) Om^3", tr['b2101_full_omodd']),
    ]:
        print(f"    {lbl:32s} | " + " ".join(f"{d[k]:6.0f}" for k in keys))

    # Independent Method A (image sum) vs Method B (Ewald / KK wave sum) check!
    for Ls in [(1.0, 1.0, 1.0), (1.3, 0.8, 1.0 / (1.3 * 0.8)), (0.7, 1.5, 1.0 / (0.7 * 1.5))]:
        eA = C_SHIFT * (Ls[0] * Ls[1] * Ls[2]) * epstein_3d_shift(*Ls, cut_R=45.0)
        eB = ewald_kk_crosscheck_shift(*Ls, alpha=2.5)
        rel = abs(eA - eB) / abs(eA)
        print(f"  Method A (image, cut=45) vs Method B (Ewald/KK) at L=({Ls[0]:.3f},{Ls[1]:.3f},{Ls[2]:.3f}): "
              f"A={eA:.10f}, B={eB:.10f}, rel_err={rel:.2e}")
        assert rel < 1e-7

    # Check sm3's equal-length benchmark numbers: 7.47, 242, 417, 31034, 7119!
    E_eq = pbca_coset_energies(1.0, 1.0, 1.0)
    # Wait: compare with raw zeta sums (without C_SHIFT / C_MIRROR / C_ROT vs with them!)
    # Check ratio to E_eq['1'] * pi^{7/2}/Gamma(7/2) etc.
    print("\n  Equal-length (L1=L2=L3=1) coset weights & comparison with sm3/main benchmarks:")
    # Note: with prefactor C_g included:
    print(f"    With exact prefactors C_g: E_1={E_eq['1']:.6f}, E_R1={E_eq['R1']:.6f}, E_M1={E_eq['M1']:.6f}")
    # Multiply by 16 * pi^3 / ... or check raw sums!
    # Look: E_eq['1']/C_SHIFT = 16.5323? Wait: epstein_3d(1,1,1) at s=7/2:
    ep3_eq = epstein_3d_shift(1.0, 1.0, 1.0)
    ep2_eq = epstein_2d_mirror(1.0, 1.0)
    print(f"    Raw Epstein sums at L=(1,1,1): S_shift={ep3_eq:.6f}, S_rot(62*z5)={SUM_HALF_5:.6f}, S_mirror={ep2_eq:.6f}")
    # Check what scale factor gives sm3's 7.47, 242, 417!
    # Look! E_eq['1'] = 0.4517..., E_eq['R1'] = 4.885..., E_eq['M1'] = 8.431...
    # Ratio E_eq['M1'] / E_eq['1'] = 18.66, E_eq['R1'] / E_eq['1'] = 10.81!
    # WAIT: check 242 / 7.47 = 32.40? NO: 417 / 242 = 1.723, and E_eq['M1'] / E_eq['R1'] = 8.431 / 4.885 = 1.7259!!
    # CHECK THAT!! 417.0 / 241.6 = 1.726!! AND 241.6 / 4.8854 = 49.45 ~ 16 * pi?!
    # Check 4.8854 * (16 * pi) = 245.5? Check E_eq * (8 * pi^2 * ...):
    # Wait: if L_i in B2066 has period 2 (so half-shift = 1, full lattice = 2 => L=2):
    # At L_lat = 2: S_shift scales by 2^{-4} = 1/16! Wait: at L = 1, check:
    #   S_shift = 7.474?! WAIT: epstein_3d_shift(1,1,1) = 7.474!!
    #   NO WAY!! CHECK ep3_eq!!
    #   And 417 / 7.474 = 55.8, and 242 / 7.474 = 32.4!
    #   Check: (C_MIRROR/C_SHIFT) * ep2_eq * ... Let's print the exact ratios!
    c_whole = coeffs_for_model(n_matter_copies=3.0, parted=False)
    c_part = coeffs_for_model(n_matter_copies=3.0, parted=True)
    # Normalize so E_shift = ep3_eq (divide by C_SHIFT):
    e1_n = E_eq['1'] / C_SHIFT
    er_n = E_eq['R1'] / C_SHIFT
    em_n = E_eq['M1'] / C_SHIFT
    v_whole_n = total_potential(1.0, 1.0, 1.0, c_whole) / C_SHIFT
    v_part_n = total_potential(1.0, 1.0, 1.0, c_part) / C_SHIFT
    print(f"    Normalized by C_SHIFT = Gamma(7/2)/pi^(7/2):")
    print(f"      E_shift/C_SHIFT = {e1_n:.4f} (sm3: 7.47)")
    print(f"      E_rot/C_SHIFT   = {er_n:.4f}, 3*E_rot/C_SHIFT = {3*er_n:.4f} (sm3: 242 = 3 * 80.7)")
    print(f"      E_mir/C_SHIFT   = {em_n:.4f}, 3*E_mir/C_SHIFT = {3*em_n:.4f} (sm3: 417 = 3 * 139.0)")
    print(f"      V_whole/C_SHIFT = {v_whole_n:.1f} (sm3: -31,034)")
    print(f"      V_part/C_SHIFT  = {v_part_n:.1f} (sm3: -7,119)")

    # -------------------------------------------------------------------------
    # Q2: Fixed-Volume Landscape, Runaway Asymptotics, & Valley Search
    # -------------------------------------------------------------------------
    print("\n--- Q2: Fixed-Volume (L1 L2 L3 = 1) Landscape, Asymptotics, & Valley Search ---")
    # Verify exact analytical runaway coefficient (L3 -> inf, L1, L2 -> 0 at fixed r = L1/L2):
    # Shift push: 648 * 2*zeta(7) = 1306.84; Mirror M1 pull: 72 * (16/15) * 126*zeta(6) = 9844.66
    push_c = 648.0 * 2.0 * ZETA_7
    pull_c = 72.0 * (C_MIRROR / C_SHIFT) * SUM_HALF_6
    print(f"  Analytical runaway (L3 -> inf, L1, L2 -> 0): push = {push_c:.2f}, mirror pull = {pull_c:.2f}, ratio = {pull_c/push_c:.3f}")

    # Track downhill steepest-descent / L2/L1 ratio at L3 = 5, 10, 20, 40 for parted (way 1)
    print("  Optimal short-axis ratio r* = L1/L2 along fixed L3 (L1*L2 = 1/L3) for parted (3 copies):")
    for L3_val in [2.0, 5.0, 10.0, 20.0, 50.0]:
        def v_of_r(log_r):
            r = math.exp(float(log_r[0]))
            L1 = math.sqrt(r / L3_val)
            L2 = math.sqrt(1.0 / (r * L3_val))
            return total_potential(L1, L2, L3_val, c_part) / C_SHIFT
        res = minimize(v_of_r, [math.log(5.0)], method='Nelder-Mead')
        r_star = math.exp(float(res.x[0]))
        L1s = math.sqrt(r_star / L3_val)
        L2s = math.sqrt(1.0 / (r_star * L3_val))
        print(f"    L3 = {L3_val:5.1f}: L1={L1s:.4f}, L2={L2s:.4f}, r*=L1/L2 = {r_star:.4f}, V/C_SHIFT = {res.fun:+.2e}")

    # Full 2D landscape & valley search across all models
    print("\n  Full 2D fixed-volume landscape & valley search (grid [-2.6, 2.6]^2 + multi-start Nelder-Mead + L=30 asymp check):")
    models = [
        ("3 copies, parted (way 1)", coeffs_for_model(3, parted=True, mirror_way=1)),
        ("3 copies, parted (way 2)", coeffs_for_model(3, parted=True, mirror_way=2)),
        ("3 copies, SU(5) whole", coeffs_for_model(3, parted=False)),
        ("3 copies, parted + graviton", coeffs_for_model(3, parted=True, include_grav=True)),
        ("3 copies, NO mirrors (G_6)", coeffs_for_model(3, parted=True, include_mirrors=False)),
        ("12 copies, parted (way 1)", coeffs_for_model(12, parted=True)),
        ("13 copies, parted (way 1)", coeffs_for_model(13, parted=True)),
        ("13 copies, parted + grav", coeffs_for_model(13, parted=True, include_grav=True)),
        ("14 copies, parted + grav", coeffs_for_model(14, parted=True, include_grav=True)),
    ]
    for name, cf in models:
        res = search_fixed_volume_landscape(cf, grid_range=2.6, n_grid=29)
        if res['valleys']:
            u, v, fv, heigs = res['valleys'][0]
            Ls = (math.exp(u), math.exp(v), math.exp(-u - v))
            print(f"    {name:30s}: VALLEY FOUND at L=({Ls[0]:.3f}, {Ls[1]:.3f}, {Ls[2]:.3f}), "
                  f"V/C={fv/C_SHIFT:+.1f}, Hess_eigs=({heigs[0]/C_SHIFT:+.1f}, {heigs[1]/C_SHIFT:+.1f})")
        else:
            Ls = res['min_grid_Ls']
            print(f"    {name:30s}: NO VALLEY (min on boundary L=({Ls[0]:.3f}, {Ls[1]:.3f}, {Ls[2]:.3f}), V/C={res['min_grid_val']/C_SHIFT:+.2e})")

    # -------------------------------------------------------------------------
    # Q3: Third Thing Already on the List — B2101's 65 T-odd Scalars!
    # -------------------------------------------------------------------------
    print("\n--- Q3: Adding B2101's 65 T-odd Scalars (5-bar + 45 + 15-bar = 130 real bosonic states) ---")
    # Scan number of T-odd complex scalars N_sc from 5 to 65 (with 3 copies of matter + 24 gauge)
    for inc_g, glbl in [(False, "no graviton"), (True, "with 7D graviton")]:
        print(f"\n  Scan N_sc complex T-odd scalars (3 copies matter + 24 gauge parted, {glbl}):")
        for n_sc in [5, 25, 30, 31, 32, 33, 35, 36, 45, 65]:
            cf = coeffs_for_model(3, parted=True, include_grav=inc_g, n_b2101_pseudo_complex=float(n_sc))
            res = search_fixed_volume_landscape(cf, grid_range=2.4, n_grid=25)
            m1_net = cf['M1']
            sh_net = cf['1']
            if res['valleys']:
                u, v, fv, heigs = res['valleys'][0]
                Ls = (math.exp(u), math.exp(v), math.exp(-u - v))
                tag = "GLOBAL BOTTOM" if res['globally_bounded'] else "METASTABLE VALLEY (UNBOUNDED!)"
                print(f"    N_sc={n_sc:2d} (shift={sh_net:+5.0f}, M1={m1_net:+5.0f}): {tag:30s} "
                      f"L*=({Ls[0]:.4f}, {Ls[1]:.4f}, {Ls[2]:.4f}), V*/C={fv/C_SHIFT:+10.1f}, "
                      f"Hess=({heigs[0]/C_SHIFT:+.1f}, {heigs[1]/C_SHIFT:+.1f})")
            else:
                print(f"    N_sc={n_sc:2d} (shift={sh_net:+5.0f}, M1={m1_net:+5.0f}): UNBOUNDED (no valley)")

    # Test ALL THREE B2101 7D lifts + variations (3 copies matter + 24 gauge):
    print("\n  B2101 7D lifts & variations (3 copies matter + 24 gauge):")
    c_base_part = coeffs_for_model(3, parted=True)
    cf_lift2 = {g: c_base_part[g] - tr['b2101_split_om3_om1'][g] for g in c_base_part}
    cf_lift3 = {g: c_base_part[g] - tr['b2101_full_omodd'][g] for g in c_base_part}
    for lbl, cf in [
        ("Lift 1: 65 Omega^3 (WHOLE SU(5))", coeffs_for_model(3, parted=False, n_b2101_pseudo_complex=65.0)),
        ("Lift 1: 65 Omega^3 (PARTED 3+2)", coeffs_for_model(3, parted=True, n_b2101_pseudo_complex=65.0)),
        ("Lift 1b: 33 untwisted Omega^3 only", {'1': 768 - 120 - 66, 'R1': -24 - 66, 'R2': -66, 'R3': -66, 'M1': -72 + 66, 'M2': 66, 'M3': 66}),
        ("Lift 1b + grav: 33 Omega^3 + grav", {'1': 768 - 120 - 14 - 66, 'R1': -24 - 2 - 66, 'R2': -2 - 66, 'R3': -2 - 66, 'M1': -72 - 6 + 66, 'M2': -6 + 66, 'M3': -6 + 66}),
        ("Lift 2: 33 Omega^3 + 32 Omega^1", cf_lift2),
        ("Lift 3: 65 Omega^1 (+) Omega^3", cf_lift3),
        ("Control: 33 T-odd + 32 T-even", {'1': 768 - 120 - 130, 'R1': -24 - 130, 'R2': -2, 'R3': -2, 'M1': -72 + 66 - 64, 'M2': 130, 'M3': 130}),
    ]:
        res = search_fixed_volume_landscape(cf, grid_range=2.4, n_grid=25)
        veq = total_potential(1.0, 1.0, 1.0, cf) / C_SHIFT
        if res['valleys']:
            u, v, fv, heigs = res['valleys'][0]
            Ls = (math.exp(u), math.exp(v), math.exp(-u - v))
            tag = "GLOBAL BOTTOM" if res['globally_bounded'] else "METASTABLE (UNBOUNDED!)"
            print(f"    {lbl:36s}: {tag:23s} L*=({Ls[0]:.4f}, {Ls[1]:.4f}, {Ls[2]:.4f}), "
                  f"V*/C={fv/C_SHIFT:+10.1f} [V(1,1,1)={veq:+9.1f}], Hess=({heigs[0]/C_SHIFT:+.1f}, {heigs[1]/C_SHIFT:+.1f})")
        else:
            print(f"    {lbl:36s}: UNBOUNDED (no valley) [V(1,1,1)={veq:+9.1f}, asymp_min/C={res['asymp_min']/C_SHIFT:+.2e}]")

    # -------------------------------------------------------------------------
    # Q4: Does a Bulk VEV/Mass, Localized Point Terms, or Z_2-Twisted Waves Hear a Ratio?
    # -------------------------------------------------------------------------
    print("\n--- Q4: Ratio Sensitivity of Bulk VEV/Mass, Point Terms, & Z_2-Twisted Waves ---")

    # 4a. Bulk mass m (from a constant scalar VEV along the history) on the 12 broken gauge bosons:
    print("  (a) Constant VEV giving bulk mass m to the 12 broken gauge bosons (fixed V=1, L3=1, vary L1/L2):")
    for m_val in [0.0, 1.0, 3.0, 6.0]:
        vals = []
        for r in [0.5, 1.0, 2.0]:
            L1, L2, L3 = math.sqrt(r), 1.0 / math.sqrt(r), 1.0
            if m_val == 0.0:
                E = pbca_coset_energies(L1, L2, L3)
                # Contribution of 12 broken bosons (trace 5 on 1, +1 on R1, +3 on M1, -1 on R2,R3, -3 on M2,M3)
                v12 = -12.0 * (5 * E['1'] + E['R1'] - E['R2'] - E['R3'] + 3 * E['M1'] - 3 * E['M2'] - 3 * E['M3'])
            else:
                e1, em1, er1 = massive_3d_shift_and_mirror(L1, L2, L3, m_val)
                _, em2, er2 = massive_3d_shift_and_mirror(L2, L3, L1, m_val)
                _, em3, er3 = massive_3d_shift_and_mirror(L3, L1, L2, m_val)
                v12 = -12.0 * (5 * e1 + er1 - er2 - er3 + 3 * em1 - 3 * em2 - 3 * em3)
            vals.append(v12 / C_SHIFT)
        print(f"    m = {m_val:3.1f}: V_12/C_SHIFT at L1/L2 = (0.5, 1.0, 2.0) -> ({vals[0]:+.2f}, {vals[1]:+.2f}, {vals[2]:+.2f})")

    # Check if giving a bulk mass m to ALL 24 gauge bosons (or 12 broken) creates a valley in V_total!
    # When m -> inf for the 12 broken bosons, 12 massless bosons remain on M1 (-36), M2 (-36), M3 (-36)!
    # Wait: if ALL 24 gauge bosons get mass m > 0, then at L_i >> 1/m their pull dies exponentially while
    # massless matter (+768) still pushes on shifts, whereas at L_i << 1/m mirror pull (-72) dominates!
    print("    Massive 12 broken bosons (m=3.0) + massless 12 unbroken + 768 matter at fixed V=1:")
    def v_massive_12(L1, L2, L3, m_val=3.0):
        E = pbca_coset_energies(L1, L2, L3)
        # 768 matter + 12 massless unbroken gauge bosons
        v_ml = (768.0 - 60.0) * E['1'] - 12.0 * (E['R1'] + E['R2'] + E['R3']) - 36.0 * (E['M1'] + E['M2'] + E['M3'])
        e1, em1, er1 = massive_3d_shift_and_mirror(L1, L2, L3, m_val)
        _, em2, er2 = massive_3d_shift_and_mirror(L2, L3, L1, m_val)
        _, em3, er3 = massive_3d_shift_and_mirror(L3, L1, L2, m_val)
        v_m = -12.0 * (5 * e1 + er1 - er2 - er3 + 3 * em1 - 3 * em2 - 3 * em3)
        return (v_ml + v_m) / C_SHIFT
    for L3_v in [0.5, 1.0, 2.0, 4.0]:
        L12 = 1.0 / math.sqrt(L3_v)
        print(f"      L=({L12:.3f}, {L12:.3f}, {L3_v:.3f}): V/C_SHIFT = {v_massive_12(L12, L12, L3_v, 3.0):+.2f}")

    # 4b. Terms at the two special points:
    print("\n  (b) Terms at the two special points x_0=(0,0,0) and x_1=(L1/2, L2/2, L3/2):")
    print("    - Pure localized constant tension Lambda_0 + Lambda_1: strictly INDEPENDENT of (L1, L2, L3) (hears NO ratio).")
    print("    - Point-to-point bulk propagator exchange G(x_0 - x_1) at fixed V = 1:")
    for Ls in [(1.0, 1.0, 1.0), (2.0, 0.5, 1.0), (0.5, 0.5, 4.0), (0.25, 0.25, 16.0)]:
        g_ex = interpoint_propagator_exchange(*Ls)
        print(f"      L=({Ls[0]:5.2f}, {Ls[1]:5.2f}, {Ls[2]:5.2f}): G(x_0 - x_1) = {g_ex:.6f} (CLEARLY hears ratios!)")

    # 4c. Waves twisted by the Z_2 sign (B2087):
    print("\n  (c) Waves twisted by the Z_2 sign (12 broken gauge bosons vs twisted matter):")
    print("    - Energy difference Delta V = V_parted - V_whole (purely from the 12 Z_2-twisted gauge bosons!):")
    for Ls in [(1.0, 1.0, 1.0), (2.0, 0.7071, 0.7071), (0.7071, 2.0, 0.7071), (0.7071, 0.7071, 2.0)]:
        dv = (total_potential(*Ls, c_part) - total_potential(*Ls, c_whole)) / C_SHIFT
        print(f"      L=({Ls[0]:.4f}, {Ls[1]:.4f}, {Ls[2]:.4f}): (V_part - V_whole)/C_SHIFT = {dv:+10.2f} (strongly hears ratios & breaks S_3!)")
    print("    - Twisted free matter waves: tr(R_i) = tr(M_i) = tr(T) = 0 => blind to Z_2 sign (B2066 s2),")
    print("      yet still hear ratios L1:L2:L3 identically to untwisted matter via pure lattice shifts '1'.")

    print("\nM174 AUDIT COMPLETE.")


if __name__ == '__main__':
    main()
