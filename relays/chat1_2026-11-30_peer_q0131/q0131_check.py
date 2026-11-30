#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0131 (fam3-v1-high-03; it refiles Q0022): a second computation in other
code. It imports nothing of the producer's and reads no file of theirs, nor any file of the card it verifies.

    python3 relays/chat1_2026-11-30_peer_q0131/q0131_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-11-30_peer_q0131/q0131_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-11-30_peer_q0131/q0131_check.py --plant Z3   # one plant alone (Z1-Z5); exits 1 if caught

WHAT THIS SEAT KNEW BEFORE. It read the card through the mask. Before writing this, by hand: the count 266 as a sum of
Jordan totients J_2(N)/2 (N >= 3) with 1 and 3 for N = 1, 2; the single T-orbits of K and K'; least_level 10; and that
the unit orbits of the two carriers (2/5, 1/10) and (2/5, 1/2) seem to have two lines each, so the least unit-invariant
set holding both would have 4 lines, not 10, if "all unit-invariant rules" means all unit-closed sets of lines. That
hand reading is the reason Z5 is posed as it is. It has not seen SM-R384 or Q0022. This seat is not blind to the mass
ratios (W-L1); nothing here touches them.

THE DEFINITIONS USED: the card's, as this seat's masked copy shows them, with masked digits read from its title and
its "what would make it fail" line. A line is a class of v = (a, b) in (Q/Z)^2 modulo v ~ -v; its order N is the
lcm of the denominators. T(a, b) = (a, b - a); a <T, -I>-cusp is an orbit of T on lines. K = {(2/5, k/10): k odd},
K' = {(1/5, k/10): k odd} (read from the title; the definitions' digits are masked). A set S of lines is unit-closed if
u v is in S for every v in S of order N and every u in (Z/NZ)^x. least_level: the least positive multiple N of 5 at
which (-3 - 2) = 0 mod N and (6 - 1) = 0 mod N fail. Pi: lines of order least_level with 3a mod 1 in {1/5, 4/5};
Pi_inv: lines of order least_level with 3a mod 1 in {1/5, 2/5, 3/5, 4/5}. Exact rationals throughout.

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if Z1 to Z5
all hold:
  Z1. There are 266 lines of exact order 1 to 12, and 36 of order 10.
  Z2. |K| = |K'| = 5, all of order 10; each is a single <T, -I>-cusp.
  Z3. K is not unit-closed; u = 3 maps K onto K' bijectively; the unit closure of K is K union K', of size 10.
  Z4. least_level = 10; Pi = K; Pi_inv = K union K'.
  Z5. The least unit-closed set of lines holding both carriers (2/5, 1/10) and (2/5, 1/2) has 10 lines, and K is not
      unit-closed (so no unit-closed rule selects K).
  A failure is a fault in the card as this seat reads it, or in this seat's reading; the note says which. Z5 reads the
  card's "minimum size 10 among all unit-invariant rules containing both carriers" over all unit-closed sets of lines.
  If Z5's least set is smaller than 10 while Z1 to Z4 hold, the note reports that the card's claim holds only over its
  14 named rules (which this seat cannot rebuild from the masked definitions), as a reading of "all", and gives the set.
  If Z5 fails unplanted, its plant shows nothing, and the note says so.
Information lines, outside the verdict: the unit orbits of the carriers, the least set, the T-orbits.

PRIOR, by hand, before the run: Z1 to Z4 hold; Z5 fails as this seat reads it (4 lines).

NOT CHECKED HERE: the 14 unit-invariant rules U01..U14 (their definitions are not given in full); the p-part
definitions' use; the card's comparison with SM-R384 on sm/cards (not opened); its controls.
"""
import math
import sys
from fractions import Fraction as F

PLANTS = {"Z1", "Z2", "Z3", "Z4", "Z5"}
if "--control" in sys.argv:
    PLANT = set(PLANTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
    assert PLANT <= PLANTS
else:
    PLANT = set()


def say(text):
    print("DECISIVE: " + text, flush=True)


def info(text):
    print("  " + text, flush=True)


def red(x):
    return x - math.floor(x)


def line(a, b):
    v1 = (red(F(a)), red(F(b)))
    v2 = (red(-F(a)), red(-F(b)))
    return min(v1, v2)


def order(v):
    return math.lcm(v[0].denominator, v[1].denominator)


def lines_of_order(N):
    out = set()
    for i in range(N):
        for j in range(N):
            v = line(F(i, N), F(j, N))
            if order(v) == N:
                out.add(v)
    return out


def T(v):
    return line(v[0], v[1] - v[0])


def t_orbit(v):
    orb, cur = {v}, T(v)
    while cur not in orb:
        orb.add(cur)
        cur = T(cur)
    return orb


def scale(v, u):
    return line(u * v[0], u * v[1])


def units(N):
    return [u for u in range(1, N + 1) if math.gcd(u, N) == 1] if N > 1 else [1]


def unit_closure(S):
    out, st = set(S), list(S)
    while st:
        v = st.pop()
        for u in units(order(v)):
            w = scale(v, u)
            if w not in out:
                out.add(w)
                st.append(w)
    return out


def main():
    res = {}
    top = 11 if "Z1" in PLANT else 12                    # wrong on purpose (Z1): orders to 11 only
    allv = {N: lines_of_order(N) for N in range(1, top + 1)}
    total = sum(len(s) for s in allv.values())
    res["Z1"] = total == 266 and len(allv.get(10, ())) == 36
    say("Z1 lines of order 1 to 12: %d; of order 10: %d: %s" % (total, len(allv.get(10, ())), res["Z1"]))
    K = {line(F(2, 5), F(k, 10)) for k in (1, 3, 5, 7, 9)}
    Kp = {line(F(1, 5), F(k, 10)) for k in (1, 3, 5, 7, 9)}
    if "Z2" in PLANT:                                     # wrong on purpose (Z2): T read as (a, b) -> (a + b, b)
        tor = lambda v: {line(v[0] + n * v[1], v[1]) for n in range(20)}  # noqa: E731
    else:
        tor = t_orbit
    c1, c2 = tor(next(iter(K))), tor(next(iter(Kp)))
    res["Z2"] = (len(K) == 5 and len(Kp) == 5 and all(order(v) == 10 for v in K | Kp) and c1 == K and c2 == Kp)
    info("T-orbit of %s: %s" % (sorted(K)[0], sorted(c1)))
    say("Z2 |K| = %d, |K'| = %d, order 10; single T-orbits %s, %s: %s" % (len(K), len(Kp), c1 == K, c2 == Kp, res["Z2"]))
    u3 = 9 if "Z3" in PLANT else 3                        # wrong on purpose (Z3): u = 9 read as the twin's map
    img = {scale(v, u3) for v in K}
    clo = unit_closure(K)
    res["Z3"] = (clo != K and img == Kp and len(img) == 5 and clo == K | Kp and len(clo) == 10)
    say("Z3 K unit-closed %s; %d K = K' %s; closure size %d, = K u K' %s: %s"
        % (clo == K, u3, img == Kp, len(clo), clo == K | Kp, res["Z3"]))
    N = 5
    while (-3 - 2) % N == 0 and (6 - 1) % N == 0:
        N += 5
    if "Z4" in PLANT:                                     # wrong on purpose (Z4): least_level one step too far
        N += 5
    pi = {v for v in allv.get(N, set()) if red(3 * v[0]) in (F(1, 5), F(4, 5))}
    piv = {v for v in allv.get(N, set()) if red(3 * v[0]) in (F(1, 5), F(2, 5), F(3, 5), F(4, 5))}
    res["Z4"] = N == 10 and pi == K and piv == K | Kp
    say("Z4 least_level %d; Pi = K %s; Pi_inv = K u K' %s: %s" % (N, pi == K, piv == K | Kp, res["Z4"]))
    carriers = [line(F(2, 5), F(1, 10)), line(F(2, 5), F(1, 2))]
    if "Z5" in PLANT:                                     # wrong on purpose (Z5): one carrier read as (2/5, 3/10)
        carriers = [line(F(2, 5), F(1, 10)), line(F(2, 5), F(3, 10))]
    orbs = [unit_closure({c}) for c in carriers]
    least = unit_closure(set(carriers))
    for c, o in zip(carriers, orbs):
        info("unit orbit of %s: %s" % (c, sorted(o)))
    info("the least unit-closed set holding both carriers: %s (%d lines)" % (sorted(least), len(least)))
    res["Z5"] = len(least) == 10 and unit_closure(K) != K
    say("Z5 the least unit-closed set holding both carriers has %d lines; K unit-closed %s: %s"
        % (len(least), unit_closure(K) == K, res["Z5"]))
    if PLANT:
        caught = all(not res[p] for p in PLANT)
        print("CONTROL: plants %s; each planted check fails: %s (results %s)" % (sorted(PLANT), caught, res))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (Z1-Z5): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
