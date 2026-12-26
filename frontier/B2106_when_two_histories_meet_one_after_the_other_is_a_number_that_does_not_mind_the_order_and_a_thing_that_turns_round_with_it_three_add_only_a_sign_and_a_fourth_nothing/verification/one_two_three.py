"""What can be said of one history, of two, of three, of four?  A history as an act on two counts, taken for itself: A = 2 M - tr M.   python3 one_two_three.py"""
import itertools, random
from math import gcd, isqrt
import two_meet as q
def trip(A, B, C): n, X = q.two(A, B); return q.two(X, C)[0]                           # the whole number that three make: A B C, what is left without a thing
def det(M):
    if len(M) == 1: return M[0][0]
    return sum((-1)**j*M[0][j]*det([r[:j] + r[j + 1:] for r in M[1:]]) for j in range(len(M)))
def third(C):
    """the ring of l and r whose line is that of the thing C (own number positive and no square), or None"""
    g = gcd(gcd(C[0][0], C[0][1]), C[1][0]); a, b, c = C[0][0]//g, C[0][1]//g, C[1][0]//g; d = a*a + b*c
    if d <= 0 or isqrt(d)**2 == d: return None
    m, k, n = 0, 1, isqrt(d); q0, q1, p0, p1 = 0, 1, 1, n                                 # the least t, u with t t - d u u = 1, by the root's own steps (continued fraction)
    while p1*p1 - d*q1*q1 != 1:
        m = k*((isqrt(d) + m)//k) - m; k = (d - m*m)//k; n = (isqrt(d) + m)//k; p0, p1, q0, q1 = p1, n*p1 + p0, q1, n*q1 + q0
        if q1 > 200000: return None
    return ring(((p1 + q1*a, q1*b), (q1*c, p1 - q1*a)))
def ring(M):
    """a ring of l and r for an act that stretches: renamed until all counts are positive"""
    if M[0][0] + M[1][1] < 0: M = tuple(tuple(-x for x in r) for r in M)
    seen = {}
    for _ in range(10000):                                                              # renaming by the two adds and their undoing, always to the smaller act
        best = M
        for g, gi in ((((1, 1), (0, 1)), ((1, -1), (0, 1))), (((1, -1), (0, 1)), ((1, 1), (0, 1))), (((0, -1), (1, 0)), ((0, 1), (-1, 0)))):
            N = q.mul(q.mul(g, M), gi)
            if sum(abs(x) for r in N for x in r) < sum(abs(x) for r in best for x in r): best = N
        if best == M: break
        M = best
    for g in itertools.product((-1, 0, 1), repeat=4):
        if g[0]*g[3] - g[1]*g[2] == 1:
            N = q.mul(q.mul(((g[0], g[1]), (g[2], g[3])), M), ((g[3], -g[1]), (-g[2], g[0])))
            if min(x for r in N for x in r) >= 0: return letters(N)
    return None
def letters(M):
    w = ''
    while M != ((1, 0), (0, 1)):
        if M[0][0] >= M[1][0] and M[0][1] >= M[1][1]: M = ((M[0][0] - M[1][0], M[0][1] - M[1][1]), M[1]); w += 'l'
        else: M = (M[0], (M[1][0] - M[0][0], M[1][1] - M[0][1])); w += 'r'
    return min(w[i:] + w[:i] for i in range(len(w)))
def square(x, y):
    """do the rings x and y meet somewhere at a right angle, that is with the whole number nought?"""
    return any(a != b and q.two(q.own(q.act(x[i:] + x[:i])), q.own(q.act(z[k:] + z[:k])))[0] == 0 for s, z, i, k, (a, b), before in q.pairs(x, y))
def main():
    random.seed(1); R = q.rings(7); names = [q.act(''.join(random.choice('lr') for _ in range(random.randint(0, 3)))) for _ in range(40)] + [((0, -1), (1, 0)), ((1, -3), (0, 1)), ((1, 0), (-4, 1))]
    inv = lambda g: ((g[1][1], -g[0][1]), (-g[1][0], g[0][0])); some = lambda: (lambda w, g, h: (w, q.own(q.mul(q.mul(q.mul(g, h), q.act(w)), inv(q.mul(g, h))))))(random.choice(R), random.choice(names), random.choice(names))
    bad3 = bad4 = tri = four = 0; apart = []; onto = meets = 0
    for _ in range(4000):
        (wa, A), (wb, B), (wc, C), (wd, E) = some(), some(), some(), some(); T = [A, B, C, E]; G = [[q.two(x, y)[0] for y in T] for x in T]; t = trip(A, B, C); tri += 1
        bad3 += t*t != -det([r[:3] for r in G[:3]]) or trip(A, C, B) != -t or trip(B, C, A) != t; bad4 += det(G) != 0
        n, X = q.two(A, B); d = q.D(A)*q.D(B); meets += n*n < d
        if n*n < d:                                                                     # the place where they meet is the one that X leaves alone: it lies on both lines
            a, b, c = X[0][0], X[0][1], X[1][0]; onto += abs(q.two(A, X)[0]) + abs(q.two(B, X)[0]) == 0 and a*a + b*c < 0
        elif n*n > d and len(apart) < 6:
            w = third(X)
            if w and len(w) < 30 and (wa, wb) not in [z[:2] for z in apart]: apart.append((wa, wb, w, square(w, wa) and square(w, wb)))
    print('threes tried: %d ; the square of what three say is not given by the pairs, or it does not turn round with the ring: %d ; four that say something new: %d' % (tri, bad3, bad4))
    print('pairs that meet: %d ; the place is the one that the order leaves alone: %d' % (meets, onto)); print('pairs that do not meet, and the third that meets both at right angles:'); [print('  %-8s %-8s : %s, %s' % (z[0], z[1], z[2], 'right' if z[3] else 'WRONG')) for z in apart]
if __name__ == '__main__': main()
