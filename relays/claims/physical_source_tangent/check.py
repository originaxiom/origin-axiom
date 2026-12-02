"""Exact second variation on the lifted seam mean, with freely variable source."""
import argparse
import sympy as sp


def require(expr, message):
    if sp.simplify(expr) != 0:
        raise ValueError(message)


def check(omit_reaction):
    x, q, b = sp.symbols("x q b", real=True)
    w, k, c = sp.symbols("w k c", positive=True)
    action = (w*x**2 + k*q**2)/2 - b*x*q
    variables = (x, q)
    hessian = sp.hessian(action, variables)
    require(hessian.det() - (w*k-b**2), "mixed Hessian mismatch")
    direction = sp.Matrix([1, b/k])
    require((direction.T*hessian.subs(w,0)*direction)[0] + b**2/k,
            "wrong sign along massless source direction")
    reduced = action.subs(q, sp.solve(sp.diff(action,q),q)[0])
    require(sp.diff(reduced,x,2) - (w-b**2/k), "source relaxation mismatch")
    print("DECISIVE: charged free source gives negative curvature at zero impedance; positive branch threshold w*k=b^2")

    # A relative displacement has the same source law in either register.
    # Its conjugate force includes a term from varying the receiver.
    relative = (w*x**2 + k*(q-b*x)**2)/2
    reaction = sp.diff(relative,x) - w*x
    if omit_reaction:
        reaction = -b*k*q
    require(reaction + b*sp.diff(relative,q), "missing reciprocal restoring term")
    require(sp.hessian(relative,variables).det() - w*k, "relative Hessian mismatch")
    require(relative.subs(q,b*x) - w*x**2/2, "wrong relaxed relative energy")
    print("DECISIVE: relative-source Schur response equals bare impedance; joint zero-impedance shift has zero cost")

    # Lift the scalar argument to the physical three-site seam.
    e = sp.ones(3,1)
    lap = c*(3*sp.eye(3)-e*e.T)
    neutral = sp.Matrix([1,-1,0])
    stiff = lap + w*sp.eye(3)
    require((stiff*neutral-(3*c+w)*neutral).norm()**2, "neutral sector changed")
    require((stiff*e-w*e).norm()**2, "uniform eigenvector changed")
    require((neutral.T*stiff.inv()*neutral)[0] - 2/(3*c+w), "neutral compliance mismatch")
    print("DECISIVE: neutral seam gain 2/(3*c+w) finite at w=0; uniform eigenvalue w")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--omit-reaction", action="store_true")
    try:
        check(parser.parse_args().omit_reaction)
    except ValueError as error:
        print(error)
        raise SystemExit(1)
