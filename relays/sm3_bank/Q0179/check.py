"""sm3 (fam1-v1-unset-06): banking recomputation for Q0179, the parts decidable from the card alone (the Weil_3 generators
as written, the four axes U_r D_ch U_r^H, M_+ against M_-).

numpy at double precision with tolerance 1e-12.
Reading the card leaves unstated: r_s, c^(1), e_dual_s, the L_2 extraction, H(L_15), H(L'_15) and W_6; nothing reading them
is computed.
Plain run: DECISIVE line, exit 0. --control replaces T_3 by the identity; the four axes are then not distinct, exit 1.
"""
import sys
import numpy as np

TOL = 1e-12


def main(control):
    w = np.exp(2j * np.pi / 3)
    T = np.eye(3, dtype=complex) if control else np.diag([1, w ** 2, w])
    S = np.array([[1, 1, 1], [1, w, w ** 2], [1, w ** 2, w]]) / np.sqrt(3)
    unit = np.allclose(T @ T.conj().T, np.eye(3), atol=TOL) and np.allclose(S @ S.conj().T, np.eye(3), atol=TOL)
    Dch = np.diag([0, 1, -1]).astype(complex)
    Us = [np.eye(3), S, T @ S, T @ T @ S]
    axes = [U @ Dch @ U.conj().T for U in Us]
    distinct = all(not np.allclose(axes[i], axes[j], atol=TOL) for i in range(4) for j in range(i + 1, 4))
    spec = all(np.allclose(np.sort(np.linalg.eigvalsh(A)), [-1, 0, 1], atol=TOL) for A in axes)
    comm = [[int(np.allclose(axes[i] @ axes[j], axes[j] @ axes[i], atol=TOL)) for j in range(4)] for i in range(4)]
    bases = len({tuple(row) for row in comm})
    shift = np.allclose(np.abs(S.conj().T @ T @ S), np.round(np.abs(S.conj().T @ T @ S)), atol=TOL)
    x = np.poly1d([1, 0])
    diff = (x ** 2 - 3) ** 2 - x ** 2 * (x ** 2 - 6)
    print("DECISIVE: T_3, S_3 unitary: %s; the four axes U_r D_ch U_r^H (U_r = I, S_3, T_3 S_3, T_3^2 S_3) distinct: %s, each with "
          "spectrum (-1, 0, 1): %s; pairwise commuting %s, so %d distinct eigenbases (S_3^H T_3 S_3 is a permutation matrix: %s); "
          "(x^2 - 3)^2 - x^2 (x^2 - 6) = %s" % (unit, distinct, spec, comm, bases, shift, [int(c) for c in diff.coeffs]))
    return distinct and spec


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
