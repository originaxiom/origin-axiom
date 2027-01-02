"""Three histories through one place (QUESTION.md of the physical seat, 87ac8ea95; EXPECT.md). Whole numbers and fractions only.
python3 three_at_one_place.py            --control: the third path is laid square to the mirror"""
import itertools, math, sys
from fractions import Fraction as F
BAD = "--control" in sys.argv
mul = lambda A, B: (A[0] * B[0] + A[1] * B[2], A[0] * B[1] + A[1] * B[3], A[2] * B[0] + A[3] * B[2], A[2] * B[1] + A[3] * B[3]); det = lambda A: A[0] * A[3] - A[1] * A[2]
def norm(A): s = next(x for x in A if x); return A if s > 0 else tuple(-x for x in A)
inv = lambda A: norm((A[3], -A[1], -A[2], A[0]))
def word(w):
    M = (1, 0, 0, 1)
    for t in w: M = mul(M, (t, 1, 1, 0))
    return M
class C:                                                                                               # numbers x + i y in fractions
    def __init__(s, x, y): s.x, s.y = F(x), F(y)
    def __mul__(s, o): return C(s.x * o.x - s.y * o.y, s.x * o.y + s.y * o.x)
    def over(s, o): n = o.x ** 2 + o.y ** 2; return C((s.x * o.x + s.y * o.y) / n, (s.y * o.x - s.x * o.y) / n)
    def bar(s): return C(s.x, -s.y)
    def key(s): return (s.x, s.y)
def act(g, z, w=None):
    """the place, and a direction at it, under a turn; the argument is conjugated when the determinant is - 1"""
    a, b, c, d = g; d_ = det(g); z_, w_ = (z, w) if d_ > 0 else (z.bar(), w.bar() if w else None); low = C(c * z_.x + d, c * z_.y); new = C(a * z_.x + b, a * z_.y).over(low); return (new, (C(d_, 0) * w_).over(low * low)) if w else new
def direction(M, z):
    """the way the path of a closed word runs at z: along c (x x + y y) + (d - a) x - b = 0, to the end that draws"""
    a, b, c, d = M; assert c * (z.x ** 2 + z.y ** 2) + (d - a) * z.x - b == 0; mid = F(a - d, 2 * c); r = (z.x - mid, z.y); t = (r[1], -r[0]); s = 1 if (a + d) * c > 0 else -1; return C(s * t[0], s * t[1])      # toward the greater end if it draws
p, q = C(F(5, 2), F(3, 2)), C(F(-1, 5), F(3, 5)); W = [((3,), p), ((1, 3, 2), q), ((1, 1, 2), q)]; U = [direction(word(w), z) for w, z in W]
def turns(z1, z2, n=12):
    """every turn that takes z1 to z2: the lower row is a short vector, so that these are all"""
    out = set(); r = z1.y / z2.y                                                                       # |c z + d|^2 = y1 / y2
    for c in range(-n, n + 1):
        for d in range(-n, n + 1):
            if (c, d) == (0, 0) or math.gcd(c, d) != 1 or (c * z1.x + d) ** 2 + (c * z1.y) ** 2 != r: continue
            g0, a, b = next((1, a, b) for a in range(-40, 41) for b in range(-40, 41) if a * d - b * c == 1)
            for s in (1, -1):
                h = (s * a, s * b, c, d); w = act(h, z1); k = z2.x - w.x
                if w.y == z2.y and k.denominator == 1: out.add(norm(mul((1, int(k), 0, 1), h)))
    return sorted(out)
pair = {(0, 1): turns(p, q), (0, 2): turns(p, q), (1, 2): turns(q, q)}; K = turns(q, q); one = (1, 0, 0, 1); s_ = next(k for k in K if k != one); print("turns that leave the place:", K, "| from p to q:", pair[0, 1])
if BAD: U[2] = C(4, 3)                                                                                     # square to the mirror at q, whose way there is (- 3, 4)
dot = lambda z, u, v: (u.x * v.x + u.y * v.y) / z.y ** 2; n2 = [dot(z, u, u) for (_, z), u in zip(W, U)]
def cosines(c):                                                                                        # of the three pairs, as (square, number whose product over the three is the product of the cosines times n1 n2 n3)
    out = []
    for (i, j), g in c.items(): z, u = act(g, W[i][1], U[i]); assert z.key() == W[j][1].key(); d = dot(z, u, U[j]); assert d * d < n2[i] * n2[j], "the paths lie along one another"; out.append((d * d / (n2[i] * n2[j]), d))
    return out
rows = []
for g01, g02, g12 in itertools.product(pair[0, 1], pair[0, 2], pair[1, 2]):
    close = norm(mul(g12, g01)) == g02; cs = cosines({(0, 1): g01, (0, 2): g02, (1, 2): g12}); pr = cs[0][1] * cs[1][1] * cs[2][1] / (n2[0] * n2[1] * n2[2]); gram = 1 + 2 * pr - sum(c[0] for c in cs); blunt = [1 + s * 2 * abs(pr) - sum(c[0] for c in cs) for s in (1, -1)]; rows.append((close, gram == 0, 0 in blunt)); ang = [math.degrees(math.acos(math.copysign(math.sqrt(c[0]), c[1]))) for c in cs]
    print("closes" if close else "  not ", "| angles first-second %.2f, first-third %.2f, second-third %.2f | lie in one plane: %s (%s), by lines without a way: %s" % (*ang, gram == 0, gram, 0 in blunt))
print("closing: %d of %d; told by the angles: %s; by lines without a way: %s" % (sum(r[0] for r in rows), len(rows), all(r[0] == r[1] for r in rows), all(r[0] == r[2] for r in rows)))
# one placement for each history, up to turning all: which triples of comparisons come of them
g0 = pair[0, 1][0]; lifts = {tuple(sorted({(0, 1): norm(mul(mul(inv(k[1]), k[0]), g0)), (0, 2): norm(mul(mul(inv(k[2]), k[0]), g0)), (1, 2): norm(mul(inv(k[2]), k[1]))}.items())) for k in itertools.product(K, repeat=3)}; print("joint placements:", len(lifts), "| they are the closing ones:", lifts == {tuple(sorted({(0, 1): a, (0, 2): b, (1, 2): c}.items())) for a, b, c in itertools.product(pair[0, 1], pair[0, 2], pair[1, 2]) if norm(mul(c, a)) == b})
# lists: how often must each joint placement be there, if each pair possibility is to be seen just once
L = [dict(l) for l in sorted(lifts)]; eq = [([1 if l[ij] == g else 0 for l in L], 1) for ij in pair for g in pair[ij]]; A = [[F(x) for x in a] + [F(b)] for a, b in eq]; r = 0
for c in range(4):
    i = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
    if i is None: continue
    A[r], A[i] = A[i], A[r]; A[r] = [x / A[r][c] for x in A[r]]; A = [[x - row[c] * y for x, y in zip(row, A[r])] if k != r else row for k, row in enumerate(A)]; r += 1
print("equations of rank %d for 4 numbers, without contradiction: %s; the only answer: %s" % (r, all(row[4] == 0 for row in A[r:]), [str(row[4]) for row in A[:4]]))
# moving one local frame
close = lambda t: norm(mul(t[2], t[0])) == t[1]
def shift(t, i): a, b, c = t; s1 = norm(mul(mul(inv(g0), s_), g0)); return {0: (norm(mul(a, s1)), norm(mul(b, s1)), c), 1: (norm(mul(s_, a)), b, norm(mul(c, s_))), 2: (a, norm(mul(s_, b)), norm(mul(s_, c)))}[i]
T = list(itertools.product(pair[0, 1], pair[0, 2], pair[1, 2])); print("moving one frame: comparisons changed", sorted({sum(x != y for x, y in zip(t, shift(t, i))) for t in T for i in range(3)}), "| whether they close is never changed:", all(close(t) == close(shift(t, i)) for t in T for i in range(3)))
# the legs of each history at the place
for (w, z), u in zip(W, U):
    v = act(s_ if z is q else norm(mul(mul(inv(g0), s_), g0)), z, u)[1]; same = v.x * u.y == v.y * u.x; print("history", w, "| its two legs at the place are", "one line" if same else "two lines, mirror images of each other")
