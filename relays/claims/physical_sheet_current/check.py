"""Exact torus selection rule for the sheet doublet's temporal current."""
import argparse
from fractions import Fraction


def check(use_absolute_polarization):
    quarter = Fraction(1, 4)
    half = Fraction(1, 2)

    def overlap(left, right):
        def polarization(momentum):
            # The decaying eigenspace of momentum * sigma_3.
            return int(momentum > 0) if not use_absolute_polarization else 1
        return int(polarization(left) == polarization(right))

    # For current coefficient +1/2 one has p=m+1/4 and q=m-1/4.
    near = (quarter, -quarter)
    if near[0] - near[1] != half:
        raise ValueError("sheet character mismatch")
    if overlap(*near):
        raise ValueError("opposite polarizations give zero temporal density")
    print("DECISIVE: the lowest spinor pair has the lifted sheet character and zero temporal matrix element")

    # At m=0 the current vanishes. Otherwise the two momenta have the
    # same sign and their total absolute momentum is exactly 2 |m|.
    for integer in (-3, -2, -1, 1, 2, 3):
        plus, minus = near[0] + integer, near[1] + integer
        if plus - minus != half or overlap(plus, minus) != 1:
            raise ValueError("same-polarization pair lost")
        if abs(plus) + abs(minus) != 2 * abs(integer):
            raise ValueError("wrong radial exponent")
    if overlap(-quarter, quarter) != 0:
        raise ValueError("conjugate root has a lowest-pair source")
    print("DECISIVE: first nonvanishing test pair for either lowest sheet-current Fourier mode has total absolute momentum 2")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--erase-polarization", action="store_true")
    try:
        check(parser.parse_args().erase_polarization)
    except ValueError as error:
        print(error)
        raise SystemExit(1)
