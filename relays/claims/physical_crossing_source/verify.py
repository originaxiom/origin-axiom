"""Producer controls for a shared, fluctuating crossing record. No input files."""
from fractions import Fraction as F
from itertools import product
from math import factorial
import sys


def check(cond, message):
    if not cond:
        print("FAILED:", message)
        raise SystemExit(1)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def meet(mat, x):
    return tuple(dot(row, x) for row in mat)


def energy(mat, n, self_term=False):
    # Count unordered pairs directly, without a quadratic matrix convention.
    cross = sum(mat[i][j] * n[i] * n[j] for i in range(3) for j in range(i))
    same = sum(mat[i][i] * n[i] * (n[i] - 1) // 2 for i in range(3))
    return cross + same + (sum(mat[i][i] * n[i] for i in range(3)) // 2 if self_term else 0)


def base_weight(mat, n, self_term=False):
    return F(1, (1 << energy(mat, n, self_term)) *
             factorial(n[0]) * factorial(n[1]) * factorial(n[2]))


def shells(d):
    return [(i, j, d-i-j) for i in range(d+1) for j in range(d+1-i)]


def insertions(mat, self_term):
    # Compare coefficients before dividing by the partition function.
    layer = [[(n, base_weight(mat, n, self_term)) for n in shells(d)] for d in range(10)]
    for i, a in enumerate(mat):
        extra = mat[i][i] // 2 if self_term else 0
        for d in range(1, 10):
            direct = sum(w * n[i] for n, w in layer[d])
            first = sum(w / (1 << (dot(a, n) + extra)) for n, w in layer[d-1])
            check(direct == first, "single insertion")
            if d < 2:
                continue
            for j, b in enumerate(mat):
                both = sum(w * n[i] * (n[j] - int(i == j)) for n, w in layer[d])
                shift = extra + (mat[j][j] // 2 if self_term else 0) + mat[i][j]
                pair = sum(w / (1 << (dot(a, n) + dot(b, n) + shift))
                           for n, w in layer[d-2])
                check(both == pair, "two copies, with their mutual contact")


def shared(mat, erase):
    # At total count d the sum is bounded by 3^d/d!, including all tilts.
    # Tail d>D bounded by its first term times a geometric series.
    D = 16
    a = mat[0]
    weights = [(base_weight(mat, n), F(1, 1 << dot(a, n)))
               for d in range(D+1) for n in shells(d)]
    tail = F(3**(D+1), factorial(D+1)) / (1 - F(3, D+2))
    z = sum(w for w, _ in weights)
    one = sum(w * u for w, u in weights)
    two = sum(w * u**2 for w, u in weights)
    lo = two / (z + tail) - ((one + tail) / z)**2
    hi = (two + tail) / z - (one / (z + tail))**2
    check(0 < lo < hi < 1, "uncapped shared-record gap")
    # A tagged double traversal has no mutual cost with itself.
    # Compute the second reading via a separately normalised tilted distribution.
    def next_reading(law):
        return sum(w * u for w, u in law) / sum(w for w, _ in law)
    first = next_reading(weights)
    second = next_reading(weights if erase else [(w*u, u) for w, u in weights])
    check(lo <= first*second - first**2 <= hi, "lost the conditional second reading")
    check(first*second == two/z, "tilted product on common prefix")
    fixed = [(F(1), F(1, 8))]
    check(next_reading(fixed)**2 == sum(w*u*u for w, u in fixed), "fixed control")
    scale = 10**6
    print("DECISIVE: full shared minus refreshed weight in millionths",
          lo*scale // 1, hi*scale // 1 + 1)


def moment(n, degree):
    # Poisson moments via x^(r+1) = x x^r and Poisson size bias.
    values = [1]
    from math import comb
    for r in range(degree):
        values.append(n * sum(comb(r, j) * values[j] for j in range(r+1)))
    return values[-1]


def series(mat, N):
    # Direct Taylor coefficients of E[(n_i/N) exp(-k E/N)] / E[exp(-k E/N)].
    # Ordered products of off-diagonal edges. No insertion or covariance used.
    edges = [(i, j) for i in range(3) for j in range(i)]
    def coefficient(deg, tagged=None):
        total = 0
        for group in product(edges, repeat=deg):
            powers = [int(i == tagged) for i in range(3)]
            term = 1
            for i, j in group:
                powers[i] += 1
                powers[j] += 1
                term *= mat[i][j]
            for p in powers:
                term *= moment(N, p)
            total += term
        return F((-1)**deg * total, factorial(deg) * N**(deg + int(tagged is not None)))
    z = [coefficient(d) for d in range(3)]
    first = [coefficient(1, i) - z[1] for i in range(3)]
    second = [coefficient(2, i) - z[2] - first[i] * z[1] for i in range(3)]
    check(z[0] == 1 and all(coefficient(0, i) == 1 for i in range(3)), "constant")
    s = meet(mat, (1, 1, 1))
    check(tuple(-x for x in first) == s, "linear response")
    rest = [a + F(b*b, 2) for a, b in zip(meet(mat, s), s, strict=True)]
    extra = tuple(2*N*(second[i] - rest[i]) for i in range(3))
    change = meet(mat, extra)
    check(extra == (5, 2, 5) and change == (12, 10, 12), "Poisson correction")
    check(s[0]*change[1] != s[1]*change[0], "not a change of unit")
    # Cumulant of a tracer in the free reference, via its raw second moment.
    def cumulant(row):
        raw = sum(row[i]*row[j]*moment(N, 2) if i == j else row[i]*row[j]*N**2
                  for i in range(3) for j in range(3))
        return F(raw - (sum(row)*N)**2, N)
    check(tuple(map(cumulant, mat)) == extra, "independent free covariance")
    check(cumulant(tuple(2*x for x in mat[0])) == 4*extra[0], "quadratic lap")
    print("DECISIVE: N", N, "twice N times count and size excess", *extra, *change)


def main():
    check(sys.argv[1:] in ([], ["--erase"]), "unexpected argument")
    slopes = ((1, 0), (0, 1), (1, 2))
    simple = tuple(tuple(abs(a*d-b*c) for c, d in slopes) for a, b in slopes)
    diagonal = ((2, 1, 2),) + simple[1:]
    for mat, self_term in ((simple, False), (diagonal, False), (diagonal, True)):
        insertions(mat, self_term)
    print("DECISIVE: factorial insertion through degree 9 both conventions")
    shared(simple, bool(sys.argv[1:]))
    for N in (1, 2, 7):
        series(simple, N)


if __name__ == "__main__":
    main()
