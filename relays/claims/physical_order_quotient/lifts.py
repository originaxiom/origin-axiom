"""Separate check on actual lifted vectors. No imports from check.py."""
from itertools import product
import sys


def require(ok, message):
    if not ok:
        sys.exit("FAIL: " + message)


def apply(g, point):
    a, b, c, d = g
    i, j = point
    return (a*i+b*j) % 25, (c*i+d*j) % 25


def direction(point):
    i, j = point
    return j * pow(i, -1, 25) % 25


def digit(g):
    a, b, c, _ = g
    return b % 5, c//5, a//5


def verify(project):
    lifts = list(product(range(1, 25, 5), range(0, 25, 5)))
    actions = {}
    matrices = 0
    for a, b, c in product(range(1, 25, 5), range(25), range(0, 25, 5)):
        g = (a, b, c, ((1+b*c)*pow(a, -1, 25)) % 25)
        matrices += 1
        x, y, z = digit(g)
        perm = {}
        for i, j in lifts:
            p = apply(g, (i, j))
            require(p == ((i+5*z+x*j) % 25, (j+5*y) % 25), "lift formula")
            perm[i, j] = p
        require(set(perm.values()) == set(lifts), "not bijective")
        require(actions.setdefault((x, y, z), perm) == perm, "extra digit")
    require(len({tuple(p.values()) for p in actions.values()}) == len(actions) == 125,
            "not faithful")
    print(f"DECISIVE: matrices={matrices} lift permutations={len(actions)}")
    count = 0
    for (x, y, _), p in actions.items():
        for (a, b, _), q in actions.items():
            delta = (x*b-y*a) % 5
            for i in lifts:
                j, k = p[q[i]], q[p[i]]
                require(j == ((k[0]+5*delta) % 25, k[1]), "wrong displacement")
                require(direction(j) == direction(k), "projected difference")
                if project and delta:
                    require(direction(j) != direction(k), "direction forgets order")
                count += int(j != k)
    require(count == 24*20*25*25, "order count")
    print(f"DECISIVE: unequal ordered outputs={count} projected differences=0")
    fix = [sum(i == actions[g][i] for i in lifts) for g in [(1, 0, 0), (0, 4, 0)]]
    require(fix == [5, 0], "exchange obstruction")
    print("DECISIVE: fixed lifts u=5 inverse-v=0")
    for x, y, z in actions:
        for k in range(1, 5):
            r = k*k % 5
            for i, j in lifts:
                ip, jp = actions[x, y, z][i, j]
                Y, Z, Yp, Zp = j//5, i//5, jp//5, ip//5
                # F |Y;r> = zeta^(3rY) |kY-2k>. Compare one term at a time.
                require((k*Yp-2*k - (k*Y-2*k+k*y)) % 5 == 0, "shift")
                left = -r*Z + r*Zp + 3*r*Yp
                right = 3*r*Y + r*(z+2*x+3*y) + k*x*(k*Y-2*k)
                require((left-right) % 5 == 0, "phase transport")
    print("DECISIVE: all four basis maps verified term by term on 25 lifts")


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--directions-only"]), "arguments")
    verify(len(sys.argv) > 1)
