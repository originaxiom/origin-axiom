"""The half-turn h: a -> 1/a, b -> 1/b, on every closed run with an odd number of swaps. Exact, in the free group on a, b; an element of the run's group is told by what it
does to a and b (the free group has no centre) and by how often it goes along the run. L: b -> a b; P: a <-> b. l = a b 1/a 1/b, the loop round both records. No data.
 1. Among the moves only 1 and h commute with every move, up to a change of the starting point.
 2. e = (b a) h has e e = 1/l: the half-turn is half of the loop round both records.
 3. With T' = u T, chosen so that T' l 1/T' = 1/l:  T' e 1/T' = l e  and  (e T')(e T') = T' T'. The special points of the closed space are where T' and l T' turn everything round; e exchanges them; e T' is a new one, of the same order.
 4. Read up to h, a state on which T' acts by z and h by s has the hand (d(z) + d(s z))/2 at the two special points, d(1) = 1, d(-1) = -1, else 0: which is d(z) for s = 1 and 0 for s = -1."""
import itertools
def red(w):
    o = []
    for x in w:
        if o and o[-1] == -x: o.pop()
        else: o.append(x)
    return tuple(o)
inv = lambda w: tuple(-x for x in reversed(w)); A, B = (1,), (2,); l = red(A + B + inv(A) + inv(B))
class Aut:                                                                              # an automorphism, by the images of a and b
    def __init__(s, a, b): s.a, s.b = red(a), red(b)
    def __call__(s, w): return red(sum((s.a if x == 1 else s.b if x == 2 else inv(s.a) if x == -1 else inv(s.b) for x in w), ()))
    def __mul__(s, t): return Aut(s(t.a), s(t.b))                                        # first t, then s
    def __eq__(s, t): return (s.a, s.b) == (t.a, t.b)
Ad = lambda g: Aut(g + A + inv(g), g + B + inv(g)); one = Aut(A, B); h = Aut(inv(A), inv(B)); L, P = Aut(A, A + B), Aut(B, A)
def matrix(t): e = lambda w: (sum(1 if x == 1 else -1 if x == -1 else 0 for x in w), sum(1 if x == 2 else -1 if x == -2 else 0 for x in w)); (p, q), (r, s) = e(t.a), e(t.b); return ((p, r), (q, s))
def runs(top):
    """one word for each cyclic class of runs in L, P without two swaps in a row, with an odd number of swaps"""
    seen = set()
    for n in range(2, top + 1):
        for w in itertools.product('LP', repeat=n):
            if w.count('P') % 2 == 0 or any(w[i] == w[(i + 1) % n] == 'P' for i in range(n)): continue
            k = min(w[i:] + w[:i] for i in range(n))
            if k not in seen: seen.add(k); yield ''.join(k)
if __name__ == '__main__':
    # 1. a matrix that commutes with L and P is a number, and of determinant 1 or -1 it is 1 or -1
    com = [(p, q, r, s) for p, q, r, s in itertools.product(range(-6, 7), repeat=4) if abs(p*s - q*r) == 1 and r == 0 and p == s and q == r]                    # L = (1 1; 0 1): r = 0, p = s; P: p = s, q = r
    print('1. moves, with entries up to 6, that every move leaves as they are:', com); assert com == [(-1, 0, 0, -1), (1, 0, 0, 1)]
    e = Ad(B + A) * h; assert e * e == Ad(inv(l)) and e(l) == l; print('2. (b a) h done twice is one over the loop round both records, and it leaves that loop as it is: True')
    n = 0; lines = {}
    for w in runs(9):
        f = one
        for x in w: f = f * (L if x == 'L' else P)
        img = f(l); k = 0
        while img[k] == -img[-1 - k]: k += 1
        u, core = img[:k], img[k:len(img) - k]; rot = [i for i in range(4) if core[i:] + core[:i] == inv(l)]; assert len(core) == 4 and rot, w
        g = red(u + core[:rot[0]]); assert red(g + inv(l) + inv(g)) == img; T = Ad(inv(g)) * f; assert T(l) == inv(l)
        assert T * e == Ad(l) * e * T, w                                              # T' e 1/T' = l e
        assert e * T * e * T == T * T, w                                              # (e T')(e T') = T' T'
        assert e * T == Ad(inv(l)) * T * e, w                                         # e T' 1/e = 1/l T': the two special points change places
        M = matrix(f); pts = [(1, 0), (0, 1), (1, 1)]; perm = {p: ((M[0][0]*p[0] + M[0][1]*p[1]) % 2, (M[1][0]*p[0] + M[1][1]*p[1]) % 2) for p in pts}; c, left = [], set(pts)
        while left:
            p = left.pop(); m, q = 1, perm[p]
            while q != p: left.discard(q); q = perm[q]; m += 1
            c.append(m)
        lines.setdefault(tuple(sorted(c)), []).append(w); n += 1
    print('3. on all %d cyclic classes of odd runs of up to 9 steps: T\' e 1/T\' = l e, (e T\')(e T\') = T\' T\', and e exchanges the two special points: True' % n)
    print('   the half-turn\'s closed lines, by how often each goes round:', {k: (len(v), v[:3]) for k, v in sorted(lines.items())})
    from fractions import Fraction as Q
    d = lambda z: 1 if z % 1 == 0 else -1 if (z - Q(1, 2)) % 1 == 0 else 0
    assert all((d(z) + d(z + Q(s, 2))) == (2*d(z) if s == 0 else 0) for s in (0, 1) for z in [Q(k, 24) for k in range(24)]); print('4. the hand at the two special points adds up to d(z) for s = 1 and to 0 for s = -1: True')
