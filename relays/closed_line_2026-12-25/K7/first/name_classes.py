"""Naming the three classes: an exact map of SnapPy's group of N onto G1 (package K7, first computation),
the naming in task (c).

SnapPy gives, for the bundle 'b++' + w on its own triangulation, a presentation with one generator for each
face outside a tree, one relator for each edge, and the two curves of the cusp as words; the group of the
closing N on that triangulation has the same generators and one more relator, the curve that is filled (T T).

Here each generator g is given an image in E = < a, b, S | S x S^-1 = psi(psi(x)) >, written S^j f S^k with f a
word in a and b.  Then, by free reduction and nothing else (words.Bundle):
    every relator of SnapPy's presentation of the bundle goes to the identity of E;
    the curve that is filled goes to S or to S^-1;  the other curve goes to l or to l^-1;
    two words in the generators go to a and to b.
So the images define a map of SnapPy's group of the bundle onto E, and, with S made the identity, a map of
SnapPy's group of N onto G1 = < a, b | psi(psi(a)) = a, psi(psi(b)) = b >.  The class of a generator, and so of
every word in the generators, is the class of its f modulo 2: the class of a, of b, of a b, or zero.  Both
groups have Z/2 + Z/2 as first homology modulo 2, so a map onto names the three classes without a choice.

What is exact and what is not.  That the map exists and is onto is exact.  That it is one-to-one is not shown
here; it follows if SnapPy's bundle is the bundle of psi psi (the record's statement), because such groups have
no proper quotient isomorphic to themselves (cited, from memory).  The images were FOUND with numbers (a search
in SnapPy's holonomy matrices for two elements of the fibre whose commutator is the longitude and on which the
other curve acts as psi psi); the kept file markings.tsv holds what the search gave, and the test above does not
use a number.

python3 name_classes.py            reads markings.tsv, makes the images by the relators alone, tests them
python3 name_classes.py search     makes the search again (numpy, mpmath) and compares it with markings.tsv
python3 name_classes.py write      makes the search again and writes markings.tsv

Needs SnapPy (for the presentation).  Writes name_classes_out.txt.  No data.
"""
import sys

import snappy

import closings as C
import words as W

LETTER = {1: 'a', 2: 'b', -1: 'A', -2: 'B'}
UNLETTER = {v: k for k, v in LETTER.items()}


def to_ints(word):
    """A SnapPy word (a, b, ... and capitals for inverses) as a tuple of nonzero integers."""
    return tuple((ord(ch) - 96) if ch.islower() else -(ord(ch) - 64) for ch in word)


def f2_string(w):
    return ''.join(LETTER[g] for g in w) if w else '1'


def f2_word(s):
    return () if s == '1' else tuple(UNLETTER[ch] for ch in s)


def presentation(run):
    """SnapPy's presentation of the bundle's group on its own triangulation, and the two curves."""
    M, l, c = C.bundle(run)
    if (l, c) != ((1, 0), (0, 1)):
        raise ArithmeticError('the curves are not SnapPy\'s meridian and longitude')
    G = M.fundamental_group(simplify_presentation=False)
    mer, lon = G.peripheral_curves()[0]
    N = M.copy()
    N.dehn_fill(c, 0)
    GN = N.fundamental_group(simplify_presentation=False)
    if GN.num_generators() != G.num_generators() or GN.relators() != G.relators() + [lon]:
        raise ArithmeticError('the closing\'s group is not the bundle\'s with the filled curve as one more relator')
    return {'n': G.num_generators(), 'relators': [to_ints(r) for r in G.relators()], 'l': to_ints(mer), 'tt': to_ints(lon),
            'closing': list(GN.relators())}


def read_markings():
    out = {}
    for line in (C.H / 'markings.tsv').read_text().strip().split('\n')[1:]:
        f = line.split('\t')
        seeds = {}
        if f[5] != '-':
            for item in f[5].split(' '):
                g, rest = item.split(':')
                j, word, k = rest.split('|')
                seeds[int(g)] = (int(j), f2_word(word), int(k))
        out[f[0]] = {'a': to_ints(f[1]), 'b': to_ints(f[2]), 's': int(f[3]), 'e': int(f[4]), 'seeds': seeds}
    return out


def equations(pres, mark):
    """(word in the generators, (f, k)) : the word must go to f S^k."""
    eqs = [(r, ((), 0)) for r in pres['relators']]
    eqs.append((mark['a'], ((1,), 0)))
    eqs.append((mark['b'], ((2,), 0)))
    eqs.append((pres['tt'], ((), mark['s'])))
    eqs.append((pres['l'], (W.ELL if mark['e'] == 1 else W.inv(W.ELL), 0)))
    return eqs


def propagate(E, eqs, img):
    """Wherever an equation holds exactly one generator without an image, once, solve for it.  Exact."""
    again = True
    while again:
        again = False
        for (w, (f, k)) in eqs:
            unknown = [g for g in w if abs(g) not in img]
            if len(unknown) == 1:
                g = unknown[0]
                i = w.index(g)
                left, right = E.word(w[:i], img), E.word(w[i + 1:], img)
                val = E.mul(E.mul(E.inverse(left), (0, f, k)), E.inverse(right))
                img[abs(g)] = val if g > 0 else E.inverse(val)
                again = True
    return img


def images(run, pres, mark):
    """The images of the generators, from the marking and the relators alone; None if they do not reach all."""
    E = W.Bundle(run)
    img = propagate(E, equations(pres, mark), dict(mark['seeds']))
    return (E, img) if len(img) == pres['n'] else (E, None)


def test(E, pres, mark, img):
    """The exact test: how many of the equations hold."""
    eqs = equations(pres, mark)
    good = [E.equals(E.word(w, img), f, k) for (w, (f, k)) in eqs]
    nrel = len(pres['relators'])
    return {'relators': sum(good[:nrel]), 'of': nrel, 'a': good[nrel], 'b': good[nrel + 1], 'tt': good[nrel + 2], 'l': good[nrel + 3],
            'all': all(good)}


def generator_classes(img):
    return {g: W.word_class(img[g][1]) for g in img}


def class_of(word, gc):
    """The class of a SnapPy word."""
    x = y = 0
    for g in to_ints(word):
        x ^= gc[abs(g)][0]
        y ^= gc[abs(g)][1]
    return (x, y)


def named(run, marks=None):
    """(the classes of SnapPy's generators, the outcome of the exact test) for a run."""
    marks = read_markings() if marks is None else marks
    pres = presentation(run)
    E, img = images(run, pres, marks[run])
    if img is None:
        return None, None
    res = test(E, pres, marks[run], img)
    gc = generator_classes(img)
    res['onto'] = len({gc[g] for g in gc} - {(0, 0)}) >= 2
    return gc, res


# ---------------------------------------------------------------- the search (numbers; not used by the test)

def search(run):
    """Find a marking with numbers.  Returns the marking as a dictionary like those of read_markings()."""
    import numpy as np
    import mpmath
    mpmath.mp.dps = 60
    pres = presentation(run)
    n = pres['n']
    M = snappy.Manifold('b++' + C.cover_word(run))
    G = M.fundamental_group(simplify_presentation=False)
    gens = [np.array([complex(z) for z in G.SL2C(chr(97 + i)).list()], dtype=complex).reshape(2, 2) for i in range(n)]
    ginv = [np.linalg.inv(g) for g in gens]

    # the map to Z: exponent sums that kill every relator, with the filled curve going to 1
    import sympy
    A = sympy.Matrix([[sum((1 if x > 0 else -1) for x in r if abs(x) == g) for g in range(1, n + 1)] for r in pres['relators']])
    ns = A.nullspace()
    if len(ns) != 1:
        raise ArithmeticError('the bundle\'s first Betti number is not 1')
    v = ns[0] * sympy.ilcm(*[sympy.Rational(x).q for x in ns[0]])
    phi = [int(x) for x in v]
    deg = lambda w: sum((1 if x > 0 else -1) * phi[abs(x) - 1] for x in w)
    d = deg(pres['tt'])
    if abs(d) != 1 or deg(pres['l']) != 0:
        raise ArithmeticError('the curves do not sit as expected')
    phi = [x * d for x in phi]

    def mat(w):
        m = np.eye(2, dtype=complex)
        for x in w:
            m = m @ (gens[x - 1] if x > 0 else ginv[-x - 1])
        return m

    def key(m):
        u = m.flatten()
        k = int(np.argmax(np.abs(u) > 1e-6))
        if u[k].real < -1e-9 or (abs(u[k].real) < 1e-9 and u[k].imag < 0):
            u = -u
        return tuple(np.round(u.real, 6)) + tuple(np.round(u.imag, 6))

    def same(x, y, tol=1e-6):
        return np.abs(x - y).max() < tol or np.abs(x + y).max() < tol

    # the elements of the fibre group near the base point
    steps = [(i + 1, gens[i], phi[i]) for i in range(n)] + [(-(i + 1), ginv[i], -phi[i]) for i in range(n)]
    eye = np.eye(2, dtype=complex)
    seen = {key(eye): ((), eye)}
    front = [((), eye)]
    while front:
        new = []
        for (w, m) in front:
            for (x, g, dp) in steps:
                if dp != 0 or (w and w[-1] == -x):
                    continue
                m2 = m @ g
                if (np.abs(m2) ** 2).sum() > 200:
                    continue
                k = key(m2)
                if k not in seen:
                    seen[k] = (w + (x,), m2)
                    new.append((w + (x,), m2))
        front = new
    ball = [v for v in seen.values() if v[0]]
    MU, LA = mat(pres['l']), mat(pres['tt'])
    MUi, LAi = np.linalg.inv(MU), np.linalg.inv(LA)
    plus = [(w, m) for (w, m) in ball if min(abs(np.trace(MU @ m) - np.trace(m)), abs(np.trace(MU @ m) + np.trace(m))) < 1e-7]
    minus = [(w, m) for (w, m) in ball if min(abs(np.trace(MUi @ m) - np.trace(m)), abs(np.trace(MUi @ m) + np.trace(m))) < 1e-7]
    p = W.psi(run)
    p2 = W.after(p, p)

    def ev(word, Am, Bm, Ai, Bi):
        m = np.eye(2, dtype=complex)
        for x in word:
            m = m @ (Am if x == 1 else Bm if x == 2 else Ai if x == -1 else Bi)
        return m

    found = []
    for (U, V, target, e) in ((minus, plus, MU, 1), (plus, minus, MUi, -1)):
        for (wu, Am) in U:
            Ai = np.linalg.inv(Am)
            for (wv, Bm) in V:
                Bi = np.linalg.inv(Bm)
                if not same(Am @ Bm @ Ai @ Bi, target):
                    continue
                for (S, Si, s) in ((LA, LAi, 1), (LAi, LA, -1)):
                    if same(S @ Am @ Si, ev(p2[1], Am, Bm, Ai, Bi), 1e-5) and same(S @ Bm @ Si, ev(p2[2], Am, Bm, Ai, Bi), 1e-5):
                        found.append((len(wu) + len(wv), wu, wv, s, e))
    if not found:
        raise ArithmeticError('no marking found')
    found.sort()
    _, wu, wv, s, e = found[0]
    mark = {'a': wu, 'b': wv, 's': s, 'e': e, 'seeds': {}}

    # the relators alone may not reach every generator: then one generator is matched with numbers and kept as a seed
    E = W.Bundle(run)
    eqs = equations(pres, mark)
    img = propagate(E, eqs, {})
    if len(img) < n:
        MH = snappy.ManifoldHP('b++' + C.cover_word(run))
        GH = MH.fundamental_group(simplify_presentation=False)
        tomp = lambda z: mpmath.mpc(*[mpmath.mpf(t) for t in C.number_to_strings(z)])
        hg = [tuple(tomp(z) for z in GH.SL2C(chr(97 + i)).list()) for i in range(n)]
        mm = lambda x, y: (x[0] * y[0] + x[1] * y[2], x[0] * y[1] + x[1] * y[3], x[2] * y[0] + x[3] * y[2], x[2] * y[1] + x[3] * y[3])
        mi = lambda x: (x[3], -x[1], -x[2], x[0])
        one = (mpmath.mpc(1), mpmath.mpc(0), mpmath.mpc(0), mpmath.mpc(1))

        def mword(w):
            m = one
            for x in w:
                m = mm(m, hg[x - 1] if x > 0 else mi(hg[-x - 1]))
            return m

        def mkey(x):
            u = list(x)
            k = next(i for i in range(4) if abs(u[i]) > 1e-6)
            if u[k].real < -1e-10 or (abs(u[k].real) < 1e-10 and u[k].imag < 0):
                u = [-t for t in u]
            return tuple(int(mpmath.nint(t.real * 10 ** 8)) for t in u) + tuple(int(mpmath.nint(t.imag * 10 ** 8)) for t in u)

        Am, Bm = mword(wu), mword(wv)
        S = mword(pres['tt']) if s == 1 else mi(mword(pres['tt']))
        Si = mi(S)
        cs = W.letters(run) * 2
        tables = []
        px, py = (1,), (2,)
        for k in range(len(cs)):
            X, Y = Am, Bm                       # the matrices of pi_k(a), pi_k(b): one product for each letter
            for ch in reversed(cs[:k]):
                X, Y = (X, mm(Y, X)) if ch == 'L' else (Y, X)
            if max(abs(t) for t in X + Y) < 1e10:
                step = {1: X, 2: Y, -1: mi(X), -2: mi(Y)}
                tab = {mkey(one): ()}
                fr = [((), one)]
                for _ in range(5):
                    nw = []
                    for (w, m) in fr:
                        for x in (1, 2, -1, -2):
                            if w and w[-1] == -x:
                                continue
                            m2 = mm(m, step[x])
                            kk = mkey(m2)
                            if kk not in tab:
                                tab[kk] = w + (x,)
                                nw.append((w + (x,), m2))
                    fr = nw
                tables.append((px, py, tab))
            px, py = W.subst(px, W.S_L if cs[k] == 'L' else W.S_P), W.subst(py, W.S_L if cs[k] == 'L' else W.S_P)
        while len(img) < n:
            got = False
            for g in range(1, n + 1):
                if g in img:
                    continue
                k = s * phi[g - 1]
                best = None
                for side in ((0, 1) if k else (0,)):
                    Y = hg[g - 1]
                    for _ in range(abs(k)):
                        Y = mm(Y, Si if k > 0 else S) if side == 0 else mm(Si if k > 0 else S, Y)
                    kk = mkey(Y)
                    for (px, py, tab) in tables:
                        if kk in tab:
                            f = W.subst(tab[kk], {1: px, 2: py})
                            if best is None or len(f) < len(best[1]):
                                best = (0, f, k) if side == 0 else (k, f, 0)
                if best is not None:
                    mark['seeds'][g] = best
                    img = propagate(E, eqs, dict(mark['seeds']))
                    got = True
                    break
            if not got:
                raise ArithmeticError('the search did not reach every generator')
    return mark


def all_spellings():
    """The hyperbolic runs in the spelling used here, then in the record's spelling where it is another."""
    first = list(C.stored_triangulations())
    return first + [W.record_spelling(r) for r in first if W.record_spelling(r) != r]


def marking_line(run, mark):
    word = lambda w: ''.join(chr(96 + x) if x > 0 else chr(64 - x) for x in w)
    seeds = ' '.join('%d:%d|%s|%d' % (g, j, f2_string(f), k) for g, (j, f, k) in sorted(mark['seeds'].items())) or '-'
    return '%s\t%s\t%s\t%d\t%d\t%s' % (run, word(mark['a']), word(mark['b']), mark['s'], mark['e'], seeds)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'read'
    runs = all_spellings()
    if mode in ('search', 'write'):
        lines = [marking_line(run, search(run)) for run in runs]
        text = 'run\tword_going_to_a\tword_going_to_b\tfilled_curve_goes_to_S_to_the\tlongitude_goes_to_l_to_the\tseeds\n' + '\n'.join(lines) + '\n'
        if mode == 'write':
            (C.H / 'markings.tsv').write_text(text)
            print('written: markings.tsv')
        else:
            same = (C.H / 'markings.tsv').exists() and (C.H / 'markings.tsv').read_text() == text
            print(text)
            print('the kept file markings.tsv is the same: %s' % ('yes' if same else 'no'))
            return 0 if same else 1
    marks = read_markings()
    out = ['An exact map of SnapPy\'s group of N (the bundle\'s own triangulation, filled along T T) onto G1, run by run:',
           'the nine hyperbolic closings in the spelling used here, then eight of them again in the record\'s spelling (another bundle, another presentation).', '']
    ok = True
    for run in runs:
        gc, res = named(run, marks)
        if gc is None:
            out.append('%-11s the relators do not reach every generator from the kept marking' % run)
            ok = False
            continue
        good = res['all'] and res['onto']
        ok = ok and good
        count = {c: sum(1 for g in gc if gc[g] == c) for c in ((1, 0), (0, 1), (1, 1), (0, 0))}
        out.append('%-11s generators %2d; relators of the bundle sent to the identity of E by free reduction: %d of %d; the filled curve goes to S^%d: %s; '
                   'the longitude goes to l^%d: %s; two words go to a and to b: %s; so the map is onto G1: %s; generators in the class of a, of b, of a b, of zero: %d, %d, %d, %d; '
                   'generators given by the kept file and not by the relators: %d' % (
                       run, len(gc), res['relators'], res['of'], marks[run]['s'], 'yes' if res['tt'] else 'NO', marks[run]['e'], 'yes' if res['l'] else 'NO',
                       'yes' if res['a'] and res['b'] else 'NO', 'yes' if good else 'NO',
                       count[(1, 0)], count[(0, 1)], count[(1, 1)], count[(0, 0)], len(marks[run]['seeds'])))
        print('%-11s classes of SnapPy\'s generators, in its order: %s' % (run, ', '.join(W.CLASS_NAME[gc[g]] for g in sorted(gc))))
    out.append('')
    out.append('the test is exact on every run: %s' % ('yes' if ok else 'NO'))
    (C.H / 'name_classes_out.txt').write_text('\n'.join(out) + '\n')
    print('\n'.join(out))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
