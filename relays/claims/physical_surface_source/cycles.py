"""Direct connected graphs vs. resummed cycles, in a formal vertex marker."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, prod
import sys

Z = [1, 2]
A = [[2, 1], [1, 4]]
M = 5


def connected(n, edges):
    seen = {0}
    for _ in range(n):
        for i, j in edges:
            if i in seen or j in seen:
                seen.update((i, j))
    return len(seen) == n


def direct(n):
    tree = correction = extra = Q(0)
    for degree in (n-1, n):
        for edges in combinations(list(combinations(range(n), 2)), degree):
            if not connected(n, edges):
                continue
            for labels in product(range(2), repeat=n):
                b = [A[labels[i]][labels[j]] for i, j in edges]
                weight = Q(prod(Z[i] for i in labels)*prod(-t for t in b), factorial(n))
                if degree == n-1:
                    tree += weight
                    correction -= weight*sum(b)/2
                    extra -= weight*sum(A[i][i] for i in labels)/2
                else:
                    correction += weight
    return tree, correction, extra


def mul(a, b):
    return [sum(a[j]*b[k-j] for j in range(k+1)) for k in range(M+1)]


def rooted():
    # x_i=t z_i exp(-sum A_ij x_j), by the logarithmic derivative.
    x = [[Q(0)]*(M+1) for _ in Z]
    for i in range(2):
        x[i][1] = Q(Z[i])
    for n in range(2, M+1):
        for i in range(2):
            x[i][n] = -sum(k*x[i][n-k]*A[i][j]*x[j][k]
                           for k in range(1, n) for j in range(2))/(n-1)
    return x


def main(wrong):
    x = rooted()
    cycles = [Q(0)]*(M+1)
    for m in range(2, M+1):
        for labels in product(range(2), repeat=m):
            term = [Q((-1)**m, 2*m)] + [Q(0)]*M
            for j, i in enumerate(labels):
                term = [a*A[labels[j-1]][i] for a in mul(term, x[i])]
            cycles = [a+b for a, b in zip(cycles, term, strict=True)]
    for n in range(1, M+1):
        tree, distinct, self_extra = direct(n)
        extra = -sum(x[i][n]*A[i][i] for i in range(2))/2
        if (tree*n != sum(v[n] for v in x)
                or distinct != cycles[n] + (extra if wrong else 0)
                or self_extra != extra):
            print("FAILED: tree, distinct or self term at degree", n)
            return 1
        print("DECISIVE: vertices", n, "tree, distinct correction, self extra",
              tree, distinct, self_extra)
    return 0


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self"]):
        raise SystemExit(2)
    raise SystemExit(main(bool(sys.argv[1:])))
