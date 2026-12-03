"""Exact dimension of the Q0008/Q0180 zero-mode unitary commutant."""

import argparse
from fractions import Fraction


def commutator_rows(generators, size):
    """Coefficients of [M, T] for each generator T and matrix entry."""
    for generator in generators:
        for row in range(size):
            for column in range(size):
                equation = [0] * (size * size)
                for inner in range(size):
                    equation[row * size + inner] += generator[inner][column]
                    equation[inner * size + column] -= generator[row][inner]
                yield equation


def rational_rank(rows):
    pivots = {}
    for coefficients in rows:
        row = [Fraction(coefficient) for coefficient in coefficients]
        for column in range(len(row)):
            value = row[column]
            if not value:
                continue
            if column in pivots:
                row = [entry - value * pivot for entry, pivot in zip(row, pivots[column])]
                continue
            pivots[column] = [entry / value for entry in row]
            break
    return len(pivots)


def unitary_dimension(generators, size):
    # The commutant of Hermitian generators is closed under adjoints.
    # Its skew-Hermitian real part has dimension equal to its complex dimension.
    return size**2 - rational_rank(commutator_rows(generators, size))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--omit-off-diagonal", action="store_true")
    args = parser.parse_args()

    # Q0008 gives eight modes in the only nonzero case, in Spin(3) doublets.
    size = 8
    diagonal = [[(-1)**row if row == column else 0 for column in range(size)]
                for row in range(size)]
    exchange = [[int(column == (row ^ 1)) for column in range(size)]
                for row in range(size)]
    full = [diagonal] if args.omit_off_diagonal else [diagonal, exchange]

    for label, generators, expected in (("unconstrained", [], 64),
                                         ("torus-covariant", [diagonal], 32),
                                         ("Spin(3)-covariant", full, 16)):
        actual = unitary_dimension(generators, size)
        if actual != expected:
            raise SystemExit(f"FAIL {label}: observed {actual}, expected {expected}")
        print(f"DECISIVE: {label} unitary domain dimension {actual}")


if __name__ == "__main__":
    main()
