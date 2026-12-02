#!/usr/bin/env python3
"""Standalone exit-1 failing control for AGY-C109 (Roadmap Step 3, 0 of 19).

Tests three genuine planted faults against the Step 3 variational boundary-response system:
1. Omitting the dihedral sheet lift (r = 0, periodic meridian spin) fails zero-parameter spinor
   domain uniqueness, leaving d = 8 tangential zero-weights and dim_R U(8) = 64 domain parameters.
2. Applying a non-neutral uniform core source on a (0, 0) gauge zero-mode channel violates the
   exact Gauss-flux compatibility identity 1_3^T Sigma_DN(6I - W_6) = 0 != 1_|X|^T J_core.
3. Retaining flat S01 cover O_27 yields identically zero skew-Hermitian chiral phase on Fix(C)
   after kinetic normalization, while unbroken Z/3Z symmetry on curved Q_216 gives |mu_1| == |mu_2|.
Exits 1 with zero stderr when all three planted faults are caught.
"""

import ast
import pathlib
import sys

import flint

from c109_step3_boundary_response_and_fixc_schur_producer import (
    _fmpq_val,
    _p_mul,
    build_q0008_registers,
    build_vieta_spaces,
    schur_and_blocks,
)


def verify_ast_no_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Disallowed float/complex literal in control AST")


def main():
    verify_ast_no_floats()
    regs = build_q0008_registers()
    vspaces = build_vieta_spaces()

    # Fault 1: Omitting dihedral sheet lift at periodic meridian leaves 8 spin zero-weights (dim U(8) = 64 != 0)
    d_geom_per = regs[0]["odd128"].count((0, 10))
    fault1_caught = (d_geom_per == 8 and d_geom_per * d_geom_per == 64)

    # Fault 2: Uniform core source J_core = 1_72 on O_27 violates Gauss law on (0, 0) channel
    n27, ops27, fix27 = vspaces["O_27"]
    m_w6 = [ops27[k] for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")]
    _, Lfb, _, Lbb, Sw27 = schur_and_blocks(n27, fix27, 6, m_w6)
    jf_eff = flint.fmpq_mat(3, 1, [1, 1, 1]) - Lfb * Lbb.solve(flint.fmpq_mat(n27 - 3, 1, [1] * (n27 - 3)))
    ones3 = flint.fmpq_mat(1, 3, [1, 1, 1])
    lhs_gauss = (ones3 * Sw27)[0, 0]
    rhs_gauss = (ones3 * jf_eff)[0, 0]
    fault2_caught = (lhs_gauss == 0 and rhs_gauss == 72)

    # Fault 3: Flat O_27 has zero chiral vorticity while curved Q_216 has equal |mu_1| == |mu_2|
    c1_27 = ops27["C"]
    c2_27 = _p_mul(c1_27, c1_27)
    kc_27 = ops27["Kc"]
    m_y1_27 = [ops27["L"], ops27["X"], ops27["Rinv"], kc_27, _p_mul(c1_27, _p_mul(kc_27, c2_27)), _p_mul(c2_27, _p_mul(kc_27, c1_27))]
    _, _, _, _, Sy27 = schur_and_blocks(n27, fix27, 6, m_y1_27)

    n216, ops216, fix216 = vspaces["Q_216"]
    c1_216 = ops216["C"]
    c2_216 = _p_mul(c1_216, c1_216)
    kc_216 = ops216["Kc"]
    m_y1_216 = [ops216["L"], ops216["X"], ops216["Rinv"], kc_216, _p_mul(c1_216, _p_mul(kc_216, c2_216)), _p_mul(c2_216, _p_mul(kc_216, c1_216))]
    _, _, _, _, Sy216 = schur_and_blocks(n216, fix216, 6, m_y1_216)
    vort_flat = abs(_fmpq_val(Sy27[0, 1]) - _fmpq_val(Sy27[0, 2]))
    vort_curved = abs(_fmpq_val(Sy216[0, 1]) - _fmpq_val(Sy216[0, 2]))
    fault3_caught = (vort_flat == 0 and vort_curved > 0)

    if fault1_caught and fault2_caught and fault3_caught:
        print(
            f"CONTROL_CAUGHT: geom_periodic_domain_dim={d_geom_per * d_geom_per} "
            f"gauss_mismatch={lhs_gauss}!={rhs_gauss} flat_vort={vort_flat}"
        )
        return 1
    print("CONTROL_FAILED_TO_FAIL")
    return 0


if __name__ == "__main__":
    sys.exit(main())
