"""Theorem 2 as numbers: the shares of the turns in what a line hears, the sum that folds up, how long a disturbance goes with itself, and the product against -2/L.   python3 by_turns.py"""
from mpmath import cosh, gamma, legenp, mp, mpf, pi, quad, sqrt
mp.dps = 20
def shares(L, first, n=3000):
    """how much a line that goes on by itself hears of m turns, m = first, first + 2, ..."""
    a, m, o = mpf(1), first, []
    for _ in range(n): o.append((m, a)); a = a*(L + m*(m + 1))/(L + (m + 1)*(m + 2)); m += 2
    return o
def of_a_form(k):
    """k even: the sum, what it folds up to, how long it goes with itself, and the product"""
    L = mpf(-k*(k - 1)); o = shares(L, k); A = 2*gamma(k + mpf(1)/2)/(sqrt(pi)*gamma(k)); long = quad(lambda t: cosh(t/2)**(-2*k), [-40, 0, 40]); return sum(a/(1 - m*m) for m, a in o), A/(2*L), long, 4/A, -long*A/(2*L)
def of_a_wave(L):
    L = mpf(L); s = (1 + mp.sqrt(1 - 4*L))/2; o = shares(L, 0); A = (2*gamma((1 + s)/2)*gamma(1 - s/2)/(gamma(s/2)*gamma((1 - s)/2))).real; long = quad(lambda t: legenp(-s, 0, cosh(t), type=3).real, [-60, -20, -5, 0, 5, 20, 60]); return 2*sum(a/(1 - m*m) for m, a in o) - 1, A/L, long, 2/A, -long*A/L
if __name__ == '__main__':
    say = lambda name, v, w: print('%-22s the sum %.7f, folded %.7f ; goes with itself %.6f, by the ends %.6f ; comes back %.6f, formula %.6f' % (name, *v, w), flush=True)
    for k in (2, 4, 6, 8, 10, 12): say('weight %d, L %d' % (2*k, -k*(k - 1)), of_a_form(k), mpf(2)/(k*(k - 1)))
    for L in ('0.25', '2', '6', '91.1413'): say('a wave, L %s' % L, of_a_wave(L), -2/mpf(L))
