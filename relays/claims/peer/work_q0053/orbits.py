"""Even exponent k=2m, m>=2. Class equation for the entire finite cusp."""
from collections import Counter
from itertools import permutations, product
import sys


def census(n, changed):
    # Reduction mod 4 rules out a primitive triple of squares summing to 0.
    # If 1 <= v=min(v2(x_i)) < m, division by 2^(2v) gives a
    # right side divisible by 4 when v>=2. When v=1, an even coordinate
    # again gives 0 mod 4; three odd coordinates instead give 3 != 2.
    # Hence x=2^m u, and the product terms in L,R vanish mod 2^(2m).
    points = set(product(range(n),repeat=3))
    counts = Counter()
    while points:
        v = next(iter(points))
        orbit = [v]
        points.remove(v)
        for x,y,z in orbit:
            for w in ((x,z,-y%n),(z,y,-x%n)):
                if w in points:
                    points.remove(w)
                    orbit.append(w)
        counts[len(orbit)] += 1
    # Independent enumeration of the orientation-preserving signed permutations.
    # The quarter turns generate these: axes can be permuted arbitrarily, and
    # their squares generate all four even sign changes.
    fixed = Counter()
    for p in permutations(range(3)):
        parity = (-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
        for signs in product((1,-1),repeat=3):
            if signs[0]*signs[1]*signs[2]*parity != 1:
                continue
            unseen = set(range(3))
            count = 1
            while unseen:
                i = next(iter(unseen))
                sign = 1
                while i in unseen:
                    unseen.remove(i)
                    sign *= signs[i]
                    i = p[i]
                count *= n if sign == 1 else 2
            fixed[count] += 1
    numerator = n**3 + (42 if changed else 44)*n
    if 24*sum(counts.values()) != numerator or sum(a*b for a,b in fixed.items()) != numerator:
        return False
    print("DECISIVE: half modulus",n,"orbits",sum(counts.values()),"largest",max(counts))
    return True


if __name__ == '__main__':
    if not all(census(n,'--coefficient' in sys.argv) for n in (4,8,16,32)):
        print("FAIL Burnside coefficient")
        sys.exit(1)
