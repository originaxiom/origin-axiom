"""THREE_TO_MAKE_ONE.md: what matter carries beside its two spins, on the two flat closed odd histories; what the sums ask for on the tick; what a smooth crease would hold. Wave by wave, heavy ones too, by traces. Exact. No data. python3 three_to_make_one.py"""
import itertools
from fractions import Fraction as F
h = F(1, 2); rng = 2
def mat(p, s): return tuple(tuple(s[r] if c == p[r] else 0 for c in range(3)) for r in range(3))
def mul(A, B): return tuple(tuple(sum(A[r][k] * B[k][c] for k in range(3)) for c in range(3)) for r in range(3))
def app(A, v): return tuple(sum(A[r][k] * v[k] for k in range(3)) for r in range(3))
det = lambda A: sum(A[0][i] * (A[1][(i + 1) % 3] * A[2][(i + 2) % 3] - A[1][(i + 2) % 3] * A[2][(i + 1) % 3]) for i in range(3)); tr = lambda A: sum(A[r][r] for r in range(3)); idp = (0, 1, 2)
gens = [(mat(idp, (-1, -1, -1)), (0, 0, 0)), (mat(idp, (-1, -1, 1)), (h, 0, h)), (mat(idp, (-1, 1, -1)), (0, h, h))]; tick = [(mat((1, 2, 0), (1, 1, 1)), (0, 0, 0))]
def group(G):
    one = (mat(idp, (1, 1, 1)), (F(0),) * 3); S, new = {one}, [one]
    while new:
        g = new.pop()
        for a in G:
            q = (mul(a[0], g[0]), tuple((x + y) % 1 for x, y in zip(app(a[0], g[1]), a[1])))
            if q not in S: S.add(q); new.append(q)
    return sorted(S)
three, one = group(gens), group(gens + tick); assert (len(three), len(one)) == (8, 24)
def proper(g): s = det(g[0]); return s, tuple(tuple(s * x for x in r) for r in g[0])
def order3(R): return tr(R) == 0
def label(name, g):
    s, R = proper(g); t = tr(R); q = tr(mul(R, R)); v = s * t
    return {"nothing": 1, "nothing, T minus": s, "one direction": v, "two directions": v * v, "two without order": (t * t + q) // 2, "an area": (t * t - q) // 2, "ring, T minus": s * (0 if order3(R) else 3), "ring": 0 if order3(R) else 3}[name]
def waves(G, name, hand, sign=None):
    """for every shell of steps: how many waves of this hand the closed history keeps. The left half of the two spins has the trace 1 + tr R, the right the same with T's sign turned"""
    P = set(itertools.product(range(-rng, rng + 1), repeat=3)); out = {}
    while P:
        p = min(P); shell = {app(g[0], p) for g in G}; P -= shell; n = 0
        for g in G:
            s, R = proper(g); a = (1 + tr(R)) * label(name, g) * (s if hand < 0 else 1)
            if sign: a *= sign(R)
            if a:
                for k in shell:
                    if app(g[0], k) == k: e = sum(x * y for x, y in zip(k, g[1])) % 1; n += a * (1 if e == 0 else -1)
        assert n % len(G) == 0; out[min(shell)] = n // len(G)
    return out
times = lambda d, m: {k: m * v for k, v in d.items()}
both = lambda G, name, sign=None: (waves(G, name, 1, sign), waves(G, name, -1, sign))
print("three ticks: is the field with a label, wave by wave, so many copies of the field with none?  (shells: %d; any three lengths, since a shell here has one)" % len(waves(three, "nothing", 1)))
for name, size, T in (("one direction", 3, "nothing, T minus"), ("two directions", 9, "nothing"), ("two without order", 6, "nothing"), ("an area", 3, "nothing")):
    A, B = both(three, name), both(three, T); print("  %-18s = %d copies: %s | the same everywhere: %d of one hand, %d of the other" % (name, size, all(a == times(b, size) for a, b in zip(A, B)), A[0][(0, 0, 0)], A[1][(0, 0, 0)]))
diag = lambda i: (lambda R: R[i][i]); print("  with a sign on the records (Q and L) and without: the same waves:", all(both(three, n, diag(i)) == both(three, n) for n in ("nothing", "one direction") for i in range(3)))
print("the tick closed flat: is a direction a ring of three, 1 + w + w^2, that the tick turns?  (shells: %d)" % len(waves(one, "nothing", 1)))
for name, rings, T in (("one direction", 1, "ring, T minus"), ("two directions", 3, "ring"), ("two without order", 2, "ring"), ("an area", 1, "ring")):
    A, B = both(one, name), both(one, T); print("  %-18s = %d ring(s): %s" % (name, rings, all(a == times(b, rings) for a, b in zip(A, B))))
# a ring on the tick is the plain field on three ticks: the shells of the tick, taken apart
A, B = waves(one, "ring", 1), waves(three, "nothing", 1); G = {app(g[0], (0, 0, 0)) for g in one}
def big(p): return min(app(g[0], p) for g in one)
sumup = {}
for p, n in B.items(): sumup[big(p)] = sumup.get(big(p), 0) + n
print("  a ring on the tick = the field with none on three ticks, wave by wave:", A == sumup)
# the tick with its turn parting the force: all 243 ways to turn five letters by thirds; those that leave the known forces; matter with n0, n1, n2 pieces that carry the thirds 1, w, w^2
def sums(states):
    """the five sums that have to vanish for the known forces; a state is (colour letters, weak letters), the charge -c/3 + w/2"""
    out = [F(0)] * 5
    for c, w in states:
        y, col, wk = F(-c, 3) + F(w, 2), (1, 3, 3, 1)[c], (1, 2, 1)[w]; out[0] += (0, 1, -1, 0)[c] * wk; out[1] += (0, 1, 1, 0)[c] * wk * y; out[2] += (0, 1, 0)[w] * col * y; out[3] += col * wk * y ** 3; out[4] += col * wk * y
    return out
kinds = [(c, w) for c in range(4) for w in range(3) if (c + w) % 2 == 0]; ways = [w for w in itertools.product(range(3), repeat=5) if len(set(w)) == 2 and 3 in (w.count(x) for x in set(w))]; free, none = None, set()
for w in ways:
    a = next(x for x in set(w) if w.count(x) == 3); b = next(x for x in set(w) if w.count(x) == 2); third = {k: (a * k[0] + b * k[1]) % 3 for k in kinds}; none.add(tuple(sorted(k for k in kinds if third[k] == 0)))
    good = {n for n in itertools.product(range(7), repeat=3) if any(n) and not any(sums([k for k in kinds for _ in range(n[-third[k] % 3])]))}; free = good if free is None else free & good; assert good == free
print("the tick, turn of order six: ways that leave the known forces: %d of 243 | with nothing beside, what is left has sums that vanish: %s" % (len(ways), any(not any(sums(k)) for k in none)))
print("  what matter may carry (pieces with the thirds 1, w, w^2, up to six each) so that the sums vanish: %s" % sorted(free))
names = {(1, 1): "Q", (2, 0): "u", (0, 2): "e", (2, 2): "d", (3, 1): "L", (0, 0): "the neutral one"}
seen = {tuple(sorted(names[k] for k in left)) for left in none}; print("  with nothing beside, what is left, by the way the letters turn:", sorted(seen))
print("  Q, u and e carry three different thirds in every one of the 60 ways:", all(len({(next(x for x in set(w) if w.count(x) == 3) * c + next(x for x in set(w) if w.count(x) == 2) * v) % 3 for c, v in ((1, 1), (2, 0), (0, 2))}) == 3 for w in ways))
# against it: a crease that is a thin tube with a field of the charge inside. Along diag(2, 2, 2, -3, -3) times s the way round is a third on three letters and nothing on two
tubes = [F(k, 6) for k in range(-6, 7) if (2 * F(k, 6)) % 1 == F(1, 3) and (3 * F(k, 6)) % 1 == 0]; print("against it: a smooth tube along the charge with that way round it: s =", [str(x) for x in tubes], "| the sum over the letters vanishes: %s | then T done twice is nothing at the two points, and one copy leaves %d of each state: a whole family, the missing states bound to the tube" % (all(3 * 2 * x - 2 * 3 * x == 0 for x in tubes), 2 * F(1, 2)))
# not only the flat ones: the tick done n times, n odd. The least crease with which the own spin comes back (B2064, theorem 1: m (1/2 + 2b) and m (1/2 - 2b) both a half, b the turn of the cube over two), and what stands for a plain piece with a phase of the turn
def power(n): a, b, c, d = 1, 0, 0, 1; [(a, b, c, d) for _ in range(0)]; M = [[1, 0], [0, 1]]; [M.__setitem__(slice(None), [[M[0][0] + M[0][1], M[0][0]], [M[1][0] + M[1][1], M[1][0]]]) for _ in range(n)]; return M
rows = []
for n in range(1, 26, 2):
    M = power(n); t, dt = M[0][0] + M[1][1], M[0][0] * M[1][1] - M[0][1] * M[1][0]; back = all((M[r][c] - (r == c)) % 2 == 0 for r in range(2) for c in range(2)); b2 = F(0) if back else F(1, 3)
    crease = next(m for m in range(1, 13) if all((m * (F(1, 2) + e * b2)) % 1 == F(1, 2) for e in (1, -1)))
    # a step under a phase z of the turn needs z among the run's own numbers: x x - t x + dt has no root of one that is nothing after 2, 3 or 6 times
    step = any(p == 0 for p in (1 - t + dt, 1 + t + dt, dt - 1 or t + 1, dt - 1 or t - 1)); rows.append((n, t % 2 == 0, back, crease, step)); assert dt == -1
print("the tick done n times, n odd up to 25: the parities are back just if 3 divides n: %s | the crease is of order 1 then and 3 otherwise: %s | a sign on the records just where there is no crease: %s | a step besides the constant, for any phase of the turn: %s" % (all(r[2] == (r[0] % 3 == 0) for r in rows), all(r[3] == (1 if r[0] % 3 == 0 else 3) for r in rows), all(r[1] == (r[3] == 1) for r in rows), any(r[4] for r in rows)))
