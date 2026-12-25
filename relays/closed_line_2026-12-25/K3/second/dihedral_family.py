"""K3, the second computation: one step past the infinitesimal, for the one gauge reading that is not zero.
Not asked by the plan (which is infinitesimal only); added because a dimension 12 invites the question whether
anything really moves. Exact (whole numbers; group multiplication only, no derivative of any kind); no data.

Where dim H^1(Gamma; chi-) = 1 this script looks for a homomorphism of Gamma(run, n) into the group D of pairs (m, s),
m a whole number, s = +1 or -1, with (m1, s1)(m2, s2) = (m1 + s1 m2, s1 s2), of the form
    a -> (x, (-1)^p),   b -> (y, (-1)^q),   T -> (0, -1),        (x, y) not (0, 0),
by multiplying out the three relators for every x, y from -12 to 12. If there is one, then for every angle f
    (m, s) -> (the rotation of a plane by m f) times (the reflection diag(1, -1) if s = -1)
is a homomorphism of D into O(2), so Gamma(run, n) has a family of flat O(2) fields, one for each angle f, which at
f = 0 is W0 + chi-; an element with image (m, 1) has trace 2 cos(m f), so the fields are not conjugate to each other.
Put on a plane spanned by one direction of the 3 and one of the 2 of the sign diag(1,1,1,-1,-1) (the other direction
of the 2 carrying chi-), this is a family of flat SU(5) fields through the sign field with T -> the sign.

    python3 dihedral_family.py > dihedral_family_out.txt
"""
import pathlib
import sys
from math import gcd

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decisive as d      # noqa: E402


def mul(u, v):
    return (u[0] + u[1] * v[0], u[1] * v[1])


def inverse(u):
    return (-u[1] * u[0], u[1])


def image(word, gens):
    r = (0, 1)
    for g in word:
        r = mul(r, gens[g] if g > 0 else inverse(gens[-g]))
    return r


def main():
    ok, pairs = True, 0
    print("Homomorphisms of Gamma(run, n) into D = Z x| {+1, -1}:  a -> (x, (-1)^p), b -> (y, (-1)^q), T -> (0, -1).")
    for run in d.runs(d.MAX_ADDS):
        G = d.Run(run)
        if G.n is None:
            continue
        if not G.kept():
            print("%-6s keeps no parity" % run)
            continue
        for p, q in G.kept():
            pairs += 1
            sols = []
            for x in range(-12, 13):
                for y in range(-12, 13):
                    gens = {1: (x, (-1) ** p), 2: (y, (-1) ** q), 3: (0, -1)}
                    if (x, y) != (0, 0) and all(image(r, gens) == (0, 1) for r in G.relators):
                        sols.append((x, y))
            prim = sorted((x, y) for x, y in sols if gcd(abs(x), abs(y)) == 1 and (x, y) > (0, 0))
            one_line = len(prim) == 1 and all(x * prim[0][1] == y * prim[0][0] for x, y in sols)
            if prim:
                gens = {1: (prim[0][0], (-1) ** p), 2: (prim[0][1], (-1) ** q), 3: (0, -1)}
                shift = next(image(w, gens) for w in ((1,), (2,), (1, 3), (2, 3), (1, 2)) if image(w, gens)[1] == 1
                             and image(w, gens)[0] != 0)
                print("%-6s chi(%d,%d)-: (x, y) = %s; all %d solutions in the box are its multiples: %s; an element of "
                      "infinite order in the image: (%d, 1)" % (run, p, q, prim[0], len(sols), one_line, shift[0]))
            else:
                print("%-6s chi(%d,%d)-: none found" % (run, p, q))
            ok = ok and one_line
    print("pairs of a run and a kept parity: %d; a family of flat O(2) fields through W0 + chi- on each: %s" % (pairs, ok))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
