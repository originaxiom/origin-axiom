"""K2, the hostile reader: Regina's recognition, on the points where the two computations differ or reach past the list.

Needs SnapPy (3.3.2 was used) and Regina (7.4): second programs, not a decisive script.  No data.  Nothing is
imported from the two computations.

1. The cyclic cover of the closing of L L L L L F (axis 2).  The first computation writes that Regina does not
   name it; the second writes that Regina names it, prints the name to the screen and keeps a description.  Here
   the cover is made as the first makes it (SnapPy's bundle 'b++' + w w filled along its perpendicular slope) and
   searched as the second searches (nearby triangulations by Pachner moves).
2. The first computation's two families, which it gives "by hand" for every m and traces at m = 2 and 6 only:
     L^(m-1) F with axis 2:   the kernel of T -> Z/4 is two Seifert pieces over the disc with cone points m, m;
     L^(m-2) F F F, no axis:  the two-sided closing is Seifert over the projective plane with cone points m, m.
   Here they are asked of Regina at m = 2, 3, 4, 5, and the second at m = 6 as well (for m = 3, 4, 5 these are not
   closings that keep the hand: they are statements about the groups Gamma(run, 2) and Gamma(run, 1) only).
What is kept is a description that does not depend on the triangulation Regina met: the kind of space, the
bases, the cone points, the Euler number, how often the two fibres meet on the torus.
Writes own_regina_out.txt.  Exit status 0 if every line holds.
"""
import warnings
warnings.filterwarnings('ignore')
import pathlib
import sys
from fractions import Fraction
from math import gcd

sys.dont_write_bytecode = True
import snappy
import regina

HERE = pathlib.Path(__file__).resolve().parent
OUT, BAD = [], []


def say(ok, text):
    OUT.append(('holds: ' if ok else 'FAILS: ') + text)
    if not ok:
        BAD.append(text)


def cover_word(run):
    w, flip = '', False
    for c in run.replace('F', 'LP') * 2:
        if c == 'P':
            flip = not flip
        else:
            w += 'R' if flip else 'L'
    return w


def perpendicular_slope(M):
    def betti_one(p, q):
        N = M.copy()
        N.dehn_fill((p, q), 0)
        return N.homology().betti_number() == 1
    cand = [(p, q) for p in range(0, 12) for q in range(-11, 12) if gcd(p, q) == 1 and (p > 0 or q > 0)]
    ls = [s for s in cand if betti_one(*s)]
    assert len(ls) == 1, ls
    l = ls[0]
    tr = M.cusp_neighborhood().translations(0)
    a, b = complex(tr[0]), complex(tr[1])
    L = l[0] * a + l[1] * b
    cs = [(p, q) for p in range(0, 41) for q in range(-40, 41) if gcd(p, q) == 1 and (p > 0 or q > 0)
          and abs(p * l[1] - q * l[0]) == 1 and abs(((p * a + q * b) / L).real) < 1e-7]
    assert len(cs) == 1, cs
    return cs[0]


def closed_cover(run, n):
    """The kernel of T -> Z/2n as a closed manifold: 'b++' + w^n filled along its perpendicular slope."""
    M = snappy.Manifold('b++' + cover_word(run) * n)
    M.dehn_fill(perpendicular_slope(M), 0)
    return M


def recognise(N, restarts=40, height=2):
    snappy.set_rand_seed(0)
    N = N.copy()
    best = None
    for _ in range(restarts):
        T = regina.Triangulation3(N.filled_triangulation()._to_string())
        T.intelligentSimplify()
        T.intelligentSimplify()
        st = regina.StandardTriangulation.recognise(T)
        if st is not None and st.manifold() is not None:
            return st.manifold()
        if best is None or T.size() < best.size():
            best = regina.Triangulation3(T)
        N.randomize()
    found = []

    def look(sig, tri):
        st = regina.StandardTriangulation.recognise(tri)
        if st is not None and st.manifold() is not None:
            found.append(st.manifold())
            return True
        return False

    for h in range(height + 1):
        best.retriangulate(h, 1, look)
        if found:
            return found[0]
    return None


def describe(mf):
    if mf is None:
        return 'not recognised'
    if isinstance(mf, regina.GraphPair):
        parts = []
        for k in (0, 1):
            s = mf.sfs(k)
            base = {regina.SFSpace.Class.bo1: 'the disc'}.get(s.baseClass(), 'another base') if (s.baseGenus() == 0 and s.punctures() == 1) else 'another base'
            parts.append('%s with cone points %s' % (base, tuple(sorted(s.fibre(i).alpha for i in range(s.fibreCount())))))
        meet = abs(mf.matchingReln()[0][1])
        return 'two Seifert pieces, over %s and over %s, glued along one torus on which the fibres meet %d time%s' % (parts[0], parts[1], meet, '' if meet == 1 else 's')
    if isinstance(mf, regina.SFSpace):
        e = -Fraction(mf.obstruction()) - sum(Fraction(mf.fibre(i).beta, mf.fibre(i).alpha) for i in range(mf.fibreCount()))
        base = 'the projective plane' if (mf.baseClass() == regina.SFSpace.Class.n2 and mf.baseGenus() == 1 and mf.punctures() == 0) else 'another base'
        return 'Seifert over %s with cone points %s, Euler number %s' % (base, tuple(sorted(mf.fibre(i).alpha for i in range(mf.fibreCount()))), e)
    return 'another kind of space'


def main():
    N = closed_cover('LLLLLF', 2)
    d = describe(recognise(N))
    say(d == 'two Seifert pieces, over the disc with cone points (6, 6) and over the disc with cone points (6, 6), glued along one torus on which the fibres meet 1 time',
        'the cyclic cover of the closing of L L L L L F (axis 2), first homology %s: Regina: %s' % (N.homology(), d))
    for m in (2, 3, 4, 5):
        run = 'L' * (m - 1) + 'F'
        N = closed_cover(run, 2)
        d = describe(recognise(N))
        want = 'two Seifert pieces, over the disc with cone points (%d, %d) and over the disc with cone points (%d, %d), glued along one torus on which the fibres meet 1 time' % (m, m, m, m)
        say(d == want, 'm = %d, the kernel of T -> Z/4 in Gamma(%s, 2), first homology %s: Regina: %s' % (m, run, N.homology(), d))
    for m in (2, 3, 4, 5, 6):
        run = 'L' * (m - 2) + 'FFF'
        N = closed_cover(run, 1)
        d = describe(recognise(N))
        want = 'Seifert over the projective plane with cone points (%d, %d), Euler number 0' % (m, m)
        say(d == want, 'm = %d, the subgroup of index 2 of Gamma(%s, 1), first homology %s: Regina: %s' % (m, run, N.homology(), d))
    OUT.append('%d lines fail' % len(BAD))
    text = '\n'.join(OUT) + '\n'
    (HERE / 'own_regina_out.txt').write_text(text)
    sys.stdout.write(text)
    return 1 if BAD else 0


if __name__ == '__main__':
    sys.exit(main())
