"""M66. Exact local checks. Coefficients at a point, never a test of global existence."""
from fractions import Fraction as F
import sys


def ricci(g, signs):
    # g[i][j] indexed by sorted tuples of variable indices is a Taylor polynomial.
    # At the evaluation point the metric must be diagonal with entries +/-1.
    I = range(len(g))

    def d(i, j, *xs):
        return g[i][j].get(tuple(sorted(xs)), 0) * (2 if len(xs) == 2 and xs[0] == xs[1] else 1)

    for i in I:
        for j in I:
            if d(i, j) != (signs[i] if i == j else 0) or g[i][j] != g[j][i]:
                raise ValueError("invalid point metric")

    def low(a, b, c, *xs):
        return F(d(a, b, c, *xs) + d(a, c, b, *xs) - d(b, c, a, *xs), 2)

    C = {(a, b, c): signs[a]*low(a, b, c) for a in I for b in I for c in I}

    def dc(a, b, c, x):
        return signs[a]*(low(a, b, c, x) - sum(d(a, j, x)*C[j,b,c] for j in I))

    def R(i, j):
        return sum(dc(k,i,j,k) - dc(k,i,k,j) +
                   sum(C[k,k,l]*C[l,i,j] - C[k,j,l]*C[l,i,k] for l in I) for k in I)

    return [[R(i, j) for j in I] for i in I]


def product(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            if len(i+j) <= 2:
                ij = tuple(sorted(i+j))
                out[ij] = out.get(ij, 0) + x*y
    return out


def add(a, b):
    return {k: a.get(k, 0)+b.get(k, 0) for k in set(a)|set(b)}


def local(q, t, wrong):
    # gamma = dx0^2 + exp(2 x0)(dx1^2+dx2^2), alpha = (1+2x0)dx1 - 3dx2
    n = q+3
    g = [[{} for _ in range(n)] for _ in range(n)]
    f = {(): 1, **{(j,j): 1 if wrong else -1 for j in range(3, n)}}
    for i in range(3):
        g[i][i] = product(f, {():1} if i == 0 else {():1, (0,):2, (0,0):2})
    for i in range(q):
        a = (i ^ 1)+3
        b = t if i % 2 else -t
        row = {1: {(a,):b, (0,a):2*b}, 2: {(a,):-3*b}, i+3: {():1}}
        for j in row:
            for k in row:
                g[j][k] = add(g[j][k], product(row[j], row[k]))
    R = ricci(g, [1]*n)
    for i in range(n):
        for j in range(n):
            expected = (q-2 if i < 3 else 3) if i == j else 0
            if R[i][j] != expected:
                raise ValueError(f"model Ricci[{i},{j}] = {R[i][j]}, expected {expected}")


def ray(A, B, l, m):
    # exp(2 A z + B z^2) times plain product with f^2 = exp(2 l z + m z^2).
    # z index 4. Derivative of the radial screen uses affine parameter.
    s = [-1]+[1]*7
    g = [[{} for _ in s] for _ in s]
    for i in range(8):
        a, b = (A+l, B+m) if i >= 5 else (A, B)
        g[i][i] = product({():s[i], (4,):2*a*s[i], (4,4):(b+2*a*a)*s[i]},
                          {():1, (5,):2, (5,5):2} if i >= 6 else {():1})
    R = ricci(g, s)
    H = R[0][0]+2*R[0][5]+R[5][5]
    line = R[0][0]+2*R[0][4]+R[4][4]
    if H != -2-m-(6*A+3*l)*l:
        raise ValueError("history identity")
    if line+(6*B+3*m-2*A*(6*A+3*l))+3*A*A+3*(A+l)**2:
        raise ValueError("screen identity")


def radial(q, b):
    # Compare to flat space with normal radius one and u'=-1, u''=-b.
    # Direct Taylor metric at that point, including quadratic gradient terms.
    n = q+3
    e = {():1, (3,):-2, (3,3):2-b, **{(i,i):-1 for i in range(4,n)}}
    R = ricci([[e if i == j else {} for j in range(n)] for i in range(n)], [1]*n)
    for i in range(n):
        linear = R[i][i] + (0 if i == 3 else n-2)
        expected = q-1+b + (n-2)*(b if i == 3 else int(i > 3))
        if linear != expected or linear <= 0:
            raise ValueError(f"return direction {i}, leading coefficient {linear}, need positive")


def main(mode):
    for args in ((0,0,0,0), (1,2,3,4), (-2,3,1,-5), (2,0,-3,7)):
        ray(*args)
    print("Rays: four exact jets, both contractions agree")
    for q in (4,6):
        for t in (0,1,7):
            local(q,t,mode == "--flip")
    print("Local: six exact Ricci tensors including off-diagonal entries agree")
    for q in (4,6):
        for b in (1,0,-1 if mode == "--fast" else -F(q-1,2*(q+2))):
            radial(q,b)
    print("Return: six exact jets agree, all leading directions positive")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--flip"], ["--fast"]):
        raise SystemExit("unexpected arguments")
    try:
        main(next(iter(sys.argv[1:]), ""))
    except ValueError as exc:
        raise SystemExit("FAIL: "+str(exc))
