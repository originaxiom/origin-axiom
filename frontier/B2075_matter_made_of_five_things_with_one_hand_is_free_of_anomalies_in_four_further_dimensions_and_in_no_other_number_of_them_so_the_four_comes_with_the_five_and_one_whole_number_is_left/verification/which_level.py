"""B2075, section 4a (P-920): of the own levels N of closed odd histories (the odd part of t t + 4, t the trace; B2065) which leave matter exactly one
number of further dimensions?  By section 1 those are D = 4, 8, 12, ... up to 2 N - 6. No data."""
from collections import defaultdict
odd = lambda n: n if n % 2 else odd(n//2)
def primes(n):
    out, p = set(), 3
    while p*p <= n:
        while n % p == 0: out.add(p); n //= p
        p += 2
    return out | ({n} if n > 1 else set())
of = defaultdict(list)
for t in range(1, 2001): of[odd(t*t + 4)].append(t)
D = lambda N: range(4, 2*N - 5, 4)
assert all(len(D(N)) == max(0, (N - 3)//2) for N in of) and all(p % 4 == 1 for N in of for p in primes(N))
print('the levels of the histories of trace up to 2000; the least of them, their traces, and the numbers of further dimensions each leaves:')
for N in sorted(of)[:9]: print('   level %3d: traces %-14s %s' % (N, ', '.join(map(str, of[N])), 'no group' if N == 1 else '%d: %s' % (len(D(N)), ', '.join(map(str, D(N)[:5])) + (', ...' if len(D(N)) > 5 else ''))))
print('levels that leave exactly one number:', [N for N in of if len(D(N)) == 1], '; the next level leaves', len(D(sorted(of)[2])))
from fractions import Fraction as Q
from math import comb
index = lambda N: Q(sum(comb(N - 2, k - 1) for k in range(2, N, 2)), 2)          # of the even half: the k-forms have the index C(N - 2, k - 1)/2
assert all(index(N) == Q(2)**(N - 4) for N in range(5, 40, 2)) and index(5) == 2
copies = lambda N: (Q(11*N, 3) / (Q(2, 3)*index(N)))                              # one loop, four dimensions: 11 N/3 - 2/3 (copies)(index) > 0
print('in four dimensions the force of SU(N) gets weaker at short distances for fewer copies than 11 N / 2^(N - 3): ' + ', '.join('%d: %.4g' % (N, copies(N)) for N in sorted(of)[1:5]))
print('levels where it does so with one copy:', [N for N in of if 1 < N < 200 and copies(N) > 1])
print('by hand: a level is odd, and -1 is a square there, so its primes are 1 modulo 4: 1, 5, 13, 17, 25, ... and (N - 3)/2 is one only for five')
