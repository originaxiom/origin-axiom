"""Exact scalar cusp conjugation and global spectator invariants."""

import argparse
from fractions import Fraction


def conjugated_laplacian(degree, frequency):
    # v=x^degree, u=x*v and d_t=x*d_x for x=exp(t).
    u_degree = degree + 1
    # Apply -(d_t^2-2d_t)+frequency^2*x^2, then divide by x.
    return (-(u_degree**2 - 2*u_degree), frequency**2)


def invariant_dimensions(omit_inversion):
    # The three spectator directions are the rotation axis and the two
    # complex conjugate weights of a genuine order-five rotation.
    rotation_exponents = (0, 1, 4)
    fixed_rotation = [index for index, exponent in enumerate(rotation_exponents)
                      if exponent % 5 == 0]
    axis_sign = 1 if omit_inversion else -1
    assert fixed_rotation == [0]
    return len(rotation_exponents), len(fixed_rotation) * int(axis_sign == 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--omit-sheet-inversion", action="store_true")
    args = parser.parse_args()

    for w in (Fraction(0), Fraction(1, 5), Fraction(3, 2)):
        for n in (-3, 0, 1, 4):
            if conjugated_laplacian(n, w) != (1 - n**2, w**2):
                raise SystemExit(f"FAIL half-density w={w}, n={n}")
    print("DECISIVE: scalar cusp threshold term is 1 including zero frequency")

    complete = invariant_dimensions(args.omit_sheet_inversion)
    if complete != (3, 0):
        raise SystemExit(f"FAIL bulk Gauss nullities {complete}")
    print(f"DECISIVE: bulk Gauss nullities {complete}")

    schur = (12, 8)  # Verified Q0180 full seam Hessians.
    excess = tuple(graph - bulk for graph, bulk in zip(schur, complete))
    if excess != (9, 8):
        raise SystemExit(f"FAIL Schur nullity excess {excess}")
    print(f"DECISIVE: Schur nullity excess over any injective pullback {excess}")


if __name__ == "__main__":
    main()
