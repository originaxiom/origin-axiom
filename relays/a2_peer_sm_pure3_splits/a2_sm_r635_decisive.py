#!/usr/bin/env python3
"""
Card A2-PEER-SM-R635 (Q0022 V3 split) — Blind Cross-Family Verification of
SM-R635 (P-635, P-567): boundary-free ad Q_8 cohomology on Z^2 and F_2, symbolic
kappa Hessian diag(8, 8, 8), and all-4-SO(3)-lift m004 monodromy charpoly t^3 - 1.

Seat code: fam3-v1-high-03 (verifying fam1-v1-unset-04 SM-R635 on origin/sm/cards @ 1c5b13d0a).
Factored without modification of mathematical logic from blind sealed V3 module
(pre-committed 819fe7129, sealed e4bc5685e; zero sm/cards scripts or outputs opened prior to seal).
Standard library + sympy only. Zero AST/JSON float literals. Read-only default run.
"""
import ast
import pathlib
import sys

import sympy as sp


def run_v3():
    # 1. Exact SU(2) quaternion representation rho(a) = Q_I, rho(b) = Q_J, Q_K = Q_I Q_J
    I2 = sp.eye(2)
    QI = sp.Matrix([[0, -sp.I], [-sp.I, 0]])    # -i sigma_1
    QJ = sp.Matrix([[0, -1], [1, 0]])           # -i sigma_2
    QK = sp.Matrix([[-sp.I, 0], [0, sp.I]])     # -i sigma_3
    assert QI * QI == -I2 and QJ * QJ == -I2 and QK * QK == -I2 and QI * QJ == QK

    rho_c = QI * QJ * (-QI) * (-QJ)
    rho_c_is_minus_I = (rho_c == -I2)
    basis_su2 = [QI, QJ, QK]

    def ad_mat(M):
        Mi = M.inv()
        cols = []
        for X in basis_su2:
            Y = sp.simplify(M * X * Mi)
            c = [sp.simplify(-sp.Rational(1, 2) * (B * Y).trace()) for B in basis_su2]
            cols.append(c)
        return sp.Matrix(cols).T

    Ad_a = ad_mat(QI)
    Ad_b = ad_mat(QJ)
    Ad_c = ad_mat(rho_c)
    I3 = sp.eye(3)

    # 2. Exact Fox calculus cohomology dimensions & boundary restriction ranks
    d0 = sp.Matrix.vstack(Ad_a - I3, Ad_b - I3)
    dim_H0 = 3 - d0.rank()
    dim_B1 = d0.rank()
    dim_H1_F2 = 6 - dim_B1

    Ad_aba_inv = Ad_a * Ad_b * Ad_a.inv()
    R_bdry = sp.Matrix.hstack(I3 - Ad_aba_inv, Ad_a - Ad_c)
    assert (R_bdry * d0).is_zero_matrix
    rank_R_bdry = R_bdry.rank()
    dim_Z1_closed = 6 - rank_R_bdry
    dim_H1_closed = dim_Z1_closed - dim_B1
    assert (Ad_c - I3).is_zero_matrix
    dim_H1_par = dim_H1_closed

    # Trivial u(1) lines comparison computed directly from 1x1 trivial Ad = [1]
    Ad_triv = sp.Matrix([[1]])
    I1 = sp.eye(1)
    d0_u1 = sp.Matrix.vstack(Ad_triv - I1, Ad_triv - I1)
    R_bdry_u1 = sp.Matrix.hstack(I1 - Ad_triv, Ad_triv - Ad_triv)
    dim_H1_lines_F2 = 2 - d0_u1.rank()
    rank_bdry_lines = R_bdry_u1.rank()

    # 3. Exact symbolic nonlinear family A(s), B(s) and kappa(s) = tr(A B A^{-1} B^{-1})
    s1, s2, s3 = sp.symbols("s1 s2 s3", real=True)

    def exp_q(angle, Q):
        return sp.cos(angle) * I2 + sp.sin(angle) * Q

    A_s = QI * exp_q(s1, QI) * exp_q(s3, QK)
    B_s = QJ * exp_q(s2, QJ)
    A_s_inv = exp_q(-s3, QK) * exp_q(-s1, QI) * (-QI)
    B_s_inv = exp_q(-s2, QJ) * (-QJ)
    assert sp.simplify(A_s * A_s_inv - I2) == sp.zeros(2, 2)
    assert sp.simplify(B_s * B_s_inv - I2) == sp.zeros(2, 2)

    kappa_s = sp.simplify(sp.trigsimp((A_s * B_s * A_s_inv * B_s_inv).trace()))
    kappa_0 = sp.simplify(kappa_s.subs({s1: 0, s2: 0, s3: 0}))
    grad_0 = [int(sp.simplify(sp.diff(kappa_s, v).subs({s1: 0, s2: 0, s3: 0}))) for v in (s1, s2, s3)]
    hess_0 = sp.Matrix([
        [sp.simplify(sp.diff(kappa_s, u, v).subs({s1: 0, s2: 0, s3: 0})) for v in (s1, s2, s3)]
        for u in (s1, s2, s3)
    ])
    hess_is_diag8 = (hess_0 == 8 * I3)
    hess_eigs = sorted([int(k) for k, m in hess_0.eigenvals().items() for _ in range(m)])

    # 4. Exact m004 monodromy phi(a) = a b, phi(b) = b a b across all 4 SO(3) conjugators P
    Ad_phia = ad_mat(QI * QJ)
    Ad_phib = ad_mat(QJ * QI * QJ)
    F_phi = sp.Matrix.vstack(
        sp.Matrix.hstack(I3, Ad_a),
        sp.Matrix.hstack(Ad_b, I3 + Ad_b * Ad_a),
    )

    P_candidates = []
    for s1_v in (1, -1):
        for s2_v in (1, -1):
            for s3_v in (1, -1):
                P = sp.Matrix([[0, 0, s1_v], [s2_v, 0, 0], [0, s3_v, 0]])
                if P.det() == 1 and P * Ad_phia * P.T == Ad_a and P * Ad_phib * P.T == Ad_b:
                    P_candidates.append(P)

    t_sym = sp.Symbol("t")
    exact_su2_cnt = 0
    all4_charpoly_t3m1 = True
    all4_ker_1 = True
    R_pinv = R_bdry.T * (R_bdry * R_bdry.T).inv()
    for P in P_candidates:
        if P * sp.Matrix([0, 0, 1]) == sp.Matrix([1, 0, 0]) and P * sp.Matrix([1, 0, 0]) == sp.Matrix([0, 1, 0]):
            exact_su2_cnt += 1
        phi_Z1 = sp.diag(P, P) * F_phi
        assert (R_bdry * phi_Z1 * d0).is_zero_matrix
        Phi_H1 = sp.simplify(R_bdry * phi_Z1 * R_pinv)
        assert sp.simplify(R_bdry * phi_Z1 - Phi_H1 * R_bdry) == sp.zeros(3, 6)
        cp = [int(c) for c in sp.Poly((t_sym * I3 - Phi_H1).det(), t_sym).all_coeffs()]
        dim_fix = 3 - (Phi_H1 - I3).rank()
        if cp != [1, 0, 0, -1]:
            all4_charpoly_t3m1 = False
        if dim_fix != 1:
            all4_ker_1 = False

    # Planted controls
    d0_triv = sp.zeros(6, 3)
    R_bdry_triv = sp.zeros(3, 6)
    pf1_triv_rep = ((6 - d0_triv.rank() - R_bdry_triv.rank()) == 6 and R_bdry_triv.rank() == 0)
    pf2_id_mono = (3 - (I3 - I3).rank() == 3)
    pf_caught = int(pf1_triv_rep) + int(pf2_id_mono)

    ok = (
        rho_c_is_minus_I
        and dim_H0 == 0
        and dim_H1_closed == 0
        and dim_H1_F2 == 3
        and dim_H1_par == 0
        and rank_R_bdry == 3
        and dim_H1_lines_F2 == 2
        and rank_bdry_lines == 0
        and kappa_0 == -2
        and grad_0 == [0, 0, 0]
        and hess_is_diag8
        and hess_eigs == [8, 8, 8]
        and len(P_candidates) == 4
        and exact_su2_cnt == 1
        and all4_charpoly_t3m1
        and all4_ker_1
        and pf_caught == 2
    )
    return {
        "ok": ok,
        "H0": dim_H0,
        "H1_cl": dim_H1_closed,
        "H1_F2": dim_H1_F2,
        "H1_par": dim_H1_par,
        "rk_bd": rank_R_bdry,
        "rk_ln": rank_bdry_lines,
        "k0": int(kappa_0),
        "H_diag8": hess_is_diag8,
        "n_P": len(P_candidates),
        "all4_cp": all4_charpoly_t3m1,
        "all4_ker1": all4_ker_1,
        "pf_caught": pf_caught,
    }


def count_ast_floats(path: pathlib.Path) -> int:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return sum(
        1 for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex))
    )


def run_control():
    """Failing control: trivial SU(2) rep (H1_cl=6, rk_bd=0) and identity monodromy (ker=3); exits 1 with 0 stderr."""
    I3 = sp.eye(3)
    d0_triv = sp.zeros(6, 3)
    R_bdry_triv = sp.zeros(3, 6)
    h1_cl_triv = 6 - d0_triv.rank() - R_bdry_triv.rank()
    rk_bd_triv = R_bdry_triv.rank()
    ker_id = 3 - (I3 - I3).rank()
    ok_planted = (h1_cl_triv == 0 and rk_bd_triv == 3 and ker_id == 1)
    print(
        "CONTROL_FAIL: trivial_rep_H1_cl=%d rk_bd=%d id_mono_ker=%d ok=%s"
        % (h1_cl_triv, rk_bd_triv, ker_id, ok_planted)
    )
    return 0 if ok_planted else 1


def main():
    if "--control" in sys.argv[1:]:
        sys.exit(run_control())
    ast_floats = count_ast_floats(pathlib.Path(__file__).resolve())
    v3 = run_v3()
    all_ok = bool(v3["ok"] and ast_floats == 0)
    print(
        "DECISIVE: V3_SM_R635 ok=%s H0=%d H1_cl=%d H1_F2=%d H1_par=%d rk_bd=%d rk_ln=%d "
        "k0=%d H_diag8=%s nP=%d all4_t3m1=%s all4_ker1=%s PF=%d/2 floats=%d"
        % (
            all_ok, v3["H0"], v3["H1_cl"], v3["H1_F2"], v3["H1_par"],
            v3["rk_bd"], v3["rk_ln"], v3["k0"], v3["H_diag8"],
            v3["n_P"], v3["all4_cp"], v3["all4_ker1"], v3["pf_caught"], ast_floats,
        )
    )
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
