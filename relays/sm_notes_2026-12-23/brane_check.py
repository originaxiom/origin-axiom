"""Note 2's checks, exact: the act LR as what twelve 7-branes fail to cancel, E_10, the walls of eleven-dimensional supergravity, and the strings between pieces.
  python3 -B relays/sm_notes_2026-12-23/brane_check.py        (standard library and sympy; a few seconds; no input file; no data)
Conventions: L = [[1,1],[0,1]], R = [[1,0],[1,1]] (GENESIS); a [p,q] brane has K = [[1 + pq, -p^2], [q^2, 1 - pq]] and a row of branes the total K_n ... K_1 (DeWolfe, Hauer, Iqbal, Zwiebach)."""
import itertools, math, random, sys
from collections import Counter
from fractions import Fraction as F
import sympy as sp
mul = lambda A, B: (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3]); inv = lambda A: (A[3], -A[1], -A[2], A[0]); tr = lambda A: A[0]+A[3]
I, L, R = (1, 0, 0, 1), (1, 1, 0, 1), (1, 0, 1, 1); LR, RL = mul(L, R), mul(R, L); K = lambda v: (1+v[0]*v[1], -v[0]**2, v[1]**2, 1-v[0]*v[1])
stack = lambda N: [(1, 0)]*(N-1)+[(1, -1), (1, 1), (1, 1)]; good = []


def total(ch):
    P = I
    for v in ch: P = mul(K(v), P)
    return P


def say(ok, text): good.append(bool(ok)); print(("%s   " % bool(ok))+text)


def conjugate(X, Y, n):
    return next((g for g in itertools.product(range(-n, n+1), repeat=4) if g[0]*g[3]-g[1]*g[2] == 1 and mul(g, X) == mul(Y, g)), None)


print("1. words and the exceptional series")
for n in range(4):
    W = L
    for _ in range(n): W = mul(W, R)
    g = conjugate(total(stack(9+n)), W, 8); say(g is not None, "L R^%d (trace %d) is conjugate in SL(2, Z) to the total of the E_%d row, %d branes; by %s" % (n, tr(W), 9+n, 11+n, g))

print("2. what twelve can fail to cancel")
G = {"P": LR, "p": inv(LR), "Q": RL, "q": inv(RL)}; size = lambda A: sum(x*x for x in A)


def as_word(M):                                                            # descend in size; None if M is not a word in LR and RL
    w = ""
    while M != I:
        for d in (1, 2):
            c = min(itertools.product(G, repeat=d), key=lambda t: size(__import__("functools").reduce(lambda A, k: mul(A, inv(G[k])), t[::-1], M)))
            N = M
            for k in c[::-1]: N = mul(N, inv(G[k]))
            if size(N) < size(M): M, w = N, "".join(c)+w; break
        else: return None
    return w


random.seed(12); prim = [(p, q) for p in range(-4, 5) for q in range(-4, 5) if math.gcd(p, q) == 1]; draw = lambda n: total([random.choice(prim) for _ in range(n)])
say(all(as_word(mul(mul(x, g), inv(x))) is not None for x in (L, inv(L), R, inv(R)) for g in (LR, RL)), "the group of words in LR and RL is kept by the moves (it is SL(2, Z)'s commutator subgroup, free on the two; classical, main's B1667)")
say(all(as_word(draw(12)) is not None for _ in range(200)), "the remainder of twelve branes is a word in LR and RL: 200 draws of twelve random charges, each written out")
say(all(as_word(draw(n)) is None for n in (10, 11, 13, 14) for _ in range(50)), "control: the remainder of 10, 11, 13 or 14 branes never is (200 draws)")
half = total(stack(10)); g = conjugate(half, inv(half), 14); other = [(g[0]*p+g[1]*q, g[2]*p+g[3]*q) for p, q in stack(10)] if g else []
say(g and total(stack(10)+other) == I, "twelve and twelve, each an E_10 row, have total 1: one half leaves LR, the other its inverse, which is the same class")

print("3. E_10 from the branes, and from supergravity near a spacelike singularity")
ch = stack(10); det = lambda x, y: x[0]*y[1]-x[1]*y[0]


def form(ch): return [[F(-1) if i == j else F(det(ch[min(i, j)], ch[max(i, j)]), 2) for j in range(len(ch))] for i in range(len(ch))]


J = form(ch); dot = lambda u, v, J: sum(u[i]*J[i][j]*v[j] for i in range(len(u)) if u[i] for j in range(len(v)) if v[j]); e = lambda *s: [dict(s).get(i, 0) for i in range(12)]
roots = [e((i, 1), (i+1, -1)) for i in range(8)]+[e((7, 1), (8, 1), (9, -1), (10, -1)), e((10, 1), (11, -1))]
C = [[-dot(x, y, J) for y in roots] for x in roots]
g_ = sp.eye(10)-sp.ones(10, 10); gi = g_.inv(); w = [sp.Matrix([[(-1 if k == i else 1 if k == i+1 else 0) for k in range(10)]]) for i in range(9)]+[sp.Matrix([[1, 1, 1]+[0]*7])]
S = [[int((x*gi*y.T)[0]) for y in w] for x in w]


def ordered(M):                                                            # the hub first, then the arms, shortest first
    adj = [[j for j in range(10) if j != i and M[i][j]] for i in range(10)]; hubs = [i for i in range(10) if len(adj[i]) == 3]; assert len(hubs) == 1; h = hubs[0]; arms = []
    for s in adj[h]:
        p, q, l = h, s, [s]
        while [t for t in adj[q] if t != p]: p, q = q, [t for t in adj[q] if t != p][0]; l.append(q)
        arms.append(l)
    o = [h]+[x for l in sorted(arms, key=len) for x in l]; return [[int(M[i][j]) for j in o] for i in o], sorted(len(l)+1 for l in arms)


(Cb, ab), (Cs, as_) = ordered(C), ordered(S)
say(Cb == Cs and ab == as_ == [2, 3, 7] and sp.Matrix(Cb).det() == -1, "ten strings with no charge, and the ten walls of D = 11 supergravity's billiard (nine from the metric, one from the three-form): one and the same 10 x 10 matrix, T(2,3,7), determinant -1")


def move(ch, i, s):                                                        # neighbours i, i+1 change places; the action on charges and on strings
    ch, x, y, T = list(ch), ch[i], ch[i+1], [[int(a == b) for b in range(12)] for a in range(12)]
    if s > 0: M = K(y); n = (M[0]*x[0]+M[1]*x[1], M[2]*x[0]+M[3]*x[1]); k = next(t for t in range(-99, 99) if (x[0]+t*y[0], x[1]+t*y[1]) == n); ch[i], ch[i+1] = y, n; T[i][i], T[i][i+1], T[i+1][i], T[i+1][i+1] = -k, 1, 1, 0
    else: M = inv(K(x)); n = (M[0]*y[0]+M[1]*y[1], M[2]*y[0]+M[3]*y[1]); k = next(t for t in range(-99, 99) if (y[0]+t*x[0], y[1]+t*x[1]) == n); ch[i], ch[i+1] = n, x; T[i][i], T[i][i+1], T[i+1][i], T[i+1][i+1] = 0, 1, 1, -k
    return ch, T


act = lambda T, v: [sum(T[i][j]*v[j] for j in range(12) if T[i][j]) for i in range(12)]


def reflection_by_moves(r):                                                # carry the row until r joins two equal neighbours, exchange them, carry back; compare with the reflection, vector by vector
    fr, seen = [(ch, r, [])], {(tuple(ch), tuple(r))}
    for depth in range(6):
        nx = []
        for c, v, path in fr:
            z = [k for k in range(12) if v[k]]
            if len(z) == 2 and z[1] == z[0]+1 and c[z[0]] == c[z[1]]:
                for u in ([int(a == b) for b in range(12)] for a in range(12)):
                    x, c1 = u, ch
                    for i, s in path: c1, T = move(c1, i, s); x = act(T, x)
                    c1, T = move(c1, z[0], 1); x = act(T, x)
                    for i, s in path[::-1]: c1, T = move(c1, i, -s); x = act(T, x)
                    if c1 != ch or [F(t) for t in x] != [u[t]+dot(u, r, J)*r[t] for t in range(12)]: return None
                return depth
            for i in range(11):
                if v[i] == v[i+1] == 0: continue
                for s in (1, -1):
                    c2, T = move(c, i, s); v2 = act(T, v)
                    if (tuple(c2), tuple(v2)) not in seen and max(abs(t) for q in c2 for t in q) < 6: seen.add((tuple(c2), tuple(v2))); nx.append((c2, v2, path+[(i, s)]))
        fr = nx
    return None


D = [reflection_by_moves(r) for r in roots]
say(None not in D, "each of the ten reflections is a sequence of brane moves that returns the row and keeps the total LR (moves needed to bring the pair together: %s)" % D)
say(all(total(move(ch, i, s)[0]) == half for i in range(11) for s in (1, -1)), "every single move keeps the total act")

print("4. forces on the pieces, matter between them: strings with no charge and self-intersection -2 inside LR's own twelve branes")


def strings(on, M=2):
    out = []
    for v in itertools.product(range(-M, M+1), repeat=len(on)):
        u = [0]*12
        for k, x in zip(on, v): u[k] = x
        if any(v) and sum(u[i]*ch[i][0] for i in on) == sum(u[i]*ch[i][1] for i in on) == 0 and dot(u, u, J) == -2: out.append(u)
    return out


three, two = (0, 1, 2), (3, 4); Y = lambda u: F(1, 3)*sum(u[i] for i in three)-F(1, 2)*sum(u[i] for i in two)
say(len(strings(three)) == 6 and len(strings(two)) == 2, "on a piece of three equal branes 6 strings (with its two diagonal ones, su(3)); on a piece of two, 2 (su(2))")
ten = Counter((abs(sum(u[i] for i in three)), abs(sum(u[i] for i in two)), str(-Y(u))) for u in strings(three+two+(9, 10)) if u[9] == 1); five = Counter((abs(sum(u[i] for i in three)), abs(sum(u[i] for i in two)), str(-Y(u))) for u in strings(three+two+(5,)) if u[5] == 1)
print("       between the five and the pair B C (ends on three, ends on two, charge): count", dict(ten)); print("       between the five and one more A:", dict(five))
say(sorted(ten.values()) == [1, 3, 6] and sorted(five.values()) == [2, 3] and {k[2] for k in ten} | {k[2] for k in five} == {"2/3", "-1/6", "-1", "1/3", "-1/2"},
    "together 10 + 5 strings with the charges of one family, up to hand; every string also runs the other way, so no hand is chosen here")
print("all as the note says:", all(good)); sys.exit(0 if all(good) else 1)
