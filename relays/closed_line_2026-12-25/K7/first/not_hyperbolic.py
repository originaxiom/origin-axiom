"""The closings of unturned runs that are not hyperbolic, named by Regina (package K7, first computation),
the other half of task (b).

For each unturned run for which SnapPy finds no hyperbolic structure: SnapPy's closed triangulation of the
closing is given to Regina, changed by random moves (python's generator with a fixed seed, and Regina's own
generator set back to its default seed) and simplified, until Regina recognises a triangulation of a kind it
can name.  The name is kept as a description that does not
depend on the triangulation met: the base of each Seifert piece and the orders of its cone points, the sum of
the fibre invariants, and from them the geometry.

A Seifert space over the projective plane with two cone points of orders p, p and fibre invariants that cancel
has the geometry of flat space for p = 2 and H2 x R for p > 2; two Seifert pieces glued along a torus have no
single geometry.  None of these is hyperbolic (cited mathematics, from memory, not read here).

This is a search: on another build it could end with 'not recognised'.  Needs SnapPy and Regina.  Writes
not_hyperbolic_out.txt.  No data.
"""
import random
import re
import sys
from fractions import Fraction

import regina

import closings as C
from list_runs import unturned_runs

BASES = {'RP2/n2': 'the projective plane', 'D': 'the disc', 'S2': 'the sphere', 'T': 'the torus', 'KB/n2': 'the Klein bottle'}


def recognise(tri):
    s = regina.StandardTriangulation.recognise(tri)
    if s is None:
        return None
    m = s.manifold()
    return None if m is None else m.name()


def search(run, tries=6000):
    regina.RandomEngine.reseedWithDefault()          # Regina's own simplification draws random moves
    N = C.closing(run)
    R = regina.Triangulation3.fromSnapPea(N.filled_triangulation()._to_string())
    if not R.isClosed():
        return None
    R.intelligentSimplify()
    name = recognise(R)
    rng = random.Random(1)
    for _ in range(tries):
        if name is not None:
            return name
        S = regina.Triangulation3(R)
        for _ in range(rng.randint(1, 6)):
            order = list(range(S.countTriangles()))
            rng.shuffle(order)
            for i in order:
                if S.pachner(S.triangle(i), True, True):
                    break
        S.intelligentSimplify()
        name = recognise(S)
        if S.size() <= R.size():
            R = S
    return name


def describe(name):
    """A description of Regina's name that keeps the bases, the orders of the cone points and the geometry."""
    pieces = re.findall(r'SFS \[([^:\]]+): ([^\]]*)\]', name)
    if not pieces:
        return None
    parts = []
    for base, fib in pieces:
        pairs = [(int(a), int(b)) for a, b in re.findall(r'\((-?\d+),(-?\d+)\)', fib)]
        orders = sorted(a for a, b in pairs)
        e = sum(Fraction(b, a) for a, b in pairs)
        parts.append((BASES.get(base, base), orders, e))
    if len(parts) == 1:
        base, orders, e = parts[0]
        text = 'a Seifert space over %s with cone points of orders %s' % (base, ', '.join(str(x) for x in orders))
        if base == 'the projective plane' and len(orders) == 2:
            chi = 1 - sum(Fraction(x - 1, x) for x in orders)
            text += '; the fibre invariants add up to %s; the base has characteristic %s' % (e, chi)
            if e == 0:
                text += ': the geometry of %s' % ('flat space' if chi == 0 else 'H2 x R' if chi < 0 else 'S2 x R')
        return text
    return '%d Seifert pieces glued along tori: %s; no single geometry' % (
        len(parts), '; '.join('over %s with cone points of orders %s' % (b, ', '.join(str(x) for x in o)) for b, o, e in parts))


def main():
    out = []
    ok = True
    kept = C.stored_triangulations()
    for run in unturned_runs(12):
        if run in kept:
            continue
        name = search(run)
        desc = describe(name) if name else None
        ok = ok and desc is not None
        out.append('%-11s first homology %s; Regina: %s' % (run, C.W.homology_string(run), desc if desc else 'not recognised in this search'))
    out.append('')
    out.append('not hyperbolic, each named: %s' % ('yes' if ok else 'no'))
    (C.H / 'not_hyperbolic_out.txt').write_text('\n'.join(out) + '\n')
    print('\n'.join(out))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
