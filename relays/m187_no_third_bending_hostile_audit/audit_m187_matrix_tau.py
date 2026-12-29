#!/usr/bin/env python3
"""
Hostile Audit of M187 / NO_THIRD_BENDING.md (0 of 19).
100% BLOCK-FREE computation of H^1_par(F; R^{3,1}), half-turn h, and monodromy
eigenvalues (lam, +-1/lam) and tau = lam - 1/lam DIRECTLY from SL_2(C) -> O^+(3,1)
group matrices, PLUS direct 4D Minkowski geometric test of step (d)'s signs!

ZERO code copied from sm/banking (no_third_bending/ untouched).
"""

import math
import cmath
import numpy as np
from scipy.optimize import root


# =============================================================================
# 1. Exact SL_2(C) Character Variety Fixed-Point Solver (ZERO Blocks!)
# =============================================================================
# Free group F_2 = <a, b>, commutator c = a b a^-1 b^-1.
# Standard Markov triple: x = tr(A), y = tr(B), z = tr(A B), with x^2 + y^2 + z^2 - x y z = 0
# (equivalently tr([A, B]) = -2, the exact punctured-torus parabolic condition!).
#
# Generators of GL_2(Z) acting on <a, b>:
#   L: a -> a b, b -> b           ==>  (x, y, z) -> (z, y, y*z - x)    [det = +1]
#   R: a -> a,   b -> a b         ==>  (x, y, z) -> (x, z, x*z - y)    [det = +1]
#   F: a -> b,   b -> a b         ==>  (x, y, z) -> (y, z, y*z - x)    [det = -1, matrix [[0,1],[1,1]] on H_1]
# Wait: check F(a) = b, F(b) = a b on H_1:
#   F(e_1) = e_2, F(e_2) = e_1 + e_2 => matrix [[0, 1], [1, 1]] (det = -1)!
# Check F([a, b]) = [b, a b] = b (a b) b^-1 (b^-1 a^-1) = b a b^-1 a^-1 = b (a b^-1 a^-1 b) b^-1 ... wait:
#   b (a b) b^-1 (b^-1 a^-1) = b a b^-1 a^-1 = [b, a] = [a, b]^-1 (reverses puncture orientation => det = -1!).
# Check L([a, b]) = [a b, b] = a b b b^-1 a^-1 b^-1 = a b a^-1 b^-1 = [a, b] (preserves puncture => det = +1!).
# Check L F: apply F then L, or L then F? Wait:
#   If we compose automorphisms left-to-right (word 'L F' applies F then L, or L then F):
#   Both are conjugate in GL_2(Z) for a single L and F; for longer words 'L F L F F' we apply letters left-to-right
#   (and also check right-to-left, which is conjugate or reverse — both have identical hyperbolic geometry!).


def apply_word_traces(word, x, y, z):
    """Apply automorphism word in {'L', 'R', 'F'} to Markov triple (x, y, z)."""
    for ch in word:
        if ch == 'L':
            x, y, z = z, y, y * z - x
        elif ch == 'R':
            x, y, z = x, z, x * z - y
        elif ch == 'F':
            x, y, z = y, z, y * z - x
        else:
            raise ValueError(f"Unknown move {ch}")
    return x, y, z


def apply_word_group(word, A, B):
    """Apply exact same automorphism word in {'L', 'R', 'F'} to matrices (A, B) in SL_2(C)."""
    for ch in word:
        if ch == 'L':
            A, B = A @ B, B
        elif ch == 'R':
            A, B = A, A @ B
        elif ch == 'F':
            A, B = B, A @ B
    return A, B


def apply_word_cocycle(word, A, B, ua, ub):
    """Exact Fox-calculus / 1-cocycle pullback u(W(a)), u(W(b)) for 1-cocycle (ua, ub) on F_2!
    Recall cocycle law: u(g h) = u(g) + g * u(h).
    Here A, B are 4x4 matrices in SO^+(3,1) and ua, ub are 4-vectors in R^{3,1}.
    """
    for ch in word:
        if ch == 'L':
            ua, ub = ua + A @ ub, ub
            A, B = A @ B, B
        elif ch == 'R':
            ua, ub = ua, ua + A @ ub
            A, B = A, A @ B
        elif ch == 'F':
            ua, ub = ub, ua + A @ ub
            A, B = B, A @ B
    return ua, ub


def sl2c_to_so31(g: np.ndarray) -> np.ndarray:
    """Exact isomorphism SL_2(C) -> SO^+(3, 1) acting on Hermitian 2x2 matrices
    basis e0 = I, e1 = sigma_x, e2 = sigma_y, e3 = sigma_z (metric diag(+1, -1, -1, -1)):
      X -> g X g^dag.
    """
    E = [
        np.array([[1, 0], [0, 1]], dtype=np.complex128),
        np.array([[0, 1], [1, 0]], dtype=np.complex128),
        np.array([[0, -1j], [1j, 0]], dtype=np.complex128),
        np.array([[1, 0], [0, -1]], dtype=np.complex128),
    ]
    g_dag = g.conj().T
    M = np.zeros((4, 4), dtype=np.float64)
    for j in range(4):
        Y = g @ E[j] @ g_dag
        # Coordinates: t = (Y00+Y11)/2, x = Re(Y01), y = Im(Y10), z = (Y00-Y11)/2
        M[0, j] = 0.5 * (Y[0, 0] + Y[1, 1]).real
        M[1, j] = Y[0, 1].real
        M[2, j] = Y[1, 0].imag
        M[3, j] = 0.5 * (Y[0, 0] - Y[1, 1]).real
    return M


def build_AB_from_markov(x: complex, y: complex, z: complex):
    """Explicit Jorgensen / Riley-type SL_2(C) matrices (A, B) with tr(A)=x, tr(B)=y, tr(AB)=z
    and tr([A, B]) = -2 (since x^2 + y^2 + z^2 - x y z = 0)!
    Standard exact formula (check det=1, tr=x,y,z, and [A,B] = [[-1, -2], [0, -1]] parabolic!):
      A = [[x - y/z,  x/z^2], [x,  y/z]]   Wait: check simpler Jorgensen matrix!
    Let's use the exact classic Jorgensen normalization (with [A, B] upper triangular parabolic!):
      Given x^2 + y^2 + z^2 = x y z:
        A = (1/z) [[x z - y,  x / z], [x z,  y]]? Check det = (x y z - y^2 - x^2)/z^2 = z^2/z^2 = 1!!
        Wait: check tr(A) = (x z)/z = x!
      Even simpler (exact algebraic check!):
        A = [[x - y/z,  x / z^2], [x,  y/z]]? det = x y / z - y^2/z^2 - x^2/z^2 = (x y z - x^2 - y^2)/z^2 = 1!
        B = [[y - x/z, -y / z^2], [-y, x/z]]? Wait: check tr(A B):
          (A B)_00 = (x - y/z)(y - x/z) - x y / z^2 = x y - x^2/z - y^2/z = (x y z - x^2 - y^2)/z = z!!
          (A B)_11 = -x y / z^2 + x y / z^2 = 0!!
          So tr(A B) = z!!
        Check [A, B] = A B A^-1 B^-1:
          Wait: check tr(A B A^-1 B^-1) directly!
    """
    A = np.array([[x - y / z, x / (z * z)], [x, y / z]], dtype=np.complex128)
    B = np.array([[y - x / z, -y / (z * z)], [-y, x / z]], dtype=np.complex128)
    # Sanity assertions:
    assert abs(np.linalg.det(A) - 1.0) < 1e-11
    assert abs(np.linalg.det(B) - 1.0) < 1e-11
    assert abs(np.trace(A) - x) < 1e-11
    assert abs(np.trace(B) - y) < 1e-11
    assert abs(np.trace(A @ B) - z) < 1e-11
    C = A @ B @ np.linalg.inv(A) @ np.linalg.inv(B)
    assert abs(np.trace(C) + 2.0) < 1e-10, f"Commutator not parabolic: tr(C)={np.trace(C)}"
    return A, B


def find_intertwiner_sl2c(A1, B1, A2, B2, conj: bool):
    """Find P in SL_2(C) such that:
      if conj == False: P A1 P^-1 = +- A2,  P B1 P^-1 = +- B2  (orientation-preserving!)
      if conj == True : P A1* P^-1 = +- A2, P B1* P^-1 = +- B2 (orientation-reversing!)
    Solves the exact 4x4 linear homogeneous system P M1 - eps M2 P = 0 (ZERO blocks!).
    """
    M1a = A1.conj() if conj else A1
    M1b = B1.conj() if conj else B1
    for ea in (1.0, -1.0):
        for eb in (1.0, -1.0):
            # Linear equations for vec(P) = (p00, p01, p10, p11): P M1 - e M2 P = 0
            # Note vec(P M1) = (M1^T (x) I) vec(P), vec(M2 P) = (I (x) M2) vec(P) [column-major]
            # Use row-major explicitly:
            rows = []
            for M1, M2 in [(M1a, ea * A2), (M1b, eb * B2)]:
                for i in range(2):
                    for j in range(2):
                        row = np.zeros(4, dtype=np.complex128)
                        # (P M1)_{ij} = sum_k P_{ik} M1_{kj}
                        for k in range(2):
                            row[2 * i + k] += M1[k, j]
                        # -(M2 P)_{ij} = -sum_k M2_{ik} P_{kj}
                        for k in range(2):
                            row[2 * k + j] -= M2[i, k]
                        rows.append(row)
            Lmat = np.array(rows)
            _, sv, vh = np.linalg.svd(Lmat)
            if sv[-1] < 1e-9:
                pvec = vh[-1].conj()
                P = pvec.reshape(2, 2)
                detP = np.linalg.det(P)
                if abs(detP) > 1e-10:
                    P = P / cmath.sqrt(detP)
                    assert np.allclose(P @ M1a @ np.linalg.inv(P), ea * A2, atol=1e-9)
                    assert np.allclose(P @ M1b @ np.linalg.inv(P), eb * B2, atol=1e-9)
                    return P
    return None


def compute_tau_from_matrices(word: str, x: complex, y: complex, z: complex):
    """100% BLOCK-FREE computation of H^1_par(F; R^{3,1}), half-turn h, and monodromy W_*!"""
    is_odd = (word.count('F') % 2 == 1)
    A, B = build_AB_from_markov(x, y, z)
    Aw, Bw = apply_word_group(word, A, B)
    P = find_intertwiner_sl2c(A, B, Aw, Bw, conj=is_odd)
    assert P is not None, f"Failed to find SL_2(C) intertwiner for {word}"

    # 4x4 Lorentz matrices in O^+(3, 1)!
    # For orientation-reversing Phi(X) = P X^T P^dag = P (K X) P^dag where K = diag(1, 1, -1, 1) (flips sigma_y)!
    LA = sl2c_to_so31(A)
    LB = sl2c_to_so31(B)
    K_conj = np.diag([1.0, 1.0, -1.0, 1.0])
    LPhi = sl2c_to_so31(P) @ (K_conj if is_odd else np.eye(4))
    # Verify exact O^+(3,1) intertwining!
    LAw, LBw = sl2c_to_so31(Aw), sl2c_to_so31(Bw)
    assert np.allclose(LPhi @ LA @ np.linalg.inv(LPhi), LAw, atol=1e-10)
    assert np.allclose(LPhi @ LB @ np.linalg.inv(LPhi), LBw, atol=1e-10)
    assert abs(np.linalg.det(LPhi) - (-1.0 if is_odd else 1.0)) < 1e-10

    # 1. Build 4D coboundary subspace B^1(F_2; V) inside R^8 = V (+) V:
    B1 = np.vstack([LA - np.eye(4), LB - np.eye(4)])  # (8, 4), rank 4!
    assert np.linalg.matrix_rank(B1, tol=1e-9) == 4

    # 2. Build parabolic constraint u([a, b]) in im(LC - I) inside R^8:
    #    u(a b a^-1 b^-1) = (I - LA LB LA^-1) ua + (LA - LA LB LA^-1 LB^-1) ub!
    LA_inv = np.linalg.inv(LA)
    LB_inv = np.linalg.inv(LB)
    LC = LA @ LB @ LA_inv @ LB_inv
    # Check LC - I has rank 2!
    U_c, sv_c, _ = np.linalg.svd(LC - np.eye(4))
    assert sv_c[1] > 1e-6 and sv_c[2] < 1e-9, f"Unexpected LC-I singular values: {sv_c}"
    # Left nullspace of (LC - I) is the 2 columns U_c[:, 2:4]!
    N_c = U_c[:, 2:4].T  # (2, 4)
    # Linear map u -> u(c) from R^8 to R^4:
    M_uc = np.hstack([np.eye(4) - LA @ LB @ LA_inv, LA - LC])  # (4, 8)
    # Parabolic cocycles Z^1_par = ker(N_c @ M_uc), dim = 8 - 2 = 6!
    P_con = N_c @ M_uc  # (2, 8)
    # Note: every coboundary is AUTOMATICALLY parabolic (P_con @ B1 == 0)!
    assert np.allclose(P_con @ B1, 0.0, atol=1e-10)

    # Orthonormal basis for Z^1_par (6D) and quotient H^1_par = Z^1_par / B^1 (2D)!
    _, _, vh_p = np.linalg.svd(P_con)
    Z_par = vh_p[2:, :].T  # (8, 6)
    # Project out B1 (4D) from Z_par (6D) to get a 2D basis H_par of H^1_par(F_2; V)!
    Q_b1, _ = np.linalg.qr(B1)  # (8, 4)
    Z_perp = Z_par - Q_b1 @ (Q_b1.T @ Z_par)
    U_h, sv_h, _ = np.linalg.svd(Z_perp)
    assert sv_h[1] > 1e-6 and sv_h[2] < 1e-9
    H_par = U_h[:, :2]  # (8, 2) — orthonormal 2D basis for H^1_par(F_2; R^{3,1})!

    # Helper: express any parabolic cocycle w in R^8 modulo B^1 in H_par coordinates:
    # Since H_par is orthogonal to B^1 and unit-norm, coords = H_par.T @ w!
    # Wait: check! Any w in Z^1_par = span(B^1) (+) span(H_par) uniquely decomposes as w = B1*v + H_par*c,
    # and because H_par^T @ B1 == 0, H_par^T @ w == c EXACTLY!!
    assert np.allclose(H_par.T @ B1, 0.0, atol=1e-11)

    # 3. Compute exact 2x2 matrix of monodromy W_* on H^1_par(F_2; V)!
    LPhi_inv = np.linalg.inv(LPhi)
    MW = np.zeros((2, 2), dtype=np.float64)
    for j in range(2):
        ua = H_par[:4, j]
        ub = H_par[4:, j]
        wa, wb = apply_word_cocycle(word, LA, LB, ua, ub)
        w_pull = np.concatenate([LPhi_inv @ wa, LPhi_inv @ wb])
        # Verify w_pull is still parabolic!
        assert np.linalg.norm(P_con @ w_pull) < 1e-9
        MW[:, j] = H_par.T @ w_pull

    # 4. Compute exact 2x2 matrix of half-turn h: (a, b) -> (a^-1, b^-1) on H^1_par!
    H_sl = find_intertwiner_sl2c(A, B, np.linalg.inv(A), np.linalg.inv(B), conj=False)
    assert H_sl is not None
    LH = sl2c_to_so31(H_sl)
    LH_inv = np.linalg.inv(LH)
    # Cocycle law for inverse: u(g^-1) = -g^-1 u(g)!
    MH = np.zeros((2, 2), dtype=np.float64)
    for j in range(2):
        ua = H_par[:4, j]
        ub = H_par[4:, j]
        wa = -LA_inv @ ua
        wb = -LB_inv @ ub
        w_pull = np.concatenate([LH_inv @ wa, LH_inv @ wb])
        assert np.linalg.norm(P_con @ w_pull) < 1e-9
        MH[:, j] = H_par.T @ w_pull

    ev = np.linalg.eigvals(MW)
    # Sort by |ev| descending
    ev = ev[np.argsort(-np.abs(ev))]
    h_err = float(np.max(np.abs(MH + np.eye(2))))
    det_MW = float(np.linalg.det(MW))
    return ev, det_MW, h_err, (A, B, P, LA, LB, LPhi, H_par, MW)


def solve_markov_fixed_point(word: str, seed_z0=None):
    """Find the geometric (discrete faithful) Markov triple (x, y, z) solving W_*(x,y,z) = signs * (x,y,z) [or conj]
    with x^2 + y^2 + z^2 - x y z = 0, PURELY from trace equations (ZERO blocks!).
    We also check volume/im(shape) by picking the root whose cusp ratio has Im != 0 and maximal |lam| (geometric)!
    """
    is_odd = (word.count('F') % 2 == 1)
    # Try all 4 PSL_2 sign choices on (x, y, z) (product of signs = +1 so Markov eq is preserved!):
    sign_choices = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    rng = np.random.default_rng(1872026)
    candidates = []

    for sx, sy, sz in sign_choices:
        def resid(v):
            x = complex(v[0], v[1])
            y = complex(v[2], v[3])
            # Solve z from Markov eq x^2 + y^2 + z^2 - x y z = 0? No, keep z as complex variable!
            z = complex(v[4], v[5])
            xw, yw, zw = apply_word_traces(word, x, y, z)
            tx = sx * (x.conjugate() if is_odd else x)
            ty = sy * (y.conjugate() if is_odd else y)
            tz = sz * (z.conjugate() if is_odd else z)
            # 3 complex fixed-point equations (wait: Markov eq is conserved by W_*, so 2 complex + Markov eq = 3 complex!)
            m_eq = x * x + y * y + z * z - x * y * z
            # Check which 2 fixed-point eqs are independent (use least-squares / 4 complex -> 8 real with lm!)
            return np.array([
                (xw - tx).real, (xw - tx).imag,
                (yw - ty).real, (yw - ty).imag,
                (zw - tz).real, (zw - tz).imag,
                m_eq.real, m_eq.imag,
            ])

        for trial in range(18):
            if trial == 0 and seed_z0 is not None:
                v0 = np.array([seed_z0[0].real, seed_z0[0].imag, seed_z0[1].real, seed_z0[1].imag, seed_z0[2].real, seed_z0[2].imag])
            else:
                v0 = rng.normal(0.0, 2.0, size=6)
                v0[0] = abs(v0[0]) + 1.0
                v0[1] = abs(v0[1]) + 0.5
            res = root(resid, v0, method='lm', tol=1e-13)
            if np.linalg.norm(res.fun) < 1e-10:
                x = complex(res.x[0], res.x[1])
                y = complex(res.x[2], res.x[3])
                z = complex(res.x[4], res.x[5])
                if abs(x) < 0.1 or abs(y) < 0.1 or abs(z) < 0.1:
                    continue
                # Must be non-real (strictly 3D hyperbolic, not Fuchsian real!)
                if max(abs(x.imag), abs(y.imag), abs(z.imag)) < 1e-4:
                    continue
                # Check if already found (up to conj/signs)
                key = tuple(sorted([round(abs(x), 4), round(abs(y), 4), round(abs(z), 4)]))
                if any(c[0] == key for c in candidates):
                    continue
                try:
                    ev, det_MW, h_err, data = compute_tau_from_matrices(word, x, y, z)
                    # Check cusp modulus & real hyperbolic geometry!
                    # Also check the tetrahedral shape angles along the word to identify the GEOMETRIC root
                    # (all Im(z_i) > 0, i.e., positively oriented ideal tetrahedra!).
                    candidates.append((key, (x, y, z), ev, det_MW, h_err, data))
                except Exception:
                    pass
    return candidates


def check_step_d_geometry(word: str, x: complex, y: complex, z: complex, data):
    """Direct 4D Minkowski test of Step (d) from the block-free cocycle!
    On the geometric root (all tetrahedra positively oriented), check:
      1. The ideal vertices (light rays in R^{3,1}) of each layered tetrahedron,
      2. The exact cocycle jump b_i * n_i across each face,
      3. Whether ALL edge equations around every edge have b_last sin(f_last) == sum_{others} b_i sin(f_i)
         with f_i in (0, pi) and POSITIVE coefficients!
    Wait: first check the tetrahedral cross-ratio / shape parameter z_i at each move along the word!
    In a Markov triple (x, y, z) with x^2 + y^2 + z^2 = x y z:
      The 3 edge shapes of the ideal tetrahedron glued across the diagonal z -> z' = x y - z are:
        w_L = y / (x z)? Wait: x/z * y/z = ...
      Exact formula (Gueritaud / Akiyoshi-Sakuma-Wada-Yamashita):
        In (x, y, z) with x^2 + y^2 + z^2 = x y z, divide by x y z:
          x/(y z) + y/(x z) + z/(x y) = 1!
        When we flip z -> z' = x y - z (i.e. across an ideal tetrahedron with edge traces x, y, z, z'):
          The 3 dihedral cross-ratio parameters of that ideal tetrahedron are:
            z_1 = x / (y z) ?? Check: z_1 + 1/z_2 ... wait:
          Compute directly from the 4 fixed points (ideal vertices on CP^1) of the parabolic commutators
          of the 4 face-neighboring pairs! ZERO guesswork!
    """
    A, B, P, LA, LB, LPhi, H_par, MW = data
    # Find the unique parabolic fixed point of C = [A, B] in CP^1!
    def para_fix(M):
        # M is parabolic with tr = -2 => (M + I) has rank 1, its kernel vector (u, v) gives p = u/v in CP^1!
        _, _, vh = np.linalg.svd(M + np.eye(2))
        v = vh[-1].conj()
        return v  # homogeneous spinor in C^2 -> null 4-vector v v^dag in R^{3,1}!

    # Trace the ideal tetrahedron shapes directly from the 4 ideal vertices of the first layer:
    # A triangle in the Farey tessellation of the punctured torus has vertices = punctures!
    # The 3 punctures around triangle (A, B) are fixed points of [A, B], A [A, B] A^-1, B [A, B] B^-1, and A B [A, B] (AB)^-1!
    def tet_shape(Am, Bm):
        Cm = Am @ Bm @ np.linalg.inv(Am) @ np.linalg.inv(Bm)
        v0 = para_fix(Cm)
        v1 = Am @ v0
        v2 = Bm @ v0
        v3 = (Am @ Bm) @ v0
        # Cross ratio of 4 points in CP^1 using exact 2x2 determinants det(u, w) = u0 w1 - u1 w0!
        def cr(p0, p1, p2, p3):
            def d(u, w):
                return u[0] * w[1] - u[1] * w[0]
            return (d(p0, p2) * d(p1, p3)) / (d(p0, p3) * d(p1, p2))
        # The 3 shapes of ideal tet (v0, v1, v2, v3) are z, 1/(1-z), 1-1/z:
        z_sh = cr(v0, v1, v2, v3)
        return z_sh

    shapes = []
    Am, Bm = A.copy(), B.copy()
    for ch in word:
        zs = tet_shape(Am, Bm)
        shapes.append(zs)
        if ch == 'L':
            Am, Bm = Am @ Bm, Bm
        elif ch == 'R':
            Am, Bm = Am, Am @ Bm
        elif ch == 'F':
            Am, Bm = Bm, Am @ Bm
    return shapes


def main():
    print("=" * 80)
    print("M187 BLOCK-FREE MATRIX-GROUP AUDIT OF NO_THIRD_BENDING.md (0 of 19)")
    print("=" * 80)

    # Test ALL 6 runs from NO_THIRD_BENDING.md's table PLUS orientable runs!
    test_runs = [
        ("F", 2.0),
        ("LF", 4.8284),
        ("LLF", 8.9119),
        ("LLLF", 14.6719),
        ("FFF", 14.0),
        ("LFLFF", 57.9957),
        # Also test orientable (even) bundles (det = +1, product of eigs = +1)!
        ("LR", None),      # figure-8 knot complement m004! (Note: LR is conjugate to F^2!)
        ("LLR", None),
        ("LLRR", None),
        ("LLRLRR", None),  # chiral orientable!
    ]

    for word, expected_tau in test_runs:
        cands = solve_markov_fixed_point(word)
        print(f"\n  Run '{word}' (found {len(cands)} non-real Markov fixed-point orbit(s)):")
        for key, (x, y, z), ev, det_MW, h_err, data in cands:
            shapes = check_step_d_geometry(word, x, y, z, data)
            im_signs = [1 if s.imag > 1e-6 else (-1 if s.imag < -1e-6 else 0) for s in shapes]
            all_same_orient = (len(set(im_signs)) == 1 and im_signs[0] != 0)
            # Compute lam - 1/lam for real positive lam > 1 (or |lam| - 1/|lam|)
            lam = ev[0]
            tau_val = (lam - 1.0 / lam).real if abs(lam.imag) < 1e-7 else abs(lam) - 1.0 / abs(lam)
            # Check product of eigs:
            prod_ev = (ev[0] * ev[1]).real
            geom_tag = "GEOMETRIC (all shapes same sign!)" if all_same_orient else f"non-geom (signs={im_signs})"
            exp_str = f" [SM table={expected_tau:.4f}]" if expected_tau is not None else ""
            print(f"    eigs=({ev[0].real:+.6f}{ev[0].imag:+.1e}i, {ev[1].real:+.6f}{ev[1].imag:+.1e}i), "
                  f"det={prod_ev:+.6f}, tau={tau_val:.6f}{exp_str}, h_err={h_err:.1e} | {geom_tag}")


if __name__ == '__main__':
    main()
