"""Exact certificates for the five closings that are not hyperbolic (package K2, first computation).
Standard library only; uses runs.py.  No data.

What is computed, and how each statement is reached:
  * an identity u = 1 in Gamma(run, n): the word u is traced through a coset table over the trivial subgroup
    (Todd and Coxeter's method, stopped at a cap); a word that comes back to coset 0 is the identity, because
    every entry of the table follows from the relators;
  * a homomorphism to exact affine maps: the relators are multiplied out with rational arithmetic;
  * an index: a coset table over the subgroup, run until it closes.
As a guard on the tracing, each certificate also asks that the table does not send to the identity a word that
the exact model keeps apart from it.
A group that contains a free abelian subgroup of rank 2, or an infinite cyclic normal subgroup, is not the group
of a closed hyperbolic 3-orbifold (known mathematics: in a discrete cocompact group of motions of hyperbolic
space an abelian subgroup is finite or has an infinite cyclic subgroup of finite index, and no infinite cyclic
subgroup is normal).
"""
import itertools
from fractions import Fraction as Fr

import runs as R

A, B, T = (1,), (2,), (3,)
AA, BB, ABAB = (1, 1), (2, 2), (1, 2, 1, 2)


def conj(g, w):
    return R.red(tuple(g) + tuple(w) + R.inv(g))


def holds(model, rels):
    """Does the affine model send every relator to the identity map?"""
    for w in rels:
        M, t = R.aword(w, model)
        if not R.is_identity(M) or any(x != 0 for x in t):
            return False
    return True


def translation(model, w):
    """The image of w if it is a translation, else None."""
    M, t = R.aword(w, model)
    return t if R.is_identity(M) else None


def independent(vectors):
    n = len(vectors[0])
    return R.rank(vectors, n) == len(vectors)


# ---------------------------------------------------------------- flat: Gamma(F, 3) and Gamma(FFF, 1)

def flat_model(run, n):
    """A flat shadow of Gamma(run, n) in which a a, b b and a b a b go to independent translations (or None)."""
    ns, img = R.shadow(run, n)
    if ns is None:
        return None, None
    for co in itertools.product((0, 1, -1, 2), repeat=len(ns)):
        vec = [sum(c * x[i] for c, x in zip(co, ns)) for i in range(9)]
        model = img(vec)
        tr = [translation(model, w) for w in (AA, BB, ABAB)]
        if all(t is not None for t in tr) and R.det3(tr) != 0:
            return model, tr
    return None, None


def involutions(elements, basis):
    """Among the cosets of the lattice: how many hold a half turn about an axis, a mirror, an inversion
    (an element of order 2 with a fixed line, plane, point)."""
    count = {'half turn about an axis': 0, 'mirror': 0, 'inversion': 0}
    for M, t in elements:
        M = [list(r) for r in M]
        tr, d = sum(M[i][i] for i in range(3)), R.det3(M)
        kind = {(1, -1): 'half turn about an axis', (-1, 1): 'mirror', (-1, -3): 'inversion'}.get((d, tr))
        if kind is None:
            continue
        for co in itertools.product(range(-2, 3), repeat=3):
            s = [t[i] + sum(co[k] * basis[k][i] for k in range(3)) for i in range(3)]
            if all(x == 0 for x in R.amul((M, s), (M, s))[1]):
                count[kind] += 1
                break
    return count


def flat_certificate(run, n, cap=4000, rels=None):
    """Gamma(run, n) as a group of motions of flat space.  Returns a dictionary of facts; 'ok' is True only if
    all of them hold: the model is a homomorphism; a a, b b, a b a b commute in the group and go to independent
    translations; the subgroup they generate has finite index, equal to the size of the model's image modulo
    those translations (so the model is faithful) and to the number of linear parts (so the model's
    translations are exactly that lattice)."""
    rels = rels if rels is not None else R.relators(run, n)
    out = {'ok': False}
    model, basis = flat_model(run, n)
    if model is None or not holds(model, rels):
        out['why'] = 'no flat model in which the relators hold and a a, b b, a b a b are independent translations'
        return out
    tb = R.Table(3, rels, cap).run()
    out['cosets'] = tb.live()
    out['commute'] = all(tb.is_one(R.comm(p, q)) for p, q in ((AA, BB), (AA, ABAB), (BB, ABAB)))
    out['consistent'] = not any(tb.is_one(w) for w in (AA, BB, ABAB))      # the table must not kill what the model keeps
    out['basis'] = basis
    out['index'] = R.index(3, rels, [AA, BB, ABAB], cap=50000)
    elements = R.closure_mod_lattice([model[1], model[2], model[3]], basis)
    linear = sorted(set(e[0] for e in elements))
    out['image'] = len(elements)
    out['point group'] = len(linear)
    mats = [[list(r) for r in m] for m in linear]
    out['forms kept'] = R.invariant_forms(mats)
    out['mats'] = mats
    out['involutions'] = involutions(elements, basis)
    out['ok'] = bool(out['commute'] and out['consistent'] and out['index'] is not None and out['index'] == out['image'] == out['point group'])
    if not out['ok']:
        out['why'] = 'commute %s, index %s, image %s, linear parts %s' % (out['commute'], out['index'], out['image'], out['point group'])
    return out


# ---------------------------------------------------------------- Sol: Gamma(LF, 2)

SOL_LINEAR = {1: [[1, -2], [0, -1]], 2: [[-1, 0], [2, 1]], 3: [[0, -1], [1, 0]]}
SOL_ACTION = (                       # g x g^-1 for x = a a, b b: the columns of the linear parts above
    ('a (b b) a^-1 = a^-4 b^-2', R.red(conj(A, BB) + R.inv(R.power(A, -4) + R.power(B, -2)))),
    ('b (a a) b^-1 = a^-2 b^4', R.red(conj(B, AA) + R.inv(R.power(A, -2) + R.power(B, 4)))),
    ('T (a a) T^-1 = b b', R.red(conj(T, AA) + R.inv(BB))),
    ('T (b b) T^-1 = a^-2', R.red(conj(T, BB) + R.inv(R.power(A, -2)))),
)


def sol_certificate(run='LF', n=2, cap=4000, rels=None):
    """Gamma(LF, 2) as a group of affine maps of the plane: a model in which a a and b b go to (1, 0) and (0, 1);
    a a and b b commute in the group; the subgroup they generate is normal, with the action read off the linear
    parts; a T acts on it with trace -2 and determinant -1."""
    rels = rels if rels is not None else R.relators(run, n)
    out = {'ok': False}
    ns, img = R.affine_space(rels, SOL_LINEAR, 2)
    if ns is None:
        out['why'] = 'the linear parts break a relator'
        return out
    model = None
    for co in itertools.product((0, 1, -1), repeat=len(ns)):
        vec = [sum(c * x[i] for c, x in zip(co, ns)) for i in range(6)]
        m = img(vec)
        if translation(m, AA) == [1, 0] and translation(m, BB) == [0, 1]:
            model = m
            break
    if model is None or not holds(model, rels):
        out['why'] = 'no model with a a -> (1, 0), b b -> (0, 1)'
        return out
    tb = R.Table(3, rels, cap).run()
    out['cosets'] = tb.live()
    out['commute'] = tb.is_one(R.comm(AA, BB))
    out['consistent'] = not tb.is_one(AA) and not tb.is_one(BB)
    out['normal'] = all(tb.is_one(w) for _, w in SOL_ACTION)
    M = R.aword(A + T, model)[0]
    out['trace'], out['det'] = M[0][0] + M[1][1], M[0][0] * M[1][1] - M[0][1] * M[1][0]
    M2 = R.mat_mul(M, M)
    out['square'] = [[int(x) for x in r] for r in M2]
    disc = out['trace'] ** 2 - 4 * out['det']
    out['irrational'] = int(disc) >= 0 and round(int(disc) ** 0.5) ** 2 != int(disc)
    out['index'] = R.index(3, rels, [AA, BB, (1, 3, 1, 3)], cap=50000)
    out['ok'] = bool(out['commute'] and out['consistent'] and out['normal'] and out['irrational'] and abs(out['det']) == 1)
    if not out['ok']:
        out['why'] = 'commute %s, normal %s' % (out['commute'], out['normal'])
    return out


# ---------------------------------------------------------------- Seifert: Gamma(LLLLFFF, 1)

def twisted_h1(rels, signs, ngens=3):
    """dim H^1(group; R twisted by the sign character): cocycles f(g h) = f(g) + sign(g) f(h), modulo the
    coboundaries f(g) = (1 - sign(g)) v.  Returns None if the signs are not a character."""
    rows = []
    for w in rels:
        s, row = 1, [0] * ngens
        for g in w:
            e = signs[abs(g)]
            if g > 0:
                row[g - 1] += s
                s *= e
            else:
                s *= e
                row[-g - 1] -= s
        if s != 1:
            return None
        rows.append(row)
    cocycles = ngens - R.rank(rows, ngens) if rows else ngens
    return cocycles - (1 if any(signs[g] == -1 for g in signs) else 0)


DISC_2_6 = [(1,) * 6, (2, 2), (3, 3), R.comm((3,), (2, 1))]      # < x, z, r | x^6, z^2, r^2, [r, z x] >: 1 = x, 2 = z, 3 = r


def seifert_certificate(run='LLLLFFF', n=1, cap=400000, rels=None):
    """Gamma(LLLLFFF, 1): a^6 commutes with a and is inverted by b and by T, and has infinite order; the quotient
    by it is the group < x, z, r | x^6, z^2, r^2, [r, z x] > of the disc with a mirror boundary and two cone
    points of orders 2 and 6 (maps both ways, traced); H^1 with the fibre's sign has dimension 1."""
    rels = rels if rels is not None else R.relators(run, n)
    out = {'ok': False}
    h = R.power(A, 6)
    tb = R.Table(3, rels, cap).run()
    out['cosets'] = tb.live()
    out['normal'] = tb.is_one(R.red(conj(B, h) + h)) and tb.is_one(R.red(conj(T, h) + h)) and not tb.is_one(h)
    ns, img = R.shadow(run, n)
    out['infinite'] = False
    if ns is not None:
        for v in ns:
            t = translation(img(v), h)
            if t is not None and any(x != 0 for x in t):
                out['infinite'] = True
    quotient = rels + [h]
    tq = R.Table(3, quotient, 20000).run()
    x, z, r = A, T, R.red(B + T)
    forward = all(tq.is_one(w) for w in (R.power(x, 6), z + z, R.red(r + r), R.comm(r, R.red(z + x))))
    td = R.Table(3, DISC_2_6, 20000).run()
    img_d = {1: (1,), 2: (3, 2), 3: (2,)}                   # a -> x, b -> r z, T -> z
    back = all(td.is_one(R.subst(w, img_d)) for w in quotient)
    out['quotient'] = forward and back
    signs = {1: 1, 2: -1, 3: -1}
    out['h1 fibre sign'] = twisted_h1(rels, signs)
    out['h1 fibre sign, base'] = twisted_h1(quotient, signs)
    out['ok'] = bool(out['normal'] and out['infinite'] and out['quotient'] and out['h1 fibre sign'] == 1 and out['h1 fibre sign, base'] == 0)
    if not out['ok']:
        out['why'] = 'normal %s, infinite %s, quotient %s' % (out['normal'], out['infinite'], out['quotient'])
    return out


# ---------------------------------------------------------------- two Seifert pieces: Gamma(LLLLLF, 2)

def graph_certificate(run='LLLLLF', n=2, cap=400000, rels=None):
    """Gamma(LLLLLF, 2): T T a^6 (T T)^-1 = a^-6, traced.  With the relator T T a (T T)^-1 = a b^6 this says
    (a b^6)^6 = a^-6, so a b^6 commutes with a^6, and b^6 commutes with a^6."""
    rels = rels if rels is not None else R.relators(run, n)
    out = {'ok': False}
    h = R.power(A, 6)
    tb = R.Table(3, rels, cap).run()
    out['cosets'] = tb.live()
    out['inverted'] = tb.is_one(R.red(conj(T + T, h) + h))
    out['relator'] = tb.is_one(R.red(conj(T + T, A) + R.inv(A + R.power(B, 6))))
    out['ok'] = bool(out['inverted'] and out['relator'])
    return out
