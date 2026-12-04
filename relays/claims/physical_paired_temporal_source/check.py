"""Exact two-charge-line check of the temporal and spatial source signs."""

import argparse


def mate(amplitude, keep_charge):
    out = [(0, 0)] * 4
    for spin in (0, 1):
        for charge in (0, 1):
            real, imaginary = amplitude[2 * spin + charge]
            other_charge = charge if keep_charge else 1 - charge
            sign = 2 * spin - 1  # i sigma_2, followed by conjugation.
            out[2 * (1 - spin) + other_charge] = (sign * real, -sign * imaginary)
    return out


def currents(amplitude):
    temporal = spatial = 0
    for spin in (0, 1):
        for charge in (0, 1):
            real, imaginary = amplitude[2 * spin + charge]
            signed_density = (1 - 2 * charge) * (real**2 + imaginary**2)
            temporal += signed_density
            spatial += (1 - 2 * spin) * signed_density
    return temporal, spatial


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--omit-charge-conjugation", action="store_true")
    args = parser.parse_args()

    general = [(2, 3), (1, -1), (0, 2), (3, -2)]
    partner = mate(general, args.omit_charge_conjugation)
    if mate(partner, args.omit_charge_conjugation) != [(-a, -b) for a, b in general]:
        raise SystemExit("FAIL conjugation square")
    temporal, spatial = currents(general)
    if not temporal or not spatial or currents(partner) != (-temporal, spatial):
        raise SystemExit("FAIL temporal-odd and spatial-even currents")
    print("DECISIVE: square -1, temporal odd, spatial even")

    single = [(1, 0), (0, 0), (0, 0), (0, 0)]
    temporal, spatial = currents(single)
    mate_temporal, mate_spatial = currents(mate(single, args.omit_charge_conjugation))
    for occupation, expected in ((1, (0, 2)), (2, (-1, 3))):
        actual = (temporal + occupation * mate_temporal, spatial + occupation * mate_spatial)
        if actual != expected:
            raise SystemExit(f"FAIL occupation weight {occupation}: {actual}")
        print(f"DECISIVE: occupation weights 1,{occupation} give currents {actual}")


if __name__ == "__main__":
    main()
