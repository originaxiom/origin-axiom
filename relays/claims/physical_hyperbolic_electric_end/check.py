"""Exact hyperbolic Maxwell end: impedance and a bound on the source load."""
import argparse
import sympy as sp


def require(expression, message):
    if sp.simplify(expression) != 0:
        raise ValueError(message)


def check(flat_impedance):
    y, w, beta = sp.symbols("y w beta", positive=True)
    h = y*sp.besselk(1,w*y)/sp.besselk(1,w)
    # y = exp(t). Dividing the transformed electric equation by y^2
    # gives the modified Bessel equation for h/y.
    flux = y**-1 * sp.diff(h,y)
    require(h.subs(y,1)-1, "incorrect seam normalization")
    require(sp.expand_func(-y*sp.diff(flux,y) + w**2*h), "Maxwell equation failed")
    impedance = -flux.subs(y,1)
    if flat_impedance:
        impedance = w
    require(sp.expand_func(impedance - w*sp.besselk(0,w)/sp.besselk(1,w)),
            "cylinder impedance inserted into the hyperbolic end")
    print("DECISIVE: hyperbolic homogeneous impedance w*K0(w)/K1(w) with unit seam trace")

    # For zero impedance, total source is deposited at the seam.
    # In v=y-1 coordinates, the source divided by the change of measure
    # denominator integrates to exp(beta) E1(beta).
    v = sp.symbols("v", nonnegative=True)
    massless_load = sp.integrate(sp.exp(-beta*v)/(1+v),(v,0,sp.oo))
    require(sp.expand_func(massless_load-sp.exp(beta)*sp.expint(1,beta)),
            "massless load mismatch")
    # The weighted derivative of the homogeneous source kernel is the
    # function used in the Green identity for this end.
    require(sp.expand_func(flux + w*sp.besselk(0,w*y)/sp.besselk(1,w)),
            "source flux factor mismatch")
    print("DECISIVE: massless exponential-in-y source load exp(beta)*E1(beta); positive-frequency flux uses the decaying K0 factor")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--flat-impedance", action="store_true")
    try:
        check(parser.parse_args().flat_impedance)
    except ValueError as error:
        print(error)
        raise SystemExit(1)
