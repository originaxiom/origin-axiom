"""Exact leading-order controls for the stationary-band charge criterion."""

import argparse
from fractions import Fraction


def charge_operator(has_charge):
    # The first two coordinates form the eigenvalue-two space.
    # Off-diagonal entries couple it to the eigenvalue-five space.
    sign = int(has_charge)
    return ((sign, 0, 1, 0), (0, -sign, 0, -1),
            (1, 0, 0, 0), (0, -1, 0, 0))


def first_order(matrix, omit_feedback):
    # At u=e_0 the charge is T_00 and the first derivative of the
    # Coulomb term is charge * T u. Here the Gauss inverse is 1.
    density = matrix[0][0]
    nonlinear = [0 if omit_feedback else density*row[0] for row in matrix]
    correction = tuple(-Fraction(value, 3) for value in nonlinear[2:])
    shift = nonlinear[0]
    residual = (nonlinear[0] - shift, nonlinear[1],
                3*correction[0] + nonlinear[2], 3*correction[1] + nonlinear[3])
    return correction, shift, residual


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--omit-feedback", action="store_true")
    args = parser.parse_args()

    for has_charge, label, expected in ((True, "charged", ((Fraction(-1, 3), 0), 1)),
                                          (False, "neutral", ((0, 0), 0))):
        matrix = charge_operator(has_charge)
        compressed = [value for row in matrix[:2] for value in row[:2]]
        if any(compressed) != has_charge:
            raise SystemExit(f"FAIL {label} compressed charge")
        correction, shift, residual = first_order(matrix, args.omit_feedback)
        if (correction, shift) != expected or any(residual):
            raise SystemExit(f"FAIL {label} first-order correction or frequency")
        print(f"DECISIVE: {label} band correction ({correction[0]}, {correction[1]}), shift {shift}")

    print("DECISIVE: both first-order coupled residuals vanish")


if __name__ == "__main__":
    main()
