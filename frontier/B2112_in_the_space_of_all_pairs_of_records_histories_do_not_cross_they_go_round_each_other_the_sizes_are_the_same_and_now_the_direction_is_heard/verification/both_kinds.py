"""The theorem as numbers: what a line hears of the turns, weighed as going round weighs them, folds up to the same for odd turns as for even ones; and how long the lowest odd turn goes with itself.   python3 both_kinds.py"""
from mpmath import gamma as G, mp, mpf, pi, power, quad, sqrt, cosh, exp
mp.dps = 20
def shares(L, first, n=4000):
    a, m, o = mpf(1), first, []
    for _ in range(n): o.append((m, a)); a = a*(L + m*(m + 1))/(L + (m + 1)*(m + 2)); m += 2
    return o
def weigh(L, m): return (L + 2)/(4*L) if m == 1 else mpf(1)/(1 - m*m)
def wave(r):
    """a wave with L = 1/4 + r r, its odd turns: the weighed sum, both ways round; A/L; 2/A; how long it goes with itself, from the two half circles at the edge; what comes back"""
    s = mpf(1)/2 + 1j*mpf(r); L = (s*(1 - s)).real; A = (2*G(1 + s/2)*G((3 - s)/2)/(G((1 + s)/2)*G(1 - s/2))).real; o = shares(L, 1); t = 2*sum(a*weigh(L, m) for m, a in o)
    I = power(2, 1 - s)*pi*exp(1j*pi/2)*G(s)/(G((s + 2)/2)*G(s/2)); long = abs(I)**2/pi; return L, t, A/L, 2/A, long, -long*t
def form(k):
    L = mpf(-k*(k - 1)); t = sum(a/(1 - m*m) for m, a in shares(L, k)); long = quad(lambda x: cosh(x/2)**(-2*k), [-40, 0, 40]); return L, t, -long*t
if __name__ == '__main__':
    for r in ('0.3', '1', '2.5', '9.5337'): L, t, u, a, b, m = wave(r); print('a wave, L %9.4f, odd turns: weighed sum %.7f, A/L %.7f ; goes with itself %.7f, 2/A %.7f ; comes back %.6f, -2/L %.6f' % (L, t, u, b, a, m, -2/L), flush=True)
    for k in (3, 9, 11, 13): L, t, m = form(k); print('a form of weight %d: comes back %.6f, 2/(k(k-1)) %.6f' % (2*k, m, mpf(2)/(k*(k - 1))), flush=True)
