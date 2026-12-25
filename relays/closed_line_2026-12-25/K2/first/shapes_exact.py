"""What the five closings that are not hyperbolic are, and what in their shape is free: the exact part
(package K2, first computation).  Standard library only; uses runs.py and certificates.py.  No data.

Each closing is the run's own closed space, with group Gamma(run, n) = < a, b, T | T a T^-1 = psi(a),
T b T^-1 = psi(b), T^(2n) = 1 >.  Identities in the group are traced through coset tables; models are exact
rational affine maps; indices are coset enumerations that close.  What is taken from the literature, from
memory and not read here, is marked so in the output.  Writes shapes_exact_out.txt.
"""
import pathlib
import sys
from fractions import Fraction as Fr

import runs as R
import certificates as C

H = pathlib.Path(__file__).resolve().parent
A, B, T = (1,), (2,), (3,)


def show(model):
    return '; '.join('%s -> x -> %s x + (%s)' % ('abT'[g - 1], [[int(v) for v in r] for r in model[g][0]], ', '.join(str(v) for v in model[g][1])) for g in sorted(model))


def yes(x):
    return 'yes' if x else 'no'


def main():
    out = []
    # ------------------------------------------------------------ the two flat closings
    for run, n, order, group in (('F', 3, 24, 'P a -3 (number 205), as B2064 says'), ('FFF', 1, 8, 'P b c a (number 61)')):
        f = C.flat_certificate(run, n)
        model, _ = C.flat_model(run, n)
        assert f['ok'] and f['point group'] == order
        has_inversion = any(m == [[-1, 0, 0], [0, -1, 0], [0, 0, -1]] for m in f['mats'])
        order3 = any(R.mat_mul(R.mat_mul(m, m), m) == [[1, 0, 0], [0, 1, 0], [0, 0, 1]] and m != [[1, 0, 0], [0, 1, 0], [0, 0, 1]] for m in f['mats'])
        out.append('Gamma(%s, %d), the closing of %s with %s: FLAT' % (run, n, ' '.join(run), 'an axis of order %d' % n if n > 1 else 'no axis'))
        out.append('   model: ' + show(model))
        out.append('   a a, b b, a b a b commute (traced) and go to %s: a lattice; its index in the group %d = size of the image modulo it = number of linear parts: the model is faithful' % (
            ', '.join(C_vec(v) for v in f['basis']), f['index']))
        out.append('   point group of order %d; holds the inversion: %s; holds a turn of order 3: %s' % (f['point group'], yes(has_inversion), yes(order3)))
        out.append('   cosets of the lattice that hold a half turn about an axis: %d; a mirror: %d; an inversion: %d' % (
            f['involutions']['half turn about an axis'], f['involutions']['mirror'], f['involutions']['inversion']))
        out.append('   quadratic forms kept by the point group: %d, so free numbers of the shape, the unit apart: %d' % (f['forms kept'], f['forms kept'] - 1))
        if run == 'FFF':
            out.append('   with the tick\'s turn of the cube asked to be a symmetry as well: forms kept %d' % R.invariant_forms(f['mats'] + [R.rot(R.lift('F'))]))
        out.append('   read against the list of the 230 space groups (from memory, not read here): a primitive lattice, a point group of order %d with the inversion, no half turn about an axis and no mirror: %s' % (order, group))
        out.append('')
    # ------------------------------------------------------------ the Sol closing
    s = C.sol_certificate()
    assert s['ok']
    out.append('Gamma(LF, 2), the closing of L F with an axis of order 2: SOL')
    ns, img = R.affine_space(R.relators('LF', 2), C.SOL_LINEAR, 2)
    out.append('   linear parts on the plane: a -> %s, b -> %s, T -> %s; translation parts that make it a homomorphism: a space of dimension %d' % (C.SOL_LINEAR[1], C.SOL_LINEAR[2], C.SOL_LINEAR[3], len(ns)))
    out.append('   a a and b b commute (traced) and go to (1, 0), (0, 1); the subgroup they generate is normal:')
    for text, _ in C.SOL_ACTION:
        out.append('      traced: ' + text)
    out.append('   a T acts on it with trace %d and determinant %d, eigenvalues -1 +- sqrt2: no power is the identity; (a T)^2 acts by %s' % (s['trace'], s['det'], s['square']))
    out.append('   the subgroup < a a, b b, (a T)^2 > has index %d: a lattice Z^2 extended by Z through [[5, 2], [2, 1]], the group of a torus bundle with that monodromy' % s['index'])
    out.append('   by hand: the quotient by < a a, b b > is < a, T | a^2, T^4, [T T, a] >, which the linear parts carry faithfully (T T -> -1, and a, T give two involutions modulo -1 with a product of infinite order); so the model is faithful')
    out.append('   free numbers of the shape, the unit apart: 1 (from memory, not read here: two lattices of Sol that are isomorphic differ by an automorphism of Sol; the automorphisms that are neither inner nor motions scale the plane of the torus; so the area of the torus, measured in the unit set by the transverse direction, is free and nothing else is)')
    out.append('')
    # ------------------------------------------------------------ the Seifert closing
    e = C.seifert_certificate()
    assert e['ok']
    rels = R.relators('LLLLFFF', 1)
    tb = R.Table(3, rels, 400000).run()
    c = (2, 1, 2)
    t1 = tb.is_one(R.red(R.power(A, 6) + R.power(c, 6)))
    t2 = tb.is_one(R.red(R.power(c, 6) + R.power((1, 2, 2), 6)))
    out.append('Gamma(LLLLFFF, 1), the closing of L L L L F F F with no axis: SEIFERT, geometry H2 x R')
    out.append('   psi(a) = %s, psi(b) = %s' % (R.wstr(R.psi('LLLLFFF')[1]), R.wstr(R.psi('LLLLFFF')[2])))
    out.append('   traced: a^6 (b a b)^6 = 1: %s; (b a b)^6 (a b b)^6 = 1: %s; b a^6 b^-1 = a^-6 and T a^6 T^-1 = a^-6: %s' % (yes(t1), yes(t2), yes(e['normal'])))
    out.append('   a has infinite order (a translation in a flat shadow): %s; so < a^6 > is an infinite cyclic normal subgroup, the fibre' % yes(e['infinite']))
    out.append('   the quotient by it is < x, z, r | x^6, z^2, r^2, [r, z x] > with x = a, z = T, r = b T (maps both ways, traced): %s' % yes(e['quotient']))
    chi = 1 - Fr(1, 2) - Fr(5, 6)
    out.append('   that is the group of the disc with a mirror boundary and two cone points of orders 2 and 6 (from memory: the standard presentation); Euler characteristic 1 - 1/2 - 5/6 = %s, a hyperbolic base' % chi)
    out.append('   the base\'s own shape: 1 number, the distance of the two cone points (by hand: x and z are turns about two points, r is then fixed as the mirror in the axis of z x; the formula -3 chi + 2 (cone points) + (corners) = -3 + 4 + 0 gives the same, from memory)')
    out.append('   H^1 of the group with the sign of the fibre (a -> +, b -> -, T -> -): dimension %d; of the quotient: %d.  So the fibre\'s length is free, nothing else is added, and the fibre is not a boundary: Euler number 0, geometry H2 x R' % (
        e['h1 fibre sign'], e['h1 fibre sign, base']))
    rp2 = [(1,) * 6, (2,) * 6, (1, 2, -3, -3)]
    out.append('   its two-sided cover (a, b alone): base the projective plane with two cone points of order 6, < x, y, e | x^6, y^6, x y = e e > with x = a, y = b a b, e = a b; Euler characteristic %s; own shape -3 + 4 = 1; H^1 of the base with the fibre\'s sign: %d' % (
        1 - Fr(5, 6) - Fr(5, 6), C.twisted_h1(rp2, {1: 1, 2: 1, 3: -1})))
    out.append('   free numbers of the shape, the unit apart: 2 (the distance of the cone points and the length of the fibre, each measured in the unit of the base)')
    out.append('')
    # ------------------------------------------------------------ the closing with two Seifert pieces
    k = C.graph_certificate()
    assert k['ok']
    out.append('Gamma(LLLLLF, 2), the closing of L L L L L F with an axis of order 2: NOT GEOMETRIC, two Seifert pieces')
    out.append('   psi(a) = %s, psi(b) = %s' % (R.wstr(R.psi('LLLLLF')[1]), R.wstr(R.psi('LLLLLF')[2])))
    out.append('   traced: T T a^6 (T T)^-1 = a^-6: %s.  With T T a (T T)^-1 = a b^6: (a b^6)^6 = a^-6, so a^6 and b^6 commute' % yes(k['inverted']))
    hand = [R.red(R.power((1,) + R.power((2,), 6), 6) + R.power((1,), 6)), R.red(R.power((2,) + R.power((1,), -6), 6) + R.power((2,), 6))]
    own = R.abelian_invariants(hand, 2)
    out.append('   by hand (Reidemeister and Schreier, transversal 1, T, T T, T T T; a_j = T^j a T^-j): the kernel of T -> Z/4 is < a_0, a_1 | (a_0 a_1^6)^6 = a_0^-6, (a_1 a_0^-6)^6 = a_1^-6 >')
    out.append('   its first homology from that presentation: %s; from the matrix of psi: %s' % (own, R.homology('LLLLLF', 2, 'cyclic')))
    out.append('   by hand: it is P *_(Z^2) P\', with P = < a_0, v | (a_0 v)^6 = a_0^-6 > and P\' = < a_1, u | (a_1 u^-1)^6 = a_1^-6 > glued by u = a_0^6, v = a_1^6: the centre of each piece is the other\'s boundary curve')
    out.append('   each piece is < p, r | p^6 r^6 >, the group of the Seifert space over the disc with two cone points of order 6; first homology %s (Regina finds the same two pieces)' % R.abelian_invariants([R.power((1,), 6) + R.power((2,), 6)], 2))
    out.append('   by hand: in a piece p^6 is central of infinite order and p^-1 r has infinite order modulo it (free product Z/6 * Z/6), so < u, v > is free abelian of rank 2; the base is hyperbolic (1 - 5/6 - 5/6 = %s) and the fibres of the two pieces do not match, so no single geometry' % (1 - Fr(5, 6) - Fr(5, 6)))
    out.append('   the rank 2 is by hand (normal forms in an amalgam), not computed here; T exchanges the two pieces')
    out.append('   free numbers of the shape: not counted, the space has no geometric structure')
    out.append('')
    # ------------------------------------------------------------ the two families, at their members in the census
    out.append('Two families, by hand, traced at their members in the census:')
    for run, n, m in (('LF', 2, 2), ('LLLLLF', 2, 6)):
        tb = R.Table(3, R.relators(run, n), 400000).run()
        ok = tb.is_one(R.red(C.conj(T + T, R.power(A, m)) + R.power(A, m)))
        out.append('   %s, axis 2, psi(a) = b, psi(b) = a b^%d: T T a^%d (T T)^-1 = a^-%d traced: %s' % (run, m, m, m, yes(ok)))
    out.append('   for L^(m-1) F closed with an axis of order 2 (m = 2 mod 4): the cover of degree 4 is two copies of < p, r | p^m r^m > glued along Z^2; m = 2 is Sol (the pieces are twisted bundles over the Klein bottle), m = 6 has two Seifert pieces')
    for run, n, m in (('FFF', 1, 2), ('LLLLFFF', 1, 6)):
        tb = R.Table(3, R.relators(run, n), 400000).run()
        c = (2, 1, 2)
        ok = tb.is_one(R.red(R.power(A, m) + R.power(c, m))) and tb.is_one(R.red(C.conj(B, R.power(A, m)) + R.power(A, m)))
        out.append('   %s, no axis, psi(a) = b a b, psi(b) = a b (b a b)^%d: a^%d (b a b)^%d = 1 and b a^%d b^-1 = a^-%d traced: %s' % (run, m - 1, m, m, m, m, yes(ok)))
    out.append('   for L^(m-2) F F F closed with no axis (m = 2 mod 4): the two-sided cover is the Seifert space over the projective plane with two cone points of order m and Euler number 0; m = 2 is flat (Hantzsche and Wendt), m = 6 is H2 x R')
    out.append('')
    out.append('Free numbers of the shape, the unit apart: F 0; FFF 2; LF 1; LLLLFFF 2; LLLLLF not geometric; each hyperbolic closing 0 (Mostow\'s rigidity theorem, cited, not proved here)')
    text = '\n'.join(out) + '\n'
    (H / 'shapes_exact_out.txt').write_text(text)
    sys.stdout.write(text)
    return 0


def C_vec(v):
    return '(' + ', '.join(str(x) for x in v) + ')'


if __name__ == '__main__':
    sys.exit(main())
