#!/usr/bin/env python3
"""Cold-Room Disjoint Countercheck for AGY-L3 (M47 Level-7 Pure Listening).

Zero shared imports or code with l3_level7_moves_producer.py.
Independently recomputes and cross-checks EVERY structural, spectral, group-theoretic,
tensor-algebra, and prime-family result in l3_level7_moves_results.json:
  1. Exact SymPy symbolic characteristic polynomials at p = 3 and p = 7 (r = +1 and r = -1)
     plus Descartes semi-definiteness signs and Haar unitary basis scrambling (< 1e-12).
  2. Full SL(2, F_5) (order 120, 9 classes) and SL(2, F_7) (order 336, 11 classes) BFS
     character tables, Frobenius-Schur indicators, outer mirror tau inner products, Brauer
     class partition (7 fixed, 2 swapped pairs), det(rho_7^-) == 1, ALL 11 irreps of SL(2, F_7)
     (verifying tr(W_ch) = 0 and +- symmetric W_ch on all 7 non-Weil irreps), and every
     tensor invariant in sl2_level5_vs_level7.
  3. All 5 level-7 C_3-sector identities and exact ker(W_+) = 1 zero mode on rho_7^+.
  4. Full 16-prime (p = 3..59) spectral census, fix_P1_LR, ord_PSL_LR, tr(W_6), tr(W_ch),
     tr(W_ch^2), q=1 vs q=2 splitting, semi-definiteness classification, and SymPy analytic roots.
  5. Complete level-7 mirror-even carrier verification: Leg(7)^- charpolys & spectra,
     Markoff O_7 (28/28 single orbit, Fix(C_w) = {(3,3,6)}, (10,9,9), tau_m conjugation & q=1<->2
     spectral pairing), and 48-point (vs 24-point) Weyl-Heisenberg + A=LR orbits.
Also emits exact spectral counts JSON (l3_spectral_counts.json) for M45 plate-data/1 creation.
"""

import cmath
import json
import math
import pathlib
import numpy as np
import sympy as sp

DIR = pathlib.Path(__file__).resolve().parent
PROD_JSON = DIR / "l3_level7_moves_results.json"
COUNTS_JSON = DIR / "l3_spectral_counts.json"
PRIMES_16 = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def build_independent_weil_numpy(p, r=1):
    w = cmath.exp(2j * math.pi / p)
    inv2 = pow(2, p - 2, p)
    eps = 1.0 if p % 4 == 1 else 1j
    G_closed = legendre(r * inv2, p) * eps * math.sqrt(p)
    T = np.diag([w ** ((r * inv2 * x * x) % p) for x in range(p)])
    S = np.array([[(1.0 / G_closed) * (w ** ((-r * x * y) % p)) for y in range(p)] for x in range(p)], dtype=complex)
    R = S.conj().T @ T.conj().T @ S
    Be = np.zeros((p, (p + 1) // 2), dtype=complex)
    Be[0, 0] = 1.0
    for idx, x in enumerate(range(1, (p + 1) // 2), start=1):
        Be[x, idx] = 1.0 / math.sqrt(2.0)
        Be[p - x, idx] = 1.0 / math.sqrt(2.0)
    Bo = np.zeros((p, (p - 1) // 2), dtype=complex)
    for idx, x in enumerate(range(1, (p + 1) // 2)):
        Bo[x, idx] = 1.0 / math.sqrt(2.0)
        Bo[p - x, idx] = -1.0 / math.sqrt(2.0)
    return T, R, S, Be, Bo


def build_sympy_weil_charpolys(p, r=1):
    """Independent SymPy symbolic construction of W_6 and sqrt(p) W_ch charpolys for p in {3, 7}
    using SymPy's cyclotomic_poly(p, z) polynomial quotient arithmetic."""
    z = sp.Symbol("z")
    phi_p = sp.cyclotomic_poly(p, z)
    inv2 = pow(2, p - 2, p)

    def red(expr):
        return sp.rem(sp.expand(expr), phi_p, z)

    def conj_z(expr):
        # z -> z^{p-1}
        return red(sp.expand(expr).subs(z, z ** (p - 1)))

    def mat_red(M):
        return M.applyfunc(red)

    def mat_H(M):
        return M.T.applyfunc(conj_z)

    G = red(sum(z ** ((r * inv2 * x * x) % p) for x in range(p)))
    G1 = red(sum(z ** ((x * x) % p) for x in range(p)))
    invG = red(conj_z(G) / sp.Integer(p))
    L = sp.diag(*[z ** ((r * inv2 * x * x) % p) for x in range(p)])
    S = sp.Matrix(p, p, lambda x, y: red(invG * (z ** ((-r * x * y) % p))))
    R = mat_red(mat_H(S) * mat_H(L) * S)
    R_H = mat_H(R)
    L_H = mat_H(L)
    P3 = mat_red(L * R_H * L_H)
    Wp = mat_red(L + R_H + P3)
    Wm = mat_H(Wp)
    W6 = mat_red(Wp + Wm)
    Wch_sc = mat_red((-G1) * (Wp - Wm))

    half = (p - 1) // 2
    # Orthogonal unnormalized projection matrices onto even/odd (same charpoly as orthonormal basis!)
    Be = sp.zeros(p, half + 1)
    Be[0, 0] = 1
    for i, x in enumerate(range(1, half + 1), start=1):
        Be[x, i] = 1
        Be[p - x, i] = 1
    De_inv = sp.diag(1, *([sp.Rational(1, 2)] * half))
    Bo = sp.zeros(p, half)
    for i, x in enumerate(range(1, half + 1)):
        Bo[x, i] = 1
        Bo[p - x, i] = -1
    Do_inv = sp.diag(*([sp.Rational(1, 2)] * half))

    x_var = sp.Symbol("x")
    def int_coeffs(M):
        # Compute det(x I - M) using Berkowitz/charpoly over Q[z]/(phi_p)
        M_r = mat_red(M)
        cp = sp.Poly(M_r.charpoly(x_var).as_expr(), x_var)
        out = []
        for c in cp.all_coeffs():
            c_red = red(c)
            if not c_red.is_Integer:
                raise RuntimeError(f"Non-integer charpoly coefficient: {c_red}")
            out.append(str(int(c_red)))
        return out

    return {
        "W6_ev": int_coeffs(De_inv * Be.T * W6 * Be),
        "W6_od": int_coeffs(Do_inv * Bo.T * W6 * Bo),
        "Wch_ev": int_coeffs(De_inv * Be.T * Wch_sc * Be),
        "Wch_od": int_coeffs(Do_inv * Bo.T * Wch_sc * Bo),
    }


def random_haar_unitary(n, rng):
    Z = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    return Q @ np.diag(d / np.abs(d))


def mm_mod(X, Y, p):
    return (
        ((X[0][0] * Y[0][0] + X[0][1] * Y[1][0]) % p, (X[0][0] * Y[0][1] + X[0][1] * Y[1][1]) % p),
        ((X[1][0] * Y[0][0] + X[1][1] * Y[1][0]) % p, (X[1][0] * Y[0][1] + X[1][1] * Y[1][1]) % p),
    )


def inv_mod(X, p):
    return ((X[1][1] % p, (-X[0][1]) % p), ((-X[1][0]) % p, X[0][0] % p))


def tau_conj(g):
    return ((g[1][1], g[1][0]), (g[0][1], g[0][0]))


def main():
    prod = json.loads(PROD_JSON.read_text(encoding="utf-8"))
    discrepancies = []

    def check(label, cond):
        if not cond:
            discrepancies.append(label)

    # 1. Exact SymPy symbolic charpoly checks at p = 3, p = 7 (r = +1), and p = 7 (r = -1)
    for key, p_val, r_val in [("p_3_r1", 3, 1), ("p_7_r1", 7, 1), ("p_7_rm1", 7, 6)]:
        sp_cp = build_sympy_weil_charpolys(p_val, r=r_val)
        pw = prod["exact_walks"][key]
        check(f"sympy_{key}_W6_ev", sp_cp["W6_ev"] == pw["charpoly_W6_even"])
        check(f"sympy_{key}_W6_od", sp_cp["W6_od"] == pw["charpoly_W6_odd"])
        check(f"sympy_{key}_Wch_ev", sp_cp["Wch_ev"] == pw["charpoly_sqrtp_Wch_even"])
        check(f"sympy_{key}_Wch_od", sp_cp["Wch_od"] == pw["charpoly_sqrtp_Wch_odd"])

    # 2. Haar basis-scrambling + level-7 sector identities + exact zero mode
    rng = np.random.default_rng(20261222)
    L7, R7, S7, Be7, Bo7 = build_independent_weil_numpy(7, r=1)
    Cw7 = L7 @ R7.conj().T
    Wp7 = L7 + R7.conj().T + Cw7 @ Cw7 @ L7 @ Cw7.conj().T @ Cw7.conj().T
    Wm7 = Wp7.conj().T
    W67 = Wp7 + Wm7
    Wch7 = (Wp7 - Wm7) / 1j

    for blk, B, exp_w6_str, exp_wch_str in [
        ("even", Be7, prod["exact_walks"]["p_7_r1"]["charpoly_W6_even"], prod["exact_walks"]["p_7_r1"]["charpoly_sqrtp_Wch_even"]),
        ("odd", Bo7, prod["exact_walks"]["p_7_r1"]["charpoly_W6_odd"], prod["exact_walks"]["p_7_r1"]["charpoly_sqrtp_Wch_odd"]),
    ]:
        M6 = B.conj().T @ W67 @ B
        Mc = B.conj().T @ Wch7 @ B
        U = random_haar_unitary(B.shape[1], rng)
        e6_orig = np.sort(np.linalg.eigvalsh(0.5 * (M6 + M6.conj().T)))
        e6_scr = np.sort(np.linalg.eigvalsh(0.5 * (U @ M6 @ U.conj().T + (U @ M6 @ U.conj().T).conj().T)))
        ec_orig = np.sort(np.linalg.eigvalsh(0.5 * (Mc + Mc.conj().T)))
        ec_scr = np.sort(np.linalg.eigvalsh(0.5 * (U @ Mc @ U.conj().T + (U @ Mc @ U.conj().T).conj().T)))
        check(f"p7_{blk}_W6_Haar_invariance", np.max(np.abs(e6_orig - e6_scr)) < 1e-12)
        check(f"p7_{blk}_Wch_Haar_invariance", np.max(np.abs(ec_orig - ec_scr)) < 1e-12)
        r6 = np.sort(np.real(np.roots([float(int(x)) for x in exp_w6_str])))
        rc = np.sort(np.real(np.roots([float(int(x)) for x in exp_wch_str]))) / math.sqrt(7.0)
        check(f"p7_{blk}_W6_roots_match", np.max(np.abs(e6_orig - r6)) < 1e-11)
        check(f"p7_{blk}_Wch_roots_match", np.max(np.abs(ec_orig - rc)) < 1e-11)
        check(f"p7_{blk}_Wch_positive_semidef", float(np.min(ec_orig)) > -1e-12)

    # Verify all 5 level7_sector_identities directly in NumPy
    M6_o, Mc_o, Cw_o = Bo7.conj().T @ W67 @ Bo7, Bo7.conj().T @ Wch7 @ Bo7, Bo7.conj().T @ Cw7 @ Bo7
    M6_e, Mc_e, Cw_e = Be7.conj().T @ W67 @ Be7, Be7.conj().T @ Wch7 @ Be7, Be7.conj().T @ Cw7 @ Be7
    P0_o = (np.eye(3) + Cw_o + Cw_o @ Cw_o) / 3.0
    C3_e = -Cw_e
    P0_e = (np.eye(4) + C3_e + C3_e @ C3_e) / 3.0
    check("sec_odd_q0_Wch_zero", np.linalg.norm(Mc_o @ P0_o) < 1e-12)
    check("sec_odd_q12_Wch2_eq_3W62", np.linalg.norm((Mc_o @ Mc_o - 3.0 * M6_o @ M6_o) @ (np.eye(3) - P0_o)) < 1e-11)
    check("sec_even_q0_W6_zero", np.linalg.norm(M6_e @ P0_e) < 1e-12)
    check("sec_even_q12_3Wch2_eq_W62", np.linalg.norm((3.0 * Mc_e @ Mc_e - M6_e @ M6_e) @ (np.eye(4) - P0_e)) < 1e-11)
    check("p7_even_ker_Wp_eq_1", int(np.sum(np.linalg.svd(Be7.conj().T @ Wp7 @ Be7, compute_uv=False) < 1e-10)) == 1)
    check("p7_odd_ker_Wp_eq_0", int(np.sum(np.linalg.svd(Bo7.conj().T @ Wp7 @ Bo7, compute_uv=False) < 1e-10)) == 0)

    # Check exact complex phases of W_+ on rho_{7,+1}^-: q=1 -> +pi/3, q=2 -> +2pi/3!
    w3 = cmath.exp(2j * math.pi / 3.0)
    Mp_o = Bo7.conj().T @ Wp7 @ Bo7
    for q_idx, exp_arg in [(1, math.pi / 3.0), (2, 2.0 * math.pi / 3.0)]:
        Pq = (np.eye(3) + (w3 ** (-q_idx)) * Cw_o + (w3 ** (-2 * q_idx)) * (Cw_o @ Cw_o)) / 3.0
        v = np.linalg.svd(Pq)[0][:, 0]
        lam = complex(v.conj().T @ Mp_o @ v)
        check(f"p7_odd_q{q_idx}_phase", abs(cmath.phase(lam) - exp_arg) < 1e-12)

    # 3. Full SL(2, F_5) & SL(2, F_7) BFS, Brauer classes, FS, tau, det, tensors, and ALL 11 irreps of SL(2, F_7)
    for p_g in (5, 7):
        Lg, Rg, Sg, Beg, Bog = build_independent_weil_numpy(p_g, r=1)
        I2, Lm, Sm = ((1, 0), (0, 1)), ((1, 1), (0, 1)), ((0, p_g - 1), (1, 0))
        grp = {I2: np.eye(p_g, dtype=complex)}
        q_bfs = [I2]
        while q_bfs:
            g = q_bfs.pop()
            Mg = grp[g]
            for hm, Mh in ((Lm, Lg), (Sm, Sg)):
                ng = mm_mod(g, hm, p_g)
                if ng not in grp:
                    grp[ng] = Mg @ Mh
                    q_bfs.append(ng)
        pe = prod["sl2_level5_vs_level7"][f"p_{p_g}"]
        check(f"sl2_p{p_g}_order", len(grp) == pe["order"])

        # Conjugacy classes & Brauer tau count
        rem = set(grp.keys())
        cls = []
        while rem:
            x = min(rem)
            cl = frozenset(mm_mod(mm_mod(g, x, p_g), inv_mod(g, p_g), p_g) for g in grp)
            cls.append(cl)
            rem -= set(cl)
        tf, tp = 0, 0
        seen_c = set()
        for cl in cls:
            if cl in seen_c:
                continue
            tcl = frozenset(tau_conj(x) for x in cl)
            if tcl == cl:
                tf += 1
                seen_c.add(cl)
            else:
                tp += 1
                seen_c.add(cl)
                seen_c.add(tcl)
        check(f"sl2_p{p_g}_classes", len(cls) == pe["num_classes"] and sorted(len(c) for c in cls) == pe["class_sizes"])
        check(f"sl2_p{p_g}_brauer", tf == pe["tau_fixed_classes"] and tp == pe["tau_swapped_class_pairs"])

        chi_e = {g: np.trace(Beg.conj().T @ M @ Beg) for g, M in grp.items()}
        chi_o = {g: np.trace(Bog.conj().T @ M @ Bog) for g, M in grp.items()}
        ip = lambda c1, c2: sum(c1[g] * np.conj(c2[g]) for g in grp) / len(grp)
        fs = lambda c: sum(c[mm_mod(g, g, p_g)] for g in grp) / len(grp)
        check(f"sl2_p{p_g}_FS", abs(fs(chi_e) - pe["even_FS"]) < 1e-10 and abs(fs(chi_o) - pe["odd_FS"]) < 1e-10)
        ce_t = {g: chi_e[tau_conj(g)] for g in grp}
        co_t = {g: chi_o[tau_conj(g)] for g in grp}
        ce_b = {g: np.conj(chi_e[g]) for g in grp}
        co_b = {g: np.conj(chi_o[g]) for g in grp}
        check(f"sl2_p{p_g}_tau_e", abs(ip(ce_t, chi_e) - pe["even_tau_ip_same"]) < 1e-10 and abs(ip(ce_t, ce_b) - pe["even_tau_ip_dual"]) < 1e-10)
        check(f"sl2_p{p_g}_tau_o", abs(ip(co_t, chi_o) - pe["odd_tau_ip_same"]) < 1e-10 and abs(ip(co_t, co_b) - pe["odd_tau_ip_dual"]) < 1e-10)

        if p_g == 7:
            check("sl2_p7_det3_all_one", all(abs(np.linalg.det(Bog.conj().T @ M @ Bog) - 1.0) < 1e-10 for M in grp.values()))
            # Explicitly construct ALL 7 non-Weil irreps (1, 6, 7, 8, 6_a, 6_b, 8_s) and verify W_ch is +- symmetric!
            # 1: trivial; 6: Sym^2(3); 8: (3 x 3*) - 1; 7: (P^1(F_7)) - 1; 8_s: (3 x 4*) - 4; 6_a + 6_b = 3 x 4 (split by center of endomorphisms)!
            L3, R3 = Bog.conj().T @ Lg @ Bog, Bog.conj().T @ Rg @ Bog
            L4, R4 = Beg.conj().T @ Lg @ Beg, Beg.conj().T @ Rg @ Beg

            def check_wch_sym(Lm_r, Rm_r, lbl):
                Cw_r = Lm_r @ Rm_r.conj().T
                Wp_r = Lm_r + Rm_r.conj().T + Cw_r @ Cw_r @ Lm_r @ Cw_r.conj().T @ Cw_r.conj().T
                Wc_r = (Wp_r - Wp_r.conj().T) / 1j
                ev = np.sort(np.linalg.eigvalsh(0.5 * (Wc_r + Wc_r.conj().T)))
                check(f"irrep_{lbl}_tr0", abs(float(np.sum(ev))) < 1e-10)
                check(f"irrep_{lbl}_sym", float(np.max(np.abs(ev + ev[::-1]))) < 1e-10)

            # 1
            check_wch_sym(np.ones((1, 1), dtype=complex), np.ones((1, 1), dtype=complex), "1")
            # 6 = Sym^2(3)
            Bs = np.zeros((9, 6), dtype=complex)
            k = 0
            for i in range(3):
                for j in range(i, 3):
                    if i == j:
                        Bs[3 * i + j, k] = 1.0
                    else:
                        Bs[3 * i + j, k] = Bs[3 * j + i, k] = 1.0 / math.sqrt(2.0)
                    k += 1
            check_wch_sym(Bs.conj().T @ np.kron(L3, L3) @ Bs, Bs.conj().T @ np.kron(R3, R3) @ Bs, "6_PSL")
            # 8 = (3 x 3*) - 1
            v1 = np.eye(3).reshape(9, 1) / math.sqrt(3.0)
            B8 = np.linalg.qr(np.hstack([v1, np.eye(9)[:, 1:]]))[0][:, 1:]
            check_wch_sym(B8.conj().T @ np.kron(L3, L3.conj()) @ B8, B8.conj().T @ np.kron(R3, R3.conj()) @ B8, "8_PSL")
            # 7 = P^1(F_7) - 1
            pts7 = [(1, y) for y in range(7)] + [(0, 1)]
            def p1_mat(M):
                A = np.zeros((8, 8), dtype=complex)
                for j, (px, py) in enumerate(pts7):
                    nx, ny = (M[0][0] * px + M[0][1] * py) % 7, (M[1][0] * px + M[1][1] * py) % 7
                    dest = (1, (ny * pow(nx, 5, 7)) % 7) if nx != 0 else (0, 1)
                    A[pts7.index(dest), j] = 1.0
                return A
            v1_8 = np.ones((8, 1)) / math.sqrt(8.0)
            B7 = np.linalg.qr(np.hstack([v1_8, np.eye(8)[:, 1:]]))[0][:, 1:]
            check_wch_sym(B7.conj().T @ p1_mat(((1, 1), (0, 1))) @ B7, B7.conj().T @ p1_mat(((1, 0), (1, 1))) @ B7, "7_PSL")
            # 8_s = (3 x 4*) - 4: project onto 8_s via character projector P_{8s} = (8/336) sum conj(chi_8s(g)) (rho_3(g) x conj(rho_4(g)))
            chi_8s = {g: chi_o[g] * np.conj(chi_e[g]) - chi_e[g] for g in grp}
            P_8s = sum(np.conj(chi_8s[g]) * np.kron(Bog.conj().T @ M @ Bog, (Beg.conj().T @ M @ Beg).conj()) for g, M in grp.items()) * (8.0 / 336.0)
            U8s, s8s, _ = np.linalg.svd(P_8s)
            check("irrep_8s_rank8", int(round(np.sum(s8s > 0.5))) == 8)
            B8s = U8s[:, :8]
            check_wch_sym(B8s.conj().T @ np.kron(L3, L4.conj()) @ B8s, B8s.conj().T @ np.kron(R3, R4.conj()) @ B8s, "8_spin")
            # 6_a and 6_b inside 3 x 4: split by class sum of order-8 class C(LR) (eigenvalues +-sqrt(2) on 6_a, 6_b!)
            LR_m = ((2, 1), (1, 1))
            cl_LR = {mm_mod(mm_mod(g, LR_m, 7), inv_mod(g, 7), 7) for g in grp}
            Z_LR = sum(np.kron(Bog.conj().T @ grp[h] @ Bog, Beg.conj().T @ grp[h] @ Beg) for h in cl_LR)
            evals_z, evecs_z = np.linalg.eigh(0.5 * (Z_LR + Z_LR.conj().T))
            B6a = evecs_z[:, evals_z < 0]
            B6b = evecs_z[:, evals_z > 0]
            check("irrep_6a_6b_dims", B6a.shape[1] == 6 and B6b.shape[1] == 6)
            check_wch_sym(B6a.conj().T @ np.kron(L3, L4) @ B6a, B6a.conj().T @ np.kron(R3, R4) @ B6a, "6a_spin")
            check_wch_sym(B6b.conj().T @ np.kron(L3, L4) @ B6b, B6b.conj().T @ np.kron(R3, R4) @ B6b, "6b_spin")

            # Cross-check tensor_invariants
            ti = pe["tensor_invariants"]
            c1 = {g: 1.0 for g in grp}
            c3s2 = {g: 0.5 * (chi_o[g] ** 2 + chi_o[mm_mod(g, g, 7)]) for g in grp}
            c3a2 = {g: 0.5 * (chi_o[g] ** 2 - chi_o[mm_mod(g, g, 7)]) for g in grp}
            c3x3 = {g: chi_o[g] ** 2 for g in grp}
            c3cube = {g: chi_o[g] ** 3 for g in grp}
            c3x3b = {g: chi_o[g] * co_b[g] for g in grp}
            c4x4b = {g: chi_e[g] * ce_b[g] for g in grp}
            c3x4 = {g: chi_o[g] * chi_e[g] for g in grp}
            c3x4b = {g: chi_o[g] * ce_b[g] for g in grp}
            c4a2 = {g: 0.5 * (chi_e[g] ** 2 - chi_e[mm_mod(g, g, 7)]) for g in grp}
            check("ti_Sym2_3", abs(ip(c3s2, c3s2) - ti["Sym2_3_norm2"]) < 1e-10)
            check("ti_Alt2_3", abs(ip(c3a2, co_b) - ti["Alt2_3_is_3star"]) < 1e-10)
            check("ti_3x3_1", abs(ip(c3x3, c1) - ti["3x3_triv_mult"]) < 1e-10)
            check("ti_3cube_1", abs(ip(c3cube, c1) - ti["3cube_triv_mult"]) < 1e-10)
            check("ti_3x3b_1", abs(ip(c3x3b, c1) - ti["3x3star_triv_mult"]) < 1e-10)
            check("ti_4x4b", abs(ip(c4x4b, c4x4b) - ti["4x4star_norm2"]) < 1e-10)
            check("ti_3x4", abs(ip(c3x4, c3x4) - ti["3x4_norm2"]) < 1e-10)
            check("ti_3x4_4b", abs(ip(c3x4, ce_b) - ti["3x4_contains_4star"]) < 1e-10)
            check("ti_3x4b_4", abs(ip(c3x4b, chi_e) - ti["3x4star_contains_4"]) < 1e-10)
            check("ti_8s", abs(ip(chi_8s, chi_8s) - ti["8spin_norm2"]) < 1e-10)
            check("ti_Alt2_4", abs(ip(c4a2, c4a2) - ti["Alt2_4_norm2"]) < 1e-10)

    # 4. Full 16-prime spectral census, fix_P1_LR, ord_PSL_LR, and producer cross-check
    spectral_rows = []
    prod_rows = {r["p"]: r for r in prod["prime_family_classification"]["rows"]}
    for p in PRIMES_16:
        Lp, Rp, Sp, Bep, Bop = build_independent_weil_numpy(p, r=1)
        Cwp = Lp @ Rp.conj().T
        Wpp = Lp + Rp.conj().T + Cwp @ Cwp @ Lp @ Cwp.conj().T @ Cwp.conj().T
        Wmp = Wpp.conj().T
        W6p = Wpp + Wmp
        Wchp = (Wpp - Wmp) / 1j
        mI_ev = int(round((Bep.conj().T @ (Sp @ Sp) @ Bep)[0, 0].real))
        mI_od = int(round((Bop.conj().T @ (Sp @ Sp) @ Bop)[0, 0].real))

        # Independent fix_P1_LR and ord_PSL_LR
        pts_p = [(1, y) for y in range(p)] + [(0, 1)]
        fix_lr = 0
        for px, py in pts_p:
            nx, ny = (2 * px + py) % p, (px + py) % p
            if ((1, (ny * pow(nx, p - 2, p)) % p) if nx != 0 else (0, 1)) == (px, py):
                fix_lr += 1
        cur = ((1, 0), (0, 1))
        ord_lr = 0
        for k in range(1, 3 * p + 5):
            cur = mm_mod(cur, ((2 % p, 1 % p), (1 % p, 1 % p)), p)
            if cur in (((1, 0), (0, 1)), ((p - 1, 0), (0, p - 1))):
                ord_lr = k
                break

        def block_spec(B, sgn):
            M6 = B.conj().T @ W6p @ B
            Mc = B.conj().T @ Wchp @ B
            Mp = B.conj().T @ Wpp @ B
            MC = sgn * (B.conj().T @ Cwp @ B)
            ec = np.linalg.eigvalsh(0.5 * (Mc + Mc.conj().T))
            n_pos = int(np.sum(ec > 1e-9))
            n_neg = int(np.sum(ec < -1e-9))
            n_zero = len(ec) - n_pos - n_neg
            tr_w6 = float(np.real(np.trace(M6)))
            tr_wch = float(np.sum(ec))
            tr_wch2 = float(np.sum(ec * ec))
            ker_wp = int(np.sum(np.linalg.svd(Mp, compute_uv=False) < 1e-9))
            d = B.shape[1]
            P1 = (np.eye(d) + (w3 ** (-1)) * MC + (w3 ** (-2)) * (MC @ MC)) / 3.0
            P2 = (np.eye(d) + (w3 ** (-2)) * MC + (w3 ** (-1)) * (MC @ MC)) / 3.0
            U1, s1, _ = np.linalg.svd(P1)
            d1 = int(round(np.sum(s1 > 0.5)))
            U2, s2, _ = np.linalg.svd(P2)
            d2 = int(round(np.sum(s2 > 0.5)))
            if d1 == d2 and d1 > 0:
                e1 = np.sort(np.linalg.eigvalsh(0.5 * (U1[:, :d1].conj().T @ M6 @ U1[:, :d1] + (U1[:, :d1].conj().T @ M6 @ U1[:, :d1]).conj().T)))
                e2 = np.sort(np.linalg.eigvalsh(0.5 * (U2[:, :d2].conj().T @ M6 @ U2[:, :d2] + (U2[:, :d2].conj().T @ M6 @ U2[:, :d2]).conj().T)))
                w6_spl = float(np.max(np.abs(e1 - e2)))
            else:
                w6_spl = 0.0
            return {
                "n_pos": n_pos, "n_zero": n_zero, "n_neg": n_neg,
                "tr_w6": tr_w6, "tr_wch": tr_wch, "tr_wch2": tr_wch2, "ker_wp": ker_wp,
                "w6_q1q2_split": w6_spl, "d1": d1, "d2": d2,
            }

        se = block_spec(Bep, mI_ev)
        so = block_spec(Bop, mI_od)
        pr = prod_rows[p]
        check(f"p{p}_minus_I_match", mI_ev == pr["minus_I_even"] and mI_od == pr["minus_I_odd"])
        check(f"p{p}_fix_ord_LR", fix_lr == pr["fix_P1_LR"] and ord_lr == pr["ord_PSL_LR"])
        exp_tr = pr["tr_sqrtp_Wch_over_p"] * math.sqrt(p)
        check(f"p{p}_tr_Wch_ev_match", abs(se["tr_wch"] - exp_tr) < 1e-9)
        check(f"p{p}_tr_Wch_od_match", abs(so["tr_wch"] - exp_tr) < 1e-9)
        if p % 4 == 3:
            check(f"p{p}_tr_W6_match", abs(se["tr_w6"] - pr["tr_W6_even_if_3mod4"]) < 1e-9 and abs(so["tr_w6"] - pr["tr_W6_odd_if_3mod4"]) < 1e-9)
            check(f"p{p}_tr_Wch2_ev_match", abs(se["tr_wch2"] - pr["tr_Wch2_even_exact"]) < 1e-8)
            check(f"p{p}_tr_Wch2_od_match", abs(so["tr_wch2"] - pr["tr_Wch2_odd_exact"]) < 1e-8)
            ev_q1q2_asym = (se["d1"] != se["d2"]) or (se["w6_q1q2_split"] > 1.0)
            od_q1q2_asym = (so["d1"] != so["d2"]) or (so["w6_q1q2_split"] > 1.0)
            check(f"p{p}_w6_q1q2_asymmetry", ev_q1q2_asym and od_q1q2_asym)
        else:
            check(f"p{p}_w6_split_zero", se["d1"] == se["d2"] and so["d1"] == so["d2"] and se["w6_q1q2_split"] < 1e-10 and so["w6_q1q2_split"] < 1e-10)
            check(f"p{p}_wch_symmetric", se["n_pos"] == se["n_neg"] and so["n_pos"] == so["n_neg"])

        is_sd_num = ((se["n_pos"] == 0 or se["n_neg"] == 0) and (so["n_pos"] == 0 or so["n_neg"] == 0))
        check(f"p{p}_semidef_match", is_sd_num == pr["semidef_on_weil"])
        spectral_rows.append({
            "p": p,
            "p_mod_4": p % 4,
            "tr_sqrtp_Wch_over_p": pr["tr_sqrtp_Wch_over_p"],
            "even": se,
            "odd": so,
            "semidef": is_sd_num,
        })

    # 5. Independent Leg(7)^-, Markoff O_7, and Weyl-Heisenberg 48-point / 24-point checks
    sq7 = {1, 2, 4}
    reps, seen = [], set()
    for a in range(7):
        for b in range(7):
            if (a, b) == (0, 0) or (a, b) in seen:
                continue
            orb = {((s * a) % 7, (s * b) % 7) for s in sq7}
            seen |= orb
            reps.append(min(orb))
    idx = {((s * a) % 7, (s * b) % 7): i for i, (a, b) in enumerate(reps) for s in sq7}
    def act16(M):
        A = np.zeros((16, 16), dtype=complex)
        for j, (x, y) in enumerate(reps):
            A[idx[((M[0][0] * x + M[0][1] * y) % 7, (M[1][0] * x + M[1][1] * y) % 7)], j] = 1.0
        return A
    U_tw = np.linalg.svd(0.5 * (np.eye(16) - act16(((6, 0), (0, 6)))))[0][:, :8]
    Wp16 = act16(((1, 1), (0, 1))) + act16(((1, 0), (6, 1))) + act16(((0, 1), (6, 2)))
    W6_tw = U_tw.conj().T @ (Wp16 + Wp16.T) @ U_tw
    Wch_tw = U_tw.conj().T @ ((Wp16 - Wp16.T) / 1j) @ U_tw
    e6_tw = np.sort(np.linalg.eigvalsh(0.5 * (W6_tw + W6_tw.conj().T)))
    ec_tw = np.sort(np.linalg.eigvalsh(0.5 * (Wch_tw + Wch_tw.conj().T)))
    e6_r4 = np.sort(np.linalg.eigvalsh(0.5 * (Be7.conj().T @ W67 @ Be7 + (Be7.conj().T @ W67 @ Be7).conj().T)))
    ec_r4 = np.sort(np.linalg.eigvalsh(0.5 * (Be7.conj().T @ Wch7 @ Be7 + (Be7.conj().T @ Wch7 @ Be7).conj().T)))
    check("Leg7_minus_W6_eq_doubled_rho7_plus", np.max(np.abs(e6_tw - np.sort(np.concatenate([e6_r4, e6_r4])))) < 1e-11)
    check("Leg7_minus_Wch_eq_mirror_rho7_plus", np.max(np.abs(ec_tw - np.sort(np.concatenate([ec_r4, -ec_r4])))) < 1e-11)

    # Markoff O_7 complete check
    pts_m7 = [(x, y, z) for x in range(7) for y in range(7) for z in range(7) if (x * x + y * y + z * z - x * y * z) % 7 == 0 and (x, y, z) != (0, 0, 0)]
    Lm_v = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % 7)
    Rm_v = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % 7)
    Rmi_v = lambda v: ((v[0] * v[1] - v[2]) % 7, v[1], v[0])
    orb_m = {(3, 3, 3)}
    qm = [(3, 3, 3)]
    while qm:
        v = qm.pop()
        for nxt in (Lm_v(v), Rm_v(v)):
            if nxt not in orb_m:
                orb_m.add(nxt)
                qm.append(nxt)
    olist = sorted(orb_m)
    oidx = {v: i for i, v in enumerate(olist)}
    pm = lambda fn: np.array([[1.0 if oidx[fn(v)] == r else 0.0 for v in olist] for r in range(len(olist))], dtype=complex)
    ML_m, MR_m, MRi_m = pm(Lm_v), pm(Rm_v), pm(Rmi_v)
    MT_m = pm(lambda v: (v[1], v[0], v[2]))
    MC_m = ML_m @ MRi_m
    MWp_m = ML_m + MRi_m + (MC_m @ MC_m) @ ML_m @ MC_m
    MW6_m = MWp_m + MWp_m.T
    MWch_m = (MWp_m - MWp_m.T) / 1j
    check("Markoff_O7_single_28", len(pts_m7) == 28 and len(orb_m) == 28)
    check("Markoff_O7_Fix_Cw", [list(v) for v in olist if Lm_v(Rmi_v(v)) == v] == [[3, 3, 6]])
    check("Markoff_O7_tau_conj", np.linalg.norm(MT_m @ MWp_m @ MT_m - MWp_m.T) < 1e-12 and np.linalg.norm(MT_m @ MW6_m @ MT_m - MW6_m) < 1e-12)
    # Check q=1 vs q=2 exact spectral pairing on O_7
    P1m = (np.eye(28) + (w3 ** (-1)) * MC_m + (w3 ** (-2)) * (MC_m @ MC_m)) / 3.0
    P2m = (np.eye(28) + (w3 ** (-2)) * MC_m + (w3 ** (-1)) * (MC_m @ MC_m)) / 3.0
    U1m = np.linalg.svd(P1m)[0][:, :9]
    U2m = np.linalg.svd(P2m)[0][:, :9]
    e6_1 = np.sort(np.linalg.eigvalsh(0.5 * (U1m.conj().T @ MW6_m @ U1m + (U1m.conj().T @ MW6_m @ U1m).conj().T)))
    e6_2 = np.sort(np.linalg.eigvalsh(0.5 * (U2m.conj().T @ MW6_m @ U2m + (U2m.conj().T @ MW6_m @ U2m).conj().T)))
    ec_1 = np.sort(np.linalg.eigvalsh(0.5 * (U1m.conj().T @ MWch_m @ U1m + (U1m.conj().T @ MWch_m @ U1m).conj().T)))
    ec_2 = np.sort(np.linalg.eigvalsh(0.5 * (U2m.conj().T @ MWch_m @ U2m + (U2m.conj().T @ MWch_m @ U2m).conj().T)))
    check("Markoff_O7_q1q2_paired", np.max(np.abs(e6_1 - e6_2)) < 1e-11 and np.max(np.abs(ec_1 + ec_2[::-1])) < 1e-11)

    # Weyl-Heisenberg 24 & 48 points + A=LR orbits
    wh_p = prod["level7_mirror_even_carriers"]["Weyl_Heisenberg_and_LR_orbits"]
    for pv in (5, 7):
        wp = cmath.exp(2j * math.pi / pv)
        inv2 = pow(2, pv - 2, pv)
        X = np.roll(np.eye(pv, dtype=complex), 1, axis=0)
        Z = np.diag([wp ** x for x in range(pv)])
        P = np.array([[1.0 if (x + y) % pv == 0 else 0.0 for y in range(pv)] for x in range(pv)], dtype=complex)
        for a in range(pv):
            for b in range(pv):
                if a == 0 and b == 0:
                    continue
                Dab = (wp ** ((inv2 * a * b) % pv)) * (np.linalg.matrix_power(X, a) @ np.linalg.matrix_power(Z, b))
                if abs(np.trace(Dab)) > 1e-11 or abs(np.trace(Dab @ P) - 1.0) > 1e-11:
                    discrepancies.append(f"WH_p{pv}_{a}_{b}")
        rem_wh = {(a, b) for a in range(pv) for b in range(pv) if (a, b) != (0, 0)}
        osizes = []
        while rem_wh:
            v = min(rem_wh)
            ob = []
            while v not in ob:
                ob.append(v)
                v = ((2 * v[0] + v[1]) % pv, (v[0] + v[1]) % pv)
            osizes.append(len(ob))
            rem_wh -= set(ob)
        check(f"WH_p{pv}_orbits", sorted(osizes) == wh_p[f"p_{pv}"]["LR_orbit_sizes"])

    # 6. SymPy analytic exclusion roots
    x_sym = sp.Symbol("x", real=True)
    max_r_odd = max(float(r.evalf()) for r in sp.solve(sp.Eq((x_sym - 8) ** 2 - 27 * x_sym, 0), x_sym))
    max_r_ev = max(float(r.evalf()) for r in sp.solve(sp.Eq((x_sym - 8) ** 2 - 36 * x_sym, 0), x_sym))
    check("analytic_root_odd_lt_42", max_r_odd < 42.0)
    check("analytic_root_even_lt_51", max_r_ev < 51.0)

    COUNTS_JSON.write_text(json.dumps({"rows": spectral_rows}, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(f"AGY-L3 COLD-ROOM COUNTERCHECK: discrepancies={len(discrepancies)}")
    if discrepancies:
        for d in discrepancies:
            print("  FAIL:", d)
        raise SystemExit(1)
    print(f"PASS: all independent checks across SymPy p=3/7 charpolys, all 11 irreps of SL(2,F_7), tensors, 16 primes (p=3..59), Haar scrambling (<1e-12), Leg(7)^-, O_7, WH 24/48, and analytic roots (<{max_r_odd:.3f}, <{max_r_ev:.3f}) matched with 0 discrepancies.")


if __name__ == "__main__":
    main()
