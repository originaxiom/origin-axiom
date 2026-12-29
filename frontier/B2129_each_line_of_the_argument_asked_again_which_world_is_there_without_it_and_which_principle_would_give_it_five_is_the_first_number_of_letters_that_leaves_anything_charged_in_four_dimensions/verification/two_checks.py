"""Two results of 2026-12-29 looked at by main before they are used (rows of agy-exp, M159, and agy-002, stage 3).  Exact.   python3 two_checks.py"""
from fractions import Fraction as Q
import itertools
def fade(n, weyl): return Q(11, 3) * n - Q(2, 3) * weyl                      # above nought: strong at long distances; weyl = the sum of the indices, 1/2 for each fundamental
if __name__ == "__main__":
    print("1. SIX FAMILIES. A force that turns the three values of the label into one another; matter holds all products, so that the odd half comes with the opposite label")
    for n in (2, 3, 4): print("   %d values: third powers, on one half alone %d times that of one set, on both halves 16 - 16 = 0; how fast it fades toward short distances (below nought: it never gets strong), one half %s, both %s" % (n, 0 if n == 2 else 16, fade(n, Q(1, 2) * 16), fade(n, Q(1, 2) * 32)))
    print("2. WHAT THE STRONG FORCE LEAVES, one sign on q of five letters, p + q = 5, charge y: q on each of the p letters and - p on each of the q")
    for p, q in ((4, 1), (3, 2)):
        y = [q] * p + [-p] * q; three = []                                    # products of 0, 2, 4 letters: (how many of the p, which of the q, charge)
        for k in (0, 2, 4):
            for j in range(k + 1):
                for s in itertools.combinations(range(q), j):
                    if 0 <= k - j <= p: three.append((k - j, s, sum(-p for _ in s) + q * (k - j)))
        strong = [t for t in three if 0 < t[0] < p]; free = [t for t in three if t[0] in (0, p)]
        pairs = {}
        for a, b in itertools.combinations_with_replacement(strong, 2):
            if a[0] + b[0] == p: pairs.setdefault((tuple(sorted(a[1] + b[1]))), set()).add(a[2] + b[2])
        print("   %d and %d: bound pairs without the strong charge, by the letters of the other kind in them and their charge: %s" % (p, q, {k: sorted(v) for k, v in pairs.items()}))
        print("      states that do not hear the strong force: %s" % [(t[1], t[2]) for t in free])
        if q == 1: print("      every bound pair has a charge, so that none can fill the ground without making the charge short; no other force is left that could make it good")
        else:
            # the charge that all of one aligned choice leaves alone: y + c t, t = +1/2, -1/2 on the two letters
            ok = [c for c in (Q(k, 1) for k in range(-12, 13)) if all((v0 + c * sum(Q(1, 2) if i == 0 else Q(-1, 2) for i in key)) == 0 for key, vs in pairs.items() for v0 in vs if key in ((0,), (0, 1, 1)))]
            print("      the charge with %s times the third turning of the two kept by the pairs of one choice: so one charge stays long" % ok)
