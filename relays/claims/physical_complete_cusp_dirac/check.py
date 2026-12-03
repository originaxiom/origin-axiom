"""Square the half-density Dirac end expression in x = exp(t) units."""

import argparse
from collections import defaultdict
from fractions import Fraction


def apply_dirac(terms, tangential_eigenvalue, warp_degree):
    """Apply C(d_t + x^warp_degree A) to two-component monomials."""
    result = defaultdict(Fraction)
    for (component, degree), coefficient in terms.items():
        # C = [[0, 1], [-1, 0]], A = diag(mu, -mu), and d_t = x d_x.
        direction = 2 * component - 1
        opposite = 1 - component
        result[opposite, degree] += direction * degree * coefficient
        result[opposite, degree + warp_degree] -= tangential_eigenvalue * coefficient
    return {key: value for key, value in result.items() if value}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--freeze-warp", action="store_true")
    args = parser.parse_args()
    warp_degree = int(not args.freeze_warp)
    for mu in (Fraction(1, 20), Fraction(-2, 3), Fraction(0)):
        tested = 0
        for component in (0, 1):
            for degree in (-2, 0, 3):
                expected = {(component, degree): -degree**2,
                            (component, degree + 1): (2 * component - 1) * mu,
                            (component, degree + 2): mu**2}
                expected = {key: value for key, value in expected.items() if value}
                once = apply_dirac({(component, degree): 1}, mu, warp_degree)
                twice = apply_dirac(once, mu, warp_degree)
                if twice != expected:
                    raise SystemExit(f"FAIL mu {mu}, component {component}, degree {degree}")
                tested += 1
        print(f"DECISIVE: cusp square for mu {mu} holds on {tested} monomials")


if __name__ == "__main__":
    main()
