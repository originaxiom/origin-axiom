"""Exact flux reduction on a three-site seam and the induced matter term."""
import argparse
import sympy as sp


def require(identity, message):
    if not identity:
        raise ValueError(message)


def check(flip_coulomb_sign):
    triangle = sp.Matrix([[1, 0, -1], [-1, 1, 0], [0, -1, 1]])
    lifted = triangle.row_join(sp.eye(3))
    uniform = sp.ones(3, 1)
    neutral = sp.Matrix([1, -1, 0])
    flat_hessian = triangle * triangle.T
    lifted_hessian = lifted * lifted.T
    require(flat_hessian * uniform == sp.zeros(3, 1), "geometric mean is not null")
    require(sp.linsolve((triangle, uniform)) == sp.EmptySet, "geometric mean passed Gauss")
    for divergence, potential, density in (
        (triangle, neutral / 3, neutral),
        (lifted, neutral / 4, neutral),
        (lifted, uniform, uniform),
    ):
        flux = divergence.T * potential
        require(divergence * flux == density, "Gauss mismatch")
        require((flux.T * flux)[0] == (density.T * potential)[0], "flux energy mismatch")
        for zero_divergence in divergence.nullspace():
            require(flux.dot(zero_divergence) == 0, "flux is not the minimum")
    print("DECISIVE: neutral Gauss data pass both registers; uniform charge fails the geometric register")

    # The density is bilinear in two real amplitudes. One lifted channel
    # suffices to test the sign and the consequence of uniform rescaling.
    a, b, scale = sp.symbols("a b scale", real=True)
    density = a * b * uniform
    potential = lifted_hessian.inv() * density
    flux = lifted.T * potential
    energy = flux.dot(flux) / 2
    if flip_coulomb_sign:
        energy = -energy
    require(sp.expand(energy - 3 * a**2 * b**2 / 2) == 0, "wrong reduced electric energy")
    rescaled = energy.subs({a: scale*a, b: scale*b})
    require(sp.simplify(sp.diff(rescaled, scale).subs(scale, 1) - 4 * energy) == 0,
            "matter scaling mismatch")
    print("DECISIVE: lifted mean induces positive quartic energy; free amplitude variation forces zero density in the free kernel")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--flip-coulomb-sign", action="store_true")
    try:
        check(parser.parse_args().flip_coulomb_sign)
    except ValueError as error:
        print(error)
        raise SystemExit(1)
