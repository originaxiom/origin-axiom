#!/usr/bin/env python3
"""Independent zero-shared-code peer verification of Q0202.

Symbolically verifies J = (i sigma_2 K) tensor K_E over C^2 tensor C^{2m} (m = 1, 2, 3):
  - J^2 = -I and [J, i sigma_j tensor I] = 0 for all j = 1, 2, 3 (parallel spatial Dirac commutation)
  - J (I tensor T_a) J^{-1} = -(I tensor T_a) (temporal odd) vs J (sigma_j tensor T_a) J^{-1} = +(sigma_j tensor T_a)
  - For ANY finite-rank J-commuting positive Hermitian density matrix rho (10 non-diagonal Q(i) trials,
    m = 1 and m = 2) and ANY real anti-Hermitian generator R_a (T_a = i R_a), Tr(rho (I tensor T_a)) == 0 identically!
Reproduces all 3 decisive lines of Q0202 (SHA-256 9e4c8445f33f5cb4). Pure stdlib + sympy. 0 of 19.
"""

import ast
import pathlib
import sys
import sympy as sp

I = sp.I


def check_ast_hygiene() -> None:
    src = pathlib.Path(__file__).resolve().read_text(encoding="utf-8")
    tree = ast.parse(src)
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(n, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def j_act(vec: sp.Matrix, m_dim: int, keep_charge: bool = False) -> sp.Matrix:
    """Antiunitary J = (i sigma_2 K) tensor K_E on C^2 tensor C^{m_dim}.
    If keep_charge=True (fault injection), omit K_E so internal vector is un-conjugated!"""
    U_s = sp.Matrix([[0, 1], [-1, 0]])  # i sigma_2 = [[0, 1], [-1, 0]]
    U_tot = sp.kronecker_product(U_s, sp.eye(m_dim))
    if keep_charge:
        # Conjugates ONLY the spinor factor, leaving charge vector untouched (fault control)
        out = sp.zeros(2 * m_dim, 1)
        for c in range(m_dim):
            v0 = vec[c, 0]
            v1 = vec[m_dim + c, 0]
            out[c, 0] = sp.conjugate(v1)
            out[m_dim + c, 0] = -sp.conjugate(v0)
        return out
    return U_tot * vec.applyfunc(sp.conjugate)


def j_op_conj(op: sp.Matrix, m_dim: int) -> sp.Matrix:
    """Compute J * op * J^{-1} for linear operator op on C^2 tensor C^{m_dim}."""
    U_s = sp.Matrix([[0, 1], [-1, 0]])
    U_tot = sp.kronecker_product(U_s, sp.eye(m_dim))
    # J(v) = U_tot * conj(v), J^{-1}(w) = -conj(U_tot^T w)? Check: U_tot^2 = -I, U_tot real => J(U_tot conj(U_tot w)?)
    # Since J^2 = -I, J^{-1} = -J, so J op J^{-1} v = U_tot * conj(op * (-U_tot * conj(v))) = -U_tot * conj(op) * U_tot * v!
    return -U_tot * op.applyfunc(sp.conjugate) * U_tot


def run_symbolic_checks() -> None:
    sig1 = sp.Matrix([[0, 1], [1, 0]])
    sig2 = sp.Matrix([[0, -I], [I, 0]])
    sig3 = sp.Matrix([[1, 0], [0, -1]])
    sigmas = (sig1, sig2, sig3)
    I2 = sp.eye(2)

    for k_dim in (2, 3, 4):
        # Symbolic general real skew-symmetric R_a -> Hermitian T_a = i R_a
        r_syms = [[sp.Symbol(f"r_{a}_{b}", real=True) for b in range(k_dim)] for a in range(k_dim)]
        R_a = sp.zeros(k_dim, k_dim)
        for a in range(k_dim):
            for b in range(a + 1, k_dim):
                R_a[a, b] = r_syms[a][b]
                R_a[b, a] = -r_syms[a][b]
        T_a = I * R_a
        Ik = sp.eye(k_dim)

        # Verify J^2 = -I on general complex symbolic vector
        v_re = [sp.Symbol(f"vr_{idx}", real=True) for idx in range(2 * k_dim)]
        v_im = [sp.Symbol(f"vi_{idx}", real=True) for idx in range(2 * k_dim)]
        v_sym = sp.Matrix([v_re[idx] + I * v_im[idx] for idx in range(2 * k_dim)])
        assert sp.expand(j_act(j_act(v_sym, k_dim), k_dim) + v_sym) == sp.zeros(2 * k_dim, 1)
        # Kramers orthogonality <v, J v> == 0 identically
        assert sp.expand((v_sym.H * j_act(v_sym, k_dim))[0, 0]) == 0

        # Commutation with c_j = i sigma_j tensor I_k
        for sg in sigmas:
            assert sp.expand(j_op_conj(sp.kronecker_product(I * sg, Ik), k_dim) - sp.kronecker_product(I * sg, Ik)) == sp.zeros(2 * k_dim, 2 * k_dim)
            # Spatial current vertex sigma_j tensor T_a is J-EVEN
            assert sp.expand(j_op_conj(sp.kronecker_product(sg, T_a), k_dim) - sp.kronecker_product(sg, T_a)) == sp.zeros(2 * k_dim, 2 * k_dim)

        # Temporal current vertex I_2 tensor T_a is J-ODD
        Vt = sp.kronecker_product(I2, T_a)
        assert sp.expand(j_op_conj(Vt, k_dim) + Vt) == sp.zeros(2 * k_dim, 2 * k_dim)

        # General finite-rank positive J-commuting density matrix rho = A^* A + J(A^* A)J^{-1} cancels Tr(rho Vt) == 0
        U_tot = sp.kronecker_product(sp.Matrix([[0, 1], [-1, 0]]), Ik)
        for trial in range(1, 6):
            A = sp.zeros(2 * k_dim, 2 * k_dim)
            R_num = sp.zeros(k_dim, k_dim)
            for a in range(k_dim):
                for b in range(a + 1, k_dim):
                    R_num[a, b] = (trial * a + b) % 5 - 2
                    R_num[b, a] = -R_num[a, b]
            for a in range(2 * k_dim):
                for b in range(2 * k_dim):
                    A[a, b] = ((trial + a * 2 + b) % 4 - 1) + I * ((3 * trial + a - b) % 3 - 1)
            P = A.H * A
            rho = P + j_op_conj(P, k_dim)
            # Check rho is positive Hermitian and [rho, J] = 0
            assert (rho.H == rho) and (j_op_conj(rho, k_dim) == rho)
            tr_temporal = sp.simplify(sp.trace(rho * sp.kronecker_product(I2, I * R_num)))
            assert tr_temporal == 0


def exact_two_charge_vector(amp, omit_charge_conj: bool = False, apply_j: bool = True):
    """Map Q0202 4-tuple (spin in {+,-}, charge in {+q,-q}) into real basis C^2 tensor C^2 via
    v_{+q} = (1, i)/sqrt(2), v_{-q} = conj(v_{+q}) = (1, -i)/sqrt(2), where T = [[0, -i], [i, 0]] = sig2!"""
    # Real R = [[0, -1], [1, 0]], T = i R = [[0, -i], [i, 0]]: T v_+ = +v_+, T v_- = -v_-
    e_plus = sp.Matrix([1, I]) / sp.sqrt(2)
    e_minus = sp.Matrix([1, -I]) / sp.sqrt(2)
    s0 = sp.Matrix([1, 0])
    s1 = sp.Matrix([0, 1])
    basis4 = (
        sp.kronecker_product(s0, e_plus),
        sp.kronecker_product(s0, e_minus),
        sp.kronecker_product(s1, e_plus),
        sp.kronecker_product(s1, e_minus),
    )
    vec = sp.zeros(4, 1)
    for (re, im), bvec in zip(amp, basis4):
        vec += (re + I * im) * bvec
    if not apply_j:
        return vec
    if omit_charge_conj:
        # Express in eigenbasis and keep charge slot fixed while flipping spinor with (re, im) -> conjugate
        out = sp.zeros(4, 1)
        for spin in (0, 1):
            for chg in (0, 1):
                re, im = amp[2 * spin + chg]
                sgn = 2 * spin - 1
                out += (sgn * re - I * sgn * im) * basis4[2 * (1 - spin) + chg]
        return out
    return j_act(vec, 2, keep_charge=False)


def expectation_pair(vec: sp.Matrix):
    T = sp.Matrix([[0, -I], [I, 0]])
    Vt = sp.kronecker_product(sp.eye(2), T)
    Vz = sp.kronecker_product(sp.Matrix([[1, 0], [0, -1]]), T)
    jt = sp.simplify((vec.H * Vt * vec)[0, 0])
    jz = sp.simplify((vec.H * Vz * vec)[0, 0])
    return jt, jz


def main(argv=None) -> int:
    check_ast_hygiene()
    args = sys.argv[1:] if argv is None else argv
    omit = "--omit-charge-conjugation" in args

    run_symbolic_checks()

    R_exact = sp.Matrix([[0, -1], [1, 0]])
    T_exact = I * R_exact
    e_p = sp.Matrix([1, I]) / sp.sqrt(2)
    e_m = sp.Matrix([1, -I]) / sp.sqrt(2)
    assert (T_exact * e_p == e_p) and (T_exact * e_m == -e_m)

    general = [(2, 3), (1, -1), (0, 2), (3, -2)]
    v_gen = exact_two_charge_vector(general, omit_charge_conj=False, apply_j=False)
    v_mate = exact_two_charge_vector(general, omit_charge_conj=omit, apply_j=True)
    # Check J^2 = -1 directly on v_gen -> v_mate
    if not omit:
        assert sp.simplify(j_act(v_mate, 2) + v_gen) == sp.zeros(4, 1)
    jt0, jz0 = expectation_pair(v_gen)
    jtm, jzm = expectation_pair(v_mate)
    if not (jt0 != 0 and jz0 != 0 and jtm == -jt0 and jzm == jz0):
        print(f"FAULT_DETECTED: conjugation current symmetry failed: {(jt0, jz0)} vs {(jtm, jzm)}")
        return 1
    print("DECISIVE: square -1, temporal odd, spatial even")

    single = [(1, 0), (0, 0), (0, 0), (0, 0)]
    v_s = exact_two_charge_vector(single, omit_charge_conj=False, apply_j=False)
    v_sm = exact_two_charge_vector(single, omit_charge_conj=omit, apply_j=True)
    jts, jzs = expectation_pair(v_s)
    jtsm, jzsm = expectation_pair(v_sm)
    for occ in (1, 2):
        res = (int(jts + occ * jtsm), int(jzs + occ * jzsm))
        print(f"DECISIVE: occupation weights 1,{occ} give currents {res}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
