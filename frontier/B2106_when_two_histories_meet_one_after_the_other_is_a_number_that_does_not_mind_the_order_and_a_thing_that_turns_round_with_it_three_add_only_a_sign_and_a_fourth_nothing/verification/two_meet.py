"""Two histories that meet.  A history is a ring of l and r, and an act on two counts.  Taken for itself: 2 M - tr M = A, and A A is a whole number D.
Tried on all pairs of rings of up to N letters: where they meet, in the letters and in the acts; the number and the thing.   python3 two_meet.py"""
import itertools, sys
from math import gcd, isqrt
G = {'l': ((1, 1), (0, 1)), 'r': ((1, 0), (1, 1))}
mul = lambda A, B: tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
def act(w):
    M = ((1, 0), (0, 1))
    for c in w: M = mul(M, G[c])
    return M
def own(M): t = M[0][0] + M[1][1]; return ((2*M[0][0] - t, 2*M[0][1]), (2*M[1][0], 2*M[1][1] - t))
def two(A, B):
    """A B for two things without trace: a whole number, and a thing without trace"""
    P = mul(A, B); s = P[0][0] + P[1][1]; assert s % 2 == 0; n = s//2; return n, ((P[0][0] - n, P[0][1]), (P[1][0], P[1][1] - n))
D = lambda A: A[0][0]**2 + A[0][1]*A[1][0]
def rings(N):
    out = []
    for n in range(2, N + 1):
        for w in itertools.product('lr', repeat=n):
            w = ''.join(w)
            if 'l' in w and 'r' in w and w == min(w[i:] + w[:i] for i in range(n)) and all(w != w[i:] + w[:i] for i in range(1, n)): out.append(w)
    return out
back = lambda w: ''.join({'l': 'r', 'r': 'l'}[c] for c in reversed(w))                 # the same history, read against its direction
def in_letters(x, i, y, k):
    """x from i on and y from k on: how far are they the same, forward and backward, and which letters stand at the two ends?"""
    n, m = len(x), len(y); f = 0
    while x[(i + f) % n] == y[(k + f) % m] and f < n + m: f += 1
    if f == n + m: return None                                                          # they are one and the same line
    b = 1
    while x[(i - b) % n] == y[(k - b) % m]: b += 1
    return (x[(i - b) % n], x[(i + f) % n]), b - 1
def pairs(x, y):
    """all places (i, k) where both pass the same edge the same way; each meeting once"""
    for sign, z in ((1, y), (-1, back(y))):
        for i in range(len(x)):
            for k in range(len(z)):
                e = in_letters(x, i, z, k)
                if e: yield sign, z, i, k, e[0], e[1]
def main(N=8):
    R = rings(N); bad = seen = meet = 0; table = {}
    for x in R:
        for y in R:
            for sign, z, i, k, (a, b), before in pairs(x, y):
                A, B = own(act(x[i:] + x[:i])), own(act(z[k:] + z[:k])); n, C = two(A, B); m, C2 = two(B, A); seen += 1
                bad += not (n == m and C2 == tuple(tuple(-v for v in r) for r in C) and n*n - D(C) == D(A)*D(B) and D(A) % 4 == D(A) % 4)
                bad += (n*n < D(A)*D(B)) != (a != b); 
                if a != b and before == 0 and len(x) <= 4 and len(y) <= 4: table.setdefault((x, y), []).append(sign*n)
                meet += a != b and before == 0
    print('rings of up to %d letters: %d ; pairs of places looked at: %d ; meetings: %d ; where the letters and the acts do not agree: %d' % (N, len(R), seen, meet, bad))
    for (x, y), v in sorted(table.items(), key=lambda s: (len(s[0][0]), len(s[0][1]), s[0])):
        if x <= y and len(x) + len(y) <= 6: dx, dy = D(own(act(x))), D(own(act(y))); g = 1; print('  %-5s with %-5s : own numbers %d, %d ; at each meeting the whole number %s ; cosines %s' % (x, y, dx, dy, sorted(v), sorted({'%+.4f' % (n/(dx*dy)**.5) for n in v})))
if __name__ == '__main__': main(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
