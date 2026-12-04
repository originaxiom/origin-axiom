"""Exact controls for the conjugate-pair signs and holonomy obstruction."""

import argparse
from itertools import product


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(a, b):
    x, y, z = a
    u, v, w = b
    return (y*w-z*v, z*u-x*w, x*v-y*u)


def add(a, b, sign=1):
    return tuple(x+sign*y for x, y in zip(a, b))


def term(h, u, v):
    # Re and Im of <u,i ad(h) v> in a real cross-product representation.
    ur, ui = u
    vr, vi = v
    r_vr, r_vi = cross(h, vr), cross(h, vi)
    return (-dot(ur, r_vi)+dot(ui, r_vr), dot(ur, r_vr)+dot(ui, r_vi))


def matmul(a, b):
    return tuple(tuple(dot(row, column) for column in zip(*b)) for row in a)


def field_mul(x, y):
    a, b = x
    c, d = y
    return ((a*c+2*b*d) % 5, (a*d+b*c) % 5)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse-cross-sign", action="store_true")
    args = parser.parse_args()

    a, b, c, d = (1, 2, -1), (0, 1, 1), (1, 0, 2), (2, 1, 0)
    expected_real = add(cross(a, d), cross(b, c))
    expected_imag = add(cross(a, c), cross(b, d), 1 if args.reverse_cross_sign else -1)
    expected_diag = add(cross(a, b), cross(c, d))
    for h in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        diag = add(term(h, (a, b), (a, b)), term(h, (c, d), (c, d)))
        off = add(term(h, (a, b), (c, tuple(-x for x in d))),
                  term(h, (c, d), (tuple(-x for x in a), b)))
        if diag != (2*dot(h, expected_diag), 0) or off != (
                -2*dot(h, expected_real), -2*dot(h, expected_imag)):
            raise SystemExit("FAIL temporal compression signs")
    bianchi = dot(cross(a, b), cross(c, d)) + dot(cross(b, c), cross(a, d))
    bianchi += dot(cross(c, a), cross(b, d))
    if bianchi:
        raise SystemExit("FAIL invariant Jacobi pairing")
    print("DECISIVE: diagonal and cross signs give the invariant Jacobi pairing")

    # P' is symmetric, with only off-diagonal blocks between the
    # one-dimensional kernel and the two-dimensional rotation plane.
    rotation = ((0, 0, 0), (0, 0, -1), (0, 1, 0))
    for x, y in product((-2, 0, 2), repeat=2):
        p_prime = ((0, x, y), (x, 0, 0), (y, 0, 0))
        if any(map(any, matmul(rotation, p_prime))) != bool(x or y):
            raise SystemExit("FAIL constant-kernel projector control")
    print("DECISIVE: the differentiated projector has zero derivative when A P'=0")

    nonzero = set(product(range(5), repeat=2)) - {(0, 0)}
    squares = {field_mul(x, x) for x in nonzero}
    orbit_sizes = {len({field_mul(a, x) for a in squares}) for x in nonzero}
    if len(squares) != 12 or orbit_sizes != {12}:
        raise SystemExit("FAIL squared-torus orbit on additive characters")
    print("DECISIVE: every nonzero F25 additive label has orbit 12, exceeding rank 8")


if __name__ == "__main__":
    main()
