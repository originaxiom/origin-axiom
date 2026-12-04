"""Exact two-column Gauss, multiplier and off-plane curvature control."""

import argparse
from fractions import Fraction


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--omit-parallel-potential", action="store_true")
    args = parser.parse_args()

    eta = Fraction(1, 5)
    columns = ((1, 0, 0), (0, 1, 0))
    gram = tuple(tuple(sum(a*b for a, b in zip(u, v)) for v in columns) for u in columns)
    density = tuple(eta * (u*u-v*v)/2 for u, v in zip(*columns))
    if gram != ((1, 0), (0, 1)) or sum(density) or not any(density):
        raise SystemExit("FAIL integrated neutrality with local charge")
    print(f"DECISIVE: neutral integrated Gram, nonzero local density {tuple(map(str, density))}")

    # The inverse is the identity on zero-sum charges. The two
    # spectator components occupy different sites and feel equal
    # self-generated shifts because their charges have opposite signs.
    free_energies = (2, 6)
    parallel = 0 if args.omit_parallel_potential else Fraction(6-2, 2)
    frequencies = (free_energies[0]+density[0]+parallel,
                   free_energies[1]-density[1]-parallel)
    expected = (Fraction(41, 10), Fraction(41, 10))
    if frequencies != expected:
        raise SystemExit(f"FAIL common stationary frequency {tuple(map(str, frequencies))}")
    print(f"DECISIVE: common frequency {frequencies[0]} with parallel multiplier {parallel}")

    # In the graph chart into the third eigenline the Hessian on
    # column j is the unoccupied eigenvalue minus the occupied one.
    normal_curvature = tuple(11-energy for energy in free_energies)
    if normal_curvature != (9, 5):
        raise SystemExit("FAIL off-plane kinetic Hessian")
    print(f"DECISIVE: off-plane kinetic Hessian {normal_curvature}")


if __name__ == "__main__":
    main()
