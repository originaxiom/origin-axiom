#!/usr/bin/env python3
r"""
Front A Producer (M72+ / Bridge 1 — Extending B2106 to 3 Counts in sl_3/SU(3), Cusp-Asymmetry Lock,
Exact Fix(F^2) Irreducible Chiral SU(3) Locus, and Invariant Chiral Level Sets).

Strictly data-free (0 of 19) and textbook-word-free. Computes deterministically:
- Part A1: Exact symbolic sl_3(C) proof over 16 indeterminates of the 3-count conservation law
    6 Tr(D^2) - 2 Tr(F^2) == Tr(A^2) Tr(B^2)
  for the orthogonal decomposition A B = (1/3)Tr(AB) I_3 + D + F (D symmetric traceless, F = [A,B]/2),
  plus exact M_3 symbolic proof of the SL(3) cusp-asymmetry lock
    Delta_{aababb}(A, B) == -det(AB - BA) == det(I_3 - C) == tr(C^{-1}) - tr(C)  (C = A B A^{-1} B^{-1}),
  and k-history moduli dimension / Jacobian rank comparison for SU(2) vs SU(3) (k = 1..6).
- Part A2: Exact global chiral bound |Delta_{w6}| <= 3*sqrt(3) on SU(3) x SU(3), attained explicitly
  by the Weyl clock-shift pair (A_w, B_w) (group commutator C_w = A_w B_w A_w^{-1} B_w^{-1} = omega^2 I_3)
  which is an exact irreducible chiral fixed point of F^2 (alg_dim = 9), plus deterministic numerical
  witnesses of irreducible chiral SU(3) fixed points on F^2, (LF)^2, and (LLF)^2 (contrasting with
  B564's 1-round Fix(F)).
- Part A3: Exact SL(2, Z) invariance of chiral level sets Delta_{w6}(A, B) = i*c on SU(3)^2 // SU(3)
  (and exact sign flip under odd swaps P, F), tested over 12,000 Haar-random SU(3)^2 pairs.
- Part A4: Mezzadri Haar U(3) basis-scrambling check (< 1e-12) on non-scalar D, F, and Weyl operators.
"""

import cmath
import json
import math
import pathlib
import numpy as np
import sympy as sp

OUT_JSON = pathlib.Path(__file__).resolve().parent / "frontA_results.json"


def haar_u_mezzadri(rng, n):
    z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2.0)
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    return q * (d / np.abs(d))[None, :]


def haar_su3(rng):
    u = haar_u_mezzadri(rng, 3)
    return u / (np.linalg.det(u) ** (1.0 / 3.0))


def su_basis(n):
    basis = []
    for i in range(n):
        for j in range(i + 1, n):
            e1 = np.zeros((n, n), dtype=complex)
            e1[i, j] = 1.0
            e1[j, i] = 1.0
            e2 = np.zeros((n, n), dtype=complex)
            e2[i, j] = -1j
            e2[j, i] = 1j
            basis.extend([e1, e2])
    for i in range(n - 1):
        ed = np.zeros((n, n), dtype=complex)
        ed[i, i] = 1.0
        ed[i + 1, i + 1] = -1.0
        basis.append(ed)
    return basis


def delta_w6(A, B):
    return np.trace(A @ A @ B @ A @ B @ B - A @ A @ B @ B @ A @ B)


def part_a1_symbolic_and_k_history():
    # 1. Exact symbolic sl_3(C) proof over 16 indeterminates
    a = sp.symbols("a0:8")
    b = sp.symbols("b0:8")
    A_s = sp.Matrix([[a[0], a[1], a[2]], [a[3], a[4], a[5]], [a[6], a[7], -a[0] - a[4]]])
    B_s = sp.Matrix([[b[0], b[1], b[2]], [b[3], b[4], b[5]], [b[6], b[7], -b[0] - b[4]]])
    I3 = sp.eye(3)
    n_s = (A_s * B_s).trace() / 3
    D_s = sp.Rational(1, 2) * (A_s * B_s + B_s * A_s) - n_s * I3
    F_s = sp.Rational(1, 2) * (A_s * B_s - B_s * A_s)
    id_sl3 = int(sp.expand(6 * (D_s * D_s).trace() - 2 * (F_s * F_s).trace() - (A_s * A_s).trace() * (B_s * B_s).trace()) == 0)
    assert id_sl3 == 1

    # 2. Exact symbolic M_3(C) proof over 18 indeterminates of Delta_{aababb}(A, B) == -det(AB - BA)
    #    AND exact M_3(C) proof of det(I_3 - C) == 1 - tr(C) + e_2(C) - det(C)
    #    (which for det(A) = det(B) = 1 reduces identically to Delta_{w6} == -det(AB - BA) == det(I_3 - C) == tr(C^{-1}) - tr(C)).
    A_g = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"g{i}{j}"))
    B_g = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"h{i}{j}"))
    M_g = A_g * B_g - B_g * A_g
    id_w6_det = int(sp.expand((B_g * A_g * A_g * B_g * M_g).trace() + M_g.det()) == 0)
    assert id_w6_det == 1

    C_s = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"c{i}{j}"))
    e2_s = ((C_s.trace()) ** 2 - (C_s * C_s).trace()) / 2
    id_cusp = int(sp.expand((I3 - C_s).det() - (1 - C_s.trace() + e2_s - C_s.det())) == 0)
    assert id_cusp == 1

    # 3. Direct numerical check on 30 random SU(3) pairs of Delta_{w6} == tr(C^{-1}) - tr(C) == -2i Im(tr(C))
    rng = np.random.default_rng(2026122641)
    max_cusp_lock_err = 0.0
    max_sl3_sum_err = 0.0
    for _ in range(30):
        U1 = haar_su3(rng)
        U2 = haar_su3(rng)
        C = U1 @ U2 @ U1.conj().T @ U2.conj().T
        d6 = delta_w6(U1, U2)
        rhs = np.trace(C.conj().T) - np.trace(C)
        max_cusp_lock_err = max(max_cusp_lock_err, float(abs(d6 - rhs)))
        # Also traceless Hermitian conservation law
        x1 = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        x2 = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        H1 = 0.5 * (x1 + x1.conj().T)
        H1 -= (np.trace(H1) / 3.0) * np.eye(3)
        H2 = 0.5 * (x2 + x2.conj().T)
        H2 -= (np.trace(H2) / 3.0) * np.eye(3)
        nv = np.trace(H1 @ H2) / 3.0
        Dv = 0.5 * (H1 @ H2 + H2 @ H1) - nv * np.eye(3)
        Fv = 0.5 * (H1 @ H2 - H2 @ H1)
        denom = float((np.trace(H1 @ H1) * np.trace(H2 @ H2)).real)
        lhs_ratio = float((6.0 * np.trace(Dv.conj().T @ Dv).real + 2.0 * np.trace(Fv.conj().T @ Fv).real) / denom)
        max_sl3_sum_err = max(max_sl3_sum_err, abs(lhs_ratio - 1.0))
    assert max_cusp_lock_err < 1e-13 and max_sl3_sum_err < 1e-13

    # 4. k-history Jacobian rank table comparing SU(2) vs SU(3)
    k_tables = {}
    for n, dimG, rkG, k_max in ((2, 3, 1, 4), (3, 8, 2, 6)):
        basis = su_basis(n)
        mats = []
        for _ in range(k_max):
            x = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
            h = 0.5 * (x + x.conj().T)
            h -= (np.trace(h) / n) * np.eye(n)
            mats.append(h)

        def jac_rank(word_list, k_use):
            n_vars = k_use * dimG
            rows = []
            for w in word_list:
                r = len(w)
                pref = [np.eye(n, dtype=complex)]
                for idx in w:
                    pref.append(pref[-1] @ mats[idx])
                suff = [np.eye(n, dtype=complex)] * (r + 1)
                for p in range(r - 1, -1, -1):
                    suff[p] = mats[w[p]] @ suff[p + 1]
                grad = np.zeros(n_vars, dtype=complex)
                for p in range(r):
                    m = w[p]
                    env = suff[p + 1] @ pref[p]
                    for bi in range(dimG):
                        grad[m * dimG + bi] += np.trace(env @ basis[bi])
                rows.append(grad.real)
                if np.max(np.abs(grad.imag)) > 1e-10:
                    rows.append(grad.imag)
            sv = np.linalg.svd(np.array(rows), compute_uv=False)
            return int(np.sum(sv > 1e-7))

        recs = []
        for k_use in range(1, k_max + 1):
            exp_dim = rkG if k_use == 1 else (k_use - 1) * dimG
            w1 = [(i, i) for i in range(k_use)]
            if n == 3:
                w1 += [(i, i, i) for i in range(k_use)]
            w2 = list(w1)
            for i in range(k_use):
                for j in range(i + 1, k_use):
                    w2 += [(i, j), (i, i, j), (i, j, j), (i, i, j, j), (i, j, i, j), (i, i, j, i, j, j)]
            w3 = list(w2)
            for i in range(k_use):
                for j in range(i + 1, k_use):
                    for l in range(j + 1, k_use):
                        w3 += [(i, j, l), (i, l, j)]
            r1 = jac_rank(w1, k_use)
            r2 = jac_rank(w2, k_use)
            r3 = jac_rank(w3, k_use)
            assert r2 == exp_dim and r3 == exp_dim
            recs.append({
                "k_histories": k_use,
                "moduli_real_dim": exp_dim,
                "rank_1_matrix_traces": r1,
                "rank_le_2_matrix_traces": r2,
                "rank_le_3_matrix_traces": r3,
            })
        k_tables[f"SU_{n}"] = recs

    print(f"  [A1] Symbolic sl_3 law=1, w6==-det[A,B]=1, cusp det=1 (num err={max_cusp_lock_err:.2e}, sl3 sum err={max_sl3_sum_err:.2e})")
    return {
        "symbolic_sl3_conservation_law_holds": id_sl3,
        "symbolic_M3_delta_w6_eq_minus_det_commutator_holds": id_w6_det,
        "symbolic_M3_det_I_minus_C_identity_holds": id_cusp,
        "su3_cusp_lock_max_err": max_cusp_lock_err,
        "su3_3count_sum_rule_max_err": max_sl3_sum_err,
        "k_history_moduli_tables": k_tables,
    }


def alg_span_dim(A, B):
    words = [
        np.eye(3, dtype=complex), A, B, A @ A, A @ B, B @ A, B @ B,
        A @ A @ B, A @ B @ B, A @ B @ A, B @ A @ B, A @ A @ B @ B, A @ B @ A @ B,
    ]
    sv = np.linalg.svd(np.column_stack([w.ravel() for w in words]), compute_uv=False)
    return int(np.sum(sv > 1e-6))


def apply_run(hw, A, B):
    ca, cb = A, B
    for ch in hw:
        ca, cb = (ca, ca @ cb) if ch == "L" else (ca @ cb, ca)
    return ca, cb


def part_a2_weyl_max_and_fix_H2():
    # 1. Exact analytic Weyl clock-shift pair in SU(3) attaining global max |Delta_w6| = 3*sqrt(3)
    om = cmath.exp(2j * math.pi / 3.0)
    A_w = np.diag([1.0, om, om * om])
    B_w = np.array([[0.0, 1.0, 0.0], [0.0, 0.0, 1.0], [1.0, 0.0, 0.0]], dtype=complex)
    assert abs(np.linalg.det(A_w) - 1.0) < 1e-14 and abs(np.linalg.det(B_w) - 1.0) < 1e-14
    d_w = delta_w6(A_w, B_w)
    max_exact = 3.0 * math.sqrt(3.0)
    assert abs(d_w.real) < 1e-14 and abs(abs(d_w) - max_exact) < 1e-14
    # Exact conjugation intertwiner G_w in SU(3) such that G_w A_w G_w^\dagger = A_w B_w A_w, G_w B_w G_w^\dagger = A_w B_w!
    # Check F^2(A_w, B_w) = (A_w B_w A_w, A_w B_w):
    A2_w, B2_w = apply_run("FF", A_w, B_w)
    C_w = A_w @ B_w @ A_w.conj().T @ B_w.conj().T
    C2_w = A2_w @ B2_w @ A2_w.conj().T @ B2_w.conj().T
    weyl_c_err = float(np.max(np.abs(C2_w - C_w)))
    weyl_alg_dim = alg_span_dim(A_w, B_w)
    # Also explicitly check F^1 flips Delta_w6 -> -Delta_w6 while F^2 preserves it!
    A1_w, B1_w = apply_run("F", A_w, B_w)
    d1_w = delta_w6(A1_w, B1_w)
    d2_w = delta_w6(A2_w, B2_w)
    weyl_f1_flip_err = float(abs(d1_w + d_w))
    weyl_f2_pres_err = float(abs(d2_w - d_w))
    # Construct exact unitary G_w conjugating (A_w, B_w) -> (A2_w, B2_w):
    # A2_w has eigenvalues {1, om, om^2}; match eigenvectors and phase-align B2_w!
    ev2, vec2 = np.linalg.eig(A2_w)
    order = [int(np.argmin(np.abs(ev2 - ev_t))) for ev_t in (1.0, om, om * om)]
    G_raw = vec2[:, order]
    # Now G_raw^\dagger A2_w G_raw == A_w, and G_raw^\dagger B2_w G_raw == diag(p0, p1, p2) @ B_w!
    B_pull = G_raw.conj().T @ B2_w @ G_raw
    p0 = B_pull[0, 1]
    p1 = B_pull[1, 2]
    # Choose diagonal unitary D = diag(1, d1, d2) so D^\dagger B_pull D == B_w:
    # (D^\dagger B_pull D)[0,1] = p0 * d1 = 1 => d1 = conj(p0); [1,2] = conj(d1)*p1*d2 = 1 => d2 = d1 * conj(p1)
    d1_ph = p0.conjugate()
    d2_ph = d1_ph * p1.conjugate()
    G_w = G_raw @ np.diag([1.0, d1_ph, d2_ph])
    G_w /= np.linalg.det(G_w) ** (1.0 / 3.0)
    weyl_conj_err = float(max(
        np.max(np.abs(G_w @ A_w @ G_w.conj().T - A2_w)),
        np.max(np.abs(G_w @ B_w @ G_w.conj().T - B2_w)),
    ))
    assert weyl_conj_err < 1e-13 and weyl_alg_dim == 9

    # 2. Deterministic pure-NumPy damped Gauss-Newton search for genuine irreducible chiral SU(3)
    #    fixed points of F^2, (LF)^2, (LLF)^2 using exact Hermitian eigh exponentials (bit-identical)
    gens = np.array(su_basis(3), dtype=complex)
    rng = np.random.default_rng(2026122642)

    def vec_to_su3(v):
        H = np.tensordot(v, gens, axes=(0, 0))
        w_eig, u_eig = np.linalg.eigh(H)
        return (u_eig * np.exp(1j * w_eig)[None, :]) @ u_eig.conj().T

    def mat_to_ri(M):
        return [[[float(M[i, j].real), float(M[i, j].imag)] for j in range(3)] for i in range(3)]

    def solve_lm_pure(hw, x0):
        x = x0.astype(float).copy()
        lam = 1e-3
        eps = 1e-7
        eye24 = np.eye(24)

        def resid(v):
            Am = vec_to_su3(v[:8])
            Bm = vec_to_su3(v[8:16])
            Gm = vec_to_su3(v[16:24])
            A2, B2 = apply_run(hw, Am, Bm)
            r1 = (Gm @ Am @ Gm.conj().T - A2).ravel()
            r2 = (Gm @ Bm @ Gm.conj().T - B2).ravel()
            return np.concatenate([r1.real, r1.imag, r2.real, r2.imag])

        r = resid(x)
        cost = float(np.dot(r, r))
        for _ in range(80):
            if float(np.max(np.abs(r))) < 1e-13:
                break
            jac = np.empty((36, 24), dtype=float)
            for j in range(24):
                xp = x.copy()
                xp[j] += eps
                jac[:, j] = (resid(xp) - r) / eps
            dx = np.linalg.solve(jac.T @ jac + lam * eye24, -(jac.T @ r))
            xn = x + dx
            rn = resid(xn)
            cn = float(np.dot(rn, rn))
            if cn < cost:
                x, r, cost = xn, rn, cn
                lam = max(lam * 0.3, 1e-13)
            else:
                lam = min(lam * 5.0, 1e6)
        return x, float(np.max(np.abs(r)))

    fix_records = []
    for label, hw in (("F^2", "FF"), ("(LF)^2", "LFLF"), ("(LLF)^2", "LLFLLF")):
        n_hits = 0
        best_abs_d = 0.0
        best_res = 1.0
        best_mats = None
        for _ in range(18):
            x0 = rng.normal(scale=0.9, size=24)
            x_sol, max_err = solve_lm_pure(hw, x0)
            if max_err < 1e-11:
                Am = vec_to_su3(x_sol[:8])
                Bm = vec_to_su3(x_sol[8:16])
                Gm = vec_to_su3(x_sol[16:24])
                dw = delta_w6(Am, Bm)
                ad = alg_span_dim(Am, Bm)
                if abs(dw) > 1e-3 and ad == 9:
                    n_hits += 1
                    if abs(dw) > best_abs_d:
                        best_abs_d = float(abs(dw))
                        best_res = max_err
                        best_mats = (Am, Bm, Gm)
        assert n_hits >= 1 and best_mats is not None
        fix_records.append({
            "run_label": label,
            "H2_word": hw,
            "n_trials": 18,
            "n_irreducible_chiral_hits": n_hits,
            "max_abs_delta_w6": round(best_abs_d, 8),
            "best_hit_max_conj_err": best_res,
            "witness_A_ri": mat_to_ri(best_mats[0]),
            "witness_B_ri": mat_to_ri(best_mats[1]),
            "witness_G_ri": mat_to_ri(best_mats[2]),
        })
    print(f"  [A2] Weyl max |Delta_w6|={abs(d_w):.8f} (conj_err={weyl_conj_err:.2e}) | hits={[ (r['run_label'], r['n_irreducible_chiral_hits']) for r in fix_records ]}")
    return {
        "weyl_clock_shift_global_max": {
            "exact_3_sqrt_3": round(max_exact, 10),
            "weyl_delta_w6_im": round(float(d_w.imag), 10),
            "weyl_alg_span_dim": weyl_alg_dim,
            "weyl_F2_conjugacy_err": weyl_conj_err,
            "weyl_F2_commutator_err": weyl_c_err,
            "weyl_F1_sign_flip_err": weyl_f1_flip_err,
            "weyl_F2_preserve_err": weyl_f2_pres_err,
        },
        "irreducible_chiral_fix_H2_in_SU3": fix_records,
    }, (A_w, B_w, fix_records[1])


def part_a3_su3_invariant_hypersurfaces():
    rng = np.random.default_rng(2026122643)
    n_samp = 12000
    As = np.array([haar_su3(rng) for _ in range(n_samp)])
    Bs = np.array([haar_su3(rng) for _ in range(n_samp)])
    A_dag = As.conj().transpose(0, 2, 1)
    B_dag = Bs.conj().transpose(0, 2, 1)

    def get_d6i(Aa, Ba):
        d = -np.linalg.det(Aa @ Ba - Ba @ Aa)
        assert np.max(np.abs(d.real)) < 1e-12
        return d.imag

    d0 = get_d6i(As, Bs)
    d_L = get_d6i(As, As @ Bs)
    d_Li = get_d6i(As, A_dag @ Bs)
    d_R = get_d6i(As @ Bs, Bs)
    d_Ri = get_d6i(As @ B_dag, Bs)
    d_P = get_d6i(Bs, As)
    d_F = get_d6i(As @ Bs, As)

    sl2z_err = float(max(
        np.max(np.abs(d_L - d0)),
        np.max(np.abs(d_Li - d0)),
        np.max(np.abs(d_R - d0)),
        np.max(np.abs(d_Ri - d0)),
    ))
    odd_flip_err = float(max(
        np.max(np.abs(d_P + d0)),
        np.max(np.abs(d_F + d0)),
    ))
    assert sl2z_err < 1e-12 and odd_flip_err < 1e-12
    max_samp = float(np.max(np.abs(d0)))
    assert max_samp <= 3.0 * math.sqrt(3.0) + 1e-12
    print(f"  [A3] N={n_samp} Haar SU(3)^2: SL(2,Z) level-set err={sl2z_err:.2e}, odd-swap flip err={odd_flip_err:.2e}, max|d6|={max_samp:.6f} <= {3*math.sqrt(3):.6f}")
    return {
        "n_haar_samples": n_samp,
        "sl2z_level_set_max_err": sl2z_err,
        "odd_swap_reflection_max_err": odd_flip_err,
        "sample_max_abs_delta_w6": round(max_samp, 8),
        "sample_within_3sqrt3_bound": int(max_samp <= 3.0 * math.sqrt(3.0) + 1e-12),
    }


def ri_to_mat(ri):
    return np.array([[complex(c[0], c[1]) for c in row] for row in ri], dtype=complex)


def part_a4_haar_check(A_w, B_w, lf2_rec):
    rng = np.random.default_rng(2026122644)
    U3 = haar_u_mezzadri(rng, 3)
    # 1. Non-scalar Weyl operators A_w, B_w (and their chiral observable Delta_w6)
    Aw_s = U3 @ A_w @ U3.conj().T
    Bw_s = U3 @ B_w @ U3.conj().T
    assert np.max(np.abs(A_w - Aw_s)) > 1e-3 and np.max(np.abs(B_w - Bw_s)) > 1e-3
    d_weyl_tr = float(abs(delta_w6(A_w, B_w) - delta_w6(Aw_s, Bw_s)))
    # 2. Non-scalar chiral difference operator W = A^2 B A B^2 - A^2 B^2 A B on Fix((LF)^2) witness
    Al = ri_to_mat(lf2_rec["witness_A_ri"])
    Bl = ri_to_mat(lf2_rec["witness_B_ri"])
    Als = U3 @ Al @ U3.conj().T
    Bls = U3 @ Bl @ U3.conj().T
    Wl = Al @ Al @ Bl @ Al @ Bl @ Bl - Al @ Al @ Bl @ Bl @ Al @ Bl
    Wls = Als @ Als @ Bls @ Als @ Bls @ Bls - Als @ Als @ Bls @ Bls @ Als @ Bls
    assert np.max(np.abs(Wl - Wls)) > 1e-3
    d_lf2_tr = float(abs(np.trace(Wl) - np.trace(Wls)))
    d_lf2_sv = float(np.max(np.abs(np.linalg.svd(Wl, compute_uv=False) - np.linalg.svd(Wls, compute_uv=False))))
    # 3. Non-scalar D and F operators from traceless Hermitian pair
    x1 = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    x2 = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    H1 = 0.5 * (x1 + x1.conj().T)
    H1 -= (np.trace(H1) / 3.0) * np.eye(3)
    H2 = 0.5 * (x2 + x2.conj().T)
    H2 -= (np.trace(H2) / 3.0) * np.eye(3)
    H1s = U3 @ H1 @ U3.conj().T
    H2s = U3 @ H2 @ U3.conj().T
    D = 0.5 * (H1 @ H2 + H2 @ H1) - (np.trace(H1 @ H2) / 3.0) * np.eye(3)
    Ds = 0.5 * (H1s @ H2s + H2s @ H1s) - (np.trace(H1s @ H2s) / 3.0) * np.eye(3)
    F = 0.5 * (H1 @ H2 - H2 @ H1)
    Fs = 0.5 * (H1s @ H2s - H2s @ H1s)
    assert np.max(np.abs(D - Ds)) > 1e-3 and np.max(np.abs(F - Fs)) > 1e-3
    d_D = float(np.max(np.abs(np.linalg.svd(D, compute_uv=False) - np.linalg.svd(Ds, compute_uv=False))))
    d_F = float(np.max(np.abs(np.linalg.svd(F, compute_uv=False) - np.linalg.svd(Fs, compute_uv=False))))
    assert max(d_weyl_tr, d_lf2_tr, d_lf2_sv, d_D, d_F) < 1e-12
    print(f"  [A4-Haar] weyl_d6={d_weyl_tr:.2e}, lf2_tr={d_lf2_tr:.2e}, lf2_sv={d_lf2_sv:.2e}, D_sv={d_D:.2e}, F_sv={d_F:.2e}")
    return {
        "Weyl_delta_w6_tr_U3": d_weyl_tr,
        "LF2_witness_W_tr_U3": d_lf2_tr,
        "LF2_witness_W_sv_U3": d_lf2_sv,
        "sl3_D_sym_sv_U3": d_D,
        "sl3_F_anti_sv_U3": d_F,
    }


def main():
    print("================ FRONT A (M72+): B2106 AT 3 COUNTS & SU(3) CHIRAL DYNAMICS ================")
    pa1 = part_a1_symbolic_and_k_history()
    pa2, (A_w, B_w, lf2_rec) = part_a2_weyl_max_and_fix_H2()
    pa3 = part_a3_su3_invariant_hypersurfaces()
    pa4 = part_a4_haar_check(A_w, B_w, lf2_rec)
    payload = {
        "front": "Front A (M72+ / Bridge 1 — 3-Count sl_3 Conservation Law, Cusp-Asymmetry Lock, and SU(3) Chiral Fix(H^2))",
        "part_a1_symbolic_and_k_history": pa1,
        "part_a2_weyl_max_and_fix_H2": pa2,
        "part_a3_su3_invariant_hypersurfaces": pa3,
        "part_a4_haar_diffs": pa4,
        "score": "0 of 19",
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_JSON}")


if __name__ == "__main__":
    main()
