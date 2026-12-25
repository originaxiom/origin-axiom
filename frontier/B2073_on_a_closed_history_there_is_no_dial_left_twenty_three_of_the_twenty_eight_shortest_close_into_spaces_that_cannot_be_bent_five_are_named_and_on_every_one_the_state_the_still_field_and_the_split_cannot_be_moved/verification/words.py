"""Words in the free group on a, b and its automorphisms: L: b -> a b, P: a <-> b, l = a b 1/a 1/b. Exact."""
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
Ad = lambda g: Aut(g + A + inv(g), g + B + inv(g)); one = Aut(A, B); L, P = Aut(A, A + B), Aut(B, A)
def matrix(t): e = lambda w: (sum(1 if x == 1 else -1 if x == -1 else 0 for x in w), sum(1 if x == 2 else -1 if x == -2 else 0 for x in w)); (p, q), (r, s) = e(t.a), e(t.b); return ((p, r), (q, s))
