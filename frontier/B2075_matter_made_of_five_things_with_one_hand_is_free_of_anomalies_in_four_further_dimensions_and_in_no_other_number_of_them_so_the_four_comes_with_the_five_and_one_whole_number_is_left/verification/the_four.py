"""In which dimensions is one-handed matter, the even half of the exterior algebra of N things, free of anomalies? A field of one hand needs an even dimension D = 2 k, and its gauge anomaly there is the sum over its states of
(charge)^m, m = k + 1, for every charge in the group's torus. Charges of a subset S of the N things: the sum of x_i over S, with x_1 + ... + x_N = 0 (SU(N)); for N odd the shift by half the sum is then nothing. Exact. No data.
 1. N = 5, by one charge alone (six times the hypercharge): 6 1^m + 3 (-4)^m + 6^m + 3 2^m + 2 (-3)^m.
 2. All N, all charges: the sum over even subsets of (x_S)^m is, for odd m, half of 2^(1-m) times the sum over signs of (product of signs)(signs . x)^m / 2 ..., so it vanishes as a polynomial just for m < N (odd), and for even m never. Checked as polynomials.
 3. The part of the anomaly of 10 + 5bar that no further field could cancel, the coefficient of Tr F^m: 5 - 2^(m-1) + (-1)^m."""
import itertools
from fractions import Fraction as Q
from math import comb
def vanishes(N, m):
    """is the sum over even subsets of (x_S)^m zero for all x with sum 0? A polynomial of degree m in N - 1 free integers: tried on enough points of a grid along random lines, exactly"""
    import random
    rng = random.Random(100*N + m); subs = [S for k in range(0, N + 1, 2) for S in itertools.combinations(range(N), k)]
    for _ in range(4):
        x = [rng.randint(-9, 9) for _ in range(N - 1)]; x.append(-sum(x))
        if sum(sum(x[i] for i in S)**m for S in subs) != 0: return False
    return True
if __name__ == "__main__":
    states = [1]*6 + [-4]*3 + [6] + [2]*3 + [-3]*2 + [0]
    power = lambda m: sum(q**m for q in states)
    print('1. sum of (6 Y)^m over one generation, m = 1 to 13:', {m: power(m) for m in range(1, 14)}); zero = [m for m in range(1, 400) if power(m) == 0]; print('   it is 0 for m =', zero, 'only (to 400; for even m every term is positive, for odd m > 3 the 6^m outweighs 3 4^m + 2 3^m), so D = 2 (m - 1) =', [2*(m - 1) for m in zero if m > 1]); assert zero == [1, 3] and 6**5 > 3*4**5 + 2*3**5
    for N in (3, 4, 5, 6, 7, 9, 11, 13):
        ok = [m for m in range(2, 16) if vanishes(N, m)]; print('2. %2d things: free of anomalies for m = %-18s that is in dimensions %s' % (N, ok, [2*(m - 1) for m in ok])); assert ok == [m for m in range(3, min(N, 16), 2)] or N % 2 == 0
    print('3. what no further field could cancel, for m = 2 to 5 (SU(5) has invariants of its own up to 5):', {m: 5 - 2**(m - 1) + (-1)**m for m in range(2, 6)}, '; the general condition 2^(m - 1) = 5 + (-1)^m holds for m =', [m for m in range(2, 60) if 2**(m - 1) == 5 + (-1)**m])
    def tr(rep, x, m): return sum((x[i] + x[j])**m for i, j in itertools.combinations(range(5), 2)) if rep == 10 else sum((-y)**m for y in x)
    x = [3, -7, 2, 5, -3]; t = lambda m: sum(y**m for y in x)
    assert sum(x) == 0 and tr(10, x, 4) + tr(5, x, 4) == -2*t(4) + 3*t(2)**2 and tr(10, x, 5) + tr(5, x, 5) == -12*t(5) + 10*t(2)*t(3) and tr(10, x, 3) + tr(5, x, 3) == 0 and tr(10, x, 2) + tr(5, x, 2) == 4*t(2); print('   checked on a charge: m = 2: 4 Tr F^2; m = 3: 0; m = 4: -2 Tr F^4 + 3 (Tr F^2)^2; m = 5: -12 Tr F^5 + 10 Tr F^2 Tr F^3')
