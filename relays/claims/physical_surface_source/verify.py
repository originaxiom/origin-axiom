"""Exact controls for the proposed scalar reduction. No external files."""
from fractions import Fraction as Q
from itertools import permutations
from math import prod
import sys


def require(test, why):
    if not test:
        print("FAILED:", why)
        raise SystemExit(1)


def mat(n, f):
    return [[Q(f(i, j)) for j in range(n)] for i in range(n)]


def diag(v):
    return mat(len(v), lambda i, j: v[i] if i == j else 0)


def add(a, b):
    return mat(len(a), lambda i, j: a[i][j] + b[i][j])


def scale(c, a):
    return mat(len(a), lambda i, j: c * a[i][j])


def mul(a, b):
    return mat(len(a), lambda i, j: sum(x*y[j] for x, y in zip(a[i], b, strict=True)))


def vec(a, v):
    return [sum(x*y for x, y in zip(r, v, strict=True)) for r in a]


def eye(n):
    return diag([1]*n)


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def inverse(a):
    n = len(a)
    m = [[Q(x) for x in row] + r for row, r in zip(a, eye(n), strict=True)]
    for i in range(n):
        sel = next(j for j in range(i, n) if m[j][i])
        m[sel], m[i] = m[i], m[sel]
        m[i] = [u/m[i][i] for u in m[i]]
        for j in range(n):
            if i != j:
                m[j] = [v-m[j][i]*u for u, v in zip(m[i], m[j], strict=True)]
    out = [row[n:] for row in m]
    require(mul(a, out) == eye(n), "inverse")
    return out


def det(a):
    # Leibniz determinant, independent of the inverse routine.
    out = Q(0)
    for p in permutations(range(len(a))):
        inv = sum(x > y for i, x in enumerate(p) for y in p[i+1:])
        out += (-1)**inv * prod(a[i][j] for i, j in enumerate(p))
    return out


def response(t):
    return mul(mul(t, t), inverse(add(eye(len(t)), t)))


def counts():
    roots = [Q(1, 2), Q(1, 3), Q(2, 5)]
    x = [r*r for r in roots]
    s = diag(roots)
    k = Q(1, 3)
    a = scale(k, [[0, 1, 2], [1, 0, 1], [2, 1, 0]])
    t = mul(s, mul(a, s))
    h = add(diag([1/v for v in x]), a)
    r = mul(a, mul(inverse(h), a))
    # Work in the similar nonsymmetric matrix D kI. Its ith row scales.
    m = mul(diag(x), a)
    b = add(eye(3), m)
    v = [2, -1, 3]
    value = Q(0)
    for i in range(3):
        row_change = b.copy()
        row_change[i] = m[i]
        d = (m[i][i]-det(row_change)/det(b))/2
        require(d == x[i]*r[i][i]/2 == response(t)[i][i]/2, "count derivative")
        value += d*v[i]
    require(value != 0, "nontrivial count fixture")
    print("DECISIVE: count derivative", value)


def projection():
    t = [[0, Q(1, 2)], [Q(1, 2), 0]]
    proj = [[Q(1, 2)]*2 for _ in range(2)]
    full = response(t)
    part = response(mul(proj, mul(t, proj)))
    a, b = trace(full)/2, trace(part)/2
    require((a, b) == (Q(1, 3), Q(1, 12)), "projection order")
    inv = inverse(add(eye(2), t))
    def seen(matrix):
        return sum(vec(inv, [matrix[i][i]/2 for i in range(2)]))
    require(seen(full) == 4*seen(part) != 0, "difference visible after screening")
    print("DECISIVE: all modes versus projected", a, b)


def minors(lap, w, f):
    # Polynomial det(L+t W) expanded along the selected diagonal entries.
    # Differentiate the area factors w_i -> exp(2 f_i u) w_i at u=0.
    n = len(w)
    c, d = [Q(0)]*(n+1), [Q(0)]*(n+1)
    for mask in range(1 << n):
        take = [i for i in range(n) if (mask >> i) & 1]
        rest = [i for i in range(n) if i not in take]
        term = prod(w[i] for i in take)*det([[lap[i][j] for j in rest] for i in rest])
        c[len(take)] += term
        d[len(take)] += 2*sum(f[i] for i in take)*term
    require(c[0] == 0 and c[1] > 0, "one zero root")
    def at_two(poly):
        return sum(v*(2**i) for i, v in enumerate(poly))
    # F = c2/c1 - log(det(L+2W)/(2 c1))/2.
    return ((d[2]*c[1]-c[2]*d[1])/c[1]**2
            - (at_two(d)/at_two(c)-d[1]/c[1])/2)


def surface_fixture(include_zero):
    n = 4
    lap = mat(n, lambda i, j: 0)
    for i, weight in enumerate([1, 2, 4]):
        lap[i][i] += weight
        lap[i+1][i+1] += weight
        lap[i][i+1] = lap[i+1][i] = -Q(weight)
    w = [1, 2, 3, 1]
    op = mul(inverse(diag(w)), lap)
    p = mat(n, lambda i, j: Q(w[j], sum(w)))
    t = scale(2, inverse(add(op, p)))
    if not include_zero:
        t = add(t, scale(-2, p))
    r = response(t)
    q = [r[i][i]/w[i] for i in range(n)]
    for f in eye(n) + [[1]*n, [1, -2, 3, -1]]:
        require(minors(lap, w, f) == sum(w[i]*f[i]*q[i] for i in range(n)),
                "independent local determinant variation")
    require(min(q) > 0 and len(set(q)) > 1, "nonuniform positive density")
    require(mul(t, p) == mat(n, lambda i, j: 0), "constants removed")
    print("DECISIVE: density", *q)
    m = add(op, scale(2, eye(n)))
    u = vec(inverse(m), q)
    require(vec(m, u) == q, "return")
    require(2*sum(x*y for x, y in zip(w, u, strict=True)) == trace(r), "area")
    # A changed continuation of the metric has linear map Id + (op+2)/3.
    a = add(eye(n), scale(Q(1, 3), m))
    q2 = vec(a, q)
    for f in eye(n):
        require(minors(lap, w, vec(a, f)) == sum(w[i]*f[i]*q2[i] for i in range(n)),
                "continued derivative")
    require(any(q[i]*q2[0] != q2[i]*q[0] for i in range(n)), "more than rescaling")
    require(vec(inverse(m), q2) == [u[i]+q[i]/3 for i in range(n)], "changed return")
    print("DECISIVE: coincident base different return", u[0], u[0]+q[0]/3)


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--include-zero"]), "unexpected argument")
    counts()
    projection()
    surface_fixture(bool(sys.argv[1:]))
