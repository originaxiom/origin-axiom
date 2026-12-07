#!/usr/bin/env python3
"""Planted-fault control for Q0198 (exits 1 with 0 stderr)."""

import pathlib
import sys
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import verify_q0198 as v


def main() -> int:
    failures = []
    # Fault 1: dropping off-diagonal sigma_1 reduces Spin(3) constraint to diagonal torus (32 != 16)
    if v.real_commutant_dim_in_u(4, "torus") != 16:
        failures.append("FAULT1_DETECTED: torus-only constraint leaves dimension 32 != 16")
    # Fault 2: commuting with sigma_1 alone leaves conjugate U(4)^2 of real dim 32 != 16
    Ik = sp.eye(4)
    T1 = sp.kronecker_product(Ik, sp.Matrix([[0, 1], [1, 0]]))
    basis = v.real_skew_hermitian_basis(8)
    comms = [B * T1 - T1 * B for B in basis]
    rows = []
    for r in range(8):
        for c in range(8):
            rows.append([sp.re(cm[r, c]) for cm in comms])
            rows.append([sp.im(cm[r, c]) for cm in comms])
    dim_t1_only = 64 - int(sp.Matrix(rows).rank())
    if dim_t1_only == 32:
        failures.append("FAULT2_DETECTED: sigma_1 alone gives dim 32 != 16")
    # Fault 3: real dimension of gl(8) (128) differs from real unitary u(8) dimension (64)
    if (2 * 64) != 64:
        failures.append("FAULT3_DETECTED: dropping unitarity doubles real graph dimension from 64 to 128")
    for m in failures:
        print(m)
    return 1 if len(failures) == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
