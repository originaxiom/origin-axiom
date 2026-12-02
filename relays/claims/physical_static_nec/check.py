"""Coordinate check of null Ricci curvature on a static hyperbolic cusp."""
import argparse
import itertools

import sympy as sp


def require(expression, message):
    if sp.simplify(expression) != 0:
        raise ValueError(message)


def check(flip_radial_drift):
    clock, t, x, y = sp.symbols("s t x y", real=True)
    coordinates = (clock, t, x, y)
    lapse = sp.Function("N", positive=True)(t,x,y)
    metric = (-lapse**2, sp.S.One, sp.exp(-2*t), sp.exp(-2*t))
    indices = range(4)
    gamma = {}
    for up, left, right in itertools.product(indices, repeat=3):
        gamma[up,left,right] = (
            (sp.diff(metric[up],coordinates[right]) if up == left else 0)
            + (sp.diff(metric[up],coordinates[left]) if up == right else 0)
            - (sp.diff(metric[left],coordinates[up]) if left == right else 0)
        ) / (2*metric[up])

    def ricci(left, right):
        return sp.simplify(
            sum(sp.diff(gamma[a,left,right],coordinates[a])
                - sp.diff(gamma[a,left,a],coordinates[right]) for a in indices)
            + sum(gamma[a,a,b]*gamma[b,left,right] - gamma[a,right,b]*gamma[b,left,a]
                  for a,b in itertools.product(indices, repeat=2))
        )

    require(ricci(0,1), "unexpected static mixed curvature")
    orthogonal = [ricci(0,0)/lapse**2 + ricci(i,i)/metric[i] for i in (1,2,3)]
    torus_lap = sp.exp(2*t)*(sp.diff(lapse,x,2)+sp.diff(lapse,y,2))
    drift = 2 if flip_radial_drift else -2
    require(orthogonal[0]+2-(drift*sp.diff(lapse,t)+torus_lap)/lapse,
            "radial null curvature has the wrong cusp drift")
    spatial_lap = sp.diff(lapse,t,2)-2*sp.diff(lapse,t)+torus_lap
    require(sum(orthogonal)+6-2*spatial_lap/lapse, "null Ricci trace mismatch")
    print("DECISIVE: radial null Ricci gives mean lapse derivative <= -mean lapse; spatial trace gives Laplacian N >= 3 N")

    model = sp.exp(-t)
    for entry in orthogonal:
        require(entry.subs(lapse,model).doit(), "local AdS cusp does not saturate")
    for left,right in itertools.product(indices, repeat=2):
        expected = -3*metric[left] if left == right else 0
        require((ricci(left,right)-expected).subs(lapse,model).doit(), "local cusp is not Einstein")
    print("DECISIVE: the isolated cusp lapse exp(-t) is locally Einstein with Ricci -3 g and saturates null convergence")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--flip-radial-drift", action="store_true")
    try:
        check(parser.parse_args().flip_radial_drift)
    except ValueError as error:
        print(error)
        raise SystemExit(1)
