"""After M60: does the history's own spin take up a sign on the records? Own code; the 24 unit quaternions of the flat tick, exact.
python3 relays/sm3_bank/M60/the_sign_is_taken_up.py [--control]   (the control leaves the own spin out: exit 1)"""
import itertools, sys
from fractions import Fraction as F

CONTROL = "--control" in sys.argv[1:]
P = 1000003
w = next(pow(g, (P - 1) // 3, P) for g in range(2, 50) if pow(g, (P - 1) // 3, P) != 1)
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


def mul(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return (a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g, a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e)


one = (F(1), F(0), F(0), F(0))
Q8 = [tuple(F(s * int(i == k)) for i in range(4)) for k in range(4) for s in (1, -1)]
t = (F(1, 2),) * 4
G = {}
for k in range(3):
    x = one
    for _ in range(k):
        x = mul(x, t)
    for q in Q8:
        G[mul(q, x)] = k                              # which third of a turn
assert len(G) == 24 and all(mul(a, b) in G and G[mul(a, b)] == (G[a] + G[b]) % 3 for a in G for b in G)
inv = lambda a: pow(a, P - 2, P)
m = lambda x: x.numerator * inv(x.denominator) % P
spin = lambda q: 1 if CONTROL else 2 * q[0]
turn = lambda q: 4 * q[0] * q[0] - 1                  # a direction; on the flat tick also the ring of the three signs


def pair(f, g, grp):
    r = sum(m(F(f(q)[0])) * f(q)[1] * m(F(g(q)[0])) * g(q)[1] for q in grp) * inv(len(grp)) % P
    return r


ph = lambda k, e: pow(w, (k * e) % 3, P)
ring = lambda q: (spin(q) * turn(q), 1)
back = lambda q: (spin(q) * turn(q), 1)               # its trace is a real number
cut = [pair(back, (lambda q, e=e: (spin(q), ph(G[q], e))), G) for e in range(3)]
print("The flat tick, the history's own spin beside: how often each plain kind is in the ring of the three signs:", cut)
say("the ring with the own spin beside is the three plain kinds, one of each", cut == [1, 1, 1])
say("so it can be cut in three, and by nothing that the law would notice", pair(ring, back, G) == 3, "parts: %d" % pair(ring, back, G))
two = lambda q: (spin(q) * turn(q) ** 2, 1)
cut2 = [pair(two, (lambda q, e=e: (spin(q), ph(G[q], e))), G) for e in range(3)]
say("a direction and the ring are nine plain fields, three of each kind", cut2 == [3, 3, 3], str(cut2))
alone = sum(m(turn(q)) ** 2 for q in G) * inv(24) % P
say("the ring by itself, without a spin, cannot be cut", alone == 1)
signs = []
for u in range(1, 4):
    chi = lambda q: 1 if (q[0] or q[u]) else -1       # the sign that the unit u does not feel
    signs.append(all(spin(q) * chi(q) == spin(q) for q in Q8))
say("on three ticks: with any of the three signs the plain field is the plain field again", all(signs))
u, v = one, (F(0), F(1), F(0), F(0))
say("   the unit of the sign's own axis does it: turned by i, the own spin gets the sign that i does not feel",
    all(mul(mul(v, q), tuple(-x if n else x for n, x in enumerate(v))) == (q if (q[0] or q[1]) else tuple(-x for x in q)) for q in Q8))
print("ALL AS SAID" if ok else "SOMETHING IS NOT AS SAID")
sys.exit(0 if ok else 1)
