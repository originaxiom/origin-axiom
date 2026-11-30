"""sm2 (fam1-v1-unset-05): recomputation of Q0131 from the card's definitions alone (exact Fractions, standard library).
Run: python3 relays/claims/banking/code/sm2_Q0131_lines.py [--control]
Control: u = 1 in place of 3, and the cusp generator T(a, b) = (a, b + 2a) in place of (a, b - a)."""
import sys
from fractions import Fraction as Fr
from math import gcd
CTRL = '--control' in sys.argv
ok = {}
def norm(v): return min((v[0] % 1, v[1] % 1), ((-v[0]) % 1, (-v[1]) % 1))
def order(v): d1, d2 = v[0].denominator, v[1].denominator; return d1 * d2 // gcd(d1, d2)
lines = {}
for N in range(1, 13):
    for A in range(N):
        for B in range(N):
            v = norm((Fr(A, N), Fr(B, N)))
            if order(v) == N: lines[v] = N
o10 = {v for v, n in lines.items() if n == 10}
K = {norm((Fr(2, 5), Fr(k, 10))) for k in (1, 3, 5, 7, 9)}; Kp = {norm((Fr(1, 5), Fr(k, 10))) for k in (1, 3, 5, 7, 9)}
T = (lambda v: norm((v[0], v[1] + 2 * v[0]))) if CTRL else (lambda v: norm((v[0], v[1] - v[0])))
def cusp(v):
    S = {v}; fr = [v]
    while fr:
        nx = []
        for x in fr:
            for y in (T(x), norm((-x[0], -x[1]))):
                if y not in S: S.add(y); nx.append(y)
        fr = nx
    return S
def units(N): return [u for u in range(1, N + 1) if gcd(u, N) == 1] if N > 1 else [1]
def closure(S):
    C = set(S); fr = list(S)
    while fr:
        nx = []
        for v in fr:
            for u in units(order(v)):
                w = norm((u * v[0], u * v[1]))
                if w not in C: C.add(w); nx.append(w)
        fr = nx
    return C
u3 = 1 if CTRL else 3
uK = {norm((u3 * a, u3 * b)) for a, b in K}
lvl = next(N for N in range(5, 1000, 5) if not ((-3 - 2) % N == 0 and (6 - 1) % N == 0))
Pi = {v for v in lines if lines[v] == lvl and (3 * v[0]) % 1 in (Fr(1, 5), Fr(4, 5))}
Pinv = {v for v in lines if lines[v] == lvl and (3 * v[0]) % 1 in (Fr(1, 5), Fr(2, 5), Fr(3, 5), Fr(4, 5))}
carriers = {norm((Fr(2, 5), Fr(1, 10))), norm((Fr(2, 5), Fr(1, 2)))}
cc = closure(carriers)
res = dict(lines=len(lines), o10=len(o10), K=len(K), Kp=len(Kp), K_cusp=cusp(next(iter(K))) == K, Kp_cusp=cusp(next(iter(Kp))) == Kp,
           K_closed=closure(K) == K, uK=uK == Kp, closure_K=len(closure(K)), closure_is=closure(K) == K | Kp, lvl=lvl, Pi=Pi == K, Pinv=Pinv == K | Kp)
print('DECISIVE: lines of order <= 12: %(lines)d, of order 10: %(o10)d; |K| = %(K)d, |K\'| = %(Kp)d; K one <T, -I>-cusp: %(K_cusp)s, K\' one: %(Kp_cusp)s; K unit-closed: %(K_closed)s; 3K = K\': %(uK)s; unit closure of K: %(closure_K)d lines, = K u K\': %(closure_is)s; least_level %(lvl)d; Pi = K: %(Pi)s; Pi_inv = K u K\': %(Pinv)s' % res)
print('DECISIVE: the smallest unit-closed set of lines containing both carriers (2/5, 1/10) and (2/5, 1/2): %d lines, %s' % (len(cc), sorted((str(a), str(b)) for a, b in cc)))
ok['lines'] = res == dict(lines=266, o10=36, K=5, Kp=5, K_cusp=True, Kp_cusp=True, K_closed=False, uK=True, closure_K=10, closure_is=True, lvl=10, Pi=True, Pinv=True)
ok['finding'] = len(cc) == 4
print('NOT COMPUTED: the 14 rules U01..U14, which the card describes but does not list')
print('RESULT:', ', '.join('%s %s' % (k, 'holds' if v else 'fails') for k, v in ok.items()))
sys.exit(0 if all(ok.values()) else 1)
