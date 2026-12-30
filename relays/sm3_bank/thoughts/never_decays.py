"""Does the lightest odd wave on three ticks never decay?  Row 2652 against the two special points.  Own code, exact but for the overlaps; no data.
python3 relays/sm3_bank/thoughts/never_decays.py [--control]   (the control puts the same term at both points and still asks for a decay: exit 1)"""
import itertools, sys
from fractions import Fraction as Fr
import numpy as np
CONTROL = "--control" in sys.argv[1:]
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


H = Fr(1, 2)
# a motion: signs of the three steps, then a slide; lengths are one, whole steps are nothing
screw = [((1, -1, -1), (H, H, 0)), ((-1, 1, -1), (0, H, H)), ((-1, -1, 1), (H, 0, H))]
turn = ((-1, -1, -1), (0, 0, 0))
shift = ((1, 1, 1), (H, H, H))
one = ((1, 1, 1), (0, 0, 0))
do = lambda g, x: tuple((s * Fr(a) + t) % 1 for s, a, t in zip(g[0], x, g[1]))
mul = lambda g, h: (tuple(a * b for a, b in zip(g[0], h[0])), tuple((s * Fr(t) + u) % 1 for s, t, u in zip(g[0], h[1], g[1])))
G = {one: (0, 0)}
gens = {screw[0]: (1, 0), screw[1]: (0, 1), turn: (0, 0)}       # the two bits are the records' sign
while True:
    new = {mul(a, g): tuple((x + y) % 2 for x, y in zip(G[a], b)) for a in G for g, b in gens.items()}
    if all(k in G for k in new):
        say("the sign on the records is one for each motion", all(G[k] == v for k, v in new.items()))
        break
    G = {**new, **G}
say("eight motions, the third half-turn among them", len(G) == 8 and mul(screw[0], screw[1]) in G, str(len(G)))
inv = lambda g: next(h for h in [(g[0], tuple((-s * Fr(t)) % 1 for s, t in zip(g[0], g[1])))])
say("the shift takes the history to itself and keeps every sign", all(mul(mul(shift, g), inv(shift)) == g for g in G))

pts = {tuple(p) for p in itertools.product((Fr(0), H), repeat=3) if any(do(g, p) == p for g in G if g[0] == (-1, -1, -1))}
places = {frozenset(do(g, p) for g in G) for p in pts}
say("two special points", len(places) == 2)
P, Q = places
say("the shift changes the two over", {do(shift, p) for p in P} == set(Q))

# waves: size cos/sin on the space, with form signs; chi: what each motion does to the wave's component
grid = [k for k in itertools.product(range(-1, 2), repeat=3)]


def waves(comp):
    """waves with |k| up to one in each step that the eight motions leave alone; comp(g): the sign on the component"""
    M = np.zeros((len(grid),) * 2, complex)
    at = {k: i for i, k in enumerate(grid)}
    for g in G:
        for k in grid:
            k2 = tuple(a * s for a, s in zip(k, g[0]))         # f(g^-1 x) of exp(2 pi i k x)
            ph = np.exp(-2j * np.pi * float(sum(a * t for a, t in zip(k2, g[1]))))
            M[at[k2], at[k]] += comp(g) * ph / 8
    w, v = np.linalg.eigh((M + M.conj().T) / 2)
    return v[:, w > .5].T


sgn = lambda bits, c: (-1) ** (bits[0] * c[0] + bits[1] * c[1])
odd_of = np.array([sum(k) % 2 for k in grid])
kinds = {"the known forces": lambda g: 1, "the twelve heavy ones": lambda g: sgn(G[g], (1, 0))}
for d in range(3):
    kinds["matter, a step along %d with its own label" % (d + 1)] = lambda g, d=d: g[0][d] * g[0][d]
at_points = lambda W, pl: sum(np.outer(f.conj(), f) for p in pl for f in [W @ np.exp(2j * np.pi * np.array([[float(sum(a * x for a, x in zip(k, p)))] for k in grid]))[:, 0]])
for name, c in kinds.items():
    W = waves(c)
    odd = np.array([abs(w[odd_of == 1]).max() > 1e-9 for w in W])
    pure = all(abs(w[odd_of == 1]).max() < 1e-9 or abs(w[odd_of == 0]).max() < 1e-9 for w in W)
    if not pure:                                       # separate the two by hand
        S = np.diag((-1.) ** odd_of)
        w, v = np.linalg.eigh(W.conj() @ S @ W.T)
        W = v.T @ W
        odd = w < 0
    k2 = np.array([[sum(a * a for a in k) for k in grid]])
    en = (abs(W) ** 2 * k2).sum(1)
    still = np.array([abs(w[13]) > .99 for w in W])
    A, B = at_points(W, P), at_points(W, Q)
    j = lambda X: abs(X[np.ix_(odd, ~odd)]).max()
    say("%s: odd waves %d, even %d, light ones even" % (name, odd.sum(), (~odd).sum()), odd.any() and not (still & odd).any())
    a, b = j(A), j(A + B)
    if a > 1e-9:
        say("   a term at one point joins odd to even, the same at both does not", (b if CONTROL else a) > 1e-9 and b < 1e-9, "%.2f and %.0e" % (a, b))
        say("   it joins them to the light one itself", abs(A[np.ix_(odd, still)]).max() > 1e-9 if still.any() else True, "" if still.any() else "no light one of this size")
    else:
        print("   its size is nothing at the points")
# which kinds have the lightest odd wave?  equal lengths; the square of the wave's number, by the signs of a component
grid = [k for k in itertools.product(range(-2, 3), repeat=3)]
odd_of = np.array([sum(k) % 2 for k in grid])
k2 = np.array([sum(a * a for a in k) for k in grid])


def lowest_odd(c):
    W = waves(c)
    Pr = W.T @ W.conj()                                # which plain waves take part
    d = np.real(np.diag(Pr))
    return min(k2[(d > 1e-9) & (odd_of == 1)], default=None)


letters = {"no sign": (0, 0), "the sign": (1, 0)}
vol = lambda g: g[0][0] * g[0][1] * g[0][2]
half = lambda g, d: g[0][d] * vol(g)                   # a direction under the space part without the turn over
print("the lightest odd wave, square of its number (one: a whole wave along one step)")
for nm, c in letters.items():
    f4 = lowest_odd(lambda g: sgn(G[g], c))
    fs = [lowest_odd(lambda g, d=d: sgn(G[g], c) * g[0][d]) for d in range(3)]
    ma = {lowest_odd(lambda g, d=d, l=l, h=h: sgn(G[g], c) * half(g, d) * half(g, l) * (vol(g) if h else 1)) for d in range(3) for l in range(3) for h in (0, 1)}
    print("   force, letters with %s: as a force in four directions %s, along the three steps %s; matter: from %s" % (nm, f4, fs, min(ma)))
    if nm == "no sign":
        say("   the known forces' own odd wave as a force in four directions is not among the lightest", f4 == 3)
    else:
        say("   the twelve that carry colour and charge are among the lightest", f4 == 1)
print("ALL AS SAID" if ok else "NOT ALL AS SAID"); sys.exit(0 if ok else 1)
