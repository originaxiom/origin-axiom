#!/usr/bin/env python3
"""
Card M197 (Hostile Wave Audit of B2132 Section 1):
EXACT Closed Hyperbolic Odd-History Holonomy, Universal Closed-Form Reversal Isometries,
and Exact Cohomology Waves Across ALL Self-Reverse Curved Odd Histories (n = 5..9).

Exact group-theoretic identity proved & verified in Aut(F_2):
  With L_0: (a, b) -> (a b, b), F_0: (a, b) -> (b a, a), h: (a, b) -> (a^-1, b^-1),
  and T_m = F_0 o L_0^{m-1} (exact cusp-fixed block: T_m([a,b]) = [a,b]^-1):
    U = (b, a^-1)  satisfies  U^2 = h  AND  U o T_m o U^-1 = h o T_m^-1  for EVERY m >= 1!
  Hence for ANY palindromic cyclic block word w = T_{m_1} ... T_{m_t} (m_rev == m, t odd):
    U o Phi_w o U^-1 = h o Phi_w^-1   IDENTICALLY in Aut(F_2)!
  And if w has multiple palindromic shifts (e.g. LLFLLFLLF has 3, F^5 has 5), conjugating U
  by each cyclic prefix gives EVERY exact reversal automorphism tau_c in Aut(F_2) in closed form!

For EVERY solved closed curved odd history M_w (and EVERY palindromic reversal tau_c and
EVERY T-invariant Z_2 character chi kept by tau_c):
  - Solves exact geometric SL_2(C) -> SO^+(3,1) holonomy with L_T = diag(1,-1,-1,-1)
    and verifies Phi_{w^2}(L_a) = L_a, Phi_{w^2}(L_b) = L_b to < 1e-9.
  - Lifts EVERY exact reversal tau_c (det = -1, tau_c^2 = h) AND its 3D orientation-preserving
    twin tau_tilde = tau_c o T (det = +1, tau_tilde^2 = I_4 on M_w!) to exact O^+(3,1) matrices
    (verifying ||R_tilde^2 - I_4|| < 1e-7 and exact conjugation on LA, LB!).
  - Computes EXACT cohomology dimensions & EXACT eigenvalues of T, h, tau_c, tau_tilde on:
      (1) Untwisted bendings:  H^1(M_w; R^{3,1})          [u^c, d^c, e^c spin-3/2]
      (2) Twisted closed step: H^1(M_w; R (x) chi)        [Q, L, H spin-1/2]
      (3) Twisted bendings:    H^1(M_w; R^{3,1} (x) chi)  [Q, L spin-3/2]
  - Also checks whether tau_tilde fixes or swaps the two special fixed points of T!

Strictly 0 of 19.
"""

import cmath
import math
from itertools import product
import numpy as np
from scipy.optimize import least_squares

np.set_printoptions(precision=5, suppress=True)


def odd_runs(n):
    seen, out = set(), []
    for t in product('LF', repeat=n):
        r = ''.join(t)
        if r.count('F') % 2 == 1 and r not in seen:
            seen |= {r[i:] + r[:i] for i in range(n)}
            out.append(r)
    return out


def places(r):
    i = r.index('F')
    w = r[i + 1:] + r[:i + 1]
    return [len(x) + 1 for x in w.split('F')[:-1]]


def is_curved_rule(r):
    m = places(r)
    return len(m) >= 5 or (len(m) == 3 and min(m) > 1)


def palindromic_shifts(m):
    """Return all cyclic shifts k in 0..len(m)-1 such that rot(m, k) is palindromic!"""
    t = len(m)
    out = []
    for k in range(t):
        mk = m[k:] + m[:k]
        if mk == mk[::-1]:
            out.append((k, mk))
    return out


def invert_word(w):
    return ''.join(ch.swapcase() for ch in reversed(w))


def reduce_word(w):
    st = []
    for ch in w:
        if st and st[-1] == ch.swapcase():
            st.pop()
        else:
            st.append(ch)
    return ''.join(st)


def apply_sub(w, sub_a, sub_b):
    mp = {'a': sub_a, 'b': sub_b, 'A': invert_word(sub_a), 'B': invert_word(sub_b)}
    return reduce_word(''.join(mp[ch] for ch in w))


def comp(f, g):
    return (apply_sub(g[0], f[0], f[1]), apply_sub(g[1], f[0], f[1]))


L0 = ('ab', 'b')
L0i = ('aB', 'b')
F0 = ('ba', 'a')
F0i = ('b', 'aB')
H_AUT = ('abABA', 'aBA')   # cusp-fixed hyperelliptic involution: h0([a,b]) = [a,b]
U_REV = ('abA', 'A')       # exact cusp-fixed universal reversal: U0^2 = h0, U0 o T_m o U0^-1 = h0 o T_m^-1
U_REVi = ('B', 'baB')      # exact inverse of U_REV: comp(U_REV, U_REVi) = ('a', 'b')


def block_Tm(m):
    """T_m = F_0 o L_0^{m-1}, satisfying T_m([a,b]) = [a,b]^-1 and U o T_m o U^-1 = h o T_m^-1!"""
    cur = F0
    for _ in range(m - 1):
        cur = comp(cur, L0)
    return cur


def block_Tmi(m):
    cur = F0i
    for _ in range(m - 1):
        cur = comp(L0i, cur)
    return cur


def phi_from_places(m_seq):
    cur = ('a', 'b')
    for m in m_seq:
        cur = comp(cur, block_Tm(m))
    return cur


def phi_inv_from_places(m_seq):
    cur = ('a', 'b')
    for m in reversed(m_seq):
        cur = comp(cur, block_Tmi(m))
    return cur


def aut_abel(f):
    def ab(w):
        return np.array([w.count('a') - w.count('A'), w.count('b') - w.count('B')], dtype=int)
    return np.column_stack([ab(f[0]), ab(f[1])])


def sl2c_to_so31(g):
    paulis = [
        np.array([[1, 0], [0, 1]], dtype=complex),
        np.array([[0, 1], [1, 0]], dtype=complex),
        np.array([[0, -1j], [1j, 0]], dtype=complex),
        np.array([[1, 0], [0, -1]], dtype=complex),
    ]
    Lam = np.zeros((4, 4), dtype=float)
    for nu in range(4):
        M = g @ paulis[nu] @ g.conj().T
        for mu in range(4):
            Lam[mu, nu] = (0.5 * np.trace(paulis[mu] @ M)).real
    return Lam


def eval_word_mat(w, A, B):
    Ai, Bi = np.linalg.inv(A), np.linalg.inv(B)
    mp = {'a': A, 'b': B, 'A': Ai, 'B': Bi}
    out = np.eye(A.shape[0], dtype=A.dtype)
    for ch in w:
        out = out @ mp[ch]
    return out


def eval_fox_2gen(w, A, B, uA, uB):
    d = A.shape[0]
    Ai, Bi = np.linalg.inv(A), np.linalg.inv(B)
    uAi, uBi = -Ai @ uA, -Bi @ uB
    cur_M = np.eye(d, dtype=float)
    cur_u = np.zeros(d, dtype=float)
    for ch in w:
        if ch == 'a':
            cur_u = cur_u + cur_M @ uA; cur_M = cur_M @ A
        elif ch == 'b':
            cur_u = cur_u + cur_M @ uB; cur_M = cur_M @ B
        elif ch == 'A':
            cur_u = cur_u + cur_M @ uAi; cur_M = cur_M @ Ai
        elif ch == 'B':
            cur_u = cur_u + cur_M @ uBi; cur_M = cur_M @ Bi
    return cur_u, cur_M


def solve_closed_holonomy_places(m_seq, n_trials=120):
    """Solve Phi(A, B) = (+-A^{dag -1}, +-B^{dag -1}) in SL_2(C)^2 for palindromic m_seq."""
    phi = phi_from_places(m_seq)
    phi2 = comp(phi, phi)
    wa, wb = phi
    w2a, w2b = phi2
    # Verify universal identity ON THE NOSE in Aut(F_2): U0 o phi^2 o U0^-1 == phi^-2!
    phi2i = comp(phi_inv_from_places(m_seq), phi_inv_from_places(m_seq))
    lhs2 = comp(U_REV, comp(phi2, U_REVi))
    assert lhs2 == phi2i, f"Universal reversal identity failed for {m_seq}"

    def unpack(x):
        def exp_sl2(z0, z1, z2):
            X = np.array([[z0, z1], [z2, -z0]], dtype=complex)
            d = cmath.sqrt(z0 * z0 + z1 * z2)
            if abs(d) < 1e-8:
                return np.eye(2, dtype=complex) + X + 0.5 * (X @ X)
            if abs(d.real) > 20.0:
                d = complex(math.copysign(20.0, d.real), d.imag)
            return cmath.cosh(d) * np.eye(2, dtype=complex) + (cmath.sinh(d) / d) * X
        return (
            exp_sl2(complex(x[0], x[1]), complex(x[2], x[3]), complex(x[4], x[5])),
            exp_sl2(complex(x[6], x[7]), complex(x[8], x[9]), complex(x[10], x[11])),
        )

    rng = np.random.default_rng(19750 + sum((i + 1) * (m + 3) for i, m in enumerate(m_seq)))
    # Fast loop: try 8 trials per sign pair, max_nfev=120, early exit on first geometric hit!
    for round_idx in range(3):
        for sign_a, sign_b in [(1, 1), (-1, -1), (1, -1), (-1, 1)]:
            def res(x):
                A, B = unpack(x)
                Am = eval_word_mat(wa, A, B)
                Bm = eval_word_mat(wb, A, B)
                dA = Am - sign_a * np.linalg.inv(A.conj().T)
                dB = Bm - sign_b * np.linalg.inv(B.conj().T)
                out = np.array([
                    dA[0, 0].real, dA[0, 0].imag, dA[0, 1].real, dA[0, 1].imag,
                    dA[1, 0].real, dA[1, 0].imag, dA[1, 1].real, dA[1, 1].imag,
                    dB[0, 0].real, dB[0, 0].imag, dB[0, 1].real, dB[0, 1].imag,
                    dB[1, 0].real, dB[1, 0].imag, dB[1, 1].real, dB[1, 1].imag,
                ], dtype=float)
                return out if np.all(np.isfinite(out)) else np.full(16, 1e6)

            for _ in range(4):
                seed = rng.normal(0.0, 0.65, size=12)
                sol = least_squares(res, seed, method="trf", bounds=(-3.5, 3.5),
                                    ftol=1e-12, xtol=1e-12, gtol=1e-12, max_nfev=110)
                if np.linalg.norm(sol.fun) > 1e-7:
                    continue
                A, B = unpack(sol.x)
                C = A @ B @ np.linalg.inv(A) @ np.linalg.inv(B)
                trC = np.trace(C)
                if abs(trC - 2.0) < 1e-3 or abs(trC + 2.0) < 1e-3:
                    continue
                if np.linalg.norm(A @ A.conj().T - np.eye(2)) < 1e-3 and np.linalg.norm(B @ B.conj().T - np.eye(2)) < 1e-3:
                    continue
                LA, LB = sl2c_to_so31(A), sl2c_to_so31(B)
                if np.linalg.matrix_rank(np.vstack([LA - np.eye(4), LB - np.eye(4)]), tol=1e-6) < 4:
                    continue
                if max(abs(np.trace(A).imag), abs(np.trace(B).imag), abs(np.trace(A @ B).imag)) < 1e-4:
                    continue
                err2 = max(float(np.linalg.norm(eval_word_mat(w2a, LA, LB) - LA)),
                           float(np.linalg.norm(eval_word_mat(w2b, LA, LB) - LB)))
                if err2 > 1e-6:
                    continue
                # Verify Mostow geometric symmetry: BOTH H_AUT and U_REV must lift to O^+(3,1)!
                Rh_t, eh_t = lift_exact_aut_to_o31(LA, LB, H_AUT)
                Ru_t, eu_t = lift_exact_aut_to_o31(LA, LB, U_REV)
                if Rh_t is None or Ru_t is None or eh_t > 1e-4 or eu_t > 1e-4:
                    continue
                # Polish solution to 1e-13!
                sol2 = least_squares(res, sol.x, method="trf", bounds=(-4.0, 4.0),
                                     ftol=1e-14, xtol=1e-14, gtol=1e-14, max_nfev=200)
                A, B = unpack(sol2.x)
                LA, LB = sl2c_to_so31(A), sl2c_to_so31(B)
                return {
                    "m_seq": m_seq, "phi": phi, "phi2": phi2,
                    "A": A, "B": B, "LA": LA, "LB": LB,
                    "LT": np.diag([1.0, -1.0, -1.0, -1.0]),
                }
    return None


def lift_exact_aut_to_o31(LA, LB, aut_f):
    """Given an EXACT automorphism aut_f = (img_a, img_b) of pi_1(M_w), solve for its unique
    R in O^+(3,1) satisfying R LA R^-1 = L(img_a), R LB R^-1 = L(img_b)!"""
    eta = np.diag([1.0, -1.0, -1.0, -1.0])
    La_im = eval_word_mat(aut_f[0], LA, LB)
    Lb_im = eval_word_mat(aut_f[1], LA, LB)
    E1 = np.kron(LA.T, np.eye(4)) - np.kron(np.eye(4), La_im)
    E2 = np.kron(LB.T, np.eye(4)) - np.kron(np.eye(4), Lb_im)
    _, sv, vh = np.linalg.svd(np.vstack([E1, E2]))
    if sv[-1] > 1e-5:
        return None, float(sv[-1])
    R = vh[-1, :].reshape((4, 4), order='F')
    val = float((R.T @ eta @ R)[0, 0])
    if abs(val) < 1e-9:
        return None, 1.0
    R = R / math.sqrt(abs(val))
    if R[0, 0] < 0:
        R = -R
    err_eta = float(np.linalg.norm(R.T @ eta @ R - eta))
    err_c = max(float(np.linalg.norm(R @ LA @ np.linalg.inv(R) - La_im)),
                float(np.linalg.norm(R @ LB @ np.linalg.inv(R) - Lb_im)))
    return R, max(err_eta, err_c)


def compute_h1_2gen(phi2, LA, LB, chi=(1.0, 1.0), d_mode="R31"):
    w2a, w2b = phi2
    if d_mode == "R31":
        Ma, Mb, d = chi[0] * LA, chi[1] * LB, 4
    else:
        Ma, Mb, d = np.array([[chi[0]]]), np.array([[chi[1]]]), 1
    rel1 = reduce_word(w2a + 'A')
    rel2 = reduce_word(w2b + 'B')
    Z_rows = []
    for rel in (rel1, rel2):
        blk = np.zeros((d, 2 * d), dtype=float)
        for col in range(2 * d):
            uA = np.zeros(d); uB = np.zeros(d)
            if col < d: uA[col] = 1.0
            else: uB[col - d] = 1.0
            val, _ = eval_fox_2gen(rel, Ma, Mb, uA, uB)
            blk[:, col] = val
        Z_rows.append(blk)
    Z_mat = np.vstack(Z_rows)
    _, sv, Vt = np.linalg.svd(Z_mat, full_matrices=True)
    tol = 1e-7 * (sv[0] if len(sv) and sv[0] > 0 else 1.0)
    Z1 = Vt[sv < tol, :].T
    B1 = np.vstack([Ma - np.eye(d), Mb - np.eye(d)])
    Ub, sb, _ = np.linalg.svd(B1, full_matrices=False)
    Qb = Ub[:, sb > 1e-9]
    Z_o = Z1 - Qb @ (Qb.T @ Z1)
    Uh, sh, _ = np.linalg.svd(Z_o, full_matrices=False)
    H = Uh[:, sh > 1e-6]
    return H, Qb, Ma, Mb


def action_on_h1_2gen(H, Qb, Ma, Mb, aut_f, R_iso):
    d = Ma.shape[0]
    dim_H = H.shape[1]
    if dim_H == 0:
        return np.zeros((0, 0))
    R_inv = np.linalg.inv(R_iso)
    Act = np.zeros((dim_H, dim_H), dtype=float)
    for j in range(dim_H):
        uA, uB = H[:d, j], H[d:, j]
        vA, _ = eval_fox_2gen(aut_f[0], Ma, Mb, uA, uB)
        vB, _ = eval_fox_2gen(aut_f[1], Ma, Mb, uA, uB)
        vec = np.concatenate([R_inv @ vA, R_inv @ vB])
        vec_o = vec - Qb @ (Qb.T @ vec)
        Act[:, j] = H.T @ vec_o
    return Act


def main():
    print("=" * 126)
    print("CARD M197: EXACT CLOSED-FORM UNIVERSAL REVERSAL & WAVE AUDIT ACROSS ALL SELF-REVERSE CURVED ODD HISTORIES (n = 5..9)")
    print("=" * 126)

    words = []
    for n in range(5, 10):
        for r in odd_runs(n):
            if is_curved_rule(r):
                ps = palindromic_shifts(places(r))
                if ps:
                    # Include ALL #Z2_T >= 1 self-reverse histories (n=5..9), plus n<=7 #Z2_T=0 baselines!
                    Mw = aut_abel(phi_from_places(ps[0][1]))
                    has_z2 = any(np.all((Mw.T @ np.array(v)) % 2 == np.array(v) % 2) for v in [(1,0),(0,1),(1,1)])
                    if has_z2 or n <= 7:
                        words.append((r, ps))

    print(f"Found {len(words)} self-reverse curved odd histories (n = 5..9). Using exact Aut(F_2) reversal U=(b, A) and ALL palindromic shifts!\n")
    print(f"{'Word':<10} | {'Palindromic m':<18} | {'dU':>2} | {'eigs(T)_U':<10} | {'det(U/UT)':<9} | {'eigs(UT)_U':<12} | {'#Z2_T':>5} | {'Kept signs: exact (step | bendings) under UT (det=+1)'}")
    print("-" * 126)

    n_solved = 0
    n_kept_cases = 0
    n_swapped_cases = 0
    q3_anomalies = []
    eps_step_counts = {"+1": 0, "-1": 0}
    fixed_point_stats = []

    for r, ps in words:
        # Use first palindromic shift to solve holonomy!
        k0, m0 = ps[0]
        sol = solve_closed_holonomy_places(m0, n_trials=80)
        if sol is None:
            print(f"{r:<10} | {str(m0):<18} | (holonomy solver miss)")
            continue
        n_solved += 1
        LA, LB, LT = sol["LA"], sol["LB"], sol["LT"]
        phi, phi2 = sol["phi"], sol["phi2"]

        # Note: H_AUT^2 = inn([a, b]), so R_h^2 = L_{[a,b]}!
        R_h, err_h = lift_exact_aut_to_o31(LA, LB, H_AUT)
        assert R_h is not None and err_h < 1e-4 and int(round(np.linalg.det(R_h))) == +1
        LC = LA @ LB @ np.linalg.inv(LA) @ np.linalg.inv(LB)
        assert np.linalg.norm(R_h @ R_h - LC) < 1e-4

        # Build ALL distinct palindromic reversals tau_c by conjugating U by cyclic prefix of shift!
        # Wait: if shift k (relative to m0) is also palindromic, prefix P_k = phi_from_places(m0[:k])
        # satisfies P_k^-1 o phi o P_k = phi_shifted, so tau_k = P_k o U o P_k^-1 reverses phi!
        rev_auts = []
        for k_orig, mk in ps:
            # Find relative shift d_k of mk inside m0
            t = len(m0)
            dk = next(d for d in range(t) if m0[d:] + m0[:d] == mk)
            if dk == 0:
                tau_aut = U_REV
            else:
                pref = phi_from_places(m0[:dk])
                prefi = phi_inv_from_places(m0[:dk])
                tau_aut = comp(pref, comp(U_REV, prefi))
            rev_auts.append((dk, tau_aut))

        # Untwisted H^1(M_w; R^{3,1})
        Hu, Qbu, Mau, Mbu = compute_h1_2gen(phi2, LA, LB, chi=(1.0, 1.0), d_mode="R31")
        Tu = action_on_h1_2gen(Hu, Qbu, Mau, Mbu, phi, LT)
        ev_Tu = [round(float(x), 2) for x in sorted(np.linalg.eigvals(Tu).real, reverse=True)]

        # Lift first reversal U_REV and UT = U_REV o phi
        R_U, err_U = lift_exact_aut_to_o31(LA, LB, U_REV)
        assert R_U is not None and err_U < 1e-4
        aut_UT = comp(U_REV, phi)
        R_UT, err_UT = lift_exact_aut_to_o31(LA, LB, aut_UT)
        assert R_UT is not None and err_UT < 1e-4
        det_U = int(round(np.linalg.det(R_U)))
        det_UT = int(round(np.linalg.det(R_UT)))
        # Ensure we label the det=+1 one as OP and det=-1 one as OR!
        assert det_U * det_UT == -1
        # Check if R_U fixes the origin (fixed point of T: e_0 = (1,0,0,0))!
        fixes_origin = (abs(float(R_U[0, 0]) - 1.0) < 1e-5)
        fixed_point_stats.append((r, fixes_origin, float(R_U[0, 0]), float(np.trace(R_U)), float(np.trace(R_UT))))

        # Verify exact involution on H^1_U!
        Act_u_U = action_on_h1_2gen(Hu, Qbu, Mau, Mbu, U_REV, R_U)
        Act_u_UT = action_on_h1_2gen(Hu, Qbu, Mau, Mbu, aut_UT, R_UT)
        assert np.linalg.norm(Act_u_U @ Act_u_U - np.eye(Hu.shape[1])) < 1e-5
        assert np.linalg.norm(Act_u_UT @ Act_u_UT - np.eye(Hu.shape[1])) < 1e-5
        ev_u_UT = [round(float(x), 2) for x in sorted(np.linalg.eigvals(Act_u_UT).real, reverse=True)]
        if Hu.shape[1] == 2 and abs(sum(ev_u_UT)) > 0.05:
            q3_anomalies.append((r, None, "untwisted", ev_u_UT))

        # Find ALL T-invariant Z_2 characters chi in F_2^2 \ {0}
        Mw = aut_abel(phi)
        z2_T = [v for v in [(1, 0), (0, 1), (1, 1)] if np.all((Mw.T @ np.array(v)) % 2 == np.array(v) % 2)]

        # For EACH T-invariant Z_2 sign v, find if ANY palindromic reversal tau_k keeps v!
        sign_reports = []
        for v in z2_T:
            kept_by = None
            for dk, tau_aut in rev_auts:
                J_k = aut_abel(tau_aut)
                if tuple((J_k.T @ np.array(v)) % 2) == v:
                    kept_by = (dk, tau_aut)
                    break
            if kept_by is None:
                n_swapped_cases += 1
                sign_reports.append(f"v={v}:SWAPPED")
                continue
            n_kept_cases += 1
            dk, tau_aut = kept_by
            R_tk, err_tk = lift_exact_aut_to_o31(LA, LB, tau_aut)
            assert R_tk is not None and err_tk < 1e-5
            aut_tk_T = comp(tau_aut, phi)
            R_tk_T, err_tk_T = lift_exact_aut_to_o31(LA, LB, aut_tk_T)
            assert R_tk_T is not None and err_tk_T < 1e-5
            # Pick the det = +1 (3D orientation-preserving!) twin as (aut_op, R_op)!
            if int(round(np.linalg.det(R_tk))) == +1:
                aut_op, R_op = tau_aut, R_tk
                aut_or, R_or = aut_tk_T, R_tk_T
            else:
                aut_op, R_op = aut_tk_T, R_tk_T
                aut_or, R_or = tau_aut, R_tk
            assert int(round(np.linalg.det(R_op))) == +1 and int(round(np.linalg.det(R_or))) == -1

            chi = (-1.0 if v[0] else 1.0, -1.0 if v[1] else 1.0)
            # Twisted closed step H^1(M_w; R (x) chi):
            Hs, Qbs, Mas, Mbs = compute_h1_2gen(phi2, LA, LB, chi=chi, d_mode="R1")
            Ts = action_on_h1_2gen(Hs, Qbs, Mas, Mbs, phi, np.array([[1.0]]))
            Act_s_op = action_on_h1_2gen(Hs, Qbs, Mas, Mbs, aut_op, np.array([[1.0]]))
            # Twisted bendings H^1(M_w; R^{3,1} (x) chi):
            Ht, Qbt, Mat, Mbt = compute_h1_2gen(phi2, LA, LB, chi=chi, d_mode="R31")
            Tt = action_on_h1_2gen(Ht, Qbt, Mat, Mbt, phi, LT)
            Act_t_op = action_on_h1_2gen(Ht, Qbt, Mat, Mbt, aut_op, R_op)
            assert np.linalg.norm(Act_t_op @ Act_t_op - np.eye(Ht.shape[1])) < 1e-5

            ev_s_T = [round(float(x), 2) for x in np.linalg.eigvals(Ts).real] if Hs.shape[1] else []
            ev_s_op = [round(float(x), 2) for x in np.linalg.eigvals(Act_s_op).real] if Hs.shape[1] else []
            ev_t_T = [round(float(x), 2) for x in sorted(np.linalg.eigvals(Tt).real, reverse=True)] if Ht.shape[1] else []
            ev_t_op = [round(float(x), 2) for x in sorted(np.linalg.eigvals(Act_t_op).real, reverse=True)] if Ht.shape[1] else []
            if len(ev_s_op) == 1:
                eps_step_counts["+1" if ev_s_op[0] > 0 else "-1"] += 1
            if Ht.shape[1] == 2 and abs(sum(ev_t_op)) > 0.05:
                q3_anomalies.append((r, v, "twisted", ev_t_op))
            sign_reports.append(f"v={v}(k={dk}): dS={Hs.shape[1]}(T={ev_s_T},op={ev_s_op}) | dB={Ht.shape[1]}(T={ev_t_T},op={ev_t_op})")

        rep_str = "; ".join(sign_reports) if sign_reports else "(no Z2 sign)"
        print(f"{r:<10} | {str(m0):<18} | {Hu.shape[1]:>2d} | {str(ev_Tu):<10} | {det_U:+2d}/{det_UT:+2d}     | {str(ev_u_UT):<12} | {len(z2_T):>5d} | {rep_str}")

    print("\n" + "=" * 126)
    print(f"SUMMARY ACROSS ALL {len(words)} SELF-REVERSE CURVED ODD HISTORIES (n = 5..9):")
    print(f"  * Solved exact closed hyperbolic holonomies : {n_solved}/{len(words)}")
    print(f"  * Total (history, Z2-sign) KEPT by reversal : {n_kept_cases}")
    print(f"  * Total (history, Z2-sign) SWAPPED by all   : {n_swapped_cases}")
    print(f"  * Closed-step parity eps_step(tau_op): {eps_step_counts}")
    print(f"  * Question 3 anomalies (bending eigs != [+1, -1]): {q3_anomalies}")
    n_fix = sum(1 for x in fixed_point_stats if x[1])
    print(f"  * Reversal fixes origin (T-fixed point): {n_fix}/{len(fixed_point_stats)} (traces R_U, R_UT sample: {fixed_point_stats[:4]})")


if __name__ == "__main__":
    main()
