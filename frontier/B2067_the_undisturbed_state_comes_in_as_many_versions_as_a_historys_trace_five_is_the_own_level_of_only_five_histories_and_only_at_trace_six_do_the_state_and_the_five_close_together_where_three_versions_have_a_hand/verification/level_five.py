"""Own level exactly five: t t + 4 = 5 x a power of two only for t = 1, 4, 6; and the classes of runs with these traces, by cyclic continued fractions of odd length. No data."""
import itertools
def odd(n):
    while n % 2 == 0: n //= 2
    return n
print('traces to a million with own level five:', [t for t in range(1, 10**6) if odd(t*t + 4) == 5])
def trace(c):
    a = (1, 0, 0, 1)
    for x in c: a = (a[0]*x + a[1], a[0], a[2]*x + a[3], a[2])
    return a[0] + a[3]
cl = {}
for n in (1, 3, 5, 7):
    for c in itertools.product(range(1, 7), repeat=n):
        if trace(c) <= 6: cl.setdefault(trace(c), set()).add(min(c[k:] + c[:k] for k in range(n)))
print({t: sorted(cl[t]) for t in sorted(cl)})
print('trace: (states with a hand, own level):', {t: (odd(t), odd(t*t + 4)) for t in range(1, 25)})
