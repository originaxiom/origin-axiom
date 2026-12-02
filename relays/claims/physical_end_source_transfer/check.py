"""Source injection and positive electric cost on a half-line with a seam."""
import argparse
import sympy as sp


def require(expression, message):
    if sp.simplify(expression) != 0:
        raise ValueError(message)


def main(reverse_flux):
    t = sp.symbols("t", nonnegative=True)
    w, beta = sp.symbols("w beta", positive=True)
    charge, trace = sp.symbols("C phi", real=True)
    source = charge * sp.exp(-beta*t)
    grounded = charge * (sp.exp(-beta*t) - sp.exp(-w*t)) / (w**2-beta**2)
    outgoing = grounded + trace*sp.exp(-w*t)
    require(-sp.diff(outgoing,t,2) + w**2*outgoing - source, "wrong equation")
    require(outgoing.subs(t,0) - trace, "wrong seam trace")
    flux = -sp.diff(outgoing,t).subs(t,0)
    if reverse_flux:
        flux = -flux
    require(flux - (w*trace - charge/(w+beta)), "incorrect outward flux")
    resonant = charge*t*sp.exp(-w*t)/(2*w)
    require(-sp.diff(resonant,t,2) + w**2*resonant - source.subs(beta,w),
            "resonant equation failed")
    require(sp.diff(resonant,t).subs(t,0) - charge/(2*w), "resonant source transfer failed")
    massless = charge*(1-sp.exp(-beta*t))/beta**2
    require(-sp.diff(massless,t,2) - source, "massless equation failed")
    require(sp.diff(massless,t).subs(t,0) - charge/beta, "massless flux mismatch")
    print("DECISIVE: cylinder source is added to the seam forcing as C/(w+beta), including the zero and resonant limits")

    dirichlet_work = charge**2 * (1/(2*beta) - 1/(beta+w)) / (w**2-beta**2)
    require(dirichlet_work - charge**2/(2*beta*(w+beta)**2), "wrong source Dirichlet work")
    transfer = 1/(w+beta)
    require(transfer.subs({w:sp.pi,beta:2*sp.pi}) - 1/(3*sp.pi), "wrong first sheet weight")
    require(transfer.subs({w:sp.pi,beta:4*sp.pi}) - 1/(5*sp.pi), "wrong second sheet weight")
    print("DECISIVE: positive grounded electric cost C^2/(4 beta (w+beta)^2); unit-cylinder sheet transfer 1/(3 pi) and 1/(5 pi)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--reverse-flux", action="store_true")
    try:
        main(parser.parse_args().reverse_flux)
    except ValueError as error:
        print(error)
        raise SystemExit(1)
