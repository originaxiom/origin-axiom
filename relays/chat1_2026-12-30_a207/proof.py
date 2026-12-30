"""A207, D3 and D4 by hand, checked. With W_t the product of the first t adds:
 det G = (N+1) + sum over s < t of |W_t W_s^-1|^2   (sum of the squares of the four entries; Cauchy and Binet).
 A product of k adds has entries a, b, c, d with ad - bc = 1, so the squares sum to (a-d)^2 + (b+c)^2 + 2; and b+c grows
 by at least 1 with each add (by d or by a, both at least 1). So it is at least k^2 + 2, and just that for k equal adds.
 Hence det G >= N+1 + sum_k (N+1-k)(k^2+2) = (N+1)^2 (N^2+2N+12)/12 and r = (N+1)/sqrt(det G) <= sqrt(12/(N^2+2N+12))."""
import sympy as sp
from itertools import product
N, k = sp.symbols('N k', integer=True, positive=True)
s = N+1+sp.summation((N+1-k)*(k**2+2), (k, 1, N))
print('the sum in closed form:', sp.factor(s), ' ; less (N+1)^2(N^2+2N+12)/12 =', sp.expand(s-(N+1)**2*(N**2+2*N+12)/12))
L, R = (1, 1, 0, 1), (1, 0, 1, 1)
def mul(x, y): return (x[0]*y[0]+x[1]*y[2], x[0]*y[1]+x[1]*y[3], x[2]*y[0]+x[3]*y[2], x[2]*y[1]+x[3]*y[3])
bad = eq = n = 0
for m in range(1, 13):
    for w in product((L, R), repeat=m):
        W = [(1, 0, 0, 1)]
        for c in w: W.append(mul(c, W[-1]))
        g = [sum(x[0]**2+x[2]**2 for x in W), sum(x[0]*x[1]+x[2]*x[3] for x in W), sum(x[1]**2+x[3]**2 for x in W)]
        d = g[0]*g[2]-g[1]**2; low = sp.Rational((m+1)**2*(m*m+2*m+12), 12); n += 1
        bad += bool(d < low); eq += bool(d == low)
print('words of 1 to 12 adds, whole numbers:', n, '; below the bound:', bad, '; on it:', eq, '(two for each length)')
