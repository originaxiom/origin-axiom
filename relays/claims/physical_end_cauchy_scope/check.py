"""Exact product-end witnesses in the compensated zero character of Q0180."""

import argparse
from fractions import Fraction


def admitted_kernel_modes(cutoff, trace_sign):
    witnesses = []
    for frequency in range(1, cutoff + 1):
        # In s = 2 pi t units, A = frequency * sigma_3 and the decaying
        # candidate is exp(-frequency * s) times the first basis vector.
        spinor = (1, 0)
        tangential = (frequency * spinor[0], -frequency * spinor[1])
        residual = tuple(value - frequency * component
                         for value, component in zip(tangential, spinor))
        trace_residual = tuple(value - trace_sign * frequency * component
                               for value, component in zip(tangential, spinor))
        if not any(residual) and not any(trace_residual):
            witnesses.append(frequency)
    return witnesses


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--swap-trace-sign", action="store_true")
    args = parser.parse_args()
    trace_sign = -1 if args.swap_trace_sign else 1

    for cutoff in (4, 17):
        witnesses = admitted_kernel_modes(cutoff, trace_sign)
        if witnesses != list(range(1, cutoff + 1)):
            raise SystemExit(f"FAIL cutoff {cutoff}: admitted {len(witnesses)} modes")
        print(f"DECISIVE: cutoff {cutoff} has {len(witnesses)} orthogonal zero modes")

    # Orthogonal unit modes with coefficient 1/n give a convergent
    # graph-norm sum, while their radial derivative has unit square
    # contribution per term in the rescaled coordinate.
    terms = [frequency**2 * Fraction(1, frequency)**2 for frequency in witnesses]
    if terms != [1] * len(witnesses):
        raise SystemExit("FAIL graph-closure derivative terms")
    print(f"DECISIVE: closure-series derivative partial norm square {sum(terms)}")


if __name__ == "__main__":
    main()
