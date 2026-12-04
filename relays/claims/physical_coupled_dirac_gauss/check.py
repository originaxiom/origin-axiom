"""Exact two-cell control for constrained electrostatic Dirac curvature."""

import argparse
from fractions import Fraction


def charge(a, b):
    """Expectation of sigma_2 in the complex pair a,b, in real coordinates."""
    return 2 * (a[0] * b[1] - a[1] * b[0])


def check_path(s):
    # Unnormalized spinors are (s,i) and (-s,i). The two density
    # cross terms cancel in the global sum.
    norm_scale_square = 1 / (1 + s**2)
    densities = [norm_scale_square * charge((sign*s, 0), (0, 1))
                 for sign in (1, -1)]
    if sum(densities) or densities[0] != 2*s/(1+s**2):
        raise SystemExit(f"FAIL Gauss compatibility at s={s}")


def curvature(frequency):
    # D=diag(frequency,1) in both cells, and the inverse on the
    # neutral densities is I. With y=s^2, the normalized kinetic
    # energy is (2+2*frequency*y)/(1+y). The electric energy is
    # 4*y/(1+y)^2. Twice the coefficient of y is F''(0).
    base_kinetic = 2
    direction_kinetic = 2 * frequency
    density_slope_square = sum(charge((sign, 0), (0, 1))**2 for sign in (1, -1))
    return 2 * (direction_kinetic - base_kinetic) + density_slope_square


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--positive-only", action="store_true")
    args = parser.parse_args()

    for s in (Fraction(0), Fraction(1, 3), Fraction(-2, 5)):
        check_path(s)
    print("DECISIVE: the normalized two-cell path obeys Gauss compatibility")

    for k, expected in ((8, (-28, 36)), (32, (-124, 132))):
        negative_frequency = k if args.positive_only else -k
        observed = (curvature(negative_frequency), curvature(k))
        if observed != expected:
            raise SystemExit(f"FAIL frequency {k}: curvature {observed}, expected {expected}")
        print(f"DECISIVE: signed fixed-norm curvature at {k} is {observed}")


if __name__ == "__main__":
    main()
