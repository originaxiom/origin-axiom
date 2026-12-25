"""A shorter proof for B2075, and what else it says. The even half of the exterior algebra of N things is the half-spinor S+ of 2N directions, restricted to SU(N). ch S+ - ch S- = (-1)^N prod 2 sinh(x_i/2) and ch S+ + ch S- = prod 2 cosh(x_i/2),
the second even in x -> -x. So for N odd the part of odd degree m of ch S+ is minus half of that of prod 2 sinh(x_i/2), which begins at degree N with x_1 ... x_N. Checked here in exact numbers."""
import itertools, math
from fractions import Fraction as Q
def trace(x, m): return sum(sum(c)**m for k in range(0, len(x) + 1, 2) for c in itertools.combinations(x, k))        # with sum x = 0: the shift by half the sum is nothing
def sinh_part(x, m):
    """m! times the degree-m part of prod 2 sinh(x_i/2)"""
    P = [Q(1)] + [Q(0)]*m
    for a in x:
        s = [Q(0)]*(m + 1)
        for j in range(1, m + 1, 2): s[j] = 2*(Q(a)/2)**j/math.factorial(j)
        P = [sum(P[i]*s[k - i] for i in range(k + 1)) for k in range(m + 1)]
    return P[m]*math.factorial(m)
import random; random.seed(1); ok = True
for N in (3, 5, 7, 9):
    for _ in range(6):
        x = [random.randint(-9, 9) for _ in range(N - 1)]; x.append(-sum(x))
        for m in range(1, N + 5, 2): t = trace(x, m); s = -sinh_part(x, m)/2; ok &= (t == s) and (m >= N or t == 0)
        ok &= 2*trace(x, N) == -math.factorial(N)*math.prod(x)
print('odd degrees: minus half of prod 2 sinh, so nothing below N, and -N!/2 times x1...xN at N:', ok)
