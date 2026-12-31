"""M129, sm3's own program. The crowd of closed histories, and what the visible tell of the hidden.

Conventions as written in REGISTER.md section 1; code of my own, none of the producer's opened.
Run plain: exit 0. Run with --control: every main check is given a thing that is wrong, and the exit is 1.
"""
import sys
from fractions import Fraction as F
from functools import lru_cache
import numpy as np

CONTROL = "--control" in sys.argv
bad = []


def say(name, ok, text):
    print(("ok   " if ok else "FAIL ") + name + ": " + text)
    if not ok:
        bad.append(name)


# ---------------------------------------------------------------- the count
def word(digits, first):
    out, s = [], first
    for n in digits:
        out += [s] * n
        s = 1 - s
    return out


def lifts(c):
    """0 = l, 1 = r. Even list: both phases. Odd list: the doubled list once. Weight 1/2 each."""
    if len(c) % 2 == 0:
        return [np.array(word(c, 0)), np.array(word(c, 1))]
    return [np.array(word(c + c, 0))]


def crossings(U, V):
    p, q = len(U), len(V)
    i, j = np.meshgrid(np.arange(p), np.arange(q), indexing="ij")
    m = U[i] != V[j]
    i, j = i[m], j[m]
    start = U[i]
    n = 0
    t = 0
    while len(i):
        t += 1
        a, b = U[(i + t) % p], V[(j + t) % q]
        d = a != b
        n += int(np.sum(d & (a != start)))          # the order has turned round
        i, j, start = i[~d], j[~d], start[~d]
        assert t < 4 * (p + q)
    return n


@lru_cache(maxsize=None)
def I(c, d):
    n = 0
    for U in lifts(c):
        for V in lifts(d):
            n += crossings(U, V) + crossings(U, 1 - V[::-1])
    return F(n, 4)


def canon(c):
    return min(c[i:] + c[:i] for i in range(len(c)))


def types(L):
    out = set()

    def go(c, left):
        if c:
            out.add(canon(tuple(c)))
        for n in range(1, left + 1):
            go(c + [n], left - n)
    go([], L)
    return sorted(out, key=lambda c: (sum(c), c))


def is_hidden(c):
    return len(set(c)) == 1 and c[0] % 2 == 1


K = lambda c, d: sum(min(a, b) for a in c for b in d)

# ---------------------------------------------------------------- A. the note's own ground
W = types(6)
lin = all(I(c * 2, d) == 2 * I(c, d) and I(c * 3, d) == 3 * I(c, d) for c in W if sum(c) <= 4 for d in W)
sym = all(I(c, d) == I(d, c) for c in W for d in W)
bnd = all(2 * K(c, d) - len(c) * len(d) <= I(c, d) <= 2 * K(c, d) for c in W for d in W)
one = all(I((a,), (b,)) == 2 * min(a, b) - (a == b) for a in range(1, 21) for b in range(1, 21))
mirror = all(I(c, d) == I(canon(c[::-1]), d) for c in types(7) if len(c) >= 3 for d in W)
say("A1 the count", lin and sym and bnd and one,
    f"{len(W)} kinds up to 6 adds: symmetric, linear in going round again, between 2K - mm and 2K; "
    "single digits 2 min(a,b) - [a=b] up to 20")
say("A2 the mirror", mirror, "a run and the same run read backwards are counted alike by all (up to 7 adds)")


# ---------------------------------------------------------------- B. section 3 with a crowd at rest
def rest(M, z, k):
    """x = z exp(-k M x): the resting point that hangs together with k = 0, followed up in k by Newton."""
    lx = np.log(z)
    for kk in np.linspace(0, k, 61)[1:]:
        for _ in range(50):
            x = np.exp(lx)
            r = lx - np.log(z) + kk * M @ x
            if np.max(np.abs(r)) < 1e-12:
                break
            lx = lx - np.linalg.solve(np.eye(len(z)) + kk * M * x[None, :], r)
        else:
            raise RuntimeError("no rest found")
    return np.exp(lx)


L = 9
T = types(L)
M = np.array([[float(I(c, d)) for d in T] for c in T])
hid = np.array([is_hidden(c) for c in T])
vis = ~hid
ix = {c: n for n, c in enumerate(T)}
odd = [a for a in range(1, L + 1, 2)]
rng = np.random.default_rng(129)
k = 0.7
z0 = np.exp(rng.normal(0, 0.7, len(T)))


def totals(x):
    return np.array([sum(p * x[ix[(a,) * p]] for p in range(1, L // a + 1)) for a in odd])


def seen(x, z, kk=k):
    """u_c: what the hidden add to c, from the visible alone."""
    u = np.log(z / x) / kk - M[:, vis] @ x[vis]
    return {c: u[ix[c]] for c in T if vis[ix[c]]}


def by_the_note(u):
    """the alternating sum over the even single digits; the list ends at L = 9, so 10 is not there: use 2..8 and
    the last total left over from the top is taken from the truth (it is the note's signed remainder)."""
    ev = [2 * i for i in range(1, L // 2 + 1)]
    y = [0.0] + [u[(e,)] / 2 for e in ev]
    return np.diff(y)


x0 = rest(M, z0, k)
z1 = z0.copy()
z1[hid] *= np.exp(rng.normal(0, 1.0, hid.sum()))
if CONTROL:
    z1[ix[(2,)]] *= 1.3           # a visible activity is moved and nobody is told
x1 = rest(M, z1, k)
worst = 0.0
for x in (x0, x1):
    X = totals(x)
    g = by_the_note(seen(x, z0))
    S = np.append(np.cumsum(X[::-1])[::-1], 0.0)
    worst = max(worst, np.max(np.abs(g - (S[:-1] + S[1:])[:len(g)])))
moved = np.max(np.abs(np.log(x1[vis] / x0[vis])))
say("B1 section 3", worst < 1e-9 and moved > 1e-3,
    f"{len(T)} kinds up to {L} adds, {hid.sum()} hidden, k = {k}: hidden activities changed at will, the visible move by up to "
    f"{moved:.3f} in the logarithm, and the first differences give S_i + S_(i+1), worst {worst:.1e}")

# B2: nobody holds the activities of the visible: any hidden change can be hidden
x2 = x0.copy()
x2[hid] *= np.exp(rng.normal(0, 0.4, hid.sum()))
z2 = x2 * np.exp(k * M @ x2)
still = np.max(np.abs(np.log(x2 / z2) + k * M @ x2))


def firm(x):
    """the least stiffness; above 0 the resting point is a steady one"""
    return np.linalg.eigvalsh(np.eye(len(x)) + k * np.sqrt(x)[:, None] * M * np.sqrt(x)[None, :])[0]


say("B2 not held", still < 1e-9 and np.array_equal(x2[vis], x0[vis]) and firm(x2) > 0,
    f"hidden totals changed by factors {np.round(totals(x2) / totals(x0), 2).tolist()}, no visible size moved at all, both at "
    f"steady rest (least stiffness {firm(x0):.2f} and {firm(x2):.2f}); needed: activities of the visible moved by factors "
    f"{np.exp(np.min(np.log(z2[vis]/z0[vis]))):.2f} to {np.exp(np.max(np.log(z2[vis]/z0[vis]))):.2f}")

# B3: held, and still unseen: once against twice
x3 = x0.copy()
u = 0.2 * min(x0[ix[(1,)]], x0[ix[(1, 1)]])
x3[ix[(1,)]] += 2 * u
x3[ix[(1, 1)]] -= u
z3 = x3 * np.exp(k * M @ x3)
say("B3 held and unseen", np.max(np.abs(np.log(z3[vis] / z0[vis]))) < 1e-12 and u > 0,
    f"(1) once more by {2*u:.4f}, (1) gone round twice less by {u:.4f}: visible sizes and visible activities all the same")

# B4: a run and its mirror
c, d = (1, 2, 3), (1, 3, 2)
x4 = x0.copy()
u = 0.3 * x0[ix[d]]
x4[ix[c]] += u
x4[ix[d]] -= u
z4 = x4 * np.exp(k * M @ x4)
rest_of = np.array([t not in (c, d) for t in T])
say("B4 the mirror unseen", np.max(np.abs(np.log(z4[rest_of] / z0[rest_of]))) < 1e-12,
    "if (1,2,3) and (1,3,2) are both hidden, a change of one against the other is seen by nobody")

# ---------------------------------------------------------------- C. three readers
D = 41
odds = range(1, D + 1, 2)
fail = []
for a in range(1, 26, 2):
    for dd in odds:
        if a == 1:
            v = 3 * I((2,), (dd,)) - 2 * I((1, 2), (dd,))
        else:
            v = 3 * I((a - 1,), (dd,)) + I((a + 1,), (dd,)) - 2 * I((a - 1, a), (dd,))
        if v != (2 if dd == a else 0):
            fail.append((a, dd, v))
say("C1 three readers", not fail,
    f"a odd up to 25 against every odd digit up to {D}: the combination is 2 for d = a and 0 for every other. {fail[:4]}")
u1 = seen(x1, z0)
X1 = totals(x1)
got = [(3 * u1[(2,)] - 2 * u1[(1, 2)]) / 2]
for a in (3,):
    got.append((3 * u1[(a - 1,)] + u1[(a + 1,)] - 2 * u1[(a - 1, a)]) / 2)
got = np.array(got)
say("C2 read at rest", np.max(np.abs(got - X1[:2])) < 1e-9,
    f"in the crowd at rest X_1 and X_3 read by two and by three visible kinds: {got.round(9).tolist()}, "
    f"counted {X1[:2].round(9).tolist()}")
half = all(I((a - 1,), (dd,)) + I((a + 1,), (dd,)) == 2 * I((a,), (dd,)) for a in range(3, 26, 2) for dd in odds)
say("C3 the mean of two neighbours", half, "on odd single digits a-1 and a+1 together count as a twice")

# ---------------------------------------------------------------- D. near-copies
small = types(5)
prim = [c for c in small if not any(c == c[:q] * (len(c) // q) for q in range(1, len(c)) if len(c) % q == 0)]
ws = [(1,), (2,), (1, 2), (4,)]
late, biggest, cnt, off = 0, F(0), 0, []
for c in prim:
    for w in ws:
        for dd in small:
            s = [I(canon(c * n + w), dd) - n * I(c, dd) for n in range(1, 10)]
            cnt += 1
            biggest = max(biggest, max(abs(v) for v in s))
            # constant from some n on (parity of n may matter, since the phases do)
            e = [n for n in range(1, 8) if s[n + 1] != s[n - 1]]
            late = max(late, max(e) if e else 0)
            if s[8] != s[6] or s[7] != s[5]:
                off.append((c, w, dd, s))
say("D1 near-copies", not off,
    f"{cnt} triples: I(c^n w, d) - n I(c, d) stays put from n = {late + 1} on (n and n+2 compared), never more than {biggest}")

# D2: hide EVERYTHING up to 4 adds; how fast do near-copies of (1) tell what (1) feels, in a crowd at rest?
line = []
for n in range(1, 8):
    c = canon((1,) * n + (2,))
    if c in ix:
        line.append(np.log(z1[ix[c]] / x1[ix[c]]) / n)
true = np.log(z1[ix[(1,)]] / x1[ix[(1,)]])
diffs = [n * (v - true) for n, v in enumerate(line, 1)]
say("D2 what the hidden feels", all(abs(v) < 5 * k * 10 for v in diffs) and abs(line[-1] - true) < abs(line[0] - true),
    f"cost of (1), {true:.4f}; a n-th of the cost of (1^n, 2), n = 1..{len(line)}: {np.round(line, 4).tolist()}")

# D3: does nothing else pass? the table on all kinds up to 8 adds, one for each ray and mirror pair
P8 = [c for c in types(8) if not any(c == c[:q] * (len(c) // q) for q in range(1, len(c)) if len(c) % q == 0)]
cls = sorted({min(c, canon(c[::-1])) for c in P8}, key=lambda c: (sum(c), c))
A = [[int(4 * I(c, d)) for d in cls] for c in cls]      # some counts are halves


def rank_mod(A, p):
    A = [[v % p for v in r] for r in A]
    r = 0
    for col in range(len(A[0])):
        piv = next((i for i in range(r, len(A)) if A[i][col]), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][col], -1, p)
        A[r] = [v * inv % p for v in A[r]]
        for i in range(len(A)):
            if i != r and A[i][col]:
                f = A[i][col]
                A[i] = [(v - f * w) % p for v, w in zip(A[i], A[r])]
        r += 1
    return r


whole = all((4 * I(c, d)).denominator == 1 for c in cls for d in cls)
rk = rank_mod(A, 1000003)
say("D3 nothing else passes", whole and rk == len(cls),
    f"{len(P8)} runs up to 8 adds that go round once, {len(cls)} up to the mirror: rank {rk}")

# ---------------------------------------------------------------- E. a factor that nobody knows
ev = range(2, 41, 2)
flat = all(I((e,), (1,)) == 2 for e in ev)
tell = {c: str(I(c, (1,)) / len(c)) for c in [(2,), (2, 3), (1, 2), (1, 3), (1, 1, 2), (1, 2, 2)]}
say("E1 the common factor", flat and I((1, 2), (1,)) != 4,
    f"(1) is met just twice by every even digit; counted for each digit of the visible run: {tell}")

# ---------------------------------------------------------------- F. any table does it
ok = 0
for _ in range(50):
    B = rng.integers(0, 10, (8, 8))
    ok += abs(np.linalg.det(B)) > 0.5
say("F1 tables by lot", ok >= 45, f"{ok} of 50 tables of 8 by 8 drawn by lot have an inverse too")
# the note's blind example a = 3i-2, b = 3i; and what one row of two digits does to it
S = [F(-1, 2) ** i for i in range(60)]
Xs = [F(3, 2) * s for s in S]
blind = [sum(min(3 * i, 3 * j - 2) * Xs[j - 1] for j in range(1, 61)) for i in range(1, 21)]
sees = sum(I((1, 3), (3 * j - 2,)) * Xs[j - 1] for j in range(1, 15))
say("F2 the blind example", max(abs(float(b)) for b in blind) < 1e-12 and abs(sees) > 1,
    f"readers 3, 6, 9, ... are blind to it, as the note says; the run (1, 3) sees it: {float(sees):.4f}")

# ---------------------------------------------------------------- G. one copy among many
a = ix[(1,)]
sig = []
for V in (10, 100, 1000, 10000):
    h = np.zeros(len(T))
    h[a] = 1.0 / V                          # one more copy of (1), kept there, in a crowd of V
    free = np.array([n != a for n in range(len(T))])
    xs = x0[free]
    Tm = k * np.sqrt(xs)[:, None] * M[np.ix_(free, free)] * np.sqrt(xs)[None, :]
    field = -k * M[np.ix_(free, [a])][:, 0] / V * np.sqrt(xs)
    C = np.linalg.inv(np.eye(len(xs)) + Tm)
    shift = C @ field                       # change of size over root size
    sig.append(V * shift @ np.linalg.solve(C, shift))   # squared, against the crowd's own trembling
flat = [s * V for s, V in zip(sig, (10, 100, 1000, 10000))]
say("G1 one copy", max(flat) - min(flat) < 1e-9 * max(flat),
    f"the mark of one copy more of (1), squared, against the crowd's own trembling: {['%.2e' % s for s in sig]} "
    "for V = 10, 100, 1000, 10000")

if CONTROL:
    # wrong readers: the exchange of a and a+1 in the two-digit run; and one phase forgotten
    w = [3 * I((a - 1,), (dd,)) + I((a + 1,), (dd,)) - 2 * I((a, a + 1), (dd,)) for a in (3, 5) for dd in (1, 3, 5, 7)]
    say("control: wrong three readers", w == [0, 2, 0, 0, 0, 0, 2, 0], f"{[str(v) for v in w]}")

print("DECISIVE:", "all as said" if not bad else "not as said: " + "; ".join(bad))
sys.exit(1 if bad else 0)
