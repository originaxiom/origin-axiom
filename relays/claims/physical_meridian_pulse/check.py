"""Exact algebra checks only. Complex scalars use integer pairs."""
from collections import Counter
from itertools import product, combinations
import sys


def require(ok, msg):
    if not ok:
        sys.exit('FAIL: ' + msg)


def spectrum(erase):
    # Tr(2*(a+b*d)^2) in F5, d^2 = 2. Pair real rotations without
    # choosing a simultaneous longitude eigenbasis.
    labels = {(min((a, b), ((-a) % 5, (-b) % 5))) for a, b in product(range(5), repeat=2)}
    weights = Counter(4*(a*a + 2*b*b) % 5 for a, b in labels)
    require(weights == {0: 1, 1: 3, 2: 3, 3: 3, 4: 3}, 'vector characters')
    chars = Counter({0: 1})
    for k in (1, 2):
        for _ in range(weights[k]):
            # The order-five lift uses half-exponents in Z/5.
            update = Counter()
            for a, n in chars.items():
                for sign in (-1, 1):
                    update[(a + 3*sign*k) % 5] += n
            chars = update
    require([chars[j] for j in range(5)] == [12, 13, 13, 13, 13], 'spin weights')
    base = [4*k for k, count in chars.items() for _ in range(count)]
    for spin in (0, 10):
        for direction in (1, -1):
            def powers(n, sheet):
                return Counter((n*(direction*(v + s*5*sheet) + spin)) % 20
                               for v in base for s in (-1, 1))
            require(all(len(powers(n, 0)) > 1 for n in range(1, 5)), 'earlier scalar')
            require(powers(5, 0) == {spin: 128}, 'geometric fifth power')
            require(powers(5, int(not erase)) == {5: 64, 15: 64},
                    'lost the quarter-turn on the odd bundle')
    print('DECISIVE: 128 odd weights, geometric scalar first at 5, joined fifth gives 64+64 quarter-turns')


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def scale(k, x):
    return tuple(k*a for a in x)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def wedge(x, y):
    return tuple(x[j]*y[k]-x[k]*y[j] for j, k in [(1, 2), (2, 0), (0, 1)])


def response():
    # J acts as quarter-turn in an oriented plane.
    J = lambda x: (-x[1], x[0])
    trials = 0
    for x in [(1, 0), (3, 4), (-5, 12)]:
        for spin, direction, orientation, phase in product((-1, 1), repeat=4):
            # Reflecting the frame also reflects the detector generator.
            frame = lambda v: (v[0], orientation*v[1])
            detector = lambda v: scale(orientation, J(v))
            real = frame(x)
            def charge(u, v):
                # (u+i v)^* iJ (u+i v)
                return dot(v, detector(u))-dot(u, detector(v))
            g = frame(scale(spin, x))
            j = frame(scale(spin*direction, J(x)))
            require(charge(real, scale(phase, g)) == 0, 'geometric charge')
            require(charge(real, scale(phase, j)) == 2*phase*spin*direction*dot(x, x),
                    'lost relative phase or detector')
            require(charge(add(real, j), (0, 0)) == charge(real, (0, 0)) == 0, 'control')
            trials += 1
    print(f'DECISIVE: {trials} transported plane tests, normalized absolute response 0 versus 2')


def currents():
    basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    grid = basis + [(0, 0, 0), (2, -1, 3)]
    norm = lambda v: dot(v, v)
    def vertex(a, b, c, d, h):
        # Hermitian product of (a+i b) with i ad_h (c+i d)
        r, s = scale(-1, wedge(h, d)), wedge(h, c)
        return dot(a, r)+dot(b, s), dot(a, s)-dot(b, r)
    count = 0
    for a, b, c, d in product(grid, repeat=4):
        rho2 = spatial2 = 0
        for h in basis:
            uu = vertex(a, b, a, b, h)[0]
            vv = vertex(c, d, c, d, h)[0]
            re, im = vertex(a, b, c, d, h)
            rho2 += (uu+vv)**2
            spatial2 += (uu-vv)**2 + 4*(re*re+im*im)
        brackets = sum(norm(wedge(x, y)) for x, y in combinations((a, b, c, d), 2))
        extra = norm(add(wedge(a, d), wedge(b, c))) + norm(add(wedge(a, c), scale(-1, wedge(b, d))))
        require(spatial2 == 4*brackets == rho2 + 4*extra, 'Pauli bracket identity')
        count += 1
    print(f'DECISIVE: {count} full current tests, spatial norm bounds temporal norm')


def null_lines():
    # Five times I+n.sigma for directions in the xz plane.
    det = lambda u, v: u[0]*v[1]-u[1]*v[0]
    for sign in (-1, 1):
        lines = []
        for x, z in [(0, 5), (3, 4)]:
            cols = [(5+sign*z, sign*x), (sign*x, 5-sign*z)]
            require(not det(*cols) and any(v != (0, 0) for v in cols), 'null rank')
            lines.append(next(v for v in cols if v != (0, 0)))
        require(det(*lines) and not det(lines[0], lines[0]), 'span')
    print('DECISIVE: null lines span two components with distinct directions and one when coincident')


if __name__ == '__main__':
    require(sys.argv[1:] in ([], ['--erase-sheet']), 'arguments')
    spectrum(bool(sys.argv[1:]))
    response()
    currents()
    null_lines()
