"""B2153, part 2: are the listening seats' "four things with a hidden sign, and a group of 24 behind them" our tick at the state that no move disturbs?
The state: the two records are the quaternions i and j.  The moves: add (a, b) -> (a b, b), exchange (a, b) -> (b, a), tick = add then exchange: (a, b) -> (a b, a).
Asked, exactly, in quaternions with rational parts:
 1. each move sends the state to a turned copy of itself; which unit quaternions carry the turn (there are always two, u and -u)?
 2. which carriers lie among the 24 units with whole and half parts, and of what order are they?
 3. the tick's carriers: do the four turned copies of each, acting on one another by x * y = x y x^-1, make the one four-thing in which
    each keeps itself and turns the three others in a ring?  Is the cube of the carrier of order six minus one?
 4. three ticks on the state itself.
No measured number.     python3 the_tick_at_the_state_no_move_disturbs.py [plant]     the plant takes add in the place of the tick and must fail"""
import itertools, sys
from fractions import Fraction as F
PLANT = "plant" in sys.argv
def mul(p, q): a, b, c, d = p; e, f, g, h = q; return (a*e - b*f - c*g - d*h, a*f + b*e + c*h - d*g, a*g - b*h + c*e + d*f, a*h + b*g - c*f + d*e)
def norm(p): return sum(x * x for x in p)
def inv(p): n = norm(p); return (p[0] / n, -p[1] / n, -p[2] / n, -p[3] / n)
def act(u, x): return mul(mul(u, x), inv(u))
ONE, I, J, K = (F(1), F(0), F(0), F(0)), (F(0), F(1), F(0), F(0)), (F(0), F(0), F(1), F(0)), (F(0), F(0), F(0), F(1)); neg = lambda p: tuple(-x for x in p)
NAME = {ONE: "1", I: "i", J: "j", K: "k", neg(ONE): "-1", neg(I): "-i", neg(J): "-j", neg(K): "-k"}
def say(q): return NAME.get(q) or "(" + " ".join(("%+d" % (2 * x) if (2 * x).denominator == 1 else "%+s" % (2 * x)) for x in q) + ")/2"
T24 = [tuple(F(s) * x for x in e) for e in (ONE, I, J, K) for s in (1, -1)] + [tuple(F(s, 2) for s in signs) for signs in itertools.product((1, -1), repeat=4)]
assert len(set(T24)) == 24 and all(mul(p, q) in T24 for p in T24 for q in T24)                       # the 24 units are closed under multiplying
def order(u):
    p, n = u, 1
    while p != ONE: p = mul(p, u); n += 1
    return n
MOVES = {"add": lambda a, b: (mul(a, b), b), "exchange": lambda a, b: (b, a), "tick": lambda a, b: (mul(a, b), a)}
def carrier(move):
    """a quaternion u, not nought, with u i u^-1 = a' and u j u^-1 = b'; it is fixed up to a number, and is found among small whole ones"""
    a2, b2 = MOVES[move](I, J)
    for u in itertools.product(range(-1, 2), repeat=4):
        u = tuple(F(x) for x in u)
        if norm(u) and act(u, I) == a2 and act(u, J) == b2: return u
def ring(four):
    t = [[four.index(act(x, y)) for y in four] for x in four]
    return all(t[a][a] == a and sorted(t[a]) == [0, 1, 2, 3] and all(t[a][b] != b for b in range(4) if b != a) for a in range(4))
if __name__ == "__main__":
    ok = True
    for m in MOVES:
        u = carrier(m); a2, b2 = MOVES[m](I, J); n = norm(u)
        print("%-9s (i, j) -> (%s, %s); a carrier has length squared %s; among the 24: %s" % (m, say(a2), say(b2), n, "yes" if n in (1, 4) else "no (it turns the cube in a way that the 24 do not hold; the group that holds it has 48)"))
    u = carrier("add" if PLANT else "tick")
    if norm(u) not in (1, 4): print("the plant: add has no carrier among the 24"); sys.exit(1)
    w = tuple(x / 2 for x in u) if norm(u) == 4 else u
    if order(w) != 6: w = neg(w)
    for c in (w, neg(w)):
        four = sorted({act(g, c) for g in T24}); cube = mul(mul(c, c), c)
        print("the tick's carrier %-14s order %d, real part %s, its cube is %s; its turned copies: %d; each keeps itself and turns the three others in a ring: %s" % (say(c), order(c), c[0], say(cube), len(four), ring(four))); ok &= len(four) == 4 and ring(four)
    ok &= order(w) == 6 and mul(mul(w, w), w) == neg(ONE) and order(neg(w)) == 3 and w[0] == F(1, 2)
    axes = sorted(tuple(int(2 * c) for c in x[1:]) for x in {act(g, w) for g in T24}); print("the four axes: %s (the four diagonals of a cube)" % axes); ok &= len({tuple(abs(c) for c in a) for a in axes}) == 1
    a, b = I, J
    for _ in range(3): a, b = MOVES["tick"](a, b)
    print("three ticks: the state is (%s, %s) again; the carrier of order six, three times, is %s" % (say(a), say(b), say(mul(mul(w, w), w)))); ok &= (a, b) == (I, J)
    print("so: the four things are the four ways the tick turns the state; the turn is a third of a turn about a diagonal, three are a full turn,\nand a full turn is minus one on the carrier of order six. Which of the two carriers is meant, the turn itself does not say." if ok else "NOT SO"); sys.exit(0 if ok else 1)
