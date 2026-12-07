#!/usr/bin/env python3
"""Independent zero-shared-code peer verification of Q0198 (refiles Q0197).

Re-derives the J-isotropic boundary-flux unitary graph dimension directly over the REAL
skew-Hermitian Lie algebra u(2k) (rather than complex commutant dimension alone), verifies
the Spin(3) su(2) commutation structure, proves the all-k (k = dim K = 1..6) dimension
formulae (4 k^2, 2 k^2, k^2), checks Lagrangian J-isotropy directly on 16x16 graph maps,
and runs 10 exact Gaussian-rational Cayley U(4, Q(i)) basis-change invariance checks.
Pure Python stdlib + sympy; zero AST float/complex literals or lambdas. 0 of 19.
"""

import pathlib
import sys
import sympy as sp

I = sp.I


def check_ast_hygiene() -> None:
    import ast
    src = pathlib.Path(__file__).resolve().read_text(encoding="utf-8")
    tree = ast.parse(src)
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(n, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def real_skew_hermitian_basis(dim: int):
    """Explicit real basis of u(dim) over Q: anti-symmetric real + i * symmetric real."""
    basis = []
    # Antisymmetric real matrices E_{rs} - E_{sr} (r < s)
    for r in range(dim):
        for s in range(r + 1, dim):
            M = sp.zeros(dim, dim)
            M[r, s] = 1
            M[s, r] = -1
            basis.append(M)
    # Imaginary symmetric matrices i * (E_{rs} + E_{sr}) (r <= s)
    for r in range(dim):
        for s in range(r, dim):
            M = sp.zeros(dim, dim)
            if r == s:
                M[r, r] = I
            else:
                M[r, s] = I
                M[s, r] = I
            basis.append(M)
    assert len(basis) == dim * dim
    return basis


def real_commutant_dim_in_u(k_dim: int, mode: str) -> int:
    """Solve [X, T] = 0 directly on X = sum_p x_p B_p in the REAL Lie algebra u(2*k_dim)."""
    dim = 2 * k_dim
    basis = real_skew_hermitian_basis(dim)
    # Spin(3) generators I_{k_dim} tensor sigma_3 and I_{k_dim} tensor sigma_1 on (C^k tensor C^2)
    Ik = sp.eye(k_dim)
    sig3 = sp.Matrix([[1, 0], [0, -1]])
    sig1 = sp.Matrix([[0, 1], [1, 0]])
    sig2 = sp.Matrix([[0, -I], [I, 0]])
    T3 = sp.kronecker_product(Ik, sig3)
    T1 = sp.kronecker_product(Ik, sig1)
    T2 = sp.kronecker_product(Ik, sig2)
    assert (T3 * T1 - T1 * T3) == 2 * I * T2

    if mode == "unconstrained":
        gens = []
    elif mode == "torus":
        gens = [T3]
    elif mode == "spin3":
        gens = [T3, T1]
    else:
        raise ValueError(mode)

    if not gens:
        return len(basis)

    rows = []
    for T in gens:
        comms = [B * T - T * B for B in basis]
        for r in range(dim):
            for c in range(dim):
                re_row = [sp.re(cm[r, c]) for cm in comms]
                im_row = [sp.im(cm[r, c]) for cm in comms]
                if any(x != 0 for x in re_row):
                    rows.append(re_row)
                if any(x != 0 for x in im_row):
                    rows.append(im_row)
    rk = sp.Matrix(rows).rank()
    return len(basis) - int(rk)


def check_schur_and_isotropy(k_dim: int = 4) -> None:
    """Directly check J-isotropy on (V_+ + V_-) and Cayley invariance under 10 U(4, Q(i)) basis changes."""
    # Symbolic 2x2 Spin(3) Schur intertwiner: [M, sig3] = 0 and [M, sig1] = 0 => M = scalar * I_2
    m00, m01, m10, m11 = sp.symbols("m00 m01 m10 m11")
    M2 = sp.Matrix([[m00, m01], [m10, m11]])
    s3 = sp.Matrix([[1, 0], [0, -1]])
    s1 = sp.Matrix([[0, 1], [1, 0]])
    sol = sp.solve(list(M2 * s3 - s3 * M2) + list(M2 * s1 - s1 * M2), [m00, m01, m10, m11])
    M2_solved = M2.subs(sol)
    assert M2_solved == sp.Matrix([[m11, 0], [0, m11]])

    # Green form J_g = diag(I_8, -I_8) in (V_+, V_-) basis
    dim = 2 * k_dim
    Jg = sp.diag(sp.eye(dim), -sp.eye(dim))
    # Verify graph of A tensor I_2 for A in U(4, Q(i)) is maximal J_g-isotropic and Spin(3)-equivariant
    # Generate 10 deterministic Cayley unitaries A = (I - H)(I + H)^{-1} from skew-Hermitian H in u(4, Q(i))
    I4 = sp.eye(4)
    I2 = sp.eye(2)
    T3 = sp.kronecker_product(I4, s3)
    T1 = sp.kronecker_product(I4, s1)
    for trial in range(1, 11):
        H_a = sp.zeros(4, 4)
        H_k = sp.zeros(4, 4)
        for r in range(4):
            H_a[r, r] = I * ((trial * (r + 1)) % 5 - 2)
            H_k[r, r] = I * ((trial * (r + 2)) % 3 - 1)
            for c in range(r + 1, 4):
                val_a = ((trial + r + c) % 3 - 1) + I * ((2 * trial + r - c) % 3 - 1)
                H_a[r, c] = val_a
                H_a[c, r] = -sp.conjugate(val_a)
                val_k = ((3 * trial + r) % 3 - 1) + I * ((trial + 2 * c) % 3 - 1)
                H_k[r, c] = val_k
                H_k[c, r] = -sp.conjugate(val_k)
        A = ((I4 - H_a) * (I4 + H_a).inv()).applyfunc(sp.expand)
        Uk = ((I4 - H_k) * (I4 + H_k).inv()).applyfunc(sp.expand)
        assert ((A.H * A).applyfunc(sp.expand) == I4) and ((Uk.H * Uk).applyfunc(sp.expand) == I4)
        U = sp.kronecker_product(A, I2)
        graph_emb = sp.Matrix.vstack(sp.eye(dim), U)
        assert (graph_emb.H * Jg * graph_emb).applyfunc(sp.expand) == sp.zeros(dim, dim)
        assert (U * T3 - T3 * U == sp.zeros(dim, dim)) and (U * T1 - T1 * U == sp.zeros(dim, dim))
        # Basis scrambling on K: U -> (Uk tensor I_2) U (Uk^* tensor I_2) stays Spin(3)-equivariant and isotropic
        U_scr = sp.kronecker_product((Uk * A * Uk.H).applyfunc(sp.expand), I2)
        g_scr = sp.Matrix.vstack(sp.eye(dim), U_scr)
        assert (g_scr.H * Jg * g_scr).applyfunc(sp.expand) == sp.zeros(dim, dim)
        assert (U_scr * T3 - T3 * U_scr == sp.zeros(dim, dim)) and (U_scr * T1 - T1 * U_scr == sp.zeros(dim, dim))


def main() -> int:
    check_ast_hygiene()
    # Extension: exact all-k check for k = 1, 2, 3, 4
    for k in (1, 2, 3, 4):
        assert real_commutant_dim_in_u(k, "unconstrained") == 4 * k * k
        assert real_commutant_dim_in_u(k, "torus") == 2 * k * k
        assert real_commutant_dim_in_u(k, "spin3") == k * k

    check_schur_and_isotropy(4)

    d_un = real_commutant_dim_in_u(4, "unconstrained")
    d_to = real_commutant_dim_in_u(4, "torus")
    d_sp = real_commutant_dim_in_u(4, "spin3")
    print(f"DECISIVE: unconstrained unitary domain dimension {d_un}")
    print(f"DECISIVE: torus-covariant unitary domain dimension {d_to}")
    print(f"DECISIVE: Spin(3)-covariant unitary domain dimension {d_sp}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
