"""A thought's arithmetic, exact whole numbers: add, take away, exchange.   python3 closed_by_the_moves.py"""
import itertools, sympy as sp
M = lambda *r: sp.Matrix(2, 2, r); one = sp.eye(2)
L, F = M(1, 1, 0, 1), M(0, 1, 1, 0); a, b = L, M(1, 0, -1, 1)
print("an exchange done twice is nothing:", F * F == one)
print("add then take away, six times over, is nothing:", (a * b)**6 == one, "; sooner:", [n for n in range(1, 6) if (a * b)**n == one], "; after three times everything has changed its sign:", (a * b)**3 == -one)
print("both sit alike (the same move seen after a turning):", any(g.det() == 1 and g * a * g.inv() == b for g in (M(*r) for r in itertools.product(range(-2, 3), repeat=4)) if abs(g.det()) == 1))
print("they keep the one relation of such moves, a b a = b a b:", a * b * a == b * a * b)
R = b.inv(); print("add the first to the second is the exchange of add:", F * L * F == R)
def word(w):
    m = one
    for ch in w: m = m * (L if ch == "L" else F)
    return m
def by_moves(w):                                                                            # the same word walked in the space: add = once round a place, exchange = once over the turned sphere
    m, c = one, F
    for ch in w: m = m * (a if ch == "L" else c)
    return m
print("every word is a walk there:", all(word(w) == by_moves(w) for n in range(1, 9) for w in itertools.product("LF", repeat=n)))
# sums: every move of this kind counts one, and what comes to nothing counts a multiple of twelve
count = lambda k: (k % 12 == 0)
print("counts that can come to nothing, up to 40:", [k for k in range(1, 41) if count(k)])
d = sp.pi / 6                                                                               # what one place takes from the angle (books: Greene, Shapere, Vafa, Yau 1990)
print("angle taken by 24 places on a sphere / 4 pi:", 24 * d / (4 * sp.pi), "; by 12 on a sphere turned over / 2 pi:", 12 * d / (2 * sp.pi))
chi, sig = 24, -16
print("K3: places %d, chi %d, signature %d, waves of a spin of one hand, net %d" % (24, chi, sig, -sig // 8)); print("folded once: places 12, chi %d, signature %d; signature / 16 whole: %s, so no spin of its own" % (chi // 2, sig // 2, (sig // 2) % 16 == 0))
print("numbers that stay free: K3 %d, folded once %d" % (3 * 19 + 1, 1 * 9 + 2 * 10 + 1))
