"""Exact producer controls for the free ground current. No external inputs."""
from collections import Counter
from itertools import product
from fractions import Fraction
import sys


def require(ok, msg):
    if not ok:
        sys.exit("FAIL: " + msg)


def weights(m, n):
    # In F25 write z=a+b*d, d^2=2. Use 2*(m-2dn)*z^2 under the trace.
    reps = {(min((a, b), (-a % 5, -b % 5))) for a, b in product(range(5), repeat=2)}
    return Counter(4*(m*(a*a+2*b*b) - 8*n*a*b) % 5 for a, b in reps)


def character(m, n):
    w = weights(m, n)
    require(w[1] == w[4] and w[2] == w[3] and w[0] % 2 == 1, "rotation planes")
    planes = [0]*((w[0]-1)//2)+[1]*w[1]+[2]*w[2]
    require(len(planes) == 6, "thirteen")
    v = Counter(sum(3*s*x for s, x in zip(signs, planes)) % 5
                for signs in product((-1, 1), repeat=6))
    require(v[1] == v[2] == v[3] == v[4], "non-rational trace")
    return v[0]-v[1]


def characters():
    table = {}
    for m, n in product(range(5), repeat=2):
        norm = (m*m-8*n*n) % 5
        c = character(m, n)
        require(c == (64 if norm == 0 else -1 if norm in (1, 4) else 4),
                "character disagrees with norm test")
        table[m, n] = c
    require(Counter(table.values()) == {64: 1, -1: 12, 4: 12}, "residue count")
    print("DECISIVE: 25 full spin traces by half-weights and norm give 64 once, -1 twelve, 4 twelve")
    return table


def sheet(erase):
    # J has eigenvalues i and -i.  Return traces of J times the sheet power.
    def multiply(a, b):
        return (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3],
                a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3])
    eye, j = (1, 0, 0, 1), (0, 1, -1, 0)
    op = eye if erase else j
    tr = []
    for _ in range(4):
        q = multiply(j, eye)
        tr.append(q[0]+q[3])
        eye = multiply(op, eye)
    require(tr == [0, -2, 0, 2], "spectator insertion lost the sheet")
    for eta, m, n in product((-1, 1), range(4), range(2)):
        insertion = tr[m]*(-1)**n     # central factor in longitude
        spin = eta**m*(-1)**n         # extending spin
        require(spin*insertion == eta*tr[m], "peripheral signs")
        require(tr[-m % 4] == -tr[m], "inverse path")
    print("DECISIVE: 16 spin and longitude checks, inverse insertion reverses, longitude signs cancel")
    return tr


def sum_box(table, tr):
    # Quantize each term outwards, then add a proved bound for all omitted shells.
    nmax, scale = 512, 10**12
    lower = upper = 0
    for m in range(-nmax, nmax+1):
        for n in range(-nmax, nmax+1):
            if not (m or n):
                continue
            a = scale*m*table[m % 5, n % 5]*(-tr[m % 4]//2)
            den = (m*m+12*n*n)**2
            lower += a//den
            upper -= (-a)//den
    require(0 <= upper-lower <= (2*nmax+1)**2-1, "directed rounding")
    # Bound each residue by 4 plus 60 on the sublattice 5 Z^2.
    # Each max-norm shell of radius k has 8k points and summand without
    # character at most 1/k^3. Dilating by five costs 1/125.
    error = Fraction(32, nmax) + Fraction(480, 125*(nmax//5))
    lo = Fraction(lower, scale)-error
    hi = Fraction(upper, scale)+error
    print(f"DECISIVE: box sum times {scale} in [{lower},{upper}], absolute tail <= {error}")
    require(hi < 0 or lo > 0, "unresolved full lattice sign")
    a, b = (-2*hi, -2*lo)
    print(f"DECISIVE: pi^2 times scaled current for positive spin in [{a},{b}], opposite spin negates it")


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--erase-sheet"]), "arguments")
    sum_box(characters(), sheet(bool(sys.argv[1:])))
