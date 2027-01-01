"""A220: which rules on two letters keep the common point (records i and j). Exact; writes what odd_rules_out.txt holds."""
import itertools
mul = lambda x, y: (x[0]*y[0]-x[1]*y[1]-x[2]*y[2]-x[3]*y[3], x[0]*y[1]+x[1]*y[0]+x[2]*y[3]-x[3]*y[2], x[0]*y[2]-x[1]*y[3]+x[2]*y[0]+x[3]*y[1], x[0]*y[3]+x[1]*y[2]-x[2]*y[1]+x[3]*y[0])
g = {'a': (0, 1, 0, 0), 'b': (0, 0, 1, 0)}
def v(w):
    r = (1, 0, 0, 0)
    for c in w: r = mul(r, g[c])
    return r
W = [''.join(p) for n in range(1, 5) for p in itertools.product('ab', repeat=n)]; bad = n = 0; least = {}
for p, q in itertools.product(W, repeat=2):
    d = p.count('a')*q.count('b')-p.count('b')*q.count('a'); A, B = v(p), v(q); keep = A[0] == B[0] == mul(A, B)[0] == 0; n += 1; bad += keep != (d % 2 == 1)
    if keep and abs(d) > 1: least.setdefault(abs(d), (p, q))
print(f"rules with images up to four letters: {n}; the common point is kept just when the determinant is odd, exceptions: {bad}; kept with determinants beyond one: {dict(sorted(least.items()))}")
