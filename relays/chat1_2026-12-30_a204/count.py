"""A204, part 2 (E6). Two lengths alike, the third d times as long. Which levels have crossed nothing below d, counted
from the PUBLISHED rule (Hitchin 1974; Bakas and Luest 2011, eq. 4.20): a pair p, q >= 1 crosses at
d^2 = 2 sqrt(4 p q d^2 + (p-q)^2) and brings p+q levels. Set beside (d^2-1)^2/12, the room's own number."""
from fractions import Fraction as F
from math import sqrt, isqrt
def crossed(p, q, d2):                    # has (p,q) crossed below d^2 = d2 ?  d^4/4 >= 4 p q d^2 + (p-q)^2
    return d2*d2 >= 16*p*q*d2 + 4*(p-q)**2
def S(d2):
    tot = 0; q = 1
    while crossed(q, q, d2):              # p >= q
        p = q
        while crossed(p, q, d2):
            tot += (p+q) if p == q else 2*(p+q)
            p += 1
        q += 1
    return tot
print(' d      levels crossed   (d^2-1)^2/12     share')
for d in (1, 2, 3, F(39, 10), 4, 5, 6, 8, 10, 15, 20, 30, 50, 80, 120, 200):
    d2 = F(d)*F(d); s = S(d2); r = (d2-1)**2/12
    print(f'{float(d):6.1f} {s:14d} {float(r):16.2f}   {float(s/r) if r else 0:8.5f}')
lim = 12*sum((-2*q+sqrt(4*q*q+0.25))**2 for q in range(1, 200000))
print('share for very large d, by hand (12 times the sum over q of (sqrt(4q^2+1/4)-2q)^2):', round(lim, 6))
# all kinds alike: what is left over one family
Y6 = [('Q', 6, 1, F(1, 3)), ('u^c', 3, -4, F(-1, 3)), ('d^c', 3, 2, F(-1, 3)), ('L', 2, -3, F(-1)), ('e^c', 1, 6, F(1))]
print('E8 fifteen: things', sum(n for _, n, _, _ in Y6), ' sum of hypercharge', sum(n*y for _, n, y, _ in Y6),
      ' sum of B-L', sum(n*x for _, n, _, x in Y6), '; with the sixteenth:', sum(n*x for _, n, _, x in Y6)+1)
