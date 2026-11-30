"""sm3 (fam1-v1-unset-06): banking computation for Q0054, the parts that need no end inside F and no imported potential.

(a) the 288 primitive order-30 pairs by their fibre a = j/30, the chords' sizes and T-orbits; (b) the Galois group
(Z/30)^x/{+-1} and its orbits on J12; (c) on sm3's own frame C (checked against main's published numbers first), that
SM-C24's 12 classes are exactly the 12 chords. Plain run: DECISIVE lines, exit 0. --control reads the point transposed
in (c); the classes then do not match the chords and the run exits 1.
"""
import sys
from fractions import Fraction as Fr
from collections import Counter, defaultdict
import validate_mine
import c24_mine


def canon(v):
    return min(((v[0]) % 1, (v[1]) % 1), ((-v[0]) % 1, (-v[1]) % 1))


def fibre(v):
    j = int(v[0] * 30) % 30
    return min(j, 30 - j)


if __name__ == "__main__":
    control = "--control" in sys.argv
    P = c24_mine.pairs30()
    by_j = Counter(fibre(v) for v in P)
    J12 = [j for j in range(16) if j % 5 and by_j[j]]
    chords = sorted((by_j[j] for j in J12), reverse=True)
    rest = {j: by_j[j] for j in (0, 5, 10, 15)}
    # T-orbits inside each fibre
    orbits = 0
    seen = set()
    invariant = True
    for v in P:
        if v in seen:
            continue
        w, orb = v, []
        while True:
            orb.append(w)
            w = canon((w[0], w[1] - w[0]))
            if w == v:
                break
        seen.update(orb)
        invariant = invariant and len({fibre(x) for x in orb}) == 1
        if fibre(v) in J12:
            orbits += 1
    units = [u for u in range(1, 30) if all(u % p for p in (2, 3, 5))]
    reps = sorted({min(u, 30 - u) for u in units})
    order = {u: next(k for k in range(1, 9) if pow(u, k, 30) in (1, 29)) for u in reps}
    gal_orbits = sorted({tuple(sorted({min((u * j) % 30, (-u * j) % 30) for u in reps})) for j in J12})
    print("DECISIVE: pairs %d; chords J12 = %s, sizes %s; the other fibres %s" % (len(P), J12, chords, rest))
    print("DECISIVE: every T-orbit stays in its fibre: %s; T-orbits in the 12 chords: %d" % (invariant, orbits))
    print("DECISIVE: (Z/30)^x/{+-1} = %s, orders %s; orbits on J12: %s" % (reps, order, gal_orbits))
    v = validate_mine.run()
    print("DECISIVE: the frame against main's published numbers: %s" % sorted(v.items()))
    c24_mine.PLANT = control
    five = [x for x in P if x[0].denominator % 5 == 0]
    cls = {}
    for x in five:
        cls[x] = c24_mine.classify(x, "2.66")[1]
    c24_mine.PLANT = False
    chord_of_class = defaultdict(set)
    class_of_chord = defaultdict(set)
    for x in five:
        chord_of_class[cls[x]].add(fibre(x))
        class_of_chord[fibre(x)].add(cls[x])
    same = all(len(s) == 1 for s in chord_of_class.values()) and all(len(s) == 1 for s in class_of_chord.values())
    print("DECISIVE: SM-C24's classes on my frame: %d; each class one chord and each chord one class: %s"
          % (len(chord_of_class), same))
    ok = (chords == [30, 30, 30, 30, 20, 20, 15, 15, 15, 15, 10, 10] and invariant and orbits == 16
          and order == {1: 1, 7: 4, 11: 2, 13: 4} and len(gal_orbits) == 4 and same and len(chord_of_class) == 12)
    print("DECISIVE: the computed parts agree with the card: %s; the potentials, vacua and phases: not computed" % ok)
    if control:
        sys.exit(1 if not same else 0)
    sys.exit(0)
