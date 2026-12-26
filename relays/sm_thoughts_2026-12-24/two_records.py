"""FOUR_OF_US.md: two records on N copies, and what is left when they are undone in turn. Exact, whole complex numbers. No data. python3 two_records.py"""
import itertools
import random
random.seed(1973)
def mul(x, y): return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])
def add(x, y, s=1): return (x[0] + s * y[0], x[1] + s * y[1])
def mm(A, B): n = len(A); return [[(sum(mul(A[i][k], B[k][j])[0] for k in range(n)), sum(mul(A[i][k], B[k][j])[1] for k in range(n))) for j in range(n)] for i in range(n)]
def herm(n):
    M = [[None] * n for _ in range(n)]
    for i in range(n):
        M[i][i] = (random.randint(1, 6), 0)
        for j in range(i): a, b = random.randint(-4, 4), random.randint(-4, 4); M[i][j], M[j][i] = (a, b), (a, -b)
    return M
def det(M):
    n, d = len(M), (0, 0)
    for p in itertools.permutations(range(n)):
        s = (-1) ** sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n)); t = (s, 0)
        for i in range(n): t = mul(t, M[i][p[i]])
        d = add(d, t)
    return d
conj = lambda M: [[(x, -y) for x, y in r] for r in M]
left = lambda A, B: [[add(x, y, -1) for x, y in zip(r, s)] for r, s in zip(mm(A, B), mm(B, A))]
print("two tables A and B on N copies; AB - BA is what is left; the mirrored opposite of the world has the conjugate tables")
for n in range(1, 6):
    zero = same = turned = 0
    for _ in range(60):
        A, B = herm(n), herm(n); d, e = det(left(A, B)), det(left(conj(A), conj(B)))
        if d == (0, 0): zero += 1
        elif d == e: same += 1
        elif d == (-e[0], -e[1]): turned += 1
    print("N = %d: the determinant of what is left is nothing in %2d of 60, the same for the mirrored opposite in %2d, and turned round in %2d" % (n, zero, same, turned))
# a folded line and a folded box: the fold takes every way round to its reverse, so every trace is the same for both; here with the fold and a way round as matrices
def sym(n):
    """a fold: a matrix whose square is one, made by turning a diagonal of signs"""
    from fractions import Fraction as F
    v = [F(random.randint(-5, 5)) for _ in range(n)]; v[0] = F(7); q = sum(x * x for x in v); H = [[F(int(i == j)) - 2 * v[i] * v[j] / q for j in range(n)] for i in range(n)]; s = [random.choice((1, -1)) for _ in range(n)]
    return [[sum(H[i][k] * s[k] * H[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
rm = lambda A, B: [[sum(x * y for x, y in zip(r, c)) for c in zip(*B)] for r in A]; told = 0
for n in range(1, 7):
    for _ in range(20):
        r, s = sym(n), sym(n); x, y = rm(r, s), rm(s, r); P, Q = x, y                 # the way round is one fold after the other; backwards it is the other order
        for _ in range(4): told += sum(P[i][i] for i in range(n)) != sum(Q[i][i] for i in range(n)); P, Q = rm(P, x), rm(Q, y)
print("a folded line, states of one to six places, 120 tried: ways round that can be told from the same way backwards:", told)
