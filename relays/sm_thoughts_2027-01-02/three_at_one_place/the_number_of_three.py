"""Does the record's own number of three (B2106, theorem 4) tell one event from three pairs? A = 2 M - tr M; the number of a pair n = tr(A B) / 2, of three t = tr(A B C) / 2, and t t = - det of the table of the pairs.
Whole numbers only.   python3 the_number_of_three.py            --control: the third history is read with its two records exchanged, and not moved to the place"""
import itertools, math, random, sys
BAD = "--control" in sys.argv
mul = lambda A, B: (A[0] * B[0] + A[1] * B[2], A[0] * B[1] + A[1] * B[3], A[2] * B[0] + A[3] * B[2], A[2] * B[1] + A[3] * B[3]); tr = lambda A: A[0] + A[3]; det = lambda A: A[0] * A[3] - A[1] * A[2]
inv = lambda A: tuple(det(A) * x for x in (A[3], -A[1], -A[2], A[0])); thing = lambda M: (2 * M[0] - tr(M), 2 * M[1], 2 * M[2], 2 * M[3] - tr(M))
def word(w):
    M = (1, 0, 0, 1)
    for t in w: M = mul(M, (t, 1, 1, 0))
    return M
def put(g, M):                                                                                         # the same history seen from the place to which g takes its own
    N = mul(mul(g, M), inv(g)); return N
half = lambda x: (x // 2 if x % 2 == 0 else 1 / 0)
n_ = lambda A, B: half(tr(mul(A, B))); three = lambda A, B, C: half(tr(mul(mul(A, B), C)))
table = lambda a, b, c, x, y, z: a * b * c + 2 * x * y * z - a * z * z - b * y * y - c * x * x              # det of ((a x y) (x b z) (y z c))
rnd = random.Random(1); ok = 0
for _ in range(2000):
    A, B, C = (thing(tuple(rnd.randint(-9, 9) for _ in range(4))) for _ in "abc"); ok += three(A, B, C) ** 2 == -table(n_(A, A), n_(B, B), n_(C, C), n_(A, B), n_(A, C), n_(B, C))
print("t t = - det of the pairs: %d of 2000 made-up threes" % ok)
g0, s, one = (0, 1, -1, 2), (1, 0, -1, -1), (1, 0, 0, 1); A, B, C = (word(w) for w in ((3,), (1, 3, 2), (1, 1, 2)))
if BAD: C = put((0, 1, 1, 0), C)
# a turn with determinant - 1 takes a way to its mirror image; a history read along its way keeps its sense, so that its thing goes over as it is
lift = {k: [thing(put(k, M)) for M in (put(g0, A), B, C)] for k in (one, s)}
print("own numbers:", [n_(x, x) for x in lift[one]])
for i, j, k in itertools.product((0, 1), repeat=3):                                                    # comparison of first and second, first and third, second and third: nought, or with the mirror
    T = lambda e: lift[s] if e else lift[one]; x, y, z = n_(T(i)[0], lift[one][1]), n_(T(j)[0], lift[one][2]), n_(T(k)[1], lift[one][2]); d = -table(*(n_(v, v) for v in lift[one]), x, y, z); closes = (i + j + k) % 2 == 0
    r = math.isqrt(d) if d >= 0 else -1; print("%s | numbers of the pairs %5d %5d %5d | t t would be %7d%s" % ("closes" if closes else "  not ", x, y, z, d, "" if d == 0 else ", no square: no three in one frame have these pairs" if r * r != d else ", the square of %d" % r))
print("the number of three itself, for every joint placement:", sorted({three(lift[a][0], lift[b][1], lift[c][2]) for a, b, c in itertools.product((one, s), repeat=3)}))
# and the other way round: three in one frame that cross two by two go through one place just if their number is nought
def centre(A, B): v = (A[0] * B[1] - A[1] * B[0], A[0] * B[2] - A[2] * B[0], A[1] * B[2] - A[2] * B[1]); return v         # the one place of two that cross, up to a factor
same = lambda u, v: all(u[i] * v[j] == u[j] * v[i] for i in range(3) for j in range(3)); W = [thing(word(w)) for n in (1, 2, 3, 4) for w in itertools.product((1, 2, 3), repeat=n)]; W = [x for x in W]; cross = lambda A, B: n_(A, B) ** 2 < n_(A, A) * n_(B, B); cnt = {}
for A_, B_, C_ in itertools.combinations(W[:70], 3):
    if cross(A_, B_) and cross(A_, C_) and cross(B_, C_): key = (three(A_, B_, C_) == 0, same(centre(A_, B_), centre(A_, C_))); cnt[key] = cnt.get(key, 0) + 1
print("threes of closed words in one frame that cross two by two: (number nought, one place):", cnt)
