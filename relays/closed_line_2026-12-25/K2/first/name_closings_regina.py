"""The five closings that are not hyperbolic, named by a second program: Regina's recognition (package K2, first computation).

For a run with least axis n the closing along T T is covered, with degree n over the two-sided closing, by a
closed manifold: the bundle 'b++' + w^n filled along its own perpendicular slope (w the cover word).  SnapPy
builds that filled triangulation; Regina (7.4 was used) simplifies it and names it by its combinatorial
recognition of standard triangulations.  For the run L F the covers of degree 4 of the two-sided closing that
Regina names as torus bundles are listed as well.  Where Regina does not name the cyclic cover (the run L L L L L F), two
further things are done: Regina names a manifold cover of degree 2 of the two-sided closing where it can, and on
the cyclic cover it looks among the vertex normal surfaces for a torus with neither side a solid torus, cuts
along it, and reads the fundamental group of each piece.

Writes name_closings_regina_out.txt.  Needs SnapPy and Regina.  No data.
"""
import warnings
warnings.filterwarnings('ignore')
import pathlib
import sys
from math import gcd

import snappy
import regina

import runs as R
from closings_snappy import slopes

H = pathlib.Path(__file__).resolve().parent
FIVE = (('F', 3), ('LF', 2), ('FFF', 1), ('LLLLLF', 2), ('LLLLFFF', 1))


def recognise(T):
    s = regina.StandardTriangulation.recognise(T)
    if s is None:
        return None
    m = s.manifold()
    return m.name() if m is not None else None


def closed_triangulations(N, tries):
    """Regina triangulations of the filled manifold N, from SnapPy's triangulation retriangulated 0, 1, 2, ... times."""
    snappy.set_rand_seed(0)
    for k in range(tries):
        Q = N.copy()
        for _ in range(k):
            Q.randomize()
        T = regina.Triangulation3(Q.filled_triangulation()._to_string())
        T.intelligentSimplify()
        yield T


def name_of(N, tries=40, heights=(1, 2)):
    """Regina's name of the closed manifold N, or None; and the smallest triangulation met."""
    best = None
    for T in closed_triangulations(N, tries):
        nm = recognise(T)
        if nm:
            return nm, T
        if best is None or T.size() < best.size():
            best = regina.Triangulation3(T)
    for h in heights:
        best.simplifyExhaustive(h, 1)
        best.intelligentSimplify()
        nm = recognise(best)
        if nm:
            return nm, best
    return None, best


def split_along_torus(T):
    """Among the vertex normal surfaces: a two-sided torus that cuts T in two pieces, neither with first
    homology Z.  Returns for each piece its first homology and its simplified group presentation."""
    S = regina.NormalSurfaces(T, regina.NS_QUAD, regina.NS_VERTEX)
    for i in range(S.size()):
        s = S.surface(i)
        if not (s.isCompact() and s.eulerChar() == 0 and s.isOrientable() and s.isTwoSided() and s.isConnected()):
            continue
        cut = s.cutAlong()
        cut.intelligentSimplify()
        if cut.countComponents() != 2:
            continue
        pieces = cut.triangulateComponents()
        if any(str(p.homology()) == 'Z' for p in pieces):
            continue
        out = []
        for p in pieces:
            p.intelligentSimplify()
            g = p.fundamentalGroup()
            g.intelligentSimplify()
            rel = sorted(g.relation(k).str().replace('^-', '^') for k in range(g.countRelations()))
            out.append((str(p.homology()), g.countGenerators(), rel, [b.eulerChar() for b in p.boundaryComponents()]))
        return sorted(out)
    return None


def main():
    out = []
    for run, n in FIVE:
        w = R.cover_word(run)
        M = snappy.Manifold('b++' + w * n)
        l, c = slopes(M)
        N = M.copy()
        N.dehn_fill(c, 0)
        nm, T = name_of(N)
        out.append('%-8s axis %d: cyclic cover b++(%s)^%d filled along its perpendicular slope; first homology %s; Regina: %s' % (
            run, n, w, n, str(T.homology()), nm if nm else 'not named'))
        if run == 'LF':
            O = snappy.Manifold('b++' + w)
            lo, co = slopes(O)
            O.dehn_fill((n * co[0], n * co[1]), 0)
            bundles = set()
            for C in O.covers(4):
                fill = [C.cusp_info(i)['filling'] for i in range(C.num_cusps())]
                if all(gcd(int(f[0]), int(f[1])) == 1 for f in fill):
                    nm4, T4 = name_of(C, tries=10, heights=())
                    if nm4 and nm4.startswith('T x I'):
                        bundles.add('first homology %s: %s' % (str(T4.homology()), nm4))
            for x in sorted(bundles):
                out.append('         a manifold cover of degree 4 of its two-sided closing that is a torus bundle, %s' % x)
        if nm is None:
            O = snappy.Manifold('b++' + w)
            lo, co = slopes(O)
            O.dehn_fill((n * co[0], n * co[1]), 0)
            named = set()
            for C in O.covers(2):
                fill = [C.cusp_info(i)['filling'] for i in range(C.num_cusps())]
                if all(gcd(int(f[0]), int(f[1])) == 1 for f in fill):
                    nm2, T2 = name_of(C, tries=10, heights=())
                    named.add('first homology %s: %s' % (str(T2.homology()), nm2 if nm2 else 'not named'))
            for x in sorted(named):
                out.append('         a manifold cover of degree 2 of its two-sided closing, %s' % x)
            pieces = split_along_torus(T)
            if pieces is None:
                out.append('         no splitting torus was found among the vertex normal surfaces')
            else:
                out.append('         the cyclic cover is cut by a normal torus into two pieces:')
                for hom, ng, rel, bd in pieces:
                    out.append('            first homology %s, boundary of Euler characteristic %s, group on %d generators with the relation %s (signs of exponents dropped)' % (
                        hom, bd, ng, ' , '.join(rel)))
    (H / 'name_closings_regina_out.txt').write_text('\n'.join(out) + '\n')
    print('\n'.join(out))
    return 0


if __name__ == '__main__':
    sys.exit(main())
