"""Can a history that turns round have a turn that, done twice, is nothing? Main's own; whole numbers, no size.
For every closed history of up to seven letters (l, r; odd ones with an exchange after them) the whole-number matrices N with entries up to a bound of
determinant +1 or -1 with N M N^-1 = M^-1 are found: they carry the history into itself backwards. With time turned back the
space is turned over just if det N = +1. Then the four places that go into their opposites are asked for the sign."""
from itertools import product
L, R, P, ONE, OPP = (1, 0, 1, 1), (1, 1, 0, 1), (0, 1, 1, 0), (1, 0, 0, 1), (-1, 0, 0, -1)


def mul(a, b): return (a[0]*b[0] + a[1]*b[2], a[0]*b[1] + a[1]*b[3], a[2]*b[0] + a[3]*b[2], a[2]*b[1] + a[3]*b[3])


def inv(a):
    d = a[0]*a[3] - a[1]*a[2]; return (d*a[3], -d*a[1], -d*a[2], d*a[0])


def matrix(w, odd):
    m = ONE
    for s in w: m = mul(m, L if s == 'l' else R)
    return mul(m, P) if odd else m


def reversers(m, most):
    """N with N M = M^-1 N, entries up to `most`, one of N and -N"""
    i, out = inv(m), []
    for a, b, c in product(range(-most, most + 1), repeat=3):
        # the first row of N M = M^-1 N fixes d where the entry of M^-1 is not nought
        x = a*m[1] + b*m[3] - i[0]*b
        if i[1] == 0 or x % i[1]: continue
        n = (a, b, c, x // i[1])
        if abs(n[0]*n[3] - n[1]*n[2]) == 1 and mul(n, m) == mul(i, n) and n > tuple(-y for y in n): out.append(n)
    return out


def run(letters, most):
    seen = turned = kept = 0; bad = []
    for k in range(1, letters + 1):
        for w in map(''.join, product('lr', repeat=k)):
            if w != min(w[j:] + w[:j] for j in range(k)): continue
            for odd in (0, 1):
                m = matrix(w, odd)
                if abs(m[0] + m[3]) <= (0 if odd else 2): continue
                seen += 1
                for n in reversers(m, most):
                    over = n[0]*n[3] - n[1]*n[2] == 1; turned += over; kept += not over
                    if (mul(n, n) == OPP) != over or (mul(n, n) == ONE) == over: bad.append((w, odd, n))
    return seen, turned, kept, bad


def lines_that_hear(sign):
    """the four places of the two records that go into their opposites, by the way round that does it; those that hear the sign"""
    return [p for p in product((0, 1), repeat=2) if sign[0]**p[0] * sign[1]**p[1] == -1]



def folded(n):
    """(sm3's, made again) of a turn n with n n = -1: which signs it keeps; the places that it keeps and exchanges; the sign that is kept as it is heard at each; and between the two places that are kept"""
    a, b, c, d = n; places = list(product((0, 1), repeat=2)); on = lambda q: ((a*q[0] + b*q[1]) % 2, (c*q[0] + d*q[1]) % 2)
    kept = [q for q in places if on(q) == q]; signs = [s for s in places[1:] if ((s[0]*a + s[1]*c) % 2, (s[0]*b + s[1]*d) % 2) == s]
    s = signs[0]; hear = lambda q: (s[0]*q[0] + s[1]*q[1]) % 2; q = next(q for q in kept if q != (0, 0))
    way = ((q[0] - a*q[0] - b*q[1]) // 2, (q[1] - c*q[0] - d*q[1]) // 2)          # what the turn about the one differs by from the turn about the other
    return len(signs), len(kept), [hear(q) for q in kept], [hear(q) for q in places if q not in kept], hear(way)


def quarter_turns(most):
    return [(a, b, (-1 - a*a) // b, -a) for a in range(-most, most + 1) for b in range(-most, most + 1) if b and (-1 - a*a) % b == 0]

if __name__ == '__main__':
    s, t, k, bad = run(7, 9)
    print('closed histories %d; ways to turn round that turn the space over: %d, each of them done twice is the half turn; that do not: %d, done twice nothing; exceptions: %d' % (s, t, k, len(bad)))
    for sign in product((1, -1), repeat=2): print('sign', sign, 'heard on', len(lines_that_hear(sign)), 'of the four lines')
    T = quarter_turns(40); print('turns that are the half turn when done twice, entries up to 40: %d; not (one sign kept, two places kept, unheard there, heard on the two exchanged and between the two ends): %d' % (len(T), sum(folded(n) != (1, 2, [0, 0], [1, 1], 1) for n in T)))
