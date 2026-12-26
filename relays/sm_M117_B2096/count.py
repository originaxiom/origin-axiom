"""M117, own count: how many numbers do books have for the fields that B2096's sentence speaks of, and for the others? SU(5) invariants by weights (Weyl), exact by rounding of whole numbers."""
import itertools
import numpy as np
from math import factorial
V = [tuple(int(i == j) for j in range(5)) for i in range(5)]; neg = lambda w: tuple(-x for x in w); add = lambda *w: tuple(map(sum, zip(*w)))
ext = lambda k: [add((0,) * 5, *c) for c in itertools.combinations(V, k)]
def minus(a, b):
    a = list(map(norm, a))
    for w in map(norm, b): a.remove(w)
    return a
norm = lambda w: tuple(x - w[4] for x in w[:4])
tens = lambda a, b: [add(u, v) for u in a for v in b]; bar = lambda a: [neg(w) for w in a]
five, fbar, ten = list(V), bar(V), ext(2); r45 = minus(tens(fbar, ext(2)), five); r15b = minus(tens(fbar, ext(4)), ext(3)); conj = lambda a: [tuple(-x for x in w) for w in a]
S = 13
def arr(ws, scale=1):
    A = np.zeros((2 * S,) * 4)
    for w in ws: w = w if len(w) == 4 else norm(w); A[tuple(scale * x for x in w)] += 1
    return A
sgn = lambda p: round(np.linalg.det(np.eye(5)[list(p)])); rho = (4, 3, 2, 1, 0)
def inv(A): return sum(sgn(p) * A[norm(tuple(rho[p[i]] - rho[i] for i in range(5)))] for p in itertools.permutations(range(5)))
def invariants(ws, top=4):
    p = [None] + [np.fft.fftn(arr(ws, k)) for k in range(1, top + 1)]; h = [np.ones_like(p[1])]
    for n in range(1, top + 1): h.append(sum(p[k] * h[n - k] for k in range(1, n + 1)) / n)
    return [int(round(inv(np.fft.ifftn(h[n]).real))) for n in range(1, top + 1)]
if __name__ == "__main__":
    letters = [norm(w) if len(w) == 5 else w for w in fbar] + r45 + r15b; real = lambda ws: ws + conj(ws); print("letters' scalars: 5-bar, 45, 15-bar:", len(letters), "complex")
    n5 = list(map(norm, five)); n10 = list(map(norm, ten)); n5b = list(map(norm, fbar))
    print("check, the plain theory's 24 and 5, scalars alone, order 1 to 4 (B2089 has 0, 2, 2, 5):", invariants(minus(tens(fbar, five), [(0,) * 5]) + real(n5)))
    L = invariants(real(letters)); print("scalars alone, order 1 to 4: the letters' only:", L)
    places = 3 * [(0, 0, 0, 0)] + real(3 * n10) + real(3 * n5b); A = invariants(real(letters) + places); print("   the whole list of the second reading, the places' three times 1, 10, 5-bar beside them, neutral ones real (B2089 has 3, 33, 233, 2059):", A, "| the places' alone:", invariants(places))
