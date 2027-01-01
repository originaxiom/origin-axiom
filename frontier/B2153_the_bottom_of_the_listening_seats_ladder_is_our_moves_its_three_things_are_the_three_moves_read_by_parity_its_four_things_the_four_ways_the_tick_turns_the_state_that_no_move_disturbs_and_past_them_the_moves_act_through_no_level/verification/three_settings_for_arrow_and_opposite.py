"""The web seat's A222 (relays/CHAT1_TO_CC_2027-01-01_A222_ARROW_AND_OPPOSITE_TOGETHER.md @ 9f76166b7), made again by main in another way (whole numbers
throughout, further out), with one walk more beside it.  Three settings for the two moves that add, L and R:
  1  to add only                                 B1482 S1, B1662 F3: the move that negates both records is never made
  2  to add, and to negate both (one move more)  B1482 S3, S4: it is there at one step, and no add can be undone
  3  to add and to take back, all four alike     B1662 F2: it is made by a turn about a balance point; the walk gets away (B1662 W1, W3)
and beside 3: the same four steps where order does not matter (two directions), and six steps in three directions where order does not matter either.
python3 three_settings_for_arrow_and_opposite.py [plant]     the plant leaves the taking back out of setting 3 and must fail"""
import sys
from collections import defaultdict
from fractions import Fraction as Fr
from math import comb
PLANT = "plant" in sys.argv
mm = lambda A, B: (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
inv = lambda m: (m[3], -m[1], -m[2], m[0])
L, R, N, E = (1, 1, 0, 1), (1, 0, 1, 1), (-1, 0, 0, -1), (1, 0, 0, 1)
BACK = (L, R) if PLANT else (inv(L), inv(R))
def products(gens, n):
    """all products of up to n of the moves, and the least number of moves for each"""
    seen = {E: 0}; front = [E]
    for k in range(1, n + 1):
        nx = []
        for m in front:
            for g in gens:
                t = mm(m, g)
                if t not in seen: seen[t] = k; nx.append(t)
        front = nx
    return seen
def walk(steps, mul, one, n):
    """the chance to be at the start after 2, 4, .. 2n steps, as exact fractions: the walk is its own mirror, so it is the sum of the squares of the counts"""
    c = {one: 1}; out = []
    for k in range(1, n + 1):
        q = defaultdict(int)
        for m, v in c.items():
            for s in steps: q[mul(m, s)] += v
        c = q; out.append(Fr(sum(v*v for v in c.values()), len(steps)**(2*k)))
    return out, len(c)
ever = lambda ps: float(1 - 1/(1 + sum(ps)))
add = lambda x, y: tuple(i + j for i, j in zip(x, y))
if __name__ == "__main__":
    ok = True
    a = products((L, R), 12); s1 = len(a) == 2**13 - 1 and N not in a and min(min(m) for m in a) >= 0; ok &= s1
    print("1. to add only: products of up to twelve: %d; the move that negates both is among them: %s; an entry below nought anywhere: %s" % (len(a), N in a, min(min(m) for m in a) < 0))
    for n in (1, 2, 3, 9, 12):
        b = products((L, R, N), n); one_sign = all(min(m) >= 0 or max(m) <= 0 for m in b); undone = sorted(m for m in b if inv(m) in b)
        ok &= len(b) == 3*2**n - 2 and N in b and one_sign and undone == [N, E]
        print("2. to add, and to negate both: products of up to %d: %d (three times two to the %d, less two: %s); it is there: %s; every product of one sign: %s; those whose undoing is among them: %s" % (n, len(b), n, len(b) == 3*2**n - 2, N in b, one_sign, undone))
    c = products((L, R) + BACK, 8); T = mm(inv(L), R); S = mm(mm(L, inv(R)), L); turn3, turn2 = mm(mm(T, T), T) == N, mm(S, S) == N
    ok &= c.get(N) == 6 and turn3 and turn2
    print("3. to add and to take back: it is first made by %s moves; the turn about the one balance point three times over is it: %s; the turn about the other twice over is it: %s" % (c.get(N, "no number of up to eight"), turn3, turn2))
    p, places = walk((L, R) + BACK, mm, E, 13); rat = [float(p[i+1]/p[i]) for i in range(len(p) - 1)]; rising = all(rat[i] < rat[i+1] for i in range(len(rat) - 1))
    web = [0.25, 0.10938, 0.05957, 0.0368, 0.02461, 0.01736, 0.01275, 0.00966, 0.0075, 0.00594, 0.00479]
    ok &= [round(float(x), 5) for x in p[:11]] == web and rising and 0.35 < ever(p) < 0.36
    print("   the chance to be at the start after 2, 4, .. 26 steps: %s; places after 13 steps: %d" % ([round(float(x), 5) for x in p], places))
    print("   the first eleven are the web seat's: %s; each chance over the one before: %s; they rise throughout: %s" % ([round(float(x), 5) for x in p[:11]] == web, [round(x, 3) for x in rat], rising))
    r = rat[-1]; print("   the mean number of returns within 22 steps: %.4f; within 26: %.4f; ever back, at least: %.4f; with the rest at the last rate, which is too little while they rise: %.4f" % (float(sum(p[:11])), float(sum(p)), ever(p), float(1 - 1/(1 + sum(p) + p[-1]*Fr(r).limit_denominator(10**6)/(1 - Fr(r).limit_denominator(10**6))))))
    two, _ = walk(((1, 0), (0, 1), (-1, 0), (0, -1)), add, (0, 0), 11); form = [Fr(comb(2*k, k)**2, 16**k) for k in range(1, 201)]; ok &= two == form[:11] and round(ever(two), 4) == 0.4597 and round(ever(form), 4) == 0.6369
    print("   beside it, the same four steps where order does not matter: ever back within 22 steps: %.4f; within 400: %.4f (it goes to one, slowly)" % (ever(two), ever(form)))
    three, _ = walk(((1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, 0, 0), (0, -1, 0), (0, 0, -1)), add, (0, 0, 0), 30); t = float(three[-1]) * sum((30/k)**1.5 for k in range(31, 200001)); e3 = float(1 - 1/(1 + sum(three) + Fr(t).limit_denominator(10**9)))
    ok &= 0.29 < ever(three) < 0.3405 and 0.335 < e3 < 0.345
    print("   and six steps in three directions where order does not matter either: ever back within 60 steps: %.4f; with the rest falling as it does there: %.3f (the books have 0.3405); this walk gets away too" % (ever(three), e3))
    print("the three settings are as the record's pages of October have them" if ok else "NOT SO"); sys.exit(0 if ok else 1)
