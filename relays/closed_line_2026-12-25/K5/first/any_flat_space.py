"""K5, first computation: a side look beyond the two runs. Exact; no data. Not part of the question as it was asked.

1. The constant forms that a flat closed space of three dimensions keeps depend on its point group alone. For every
   group of whole 3 x 3 matrices inside the two largest ones (the 48 signed permutations, and the 24 symmetries of
   the hexagonal lattice in its own basis) that holds an element reversing orientation: the forms of even less odd
   degree. The claim to see: the values are 0, 1, 2 and 4, and never 3.
   (That every finite group of whole 3 x 3 matrices is one of these up to a change of basis with fractions is
   classical; it is recalled from memory and not read here. The proof by hand in THOUGHT.md does not use it.)
2. Two flat closed spaces that do have six special points in the plain sense (six orbits of points, each the only
   fixed point of a motion that reverses orientation), neither of them a cover of a run: the crystal groups 174
   (P -6) and 12 (C 2/m), both with the origin in the group. For each: the special points, the orders of their
   groups, whether a mirror passes through, the forms, and the sum over the special points of the share of their
   group that reverses orientation and is not a mirror, which is the forms' count.

Uses the small matrix functions of decisive.py. Standard library only. Run:  python3 any_flat_space.py
"""
import sys
from fractions import Fraction as Fr
from itertools import product

import decisive as d


def closure(gens):
    G = {d.I3}
    todo = [d.I3]
    while todo:
        h = todo.pop()
        for s in gens:
            k = d.mmul(h, s)
            if k not in G:
                G.add(k)
                todo.append(k)
    return frozenset(G)


def all_subgroups(G):
    """every subgroup, by adding one element at a time to the subgroups found so far"""
    found = {frozenset([d.I3])}
    todo = list(found)
    while todo:
        H = todo.pop()
        for g in G:
            if g not in H:
                K = closure(list(H) + [g])
                if K not in found:
                    found.add(K)
                    todo.append(K)
    return found


def net(P):
    f = d.forms_of(sorted(P))
    return f, f[0] + f[2] - f[1] - f[3]


def is_mirror(g):
    return d.det(g) == -1 and d.trace(g) == 1


def special_points(P):
    """for the group of all whole shifts with the point group P (origin kept by P): the special points modulo the
    shifts, one from each orbit, each with the order of its group, whether that group holds a mirror, and the share
    of the group that reverses orientation without being a mirror"""
    pts = set()
    for g in P:
        m = d.one_minus(g)
        if d.det(g) != -1 or d.det(m) == 0:
            continue
        for lam in product(range(abs(d.det(m))), repeat=3):
            pts.add(tuple(x % 1 for x in d.solve3(m, tuple(Fr(x) for x in lam))))
    out = []
    left = set(pts)
    while left:
        p = min(left)
        orbit = {tuple(x % 1 for x in d.mvec(g, p)) for g in P}
        left -= orbit
        p = min(orbit)
        stab = [g for g in P if d.whole(x - y for x, y in zip(d.mvec(g, p), p))]
        share = Fr(sum(1 for g in stab if d.det(g) == -1 and not is_mirror(g)), len(stab))
        out.append((p, len(stab), any(is_mirror(g) for g in stab), share))
    return sorted(out)


def main():
    cube = closure(d.signed_permutations())
    six = ((1, -1, 0), (1, 0, 0), (0, 0, 1))                         # a sixth of a turn in the hexagonal basis
    flip = ((0, 1, 0), (1, 0, 0), (0, 0, -1))                        # a half turn about an axis in the plane
    hexa = closure([six, flip, d.MINUS])
    assert len(cube) == 48 and len(hexa) == 24
    print("1. Point groups inside the two largest groups of whole matrices, and the constant forms of even less odd degree")
    values = set()
    for name, G in (("the 48 signed permutations", cube), ("the 24 symmetries of the hexagonal lattice", hexa)):
        subs = all_subgroups(G)
        rev = [P for P in subs if any(d.det(g) == -1 for g in P)]
        hist = {}
        for P in rev:
            v = net(P)[1]
            hist[v] = hist.get(v, 0) + 1
            values.add(v)
        four = [len(P) for P in rev if net(P)[1] == 4]
        print("   %s: %d subgroups, %d with an element that reverses orientation; even less odd: number of subgroups: %s"
              % (name, len(subs), len(rev), ", ".join("%d: %d" % kv for kv in sorted(hist.items()))))
        print("   %s: the value 4 is taken by groups of order %s (the group of 1 and -1 alone)" % (name, sorted(four)))
    print("   the values that occur: %s; three is among them: %s" % (sorted(values), 3 in values))
    print("2. Two flat closed spaces with six special points in the plain sense, neither a cover of a run")
    ok = 3 not in values
    for name, gens in (("crystal group 174, P -6: all whole shifts of the hexagonal lattice and a sixth of a turn turned over",
                        [d.mmul(d.MINUS, six)]),
                       ("crystal group 12, C 2/m: all whole shifts of a lattice, a half turn that exchanges two of its basis vectors, and -1",
                        [flip, d.MINUS])):
        P = closure(gens)
        sp = special_points(P)
        f, v = net(P)
        total = sum(s[3] for s in sp)
        print("   %s" % name)
        print("      point group of order %d; special points: %d, at %s"
              % (len(P), len(sp), ", ".join("(%s)" % ", ".join(str(x) for x in s[0]) for s in sp)))
        print("      orders of their groups %s; a mirror passes through: %s"
              % ([s[1] for s in sp], [s[2] for s in sp]))
        print("      constant forms of degree 0, 1, 2, 3: %s; even less odd %d; half the special points %s; the sum of the shares %s"
              % (list(f), v, Fr(len(sp), 2), total))
        ok = ok and len(sp) == 6 and total == v and v == 2
    print("   in both the six points give two, not three: where a mirror passes through a special point it counts for less than a half")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
