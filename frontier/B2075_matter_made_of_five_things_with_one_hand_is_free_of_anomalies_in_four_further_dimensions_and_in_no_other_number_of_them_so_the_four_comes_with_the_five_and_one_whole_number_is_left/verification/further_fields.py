"""Could something further save a dimension that falls? agy-exp's answer (M109), again by main's own lines, in exact numbers. One field of forms can take an anomaly away if the anomaly is a product of two things that are each made of the
forces' and gravity's own invariants (Green and Schwarz). For five things of one hand the anomaly in D = 4 k dimensions is A(R) times the odd part of ch, and that begins with x1 x2 x3 x4 x5 and has it as a factor throughout. No data."""
import itertools, math, random
from fractions import Fraction as Q
def series(f, m): return [Q(0) if j % 2 == 0 else 2*(Q(f)/2)**j/math.factorial(j) for j in range(m + 1)]
def odd_part(x, m):
    """the degree-m part of prod 2 sinh(x_i/2)"""
    P = [Q(1)] + [Q(0)]*m
    for a in x: s = series(a, m); P = [sum(P[i]*s[k - i] for i in range(k + 1)) for k in range(m + 1)]
    return P[m]
def gravity_alone(K):
    """the coefficient of p_k, the invariant of gravity that is no product, in the part of degree 4 k of A(R), k = 1..K. Hirzebruch: 1 - z d/dz log Q(z) = sum (-1)^k s_k z^k, Q(z) = (r/2)/sinh(r/2), r r = z"""
    q = [Q(1, 4**j*math.factorial(2*j + 1)) for j in range(K + 1)]; inv = [Q(1)]                          # sinh(r/2)/(r/2) and its inverse, Q
    for k in range(1, K + 1): inv.append(-sum(q[j]*inv[k - j] for j in range(1, k + 1)))
    d = [j*inv[j] for j in range(K + 1)]; r = [sum(d[j]*q[k - j] for j in range(k + 1)) for k in range(K + 1)]    # z Q'/Q = z Q' * (1/Q)
    return [(-1)**k*(-r[k]) for k in range(1, K + 1)]
random.seed(3); ok = {'D = 12: x1...x5 times the sum of squares over 24': True, 'every D = 12, 16, 20: x1...x5 divides it': True}
for _ in range(8):
    x = [random.randint(-9, 9) for _ in range(4)]; x.append(-sum(x)); p = math.prod(x)
    ok['D = 12: x1...x5 times the sum of squares over 24'] &= odd_part(x, 7) == p*Q(sum(a*a for a in x), 24)
    for m in (7, 9, 11):
        y = x[:]; y[0] = 0; ok['every D = 12, 16, 20: x1...x5 divides it'] &= odd_part(y, m) == 0          # with one factor set to nothing it goes, whatever the others are
print('for the whole SU(5):', ok)
print('  D = 8: only x1...x5 itself, which is no product of lower invariants of SU(5): the coefficient of Tr F^5 is not 0 (the_four.py, 3)')
print('  D = 2, 6, 10, 14, ...: the coefficient of gravity\'s own p_k, which is no product:', [str(v) for v in gravity_alone(6)]); assert all(gravity_alone(6))
def product_on_parts():
    for _ in range(20):
        a = [random.randint(-9, 9) for _ in range(3)]; b = [random.randint(-9, 9)]; b.append(-sum(a) - b[0])
        if odd_part(a + b, 5) != math.prod(a)*math.prod(b): return False
    return True
print('for the forces that cannot tell the half-turn, the three places and the two apart: D = 8 is a product as well, the three\'s own cubic times the two\'s own square:', product_on_parts())
