"""M131, sm3's own program: what goes with a curved history when it is laid as a sheet into a larger closed space.

Exact throughout (whole numbers mod a prime, sympy for the metric). Run plain: exit 0. With --control: exit 1.
"""
import sys
from itertools import product
from math import comb
import numpy as np
import sympy as sp

CONTROL = "--control" in sys.argv
bad = []


def say(name, ok, text):
    print(("ok   " if ok else "FAIL ") + name + ": " + text)
    if not ok:
        bad.append(name)


# ------------------------------------------------ the group of the run: add add add exchange, three times
# words: lists of (letter, +1/-1), letters 'a','b','t'
def inv(w):
    return [(x, -e) for x, e in reversed(w)]


def red(w):
    o = []
    for x in w:
        if o and o[-1][0] == x[0] and o[-1][1] == -x[1]:
            o.pop()
        else:
            o.append(x)
    return o


def use(f, w):
    o = []
    for x, e in w:
        o += f[x] if e == 1 else inv(f[x])
    return red(o)


A, B, Tt = [("a", 1)], [("b", 1)], [("t", 1)]
ADD = {"a": A + B, "b": B}
EXC = {"a": B, "b": A}


def after(f, g):
    return {x: use(f, g[x]) for x in "ab"}


P = after(after(after(ADD, ADD), ADD), EXC)
R = after(after(P, P), P)
lam = A + B + inv(A) + inv(B)
say("A1 the run", use(R, lam) == inv(lam),
    "the run takes the loop round the puncture to its own inverse, letter for letter; "
    f"lengths of the images of a and b: {len(R['a'])}, {len(R['b'])}")


def ab(w):
    return [sum(e for x, e in w if x == y) for y in "ab"]


MR = sp.Matrix([ab(R["a"]), ab(R["b"])])
MP = sp.Matrix([ab(P["a"]), ab(P["b"])])
nR, nP = abs((MR - sp.eye(2)).det()), abs((MP - sp.eye(2)).det())
say("A2 how many phases", (nR, nP) == (36, 3), f"kept by the run {nR}, kept by its ring {nP}")

# every phase of finite order kept by the run: (i/n, j/n)
q = 37 * 36 + 1                      # a prime with roots of order 36 in it?
while not (sp.isprime(q) and q % 36 == 1):
    q += 36
g = sp.primitive_root(q)
z36 = pow(int(g), (q - 1) // 36, q)
kept = []
for i, j in product(range(36), repeat=2):
    v = [(MR[r, 0] * i + MR[r, 1] * j) % 36 for r in (0, 1)]
    if v == [i, j]:
        kept.append((i, j))


def val(w, ch):                      # ch: exponent of z36 for a, b, t
    return sum(e * ch[x] for x, e in w) % 36


second = Tt + lam                    # the turn at the second point
heard = [c for c in kept for s in (0, 18)
         if val(Tt, dict(a=c[0], b=c[1], t=s)) != val(second, dict(a=c[0], b=c[1], t=s))]
twice = red(second + second)
# (t lam)^2 = t lam t^-1 . t t . lam = lam^-1 lam = 1 with t t = 1
by_hand = red(use(R, lam) + lam) == []
say("A3 at both points", len(kept) == 36 and not heard and by_hand,
    f"{len(kept)} phases, each with both lifts of the turn: the turn acts alike at the two points in every one; "
    "the turn at the second point, t times the loop round the puncture, done twice is nothing")
# control in general: with a second point t.g a cube root can never be heard, a sign can
can = {n: [k for k in range(1, n) if (2 * k) % n == 0] for n in (2, 3, 4, 5, 6)}
say("A4 in general", can[3] == [] and can[5] == [] and can[2] == [1],
    f"a phase of order n that the turn keeps can be heard at a second point only as k/n with 2k = 0 mod n: {can}")


# ------------------------------------------------ light things: the page's law, and the bending
def fox(w, ch):
    """derivatives of the word by a, b, t under the phase, mod q"""
    d, here = dict(a=0, b=0, t=0), 1
    for x, e in w:
        c = pow(z36, ch[x] % 36, q)
        if e == 1:
            d[x] = (d[x] + here) % q
            here = here * c % q
        else:
            here = here * pow(c, -1, q) % q
            d[x] = (d[x] - here) % q
    return [d["a"], d["b"], d["t"]]


def rank(M):
    M, r = [m[:] for m in M], 0
    for c in range(3):
        p = next((i for i in range(r, len(M)) if M[i][c] % q), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        k = pow(M[r][c], -1, q)
        M[r] = [v * k % q for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(v - f * u) % q for v, u in zip(M[i], M[r])]
        r += 1
    return r


REL = [Tt + A + inv(Tt) + inv(R["a"]), Tt + B + inv(Tt) + inv(R["b"]), Tt + Tt]


def light(c):
    """(b0 even, b0 odd, b1 even, b1 odd) of the smooth room, parted by the turn"""
    out = []
    for s in (0, 18):
        ch = dict(a=c[0], b=c[1], t=s)
        some = any(v % 36 for v in ch.values())
        out.append((0 if some else 1, 3 - rank([fox(w, ch) for w in REL]) - (1 if some else 0)))
    return out[0][0], out[1][0], out[0][1], out[1][1]


ringkept = [c for c in kept if [(MP[r, 0] * c[0] + MP[r, 1] * c[1]) % 36 for r in (0, 1)] == list(c)]
signs = [c for c in kept if c != (0, 0) and all(2 * v % 36 == 0 for v in c)]
nine = {(s, r): light(((s[0] + r[0]) % 36, (s[1] + r[1]) % 36)) for s in signs for r in ringkept}
steps = {v[2:] for v in nine.values()}
page = len(steps) == 1 and sum(next(iter(steps))) == 1
bend = sum(v[0] + v[1] for v in nine.values())
say("B1 the nine", len(signs) == 3 and len(ringkept) == 3 and page and bend == 0,
    f"three labels times three powers of the cube root: closed steps (turn even, turn odd) {sorted(steps)} for each of the nine; "
    f"things that do not change along the history, for all nine together: {bend}")

# ------------------------------------------------ the metric near the sheet, with c free
x, y, z, b, p1, p2, c, t = sp.symbols("x y z b p1 p2 c t", real=True)
X = [x, y, z, b, p1, p2]
n = 6
rr = b**2 + p1**2 + p2**2
al = sp.Matrix([0, x, 0, 0, 0, 0])                                  # the field of the twist: x dy
D = [sp.Matrix([0, 0, 0, 1, 0, 0]),
     sp.Matrix([0, 0, 0, 0, 1, 0]) - t * p2 * al,
     sp.Matrix([0, 0, 0, 0, 0, 1]) + t * p1 * al]
Y = [b, p1, p2]
yDy = sum((Y[i] * D[i] for i in range(3)), sp.zeros(n, 1))
fib = sum((D[i] * D[i].T for i in range(3)), sp.zeros(n, n))
# (sin r / r)^2 (|Dy|^2 - dr^2) + dr^2, up to second order in y
fib = fib - sp.Rational(1, 3) * (rr * fib - yDy * yDy.T)
warp = 1 - (p1**2 + p2**2) + c * b**2
if CONTROL:
    warp = 1 - (p1**2 + p2**2) + 2 * c * b**2
G = sp.diag(1, 1, 1, 0, 0, 0) * warp / z**2 + fib
at = {x: sp.Rational(1, 3), y: 2, z: sp.Rational(3, 2), b: 0, p1: 0, p2: 0}
g0 = G.subs(at)
gi = g0.inv()
d1 = [G.diff(v).subs(at) for v in X]
d2 = [[G.diff(u, v).subs(at) for v in X] for u in X]
low = [[[(d1[j][k, i] + d1[k][j, i] - d1[i][j, k]) / 2 for i in range(n)] for k in range(n)] for j in range(n)]


def Rm(i, j, k, l):
    s = (d2[j][k][i, l] + d2[i][l][j, k] - d2[i][k][j, l] - d2[j][l][i, k]) / 2
    for m in range(n):
        for h in range(n):
            if gi[m, h] != 0:
                s += gi[m, h] * (low[j][k][m] * low[i][l][h] - low[j][l][m] * low[i][k][h])
    return sp.expand(s)


Ric = sp.zeros(n, n)
for j in range(n):
    for k in range(j, n):
        Ric[j, k] = Ric[k, j] = sp.expand(sum(gi[i, l] * Rm(i, j, k, l) for i in range(n) for l in range(n) if gi[i, l] != 0))
# signs: a plane in the history must come out as minus one
plane = sp.simplify(Rm(0, 1, 1, 0) / (g0[0, 0] * g0[1, 1] - g0[0, 1]**2))
if plane == 1:
    Ric, sg = -Ric, -1
else:
    sg = 1
plane = sg * plane
want = sp.diag(*([(-2 + 2 - c) * g0[0, 0]] * 3 + [2 - 3 * c, 2 + 3, 2 + 3]))
say("C1 the sources", plane == -1 and sp.simplify(Ric - want) == sp.zeros(n, n),
    "with 1 - |y_P|^2 + c y_B^2 before the history (B one, P two directions, any twist t): along the history p - 2 - c b, "
    f"in P q + 2, in B q - 1 - 3c; found {[sp.simplify(Ric[i, i] / g0[i, i]) for i in (0, 3, 4)]} for p = 2, b = 1, q = 3")
shiftB = sp.simplify(-sum(sg * Rm(i, 3, 3, i) * gi[i, i] for i in range(3)))
shiftP = sp.simplify(-sum(sg * Rm(i, 4, 4, i) * gi[i, i] for i in range(3)))
say("C2 the shift", sp.simplify(shiftB - 3 * c) == 0 and shiftP == -3,
    f"the law of bending is nabla* nabla + ({shiftB}) in B and + ({shiftP}) in P: c = 0 is allowed and has no shift")


# ------------------------------------------------ half spins
def gammas(k):
    s1, s2, s3, e = (np.array(v, dtype=complex) for v in
                     ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]], [[1, 0], [0, 1]]))
    out = []
    for i in range(k):
        for s in (s1, s2):
            m = np.eye(1)
            for r in range(k):
                m = np.kron(m, s3 if r < i else s if r == i else e)
            out.append(m)
    return out


g8 = gammas(4)
sq = []
for m in range(1, 9):
    w = np.eye(16)
    for v in g8[:m]:
        w = w @ v
    s = (w @ w)[0, 0].real
    assert np.allclose(w @ w, s * np.eye(16))
    sq.append(int(round(s)))
say("D1 the turn done twice on half spins", sq == [(-1)**(m * (m - 1) // 2) for m in range(1, 9)],
    f"m directions to their opposite, one mirror twice being nothing, m = 1..8: {sq}")
alone = {}
for p in (4, 6, 8, 10):
    gm = gammas(p // 2)
    J = sum(gm[2 * i] @ gm[2 * i + 1] for i in range(p // 2)) / 2
    alone[p] = int(np.sum(np.abs(np.linalg.eigvalsh(1j * J)) < 1e-9))
say("D2 who does not feel the strong twist", alone == {p: comb(p // 2, p // 4) if p % 4 == 0 else 0 for p in alone},
    f"half spins on p directions turned by one field, left alone: {alone}")
vals = [np.sqrt(2), np.sqrt(3), np.sqrt(5), np.sqrt(2) + np.sqrt(3), np.sqrt(2) + np.sqrt(5)]
odd = []
for m in range(2, 6):
    for tw in product(vals + [1.0, 2.0, 3.0], repeat=m) if m < 5 else [(1.0, 1.0, 1.0, 1.0, 2.0), (1, 2, 3, 4, 5)]:
        k = sum(abs(np.dot(e, tw)) < 1e-9 for e in product((1, -1), repeat=m))
        if k % 2:
            odd.append((tw, k))
say("D3 unlike twists", not odd, "with another strength in each plane those left alone always come in an even number, never one")

print("DECISIVE:", "all as said" if not bad else "not as said: " + "; ".join(bad))
sys.exit(1 if bad else 0)
