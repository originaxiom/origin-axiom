"""P-1007: a run that keeps a cube root keeps two lattices of every third point.  The same step, told on each of them, is a run again
with the same trace: its partners.  Worked out for all runs up to a trace of 60 that keep each sign and a cube root.  Exact; no data.   python3 partners.py"""
from math import isqrt


def table(ms):
    A = (1, 0, 0, 1)
    for m in ms: A = (A[1], A[0] + m*A[1], A[3], A[2] + m*A[3])
    return A


def name(ms): return min(tuple(v[i:] + v[:i]) for v in (list(ms), list(ms)[::-1]) for i in range(len(ms)))


def run_of(M):
    """the rows of a table with determinant minus one, by the endless fraction of the point that it leaves in place"""
    p, q, r, s = M; t = p + s; assert p*s - q*r == -1 and t > 0 and r != 0
    P, Q, D = (p - s, 2*r, t*t + 4)                              # the point (P + root D)/Q draws near
    if (D - P*P) % Q: k = abs(Q); P, Q, D = P*k, Q*k, D*k*k
    root, seen, a = isqrt(D), {}, []
    while (P, Q) not in seen:
        seen[P, Q] = len(a); n = (P + root)//Q if Q > 0 else (P + root + 1)//Q; a.append(n); P = n*Q - P; Q = (D - P*P)//Q
    once = a[seen[P, Q]:]; w = list(once)
    while len(w) % 2 == 0 or table(w)[0] + table(w)[3] != t: w += once; assert len(w) < 500
    return name(w)


def partners(ms):
    p, q, r, s = table(ms); out = []
    for (a, c), (b, d) in (((1, 0), (0, 1)), ((0, 1), (-1, 0)), ((1, 1), (0, 1)), ((1, 2), (0, 1))):      # the four directions by threes, and a second step beside each
        x, y = p*a + q*c, r*a + s*c
        for e in (1, -1):
            if (x - e*a) % 3 == 0 and (y - e*c) % 3 == 0:
                u, v = p*b + q*d, r*b + s*d; N = (d*x - b*y, d*u - b*v, a*y - c*x, a*v - c*u); assert N[2] % 3 == 0
                out.append(('kept' if e == 1 else 'turned over', run_of((N[0], 3*N[1], N[2]//3, N[3]))))
    return sorted(out)


def fourteen(top=60):
    found = set()
    def grow(ms):
        A = table(ms)
        if ms and len(ms) % 2 and A[0] + A[3] <= top and (A[0] % 2, A[1] % 2, A[2] % 2, A[3] % 2) == (1, 0, 0, 1) and (A[0] + A[3]) % 3 == 0: found.add(name(ms))
        for m in range(1, top + 1):
            if table(ms + [m])[3] <= top: grow(ms + [m])
    grow([]); return sorted(found, key=lambda w: (table(w)[0] + table(w)[3], w))


if __name__ == "__main__":
    R = fourteen(); print(len(R), 'runs')
    for w in R: assert run_of(table(w)) == w; print(table(w)[0] + table(w)[3], w, '->', partners(w))
