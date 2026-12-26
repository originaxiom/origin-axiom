"""All closed odd runs of L and F (F = L then swap): the signs on the records that the turn keeps, and whether a reversal of the run keeps them. Exact, by whole numbers.   pairs.py NMAX"""
import sys, itertools
from collections import defaultdict
def mul(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
def inv(A): (a, b), (c, d) = A; e = a * d - b * c; return ((d * e, -b * e), (-c * e, a * e))
L, P, I, J = ((1, 1), (0, 1)), ((0, 1), (1, 0)), ((1, 0), (0, 1)), ((0, 1), (-1, 0)); F = mul(L, P); LET = {"L": L, "F": F}
def act(r):
    M = I
    for c in r: M = mul(M, LET[c])
    return M
def neck(r): return min(r[i:] + r[:i] for i in range(len(r)))
neg = lambda A: tuple(tuple(-x for x in y) for y in A)
def backs(r):
    """motions g of the records with g M 1/g = M turned back (up to the half turn), one for each way in which the run reads the same backwards"""
    n, out = len(r), set(); M = act(r); Mi = inv(M)
    # turned over (transposed) the run reads backwards: L^t = P L P, F^t = F = P (L^t) ... so M^t = the product of the turned letters in the other order
    LT = {"L": mul(mul(P, L), P), "F": mul(P, mul(mul(P, L), P))}                        # F^t = (L P)^t = P L^t
    # M^t = LT[r_n] ... LT[r_1]; J M^t 1/J = det M times 1/M
    A = I
    for i in range(n):
        # word begun after i letters
        for S in (I, P, L, mul(P, L), mul(L, P), F, inv(F), inv(L)):
            K = mul(A, S); Q = mul(mul(inv(K), M), K); T = tuple(zip(*M))
            if Q == T: g = mul(J, inv(K)); assert mul(mul(g, M), inv(g)) in (Mi, neg(Mi)); out.add(tuple(tuple(x % 2 for x in y) for y in g))
        A = mul(A, LET[r[i]])
    return out
def keeps(c, g): return tuple(sum(c[i] * g[i][j] for i in (0, 1)) % 2 for j in (0, 1)) == c
SIGNS = ((0, 1), (1, 0), (1, 1))
def told(r):
    """signs the turn keeps; those that no reversal keeps"""
    M = tuple(tuple(x % 2 for x in y) for y in act(r)); own = neck(r[::-1]) == neck(r); B = backs(r); assert own == bool(B), (r, own, B); k = [c for c in SIGNS if keeps(c, M)]; return k, [c for c in k if not any(keeps(c, g) for g in B)], own
if __name__ == "__main__":
    for r in ("LFLFFFF", "LFLFLFFF", "FLFLFLLL", "FFFFFL", "LLFLLFLF", "LLFLFFFF", "LLFFLFFF", "LLFLLFLLF", "LFLFFLLFF"): k, f, own = told(r); print(r, "own reverse" if own else "not", "| kept by the turn:", *["%d%d" % c for c in k], "| kept by no reversal:", *["%d%d" % c for c in f])
