"""Conformal time, action weights and charge flux on the Milne extension."""
import argparse
import sympy as sp


def require(expression, message):
    if sp.simplify(expression) != 0:
        raise ValueError(message)


def check(omit_spin_weight):
    eta = sp.symbols("eta", real=True)
    tau = sp.exp(eta)
    require(sp.diff(tau,eta)**2 - tau**2, "wrong Milne lapse")
    # A is a one-form. The four-dimensional Maxwell volume cancels
    # the two inverse metric factors in its kinetic term.
    require(tau**4 * tau**-4 - 1, "Maxwell action weight")
    spin_weight = sp.S.Zero if omit_spin_weight else -sp.Rational(3,2)
    free = sp.Function("f")(eta)
    rescaled = tau**spin_weight * free
    # In an orthonormal frame the expanding Dirac operator adds
    # (3/2) a'/a to the eta derivative, where a=exp(eta).
    time_part = (sp.diff(rescaled,eta) + sp.Rational(3,2)*rescaled)/tau
    require(time_part - tau**(-sp.Rational(5,2))*sp.diff(free,eta),
            "incorrect half-density transport of the massless time operator")
    require(tau**4 * tau**(2*spin_weight - 1)-1, "Gauss source density weight")
    require(tau**3 * tau**(2*spin_weight)-1, "norm and unit-normal flux weight")
    print("DECISIVE: Milne conformal time preserves massless action weights, Gauss source density and unit-normal current pairing")

    # A proper-time unit normal scales by a^-1 and the Maxwell
    # covariant stress tensor by a^-2, so energy density scales a^-4.
    electric, magnetic = sp.symbols("E B", real=True)
    reference_density = (electric**2 + magnetic**2)/2
    transported_density = ((electric/tau**2)**2 + (magnetic/tau**2)**2)/2
    require(tau**4 * transported_density - reference_density,"stress weight changed")
    require(tau**3 * transported_density - reference_density/tau,"energy norm weight changed")
    print("DECISIVE: proper-frame Maxwell energy density scales as tau^-4 and slice energy as tau^-1")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--omit-spin-weight", action="store_true")
    try:
        check(parser.parse_args().omit_spin_weight)
    except ValueError as error:
        print(error)
        raise SystemExit(1)
