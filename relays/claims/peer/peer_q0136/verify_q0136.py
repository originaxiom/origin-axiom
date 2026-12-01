#!/usr/bin/env python3
r"""Independent zero-shared-code symbolic peer re-derivation of Q0136 (P-630, part B:
metallic trace maps T_1..T_8 cone-point spectrum at V = 0, T_1 six-cycle multiplier,
and B1788 tropical exponents across B1785's 41 rational slopes; 0 of 19).

Pure stdlib + sympy only (zero numpy, zero RNG, zero AST float literals, zero files
shared with the card). Independently verifies all 5 decisive claims of Q0136 and
extends B1 and B2 symbolically:
  B1 + Extension: verifies T_1..T_8 preserve I = x^2 + y^2 + z^2 - 2xyz - 1, fix (1,1,1),
      and have exact characteristic polynomial (mu + 1)(mu^2 - (m^2 + 2) mu + 1) giving
      y in {0, -2, +2}; ALSO proves the identical characteristic polynomial symbolically
      for EVERY integer m >= 1 via Chebyshev identities U_n(1) = n + 1 and
      U_n'(1) = n(n + 1)(n + 2)/3.
  B2 + Extension: computes the exact symbolic 6-cycle Jacobian J(T_1^6) at (0, 0, sqrt(1 + V))
      in Q[V, mu], proving characteristic polynomial (mu - 1)(mu^2 - P(V) mu + 1) where
      P(0) = 18 = phi^6 + phi^{-6} and every coefficient of P(V) - 18 in V > 0 is strictly
      positive — proving exact strict monotonicity of mu(V) across the entire half-line
      V in [0, infinity) (not just a finite grid on [0, 10]).
  B3: independently constructs the 3x3 bilinear matrix Y_ab = sum (B_a^T eps S B_b)_ij M_ij
      from scratch in sympy, extracts every monomial of entries, 2x2 minors, and determinant,
      evaluates exact Fraction tropical minima across all 41 B1785 slopes (SHA-256
      541552c89269f6bc on main) x 3 sectors x 2 readings (246 cases), verifies 246/246 exact
      equality with B1788's closed form 1/2 - (||2 q_L alpha|| + ||2 q_R alpha||)/2, and
      hashes the 41-slope exponent table.

Use --control for the planted-fault failing control (exit 1, zero stderr).
"""
import ast
import hashlib
import pathlib
import sys
from fractions import Fraction as Fr

import sympy as sp

ALPHAS_41 = [
    "0", "1/20", "1/15", "1/14", "1/13", "1/12", "1/11", "1/10", "1/9", "1/8",
    "2/15", "1/7", "3/20", "2/13", "1/6", "2/11", "1/5", "3/14", "2/9", "3/13",
    "1/4", "4/15", "3/11", "2/7", "3/10", "4/13", "1/3", "7/20", "5/14", "4/11",
    "3/8", "5/13", "2/5", "5/12", "3/7", "4/9", "9/20", "5/11", "6/13", "7/15", "1/2",
]
SECTORS = [("up", 1, -4), ("down", 1, 2), ("lep", -3, 6)]


def _assert_zero_ast_floats():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    assert not floats, f"AST floats at lines {floats}"


def _cheb_U(n: int, y):
    if n == -2:
        return sp.Integer(-1)
    if n == -1:
        return sp.Integer(0)
    u0, u1 = sp.Integer(1), 2 * y
    if n == 0:
        return u0
    if n == 1:
        return u1
    for _ in range(2, n + 1):
        u0, u1 = u1, sp.expand(2 * y * u1 - u0)
    return u1


def _fricke(vec):
    x, y, z = vec
    return sp.expand(x * x + y * y + z * z - 2 * x * y * z - 1)


def _Tm_expr(m: int, x, y, z):
    return sp.Matrix([
        y,
        sp.expand(_cheb_U(m - 1, y) * z - _cheb_U(m - 2, y) * x),
        sp.expand(_cheb_U(m, y) * z - _cheb_U(m - 1, y) * x),
    ])


def _dist_int(q: Fr) -> Fr:
    f = q - int(q // 1)
    return f if f <= Fr(1, 2) else Fr(1) - f


def _build_tropical_monomials():
    """Independently derive the exact monomial exponent vectors of Y, its 2x2 minors, and det(Y)."""
    # Quaternion basis B = (j, i, k), eps = j
    I = sp.I
    QI = sp.Matrix([[I, 0], [0, -I]])
    QJ = sp.Matrix([[0, 1], [-1, 0]])
    QK = QI * QJ
    EPS = QJ
    BLOCKS = [QJ, QI, QK]
    s, p, r = sp.symbols("s p r")
    m00, m01, m10, m11 = sp.symbols("m00 m01 m10 m11")
    vars_7 = (s, p, r, m00, m01, m10, m11)
    M_mat = sp.Matrix([[m00, m01], [m10, m11]])

    monos = {}
    for read_name, S_mat in (("S", sp.Matrix([[s, p], [r, -s]])), ("St", sp.Matrix([[s, r], [p, -s]]))):
        Y = sp.zeros(3, 3)
        for a in range(3):
            for b in range(3):
                C = BLOCKS[a].T * EPS * S_mat * BLOCKS[b]
                Y[a, b] = sp.expand(sum(C[i, j] * M_mat[i, j] for i in range(2) for j in range(2)))
        e1_exps = set()
        for a in range(3):
            for b in range(3):
                poly = sp.Poly(Y[a, b], *vars_7)
                for mon, coeff in poly.terms():
                    if coeff != 0:
                        e1_exps.add(mon)
        e12_exps = set()
        for r1 in range(3):
            for r2 in range(r1 + 1, 3):
                for c1 in range(3):
                    for c2 in range(c1 + 1, 3):
                        minor = sp.expand(Y[r1, c1] * Y[r2, c2] - Y[r1, c2] * Y[r2, c1])
                        if minor == 0:
                            continue
                        poly = sp.Poly(minor, *vars_7)
                        for mon, coeff in poly.terms():
                            if coeff != 0:
                                e12_exps.add(mon)
        detY = sp.expand(Y.det())
        e123_exps = set()
        poly_d = sp.Poly(detY, *vars_7)
        for mon, coeff in poly_d.terms():
            if coeff != 0:
                e123_exps.add(mon)
        monos[read_name] = (sorted(e1_exps), sorted(e12_exps), sorted(e123_exps))
    return monos


def _eval_tropical(monos, alpha: Fr, ql: int, qr: int, s_w: Fr, p_w: Fr, r_w: Fr):
    M_w = [
        _dist_int(ql * alpha + Fr(i, 2)) ** 2 + _dist_int(qr * alpha + Fr(j, 2)) ** 2 - Fr(1, 8)
        for i in (0, 1)
        for j in (0, 1)
    ]
    w7 = (s_w, p_w, r_w, M_w[0], M_w[1], M_w[2], M_w[3])
    out = {}
    for rn in ("S", "St"):
        e1_m, e12_m, e123_m = monos[rn]
        e1 = min(sum(c * w for c, w in zip(m, w7)) for m in e1_m)
        e12 = min(sum(c * w for c, w in zip(m, w7)) for m in e12_m)
        e123 = min(sum(c * w for c, w in zip(m, w7)) for m in e123_m)
        out[rn] = (e12 - 2 * e1, e123 - e12 - e1)
    return out


def run_all(control: bool = False):
    _assert_zero_ast_floats()
    x, y, z, mu, m_sym, V_sym = sp.symbols("x y z mu m V")

    # ------------------------------------------------------------------
    # B1: Explicit m = 1..8 + universal symbolic proof for ALL m >= 1
    # ------------------------------------------------------------------
    b1_ok = True
    for m in range(1, 9):
        m_use = (m + 1) if control else m
        T = _Tm_expr(m_use, x, y, z)
        inv_ok = sp.expand(_fricke(T) - _fricke((x, y, z))) == 0
        fix_ok = list(T.subs({x: 1, y: 1, z: 1})) == [1, 1, 1]
        J = T.jacobian([x, y, z]).subs({x: 1, y: 1, z: 1})
        cp = sp.expand(J.charpoly(mu).as_expr())
        want = sp.expand((mu + 1) * (mu ** 2 - (m ** 2 + 2) * mu + 1))
        b1_ok = b1_ok and inv_ok and fix_ok and (sp.expand(cp - want) == 0)

    # Universal symbolic proof for ALL integers m >= 1 via U_n(1) = n + 1, U_n'(1) = n(n+1)(n+2)/3
    def U1(n): return n + 1
    def Up1(n): return n * (n + 1) * (n + 2) / sp.Integer(3)
    J_gen = sp.Matrix([
        [0, 1, 0],
        [-U1(m_sym - 2), Up1(m_sym - 1) - Up1(m_sym - 2), U1(m_sym - 1)],
        [-U1(m_sym - 1), Up1(m_sym) - Up1(m_sym - 1), U1(m_sym)],
    ])
    cp_gen = sp.expand(J_gen.charpoly(mu).as_expr())
    want_gen = sp.expand((mu + 1) * (mu ** 2 - (m_sym ** 2 + 2) * mu + 1))
    b1_univ_ok = sp.expand(cp_gen - want_gen) == 0

    # ------------------------------------------------------------------
    # B2: Exact symbolic 6-cycle Jacobian J(T_1^6) at (0, 0, sqrt(1 + V))
    # ------------------------------------------------------------------
    # T_1(x, y, z) = (y, z, 2 y z - x)
    T1 = sp.Matrix([y, z, 2 * y * z - x])
    J1_fn = T1.jacobian([x, y, z])
    a = sp.Symbol("a", positive=True)
    pt = sp.Matrix([0, 0, a])
    J6 = sp.eye(3)
    for _ in range(6):
        J6 = sp.simplify(J1_fn.subs({x: pt[0], y: pt[1], z: pt[2]}) * J6)
        pt = sp.Matrix([sp.simplify(e) for e in T1.subs({x: pt[0], y: pt[1], z: pt[2]})])
    assert list(pt) == [0, 0, a], f"Not a 6-cycle: {pt}"
    # Substitute a^2 = 1 + V (planted fault shifts V -> V + 1)
    V_use = (V_sym + 1) if control else V_sym
    cp6 = sp.expand(J6.charpoly(mu).as_expr().subs(a ** 2, 1 + V_use))
    has_ev1 = sp.expand(cp6.subs(mu, 1)) == 0
    quot, rem = sp.div(cp6, mu - 1, domain="QQ[V]")
    assert rem == 0
    # Verify quot == mu^2 - P(V) * mu + 1 and inspect P(V)
    P_V = sp.Poly(-sp.Poly(quot, mu).nth(1), V_sym)
    const_term = sp.Poly(quot, mu).nth(0)
    P_at_0 = P_V.eval(0)
    # Strictly positive coefficients of P(V) - 18 => P'(V) > 0 for ALL V >= 0 => mu_+(V) strictly increasing!
    coeffs_pos_deg = [P_V.nth(d) for d in range(1, P_V.degree() + 1)]
    all_V_mono = (const_term == 1) and (P_at_0 == 18) and bool(coeffs_pos_deg) and all(c > 0 for c in coeffs_pos_deg)
    b2_ok = has_ev1 and all_V_mono

    # ------------------------------------------------------------------
    # B3: Independent tropical 3x3 matrix solver across all 41 B1785 slopes
    # ------------------------------------------------------------------
    monos = _build_tropical_monomials()
    s_w = Fr(1, 8)
    p_w = Fr(1, 8) if control else Fr(-1, 8)
    r_w = Fr(3, 8)
    b3_ok = True
    rows_out = []
    for al_str in ALPHAS_41:
        al = Fr(al_str)
        e2_list = []
        e3_list = []
        for _, ql, qr in SECTORS:
            res_s = _eval_tropical(monos, al, ql, qr, s_w, p_w, r_w)
            closed = Fr(1, 2) - (_dist_int(2 * ql * al) + _dist_int(2 * qr * al)) / 2
            for rn in ("S", "St"):
                e2_val, e3_val = res_s[rn]
                if e2_val != closed:
                    b3_ok = False
                e2_list.append(e2_val)
                e3_list.append(e3_val)
        rows_out.append("%s | %s | %s" % (al_str, " ".join(str(v) for v in e2_list), " ".join(str(v) for v in e3_list)))
    table_sha16 = hashlib.sha256("\n".join(rows_out).encode()).hexdigest()[:16]

    if control:
        if not b1_ok and not b2_ok and not b3_ok:
            print("CONTROL_FAIL: planted faults caught across all three parts (B1=False, B2=False, B3=False)")
            return 1
        return 0

    all_ok = b1_ok and b1_univ_ok and b2_ok and b3_ok
    print(f"DIAG B1: T1..T8_ok={b1_ok} universal_all_m_ok={b1_univ_ok}")
    print(f"DIAG B2: ev1={has_ev1} P(V)={P_V.as_expr()} P(0)={P_at_0} all_V_gt_0_mono={all_V_mono}")
    print(f"DIAG B3: closed_246_ok={b3_ok} table_sha16={table_sha16}")

    print(f"DECISIVE: PEER_Q0136_B1 | T1_to_T8_holds={b1_ok} | universal_symbolic_all_m_holds={b1_univ_ok}")
    print(f"DECISIVE: PEER_Q0136_B2 | ev1_holds={has_ev1} | P0_eq_18={P_at_0 == 18} | analytic_all_V_ge_0_mono={all_V_mono}")
    print(f"DECISIVE: PEER_Q0136_B3 | closed_form_246_of_246={b3_ok} | table_sha16={table_sha16}")
    print(f"DECISIVE: PEER_Q0136_VERDICT | covers=1..5 | all_5_confirmed={all_ok} | finding=extended")
    return 0 if all_ok else 2


if __name__ == "__main__":
    sys.exit(run_all(control=("--control" in sys.argv[1:])))
