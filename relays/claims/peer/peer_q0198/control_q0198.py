#!/usr/bin/env python3
"""Planted-fault control for Q0198 (exits 1 with 0 stderr)."""

import pathlib
import sys

import sympy as sp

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
    # Fault 3: dropping unitarity (computing real dimension of gl(2*k) instead of skew-Hermitian u(2*k)) doubles dim
    I = sp.I
    dim_gl_k1 = []
    for r in range(2):
        for c in range(2):
            E_re = sp.zeros(2, 2)
            E_im = sp.zeros(2, 2)
            E_re[r, c] = 1
            E_im[r, c] = I
            dim_gl_k1.extend([E_re, E_im])
    if len(dim_gl_k1) != v.real_commutant_dim_in_u(1, "unconstrained"):
        failures.append("FAULT3_DETECTED: dropping unitarity doubles real graph dimension (gl(2k) != u(2k))")
    for m in failures:
        print(m)
    return 1 if len(failures) == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
