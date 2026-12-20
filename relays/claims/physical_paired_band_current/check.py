"""Producer checks for the paired spectral current. Exact integers only."""
from collections import Counter
from itertools import product
import sys


def require(test, message):
    if not test:
        sys.exit("FAIL: " + message)


def matmul(a, b):
    return tuple(tuple(sum(l*r for l, r in zip(row, col)) for col in zip(*b)) for row in a)


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def peripheral():
    # Action on Z[t]/(t^2-t+1) using column vectors. Blocks are two by two.
    i = ((1, 0), (0, 1))
    t = ((0, -1), (1, 1))
    z = ((0, 0), (0, 0))
    neg = lambda a: tuple(tuple(-v for v in row) for row in a)
    blocks = lambda a, b, c, d: tuple(x+y for x, y in zip(a+c, b+d))
    matrices = dict(a=blocks(i, i, z, i), A=blocks(i, neg(i), z, i),
                    b=blocks(i, z, t, i), B=blocks(i, z, neg(t), i))
    w = blocks(i, z, z, i)
    for letter in "bABaaBAb":
        w = matmul(w, matrices[letter])
    d = tuple(tuple(2*x-y for x, y in zip(r, s)) for r, s in zip(t, i))
    require(matmul(d, d) == ((-3, 0), (0, -3)), "cusp discriminant")
    twice = tuple(tuple(2*x for x in r) for r in d)
    require(w == blocks(neg(i), twice, z, neg(i)), "peripheral word")
    print("DECISIVE: longitude -U(-2 delta), delta squared -3, squared translation ratio 12")


def spin_character():
    # Recover opposite pairs without assuming their multiplicities.
    reps = {(min((x, y), (-x % 5, -y % 5))) for x, y in product(range(5), repeat=2)}
    wt = Counter((4*x*x + 8*y*y) % 5 for x, y in reps)
    require(wt[0] == 1 and all(wt[k] == wt[5-k] for k in (1, 2)), "opposite pairs")
    axes = tuple(k for k in (1, 2) for _ in range(wt[k]))
    mult = Counter(3*sum(x*y for x, y in zip(axes, signs)) % 5
                   for signs in product((-1, 1), repeat=len(axes)))
    require(sum(mult.values()) == 64 and len({mult[k] for k in range(1, 5)}) == 1,
            "cyclotomic reduction")
    chi = mult[0]-mult[1]
    require(chi == -1, "spin character")
    print("DECISIVE: trace on the geometric 64 at both meridian orientations is -1")
    return chi


def paired(chi, drop):
    # J=i sigma_2, j=J. The spatial vertex sigma_2 tensor iJ equals J tensor J.
    # Half-angle sine 3/5 for displacement / (2 height) = 3/4.
    # Use five times the spin matrix with the denominator left outside.
    eye = ((1, 0), (0, 1))
    turn = lambda a: ((0, a), (-a, 0))
    require(matmul(turn(1), turn(1)) == ((-1, 0), (0, -1)), "spectator lift")
    for spin, sf, vf in product((-1, 1), repeat=3):
        spatial, temporal, geometric = [], [], []
        for direction in (-1, 1):
            a, b = (5, 0) if drop else (4, 3*direction*sf)
            transport = ((a, b), (-b, a))
            h = turn(direction*vf)
            require(a*a+b*b == 25, "spin norm")
            spin_trace = spin*trace(matmul(turn(sf), transport))
            gauge_trace = chi*trace(matmul(turn(vf), h))
            spatial.append(spin_trace*gauge_trace)
            temporal.append(spin*trace(transport)*gauge_trace)
            geometric.append(spin_trace*chi*trace(matmul(turn(vf), eye)))
        require(sum(temporal) == sum(geometric) == 0, "false charge or geometric signal")
        require(spatial == [-12*spin]*2 and sum(spatial) == -24*spin,
                "lost the spin rotation in the inverse pair")
    print("DECISIVE: inverse currents add to absolute 24/5, temporal and geometric spectator sums zero")


def radial():
    # Polynomials in y=tanh(r/2), in ascending powers. delta=2 d/dr.
    def delta(poly):
        out = [0]*(len(poly)+1)
        for k, v in enumerate(poly[1:], 1):
            out[k-1] += k*v
            out[k+1] -= k*v
        return out
    y = [0, 1]
    twice_potential = [-1, 0, 1]  # 2(1+R/4+2(y/2)^2), R=-6
    require(all(a+b == 0 for a, b in zip(delta(y), twice_potential)), "r residual")
    require(delta(delta(y)) == [0]+[2*v for v in twice_potential], "s residual")
    print("DECISIVE: both polynomial residuals vanish for the radial spin heat kernel")


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--drop-spin"]), "arguments")
    peripheral()
    chi = spin_character()
    paired(chi, bool(sys.argv[1:]))
    radial()
