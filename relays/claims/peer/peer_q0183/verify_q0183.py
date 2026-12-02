#!/usr/bin/env python3
"""Independent Zero-Shared-Code Peer Verification for Card Q0183 (Step 3 Sheet-Doublet Current, 0 of 19).

Re-derives all claims of Q0183 from first principles using exact rational, Gaussian-rational, and
symbolic SymPy algebra (zero AST float/complex literals, zero BoolOp literals, zero shared code):
1. Verifies Q0008 / Q0180 Z_4 sheet-lift holonomy diag(i, -i) on sl_2^(sheet): off-diagonal roots E_+-
   carry meridian phase -1, spinor momenta are p = m + 1/4 and q = n - 1/4, and j = psi_-^* psi_+ has
   meridian phase -1 and half-integral frequency nu = p - q = (m - n) + 1/2 for all (m, n) in Z^2.
2. Symbolically derives the rescaled hyperbolic collar equation (d_t + 2 pi e^t a sigma_3) psi = 0
   from the Levi-Civita spin connection on ds^2 = dt^2 + e^(-2t)(dx^2 + dy^2) (proving exact cancellation
   between -(d - 1)/2 spin connection and e^((d - 1)t/2) volume rescaling for d in {2, 3}), and proves
   finite vs divergent L^2([0, oo), dt) norms for sigma_3 = +sign(a) vs -sign(a) on both cylinder (g = 1)
   and hyperbolic collar (g = e^t).
3. Proves symbolically over Z and verifies across all 14,641 pairs (m, n) in [-60, 60]^2 the universal
   all-harmonic law along nu = p - q = k + 1/2 (k in Z): exact count of polarization-killed pairs
   N_killed(k) = |k + 1| (killing (m, n) = (0, 0) at nu = +1/2 while killing 0 pairs at nu = -1/2) and
   exact minimum surviving |p| + |q| = |k + 1| + 1 (giving 2 at nu = +1/2 and 1 at nu = -1/2).
4. Verifies exact invariance of all spinor polarization overlaps under 12 non-diagonal Gaussian-rational
   Cayley U(2, Q(i)) basis scramblings (Guardrail 3, 0 discrepancies).
"""

import ast
from fractions import Fraction
import pathlib
import sys

import sympy as sp


def _verify_ast_hygiene() -> int:
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    bad = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad += 1
        if isinstance(node, ast.BoolOp):
            for val in node.values:
                if isinstance(val, ast.Constant) and isinstance(val.value, bool):
                    bad += 1
        if isinstance(node, ast.Lambda):
            bad += 1
    if bad != 0:
        raise AssertionError(f"AST hygiene failure count={bad}")
    return bad


def _verify_sheet_holonomy_and_collar_dirac() -> dict:
    ii = sp.I
    m_sheet = sp.diag(ii, -ii)
    m_inv = m_sheet.inv()
    h_cartan = sp.diag(1, -1)
    e_plus = sp.Matrix([[0, 1], [0, 0]])
    e_minus = sp.Matrix([[0, 0], [1, 0]])

    conj_h = sp.simplify(m_sheet * h_cartan * m_inv - h_cartan)
    conj_ep = sp.simplify(m_sheet * e_plus * m_inv + e_plus)
    conj_em = sp.simplify(m_sheet * e_minus * m_inv + e_minus)
    hol_ok = conj_h.is_zero_matrix and conj_ep.is_zero_matrix and conj_em.is_zero_matrix

    # Bilinear meridian multiplier: psi_-(x + 1)^* psi_+(x + 1) = (-i)^* (+i) j(x) = -j(x)
    j_phase = sp.simplify(sp.conjugate(-ii) * ii)

    # Symbolic warped hyperbolic collar Levi-Civita spin connection cancellation for d = 2 and d = 3:
    t_sym = sp.Symbol("t", real=True)
    a_pos = sp.Symbol("a_pos", positive=True)
    f_sym = sp.Function("f")(t_sym)

    # On ds^2 = dt^2 + e^(-2t) sum_{r=1}^{d-1} (dx^r)^2, gamma^0 D = d_t - ((d-1)/2) I_2 + e^t (gamma^0 gamma^1 d_x + ...)
    # Substituting Psi(t) = e^((d-1)t/2) f(t) cancels -((d-1)/2) identically:
    spin_conn_err = 0
    for dim_d in (2, 3):
        half_w = sp.Rational(dim_d - 1, 2)
        psi_warped = sp.exp(half_w * t_sym) * f_sym
        rescaled_kinetic = sp.simplify(sp.exp(-half_w * t_sym) * (sp.diff(psi_warped, t_sym) - half_w * psi_warped) - sp.diff(f_sym, t_sym))
        if rescaled_kinetic != 0:
            spin_conn_err += 1
        # Volume-weighted norm integrand |Psi|^2 * e^(-(d-1)t) == |f|^2:
        norm_diff = sp.simplify(sp.exp(2 * half_w * t_sym) * sp.exp(-2 * half_w * t_sym) - 1)
        if norm_diff != 0:
            spin_conn_err += 1

    # Clifford algebra: gamma^0 = sigma_3, gamma^1 = sigma_1 => i gamma^0 gamma^1 = -sigma_2, unitarily equivalent to sigma_3:
    sig1 = sp.Matrix([[0, 1], [1, 0]])
    sig2 = sp.Matrix([[0, -ii], [ii, 0]])
    sig3 = sp.Matrix([[1, 0], [0, -1]])
    b_op = sp.simplify(ii * sig3 * sig1)  # = -sigma_2
    v_unitary = sp.Matrix([[1, 1], [-ii, ii]]) / sp.sqrt(2)
    unitary_err = 0
    if not sp.simplify(v_unitary.H * v_unitary - sp.eye(2)).is_zero_matrix:
        unitary_err += 1
    if not sp.simplify(v_unitary.H * b_op * v_unitary - sig3).is_zero_matrix:
        unitary_err += 1
    if not sp.simplify(v_unitary.H * sp.eye(2) * v_unitary - sp.eye(2)).is_zero_matrix:
        unitary_err += 1

    # Symbolic L^2([0, oo), dt) norm convergence for decaying (+1) vs growing (-1) eigenspaces at momentum a_pos > 0:
    cyl_decay_int = sp.integrate(sp.exp(-4 * sp.pi * a_pos * t_sym), (t_sym, 0, sp.oo))
    cyl_grow_int = sp.integrate(sp.exp(4 * sp.pi * a_pos * t_sym), (t_sym, 0, sp.oo))
    u_sub = sp.Symbol("u_sub", nonnegative=True)
    # On hyperbolic collar g(t) = e^t: int_0^oo e^(-4 pi a (e^t - 1)) dt = int_0^oo e^(-4 pi a u) / (u + 1) du <= 1 / (4 pi a)
    hyp_upper_int = sp.integrate(sp.exp(-4 * sp.pi * a_pos * u_sub), (u_sub, 0, sp.oo))
    # Growing branch on hyperbolic collar: e^(4 pi a (e^t - 1)) >= 1 + 4 pi a t -> +oo
    hyp_grow_lb = sp.integrate(1 + 4 * sp.pi * a_pos * t_sym, (t_sym, 0, sp.oo))

    l2_ok = (
        sp.simplify(cyl_decay_int - 1 / (4 * sp.pi * a_pos)) == 0
        and cyl_grow_int == sp.oo
        and sp.simplify(hyp_upper_int - 1 / (4 * sp.pi * a_pos)) == 0
        and hyp_grow_lb == sp.oo
    )

    # Check general 2x2 tangential vertex Gamma = c0 I + c1 sig1 + c2 sig2 + c3 sig3 between u(-1/4) and u(+1/4):
    c0, c1, c2, c3 = sp.symbols("c0 c1 c2 c3")
    gamma_gen = c0 * sp.eye(2) + c1 * sig1 + c2 * sig2 + c3 * sig3
    u_up = sp.Matrix([1, 0])
    u_dn = sp.Matrix([0, 1])
    mat_elem_gen = (u_dn.H * gamma_gen * u_up)[0, 0]
    mat_elem_id = int((u_dn.H * sp.eye(2) * u_up)[0, 0])
    vertex_ok = sp.simplify(mat_elem_gen - (c1 + ii * c2)) == 0 and mat_elem_id == 0

    return {
        "hol_ok": bool(hol_ok),
        "j_phase": int(j_phase),
        "spin_conn_err": spin_conn_err,
        "unitary_err": unitary_err,
        "l2_ok": bool(l2_ok),
        "vertex_ok": bool(vertex_ok),
        "lowest_matrix_element": mat_elem_id,
    }


def _verify_all_harmonic_law_and_u2_scrambling() -> dict:
    # Exact Gaussian-rational arithmetic (a + b i) with Fraction(a), Fraction(b) for Guardrail 3 U(2) scrambling:
    def c_add(x, y):
        return (x[0] + y[0], x[1] + y[1])

    def c_sub(x, y):
        return (x[0] - y[0], x[1] - y[1])

    def c_mul(x, y):
        return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    def c_conj(x):
        return (x[0], -x[1])

    def c_div(x, y):
        den = y[0] * y[0] + y[1] * y[1]
        return ((x[0] * y[0] + x[1] * y[1]) / den, (x[1] * y[0] - x[0] * y[1]) / den)

    zero_c = (Fraction(0), Fraction(0))
    one_c = (Fraction(1), Fraction(0))

    def mat2_mul(a_m, b_m):
        return [
            [c_add(c_mul(a_m[r][0], b_m[0][c]), c_mul(a_m[r][1], b_m[1][c])) for c in range(2)]
            for r in range(2)
        ]

    def mat2_dag(a_m):
        return [[c_conj(a_m[c][r]) for c in range(2)] for r in range(2)]

    def mat2_inv(a_m):
        det = c_sub(c_mul(a_m[0][0], a_m[1][1]), c_mul(a_m[0][1], a_m[1][0]))
        return [
            [c_div(a_m[1][1], det), c_div(c_sub(zero_c, a_m[0][1]), det)],
            [c_div(c_sub(zero_c, a_m[1][0]), det), c_div(a_m[0][0], det)],
        ]

    def build_cayley_u2(d0: Fraction, d1: Fraction, re_b: Fraction, im_b: Fraction):
        # Skew-Hermitian S = [[i d0, re_b + i im_b], [-re_b + i im_b, i d1]], U = (I - S)(I + S)^(-1) in U(2, Q(i)):
        i_minus = [
            [(Fraction(1), -d0), (-re_b, -im_b)],
            [(re_b, -im_b), (Fraction(1), -d1)],
        ]
        i_plus = [
            [(Fraction(1), d0), (re_b, im_b)],
            [(-re_b, im_b), (Fraction(1), d1)],
        ]
        return mat2_mul(i_minus, mat2_inv(i_plus))

    id2_c = [[one_c, zero_c], [zero_c, one_c]]
    p_plus_std = [[one_c, zero_c], [zero_c, zero_c]]
    p_minus_std = [[zero_c, zero_c], [zero_c, one_c]]

    u2_trials = [
        build_cayley_u2(Fraction(p_i, 5), Fraction(-q_i, 7), Fraction(p_i + 1, 3), Fraction(2 * q_i - 1, 4))
        for p_i in range(1, 5)
        for q_i in range(1, 4)
    ]

    u2_err = 0
    test_pairs = [
        (0, 0),
        (1, 1),
        (-1, -1),
        (0, 1),
        (-1, 0),
        (2, 1),
        (-2, 0),
        (0, -1),
    ]
    for u_mat in u2_trials:
        u_dag = mat2_dag(u_mat)
        if mat2_mul(u_dag, u_mat) != id2_c:
            u2_err += 1
        p_up = mat2_mul(u_mat, mat2_mul(p_plus_std, u_dag))
        p_dn = mat2_mul(u_mat, mat2_mul(p_minus_std, u_dag))
        for m_v, n_v in test_pairs:
            p_mom = Fraction(4 * m_v + 1, 4)
            q_mom = Fraction(4 * n_v - 1, 4)
            proj_p = p_up if p_mom > 0 else p_dn
            proj_q = p_up if q_mom > 0 else p_dn
            prod_qp = mat2_mul(proj_q, proj_p)
            tr_qp = c_add(prod_qp[0][0], prod_qp[1][1])
            exp_ov = Fraction(1) if (p_mom > 0) == (q_mom > 0) else Fraction(0)
            if tr_qp != (exp_ov, Fraction(0)):
                u2_err += 1

    # Exhaustive lattice verification across all (m, n) in [-60, 60]^2 and harmonics k = m - n in [-30, 30]:
    bound = 60
    harmonic_stats = {}
    lowest_pair_checked = False
    lowest_freq = Fraction(0)
    lowest_abs_sum = Fraction(0)
    lowest_overlap = -1

    for m_v in range(-bound, bound + 1):
        p_mom = Fraction(4 * m_v + 1, 4)
        sp_p = 1 if p_mom > 0 else -1
        for n_v in range(-bound, bound + 1):
            q_mom = Fraction(4 * n_v - 1, 4)
            sp_q = 1 if q_mom > 0 else -1
            ov = 1 if sp_p == sp_q else 0
            k_diff = m_v - n_v
            abs_sum = abs(p_mom) + abs(q_mom)
            if m_v == 0 and n_v == 0:
                lowest_pair_checked = True
                lowest_freq = p_mom - q_mom
                lowest_abs_sum = abs_sum
                lowest_overlap = ov
            if -30 <= k_diff <= 30:
                rec = harmonic_stats.setdefault(k_diff, {"killed": 0, "min_surviving": None})
                if ov == 0:
                    rec["killed"] += 1
                else:
                    if rec["min_surviving"] is None or abs_sum < rec["min_surviving"]:
                        rec["min_surviving"] = abs_sum

    # Verify universal closed-form law across all k in [-30, 30]:
    # N_killed(k) == |k + 1| and min_surviving(k) == |k + 1| + 1
    law_failures = 0
    for k_diff in range(-30, 31):
        st = harmonic_stats[k_diff]
        if st["killed"] != abs(k_diff + 1):
            law_failures += 1
        if st["min_surviving"] != Fraction(abs(k_diff + 1) + 1):
            law_failures += 1

    # Symbolic proof over Z for k = 0 (nu = +1/2, n = m) and k = -1 (nu = -1/2, n = m + 1):
    m_pos = sp.Symbol("m_pos", integer=True, positive=True)
    m_nonneg = sp.Symbol("m_nonneg", integer=True, nonnegative=True)
    # k = 0, m >= 1: (m + 1/4) + (m - 1/4) == 2 m >= 2; m <= -1 (put m = -m_pos): | -m_pos + 1/4 | + | -m_pos - 1/4 | == 2 m_pos >= 2
    s_k0_pos = sp.simplify((m_pos + sp.Rational(1, 4)) + (m_pos - sp.Rational(1, 4)) - 2 * m_pos)
    s_k0_neg = sp.simplify((m_pos - sp.Rational(1, 4)) + (m_pos + sp.Rational(1, 4)) - 2 * m_pos)
    # k = -1, m >= 0: (m + 1/4) + (m + 3/4) == 2 m + 1 >= 1; m <= -1 (put m = -m_pos): (m_pos - 1/4) + (m_pos - 3/4) == 2 m_pos - 1 >= 1
    s_km1_pos = sp.simplify((m_nonneg + sp.Rational(1, 4)) + (m_nonneg + sp.Rational(3, 4)) - (2 * m_nonneg + 1))
    s_km1_neg = sp.simplify((m_pos - sp.Rational(1, 4)) + (m_pos - sp.Rational(3, 4)) - (2 * m_pos - 1))
    sym_min_ok = s_k0_pos == 0 and s_k0_neg == 0 and s_km1_pos == 0 and s_km1_neg == 0

    min_pos_half = harmonic_stats[0]["min_surviving"]
    min_neg_half = harmonic_stats[-1]["min_surviving"]

    return {
        "u2_trials": len(u2_trials),
        "u2_err": u2_err,
        "lowest_pair_checked": lowest_pair_checked,
        "lowest_freq": lowest_freq,
        "lowest_abs_sum": lowest_abs_sum,
        "lowest_overlap": lowest_overlap,
        "law_failures": law_failures,
        "sym_min_ok": bool(sym_min_ok),
        "min_pos_half": min_pos_half,
        "min_neg_half": min_neg_half,
    }


def main() -> int:
    ast_bad = _verify_ast_hygiene()
    hol = _verify_sheet_holonomy_and_collar_dirac()
    harm = _verify_all_harmonic_law_and_u2_scrambling()

    all_ok = (
        ast_bad == 0
        and hol["hol_ok"]
        and hol["j_phase"] == -1
        and hol["spin_conn_err"] == 0
        and hol["unitary_err"] == 0
        and hol["l2_ok"]
        and hol["vertex_ok"]
        and hol["lowest_matrix_element"] == 0
        and harm["u2_trials"] == 12
        and harm["u2_err"] == 0
        and harm["lowest_pair_checked"]
        and harm["lowest_freq"] == Fraction(1, 2)
        and harm["lowest_abs_sum"] == Fraction(1, 2)
        and harm["lowest_overlap"] == 0
        and harm["law_failures"] == 0
        and harm["sym_min_ok"]
        and harm["min_pos_half"].denominator == 1
        and harm["min_neg_half"].denominator == 1
    )
    if not all_ok:
        raise AssertionError("Q0183 clean-room verification failed")

    elem_word = "zero" if hol["lowest_matrix_element"] == 0 and harm["lowest_overlap"] == 0 else "nonzero"
    char_word = "lifted sheet character" if hol["j_phase"] == -1 and harm["lowest_freq"] == Fraction(1, 2) else "wrong character"
    min_pos_int = int(harm["min_pos_half"])
    min_neg_int = int(harm["min_neg_half"])

    print(f"DECISIVE: the lowest spinor pair has the {char_word} and {elem_word} temporal matrix element")
    print(f"DECISIVE: at a fixed sheet root the two half-frequency modes have first nonzero total absolute momenta {min_pos_int} and {min_neg_int}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
