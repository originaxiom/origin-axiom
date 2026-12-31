"""B2150, section 8: does a force that is spread over further directions pull strongly enough for its light halves to pair?  The books' reckoning made again, and then carried to seven directions, WHERE NOBODY HAS DONE IT.
From Hashimoto, Tanabashi and Yamawaki (hep-ph/0311165; Eqs. 15 to 18, 21, 42, 47, and hep-ph/0010260 for the formula): D = 4 + d directions, a force of three colours, n families of matter everywhere.
  how the force changes with the height, once many waves are there:  16 pi^2 m dg/dm = b' N g^3,  b' = - 11 + d/2 + (8/3) n w,  N the waves of one kind below m, w how many waves with a spin come for one of the force
  the pull:  k = (4/3) g^2 N/(16 pi^2 (1 + d/2));   if b' is below nothing it never passes  (4/3)/(- (1 + 2/d) b')
  what is needed:  in one approximation (D - 2)/(8 (D - 1)), in another D (D - 2)/(32 (D - 1)), and by number 0.122, 0.146, 0.163 for D = 6, 8, 10
CORRECTED AFTER sm2's ATTACK (M115, row 2783): above the first waves the whole force of five letters is there, and not colour alone; so b' = - 5 (22 - d)/6 + (8/3) n w.
The pull of a pair is its own number times g^2 N/(16 pi^2 (1 + d/2)): 12/5 for ten with ten into what gives weight, 18/5 for ten with ten-bar into a neutral thing.
No measured number.   python3 how_strong.py [plant]     the plant leaves out the force's own further directions, and the published limits do not come"""
import math, sys
PLANT = "plant" in sys.argv
WAVES = {2: 1, 3: 2, 4: 2, 6: 4}                                         # a field with a spin in D directions, by components: 4 (one hand) in six, 8 in seven, 8 (one hand) in eight, 16 (one hand) in ten; divided by four


def b(d, n): return -11 + (0 if PLANT else d / 2) + 8 / 3 * n * WAVES[d]
def limit(d, n): return 4 / 3 / (-(1 + 2 / d) * b(d, n)) if b(d, n) < 0 else math.inf
def whole(n, own): return -5 * (22 - 3) / 6 + 8 / 3 * n * (4 if own else 2)                 # seven directions, the whole force; with own spin beside, twice the waves of matter
def most(n, own, pair): return pair / (-(1 + 2 / 3) * whole(n, own)) if whole(n, own) < 0 else math.inf
def needed(d): D = 4 + d; return (D - 2) / (8 * (D - 1)), D * (D - 2) / (32 * (D - 1))


def passes(d, n, a0, need):
    """a0 = g^2/(16 pi^2) at the height where the waves begin; by how many waves of one kind has the pull passed what is needed? 1/a = 1/a0 - (2/d) b' N, since N goes as m^d"""
    lo, hi = 0.0, 1.0
    k = lambda N: (lambda inv: math.inf if inv <= 0 else 4 / 3 * N / inv / (1 + d / 2))(1 / a0 - 2 / d * b(d, n) * N)
    while k(hi) < need and hi < 1e12: hi *= 2
    if hi >= 1e12: return math.inf
    for _ in range(80):
        m = (lo + hi) / 2; lo, hi = (m, hi) if k(m) < need else (lo, m)
    return hi


if __name__ == "__main__":
    ok = True
    print("the books' cases: the most that the pull can be, and what is needed (two approximations; by number)")
    for d, n, seen, num in ((2, 1, 0.091, 0.122), (4, 1, 0.242, 0.146)): print("  D = %d, one family: b' = %.2f, at most %.3f (published %.3f); needed %.3f, %.3f; %.3f" % (4 + d, b(d, n), limit(d, n), seen, *needed(d), num)); ok &= abs(limit(d, n) - seen) < 6e-4
    print("  D = 10, one family: b' = %.2f, no limit (published: it grows without end)" % b(6, 1)); ok &= limit(6, 1) == math.inf
    print("carried to seven, on nobody's word but ours; needed %.3f, %.3f" % needed(3))
    for n, what in ((1, "one family"), (2, "two"), (3, "three"), (6, "three with an own spin beside, as on the argument's page")): print("  %-58s b' = %+6.2f, the pull at most %s" % (what, b(3, n), "%.3f" % limit(3, n) if b(3, n) < 0 else "without limit"))
    print("without a limit it passes what is needed whatever it was at the beginning; waves of one kind below that height, for g^2/(16 pi^2) = 1/1000, 1/300, 1/100 at the beginning:")
    for n in (3, 6): r = [passes(3, n, a, needed(3)[1]) for a in (1e-3, 1 / 300, 1e-2)]; print("  matter %d: " % n, ", ".join("%.0f" % x for x in r)); ok &= r[0] > r[1] > r[2] > 0 and r[0] < math.inf
    print("THE WHOLE FORCE OF FIVE LETTERS (sm2): one family with own spin %+.2f, the pull at most %.3f (ten with ten) and %.3f (ten with ten-bar); three without own spin %+.2f; three with own spin %+.2f" % (whole(1, True), most(1, True, 12 / 5), most(1, True, 18 / 5), whole(3, False), whole(3, True)))
    ok &= abs(whole(3, True) - 16.17) < .01 and abs(whole(3, False) - .17) < .01 and abs(most(1, True, 12 / 5) - .279) < 1e-3 and abs(most(1, True, 18 / 5) - .418) < 1e-3 and 18 / 5 > 12 / 5
    print("   the neutral pair is pulled by 18/5 and what gives weight by 12/5: the neutral one passes first")
    print("as published" if ok else "NOT AS PUBLISHED"); sys.exit(0 if ok else 1)
