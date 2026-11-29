#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0054 (fam3-v1-high-03): a second computation in other code, by other means.

The card has two halves: the arithmetic of the 288 primitive order-30 pairs and their 12 chords (fibers, T-orbits,
the C_4 Galois group and its orbits), and the 1-loop Coleman-Weinberg potentials of the chords built on Frame C
Yukawas, with their tiers, inversions and minima. This script checks the first half only, in exact integer arithmetic,
standard library only. The second half rests on the Frame C Yukawa engine and on constants the card masks in the copy
this seat reads (the potential's prefactors, power, log shift and colour weights); it is not checked here. It imports
nothing of the producer's and reads no file of theirs.

THE DEFINITIONS USED (the card's definitions field). A primitive order-30 pair is an unordered pair +-v,
v = (A, B) in (Z/30)^2 with gcd(A, B, 30) = 1 (so a = A/30, b = B/30 and gcd(30a, 30b, 30) = 1); its fiber is
j = min(A, 30 - A) in {0..15}. It is "5-part" when 5 divides the denominator of a, i.e. 5 does not divide A. The chord
C_j collects the pairs of fiber j. T: v -> (a, b - a), i.e. (A, B) -> (A, B - A) mod 30, on unordered pairs.
The Galois group is (Z/30)^x / {+-1}, acting on fibers by j -> min(u j mod 30, -u j mod 30).

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if all of:
  M1. There are 288 primitive pairs; 240 of them are 5-part, falling into the 12 fibers j in J_12 = {1, 2, 3, 4, 6, 7, 8,
      9, 11, 12, 13, 14} with sizes 30 at j in {1, 7, 11, 13}, 15 at {2, 4, 8, 14}, 20 at {3, 9}, 10 at {6, 12}; the
      other 48 lie in the fibers j in {0, 5, 10, 15}.
  M2. T maps every fiber to itself; each of the 12 chords is one or two T-orbits, 16 in all.
  M3. (Z/30)^x / {+-1} has order 4 and is cyclic; its orbits on J_12 are exactly {1, 7, 11, 13}, {2, 4, 8, 14},
      {3, 9} and {6, 12}.
  Any one failing is a fault in the card as this seat reads it, or in this seat's reading; the note says which.
  Printed, not judged: the sizes of the four non-5-part fibers and their T-orbit counts (masked in the card's copy).

NOT CHECKED HERE: the identity with SM-C24's asymptotic tuples on its grid; the T-invariance and S-breaking of the chord
potentials and the S-invariance of their sum; every Coleman-Weinberg value, tier and inversion at the four vacua; the
coupled potential's minima and the 3 + 7 + 2 bifurcation at c_F = 70; the Haar scrambling; the card's controls.

    python3 relays/chat1_2026-11-29_peer_q0054/q0054_check.py            # the check; exits 0, prints the verdict
    python3 relays/chat1_2026-11-29_peer_q0054/q0054_check.py --control  # one input made wrong per part; exits 1
"""
import sys
from math import gcd

CONTROL = "--control" in sys.argv
N = 30


def say(text):
    print("DECISIVE: " + text, flush=True)


def canon(v):
    A, B = v[0] % N, v[1] % N
    w = ((-A) % N, (-B) % N)
    return min((A, B), w)


def main():
    pairs = sorted({canon((A, B)) for A in range(N) for B in range(N) if gcd(gcd(A, B), N) == 1})
    fiber = lambda v: min(v[0], N - v[0])
    five = [v for v in pairs if v[0] % 5 != 0]
    J12 = [1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14]
    sizes = {j: sum(1 for v in pairs if fiber(v) == j) for j in range(16)}
    if CONTROL:                     # wrong on purpose: one size target changed
        want = {1: 30, 7: 30, 11: 30, 13: 30, 2: 15, 4: 15, 8: 15, 14: 15, 3: 20, 9: 20, 6: 10, 12: 12}
    else:
        want = {1: 30, 7: 30, 11: 30, 13: 30, 2: 15, 4: 15, 8: 15, 14: 15, 3: 20, 9: 20, 6: 10, 12: 10}
    m1 = len(pairs) == 288 and len(five) == 240 and sorted({fiber(v) for v in five}) == J12 and \
        all(sizes[j] == want[j] for j in J12) and sum(sizes[j] for j in (0, 5, 10, 15)) == 48
    say("M1 %d primitive pairs, %d 5-part, in fibers %s with sizes %s; 48 elsewhere: %s; as the card says: %s"
        % (len(pairs), len(five), sorted({fiber(v) for v in five}), [sizes[j] for j in J12],
           sum(sizes[j] for j in (0, 5, 10, 15)) == 48, m1))
    Tm = (lambda v: canon((v[0], v[1] - v[0]))) if not CONTROL else (lambda v: canon((v[0] + 1, v[1] - v[0])))
    inv_all = all(fiber(Tm(v)) == fiber(v) for v in pairs)
    torb = {}
    for j in range(16):
        members = {v for v in pairs if fiber(v) == j}
        seen, count = set(), 0
        for v in members:
            if v in seen:
                continue
            count += 1
            w = v
            while w not in seen:
                seen.add(w)
                w = Tm(w)
        torb[j] = count
    m2 = inv_all and all(torb[j] in (1, 2) for j in J12) and sum(torb[j] for j in J12) == 16
    say("M2 T keeps every fiber: %s; T-orbits per chord %s, %d in all; as the card says: %s"
        % (inv_all, [torb[j] for j in J12], sum(torb[j] for j in J12), m2))
    print("  non-5-part fibers j = 0, 5, 10, 15: sizes %s, T-orbits %s"
          % ([sizes[j] for j in (0, 5, 10, 15)], [torb[j] for j in (0, 5, 10, 15)]))
    units = [u for u in range(1, N) if gcd(u, N) == 1]
    classes = sorted({min(u, N - u) for u in units})
    orders = {}
    for u in classes:
        k, x = 1, u
        while x not in (1, N - 1):
            x, k = (x * u) % N, k + 1
        orders[u] = k
    cyclic = len(classes) == 4 and max(orders.values()) == 4
    act = (lambda u, j: min((u * j) % N, (-u * j) % N)) if not CONTROL else (lambda u, j: (u * j) % N % 16)
    seen, orbs = set(), []
    for j in J12:
        if j in seen:
            continue
        o = sorted({act(u, j) for u in classes})
        seen |= set(o)
        orbs.append(o)
    m3 = cyclic and sorted(orbs) == sorted([[1, 7, 11, 13], [2, 4, 8, 14], [3, 9], [6, 12]])
    say("M3 (Z/30)^x / {+-1} = %s with orders %s, cyclic: %s; orbits on J_12 %s; as the card says: %s"
        % (classes, orders, cyclic, orbs, m3))
    r = {"M1": m1, "M2": m2, "M3": m3}
    if CONTROL:
        caught = not any(r.values())
        print("CONTROL: the checks %s the errors made on purpose (M1, M2, M3 each fail: %s)"
              % ("caught" if caught else "MISSED", caught))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (M1-M3): %s; failing: %s"
        % (all(r.values()), [k for k, v in r.items() if not v]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
