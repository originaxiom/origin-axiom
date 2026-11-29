"""Exact bilateral C3 projectors in the regular representation. No bundle frames."""
from array import array
from collections import Counter
import sys


def compose(f, g):
    return tuple(f[i] for i in g)


def inverse(g):
    out = [0] * len(g)
    for i, j in enumerate(g):
        out[j] = i
    return tuple(out)


def orbit_generators(n):
    def cycle(v):
        return v[1], v[2], v[0]

    def involution(v):
        x, y, z = v
        return y, x, (x*y-z) % n

    points = [(3, 3, 3)]
    index = {points[0]: 0}
    for v in points:
        for u in (cycle(v), involution(v)):
            if u not in index:
                index[u] = len(points)
                points.append(u)
    return tuple(index[cycle(v)] for v in points), tuple(index[involution(v)] for v in points)


def check(n, changed):
    c, s = orbit_generators(n)
    identity = tuple(range(len(c)))
    powers = [identity, c, inverse(c)]
    group = [identity]
    key = lambda g: array('H', g).tobytes()
    index = {key(identity): 0}
    left = []
    for g in group:
        row = []
        for f in (c, s):
            h = compose(f, g)
            k = key(h)
            if k not in index:
                index[k] = len(group)
                group.append(h)
            row.append(index[k])
        left.append(row)
    if len(group) != 3*len(c):
        return False
    # Left C^a sigma C^b for the two cyclic triples of moves.
    moves = []
    for i in range(len(group)):
        neighbours = []
        for a,b in ((0,1),(0,2),(1,0),(2,0),(1,1),(2,2)):
            j = i
            for _ in range(b):
                j = left[j][0]
            j = left[j][1]
            for _ in range(a):
                j = left[j][0]
            neighbours.append(j)
        moves.append(neighbours)
    # Tr(L_(C^a h) R_(C^b)) counts g with h = C^-a g C^-b g^-1.
    tables = [[Counter() for _ in range(3)] for _ in range(3)]
    for g in group:
        gi = inverse(g)
        for b in range(3):
            conjugate = compose(g, compose(powers[-b], gi))
            for a in range(3):
                tables[a][b][index[key(compose(powers[-a], conjugate))]] += 1
    walk = [1] + [0]*(len(group)-1)
    moments = [[] for _ in range(3)]
    degree = len(c)//3-1
    # Compare the larger sector with the direct sum of a smaller sector
    # and the three proposed roots. Newton needs the larger dimension.
    for r in range(degree+4):
        tr = [[sum(count*walk[i] for i,count in tab.items()) for tab in row] for row in tables]
        for j in range(3):
            common = []
            for q in range(3):
                coeff = [0,0,0]
                for a in range(3):
                    for b in range(3):
                        coeff[(-a*q-b*j)%3] += tr[a][b]
                divisor = 9*(2**r if q == 0 else 1)
                value, rem = divmod(coeff[0]-coeff[2], divisor)
                if rem or coeff[1] != coeff[2]:
                    return False
                if q == ((j+1)%3 if changed else j):
                    value -= 0**r + 3**r + (-3)**r
                common.append(value)
            if len(set(common)) != 1 or (r == 0 and common[0] != degree):
                return False
            moments[j].append(common[0])
        walk = [sum(walk[k] for k in neighbours) for neighbours in moves]
    if n == 81:
        multiplicities = []
        for trace in moments:
            coeffs = [1]
            for k in range(1, degree+1):
                h, rem = divmod(-sum(coeffs[k-i]*trace[i] for i in range(1,k+1)),k)
                if rem:
                    return False
                coeffs.append(h)
            # Strip every copy of the irreducible signed ninth-root cubic.
            power = 0
            while len(coeffs) >= 4:
                remainder = coeffs[:]
                quotient = []
                for i in range(len(coeffs)-3):
                    h = remainder[i]
                    quotient.append(h)
                    remainder[i+2] += 3*h
                    remainder[i+3] -= h
                if any(remainder[-3:]):
                    break
                coeffs = quotient
                power += 1
            multiplicities.append(power)
        if min(multiplicities) < 1:
            return False
        print("DECISIVE: signed ninth-root multiplicities in each common bundle core", *multiplicities)
    print("DECISIVE: modulus",n,"group order",len(group),"common degree per bundle",degree,
          "marker roots -3 0 3 in matching sector; power sums through degree",degree+3)
    return True


if __name__ == '__main__':
    if not all(check(n, '--shift' in sys.argv) for n in (27,81)):
        print("FAIL sector dimensions, moments or signed cubic")
        sys.exit(1)
