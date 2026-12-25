"""The three lengths: the shortest closed geodesic in each non-zero class of H_1(N; Z/2), for every unturned run
of up to 11 adds whose closing is hyperbolic (package K7, first computation), tasks (c), (d), (f), (g).

Method.  SnapPy's length spectrum, which it builds from a Dirichlet domain and which holds every closed geodesic
up to its cutoff (a statement about the algorithm with its default 'full rigor'; the arithmetic is SnapPy's high
precision, about 63 digits, and is not interval arithmetic: so "numerically").  It is made twice for each run:

  on the bundle's own triangulation filled along T T.  There each geodesic comes with a word in the generators
  of SnapPy's group, and name_classes.py gives every generator its class exactly: so each geodesic is in the
  class of a, of b, of a b or of zero.  (On 7 of the 9 runs this triangulation has negatively oriented
  tetrahedra; SnapPy's Dirichlet domain is built there all the same at high precision.)

  on the kept triangulation with every tetrahedron positively oriented (hyperbolic.py encloses its structure).
  There the classes are the sign characters of that triangulation's own group, without names.  The two spectra,
  split by class, are compared: lengths and twists to 6 places, class by class, under a matching of the classes.

Least in its class: the list is complete up to the cutoff 3 and every class has a geodesic far below it.

The twist is the rotation part of the geodesic (the imaginary part of its complex length), between -pi and pi.
The turn T is a symmetry of N that reverses orientation and keeps each class (symmetries.py), so each length
comes with both signs of its twist; the absolute value is printed, with +/- before it.

Needs SnapPy.  Writes three_lengths_out.txt and three_lengths.tsv.  No data: no length and no ratio of lengths
is given any reading.
"""
import itertools
import sys

import snappy

import closings as C
import name_classes as NC
import symmetries as SY
import words as W
from list_runs import unturned_runs

CUTOFF = 3.0
DISPLACEMENT = (0.1, 0.07, -0.05)     # for second_domain.py
ORDER = ('a', 'b', 'a b')
NOT_HYPERBOLIC = {            # as Regina names them: not_hyperbolic.py
    'FFF': 'flat (a Seifert space over the projective plane, cone points 2, 2)',
    'FFFLLLL': 'H2 x R (a Seifert space over the projective plane, cone points 6, 6)',
    'FFFLLLLLLLL': 'H2 x R (a Seifert space over the projective plane, cone points 10, 10)',
    'FFLLLLFLLLL': 'no single geometry (two Seifert pieces over the disc, cone points 6, 6 each)',
}


def spectrum(X, displaced=False, cutoff=CUTOFF):
    """Every closed geodesic of X up to the cutoff: (length, twist, word), from a Dirichlet domain of SnapPy:
    its default one (centred where the injectivity radius is largest), or one centred at a displaced point."""
    G = X.fundamental_group(simplify_presentation=False)
    if displaced:
        D = X.dirichlet_domain(include_words=True, displacement=DISPLACEMENT, maximize_injectivity_radius=False)
        found = [(g['length'], g['word']) for g in D.length_spectrum_dicts(cutoff_length=cutoff, grouped=False)]
    else:
        found = [(g.length, g.word) for g in X.length_spectrum(cutoff, include_words=True, grouped=False)]
    out = []
    for z, word in found:
        length, twist = float(z.real()), float(z.imag())
        again = G.complex_length(word)
        if abs(float(again.real()) - length) > 1e-9 or abs(abs(float(again.imag())) - abs(twist)) > 1e-9:
            raise ArithmeticError('a word does not give its geodesic\'s length')
        out.append((length, twist, word))
    return G, out


def sign_characters(G):
    """A basis of the maps of the generators to Z/2 that kill every relator (elimination modulo 2)."""
    n = G.num_generators()
    rows = []
    for r in G.relators():
        v = [0] * n
        for x in NC.to_ints(r):
            v[abs(x) - 1] ^= 1
        rows.append(v)
    piv = []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                rows[i] = [x ^ y for x, y in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    basis = []
    for f in (c for c in range(n) if c not in piv):
        v = [0] * n
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = rows[i][f]
        basis.append(v)
    return basis


def split(pairs):
    """class -> sorted list of (length, absolute twist) rounded to 6 places."""
    out = {}
    for c, length, twist in pairs:
        out.setdefault(c, []).append((round(length, 6) + 0.0, round(abs(twist), 6) + 0.0))
    return {c: sorted(v) for c, v in out.items()}


def named_and_unnamed(run, kept, marks, plant=None, displaced=False, cutoff=CUTOFF):
    """The two spectra of one run: on the bundle's own triangulation with the names of the classes, and on the
    kept triangulation with its own sign characters.  plant (control.py only): 'names' exchanges the classes
    of a and of b on SnapPy's generators."""
    gc, res = NC.named(run, marks)
    if gc is None or not (res['all'] and res['onto']):
        raise ArithmeticError('the exact naming failed on ' + run)
    if plant == 'names':
        gc = {g: (c[1], c[0]) for g, c in gc.items()}
    NB = C.closing(run, high=True)
    GB, sb = spectrum(NB, displaced, cutoff)
    if list(GB.relators()) != NC.presentation(run)['closing']:
        raise ArithmeticError('the words of the spectrum are not in the generators that were named')
    named = [(W.CLASS_NAME[NC.class_of(w, gc)], length, twist) for (length, twist, w) in sb]
    QH = snappy.ManifoldHP(kept[run])
    GQ, sq = spectrum(QH, displaced, cutoff)
    chars = sign_characters(GQ)
    if len(chars) != 2:
        raise ArithmeticError('the kept triangulation has not two sign characters')
    val = lambda w: tuple(sum(ch[abs(x) - 1] for x in NC.to_ints(w)) % 2 for ch in chars)
    unnamed = [(val(w), length, twist) for (length, twist, w) in sq]
    return NB, QH, named, unnamed


def matchings(A, B):
    """The number of ways to match the three named classes with the three unnamed ones so that the lists agree."""
    nonzero = [(1, 0), (0, 1), (1, 1)]
    return sum(1 for perm in itertools.permutations(nonzero)
               if all(A.get(ORDER[i], []) == B.get(perm[i], []) for i in range(3)) and A.get('0', []) == B.get((0, 0), []))


def one_run(run, kept, marks, plant=None):
    """All that is computed for one hyperbolic closing."""
    NB, QH, named, unnamed = named_and_unnamed(run, kept, marks, plant)
    A, B = split(named), split(unnamed)
    d = {'run': run, 'volume': float(NB.volume()), 'volume_kept': float(QH.volume()), 'count': len(named), 'count_kept': len(unnamed),
         'matchings': matchings(A, B), 'lists': A, 'least': {}, 'twist': {}, 'both_signs': {}, 'number': {}}
    for c in ORDER + ('0',):
        mine = [(length, twist) for (cc, length, twist) in named if cc == c]
        if not mine:
            d['least'][c] = None
            continue
        m = min(x[0] for x in mine)
        at = [x for x in mine if abs(x[0] - m) < 1e-9]
        d['least'][c] = m
        d['twist'][c] = abs(at[0][1])
        d['both_signs'][c] = any(x[1] > 0 for x in at) and any(x[1] < 0 for x in at) and all(abs(abs(x[1]) - abs(at[0][1])) < 1e-9 for x in at)
        d['number'][c] = len(at)
    return d


def record_run(run, marks):
    """The named spectrum computed again from the start on the record's spelling of the run (another bundle,
    another presentation, another marking), and the test of the rule for rotations: the names must move as
    the product of the letters passed over says (symmetries.rotation_map)."""
    rs = W.record_spelling(run)
    gc, res = NC.named(rs, marks)
    if gc is None or not (res['all'] and res['onto']):
        raise ArithmeticError('the exact naming failed on ' + rs)
    GB, sb = spectrum(C.closing(rs, high=True))
    if list(GB.relators()) != NC.presentation(rs)['closing']:
        raise ArithmeticError('the words of the spectrum are not in the generators that were named')
    lists = split([(W.CLASS_NAME[NC.class_of(w, gc)], length, twist) for (length, twist, w) in sb])
    k = next(i for i in range(len(run)) if run[i:] + run[:i] == rs)
    return {'spelling': rs, 'lists': lists, 'map': SY.rotation_map(run, k), 'least': {c: (lists[c][0][0] if c in lists else None) for c in ORDER}}


def twist_text(x):
    """The twist with both signs, or a plain zero."""
    return C.r6(0.0) if round(abs(x), 6) == 0 else '+/- ' + C.r6(abs(x))


def equalities(d):
    """Which of the three least lengths are equal (to 1e-9): a list of groups of class names."""
    groups = []
    for c in ORDER:
        for g in groups:
            if abs(d['least'][c] - d['least'][g[0]]) < 1e-9:
                g.append(c)
                break
        else:
            groups.append([c])
    return groups


def equal_text(groups):
    if len(groups) == 1:
        return 'all three equal'
    if len(groups) == 3:
        return 'all three different'
    two = next(g for g in groups if len(g) == 2)
    one = next(g for g in groups if len(g) == 1)
    return '%s = %s, %s differs' % (two[0], two[1], one[0])


def compute(plant=None):
    kept = C.stored_triangulations()
    marks = NC.read_markings()
    data = {run: one_run(run, kept, marks, plant) for run in unturned_runs(11) if run in kept}
    for run in data:
        data[run]['record'] = record_run(run, marks)
    return data


def judge(data):
    """The statements about the nine triples, each with whether it holds: a list of (text, holds)."""
    out = []
    runs = unturned_runs(11)
    hyp = [r for r in runs if r in data]
    complete = all(all(data[r]['least'][c] is not None and data[r]['least'][c] < CUTOFF - 1.0 for c in ORDER) for r in hyp)
    out.append(('on each of the %d hyperbolic closings every one of the three classes has a closed geodesic shorter than %.1f, the cutoff being %.1f: %s' % (
        len(hyp), CUTOFF - 1.0, CUTOFF, 'yes' if complete else 'NO'), complete))
    agree = all(data[r]['matchings'] >= 1 and data[r]['count'] == data[r]['count_kept'] and abs(data[r]['volume'] - data[r]['volume_kept']) < 1e-9 for r in hyp)
    out.append(('the spectrum up to the cutoff on the bundle\'s own triangulation and on the kept positively oriented one, split by class, are the same to 6 places under a matching of the classes, on %d of %d: %s' % (
        sum(1 for r in hyp if data[r]['matchings'] >= 1), len(hyp), 'yes' if agree else 'NO'), agree))
    signs = all(data[r]['both_signs'][c] for r in hyp for c in ORDER)
    out.append(('each least length comes with both signs of one twist: %s' % ('yes' if signs else 'NO'), signs))
    # the symmetries, exactly known, against the lengths
    sym_ok = True
    for r in hyp:
        s = SY.analyse(r)
        for m in s['maps']:
            for c in ORDER:
                if data[r]['lists'].get(c) != data[r]['lists'].get(m[c]):
                    sym_ok = False
    out.append(('where an exact symmetry of the group sends one class to another, the two classes have the same list of lengths and twists up to the cutoff: %s' % (
        'yes' if sym_ok else 'NO'), sym_ok))
    rot = all(data[r]['lists'].get(c) == data[r]['record']['lists'].get(data[r]['record']['map'][c]) for r in hyp for c in ORDER + ('0',) if c != '0') \
        and all(data[r]['lists'].get('0') == data[r]['record']['lists'].get('0') for r in hyp)
    out.append(('computed again from the start on the record\'s spelling of each run (L before F), the lists are the same, with the names moved as the letters passed over say: %s' % (
        'yes' if rot else 'NO'), rot))
    powers = [r for r in hyp if W.root(r)[1] > 1]
    e2 = all(len(equalities(data[r])) == 1 for r in powers)
    out.append(('expectation 2, all three equal on the powers of a run that turns the cube by a third (%s): %s' % (', '.join(powers), 'holds' if e2 else 'FAILS'), e2))
    rev = [r for r in hyp if W.root(r)[1] == 1 and W.own_reverse(r)]
    e3 = all(sorted(len(g) for g in equalities(data[r])) == [1, 2] for r in rev)
    out.append(('expectation 3, two equal and one different on the runs that are their own reverse and not a power (%s): %s' % (', '.join(rev), 'holds' if e3 else 'FAILS'), e3))
    rule = True
    for r in rev:
        kept_c = SY.kept_class(SY.reverse_symmetries(r)[0][3])[0]
        odd = [g[0] for g in equalities(data[r]) if len(g) == 1]
        rule = rule and odd == [kept_c]
    out.append(('on those runs the class whose length differs is the class the reversing symmetry keeps: %s' % ('yes' if rule else 'NO'), rule))
    nei = [r for r in hyp if W.root(r)[1] == 1 and not W.own_reverse(r)]
    e4a = all(len(equalities(data[r])) == 3 for r in nei)
    gap = min(abs(data[r]['least'][x] - data[r]['least'][y]) for r in nei for x, y in (('a', 'b'), ('a', 'a b'), ('b', 'a b'))) if nei else 0.0
    share = len(nei) == 2
    if share:
        m = SY.reverse_symmetries(nei[0], nei[1])[0][3]
        share = all(abs(data[nei[0]]['least'][c] - data[nei[1]]['least'][m[c]]) < 1e-9 and data[nei[0]]['lists'].get(c) == data[nei[1]]['lists'].get(m[c]) for c in ORDER)
    out.append(('expectation 4, all three different on the two runs that are neither (%s), the least difference of two being %s; and the two share one triple, class by class under the exact map kappa: %s' % (
        ', '.join(nei), C.r6(gap), 'holds' if e4a and share else 'FAILS'), e4a and share))
    fail1 = any(abs(data[r]['least'][x] - data[r]['least'][y]) < 1e-6 for r in nei for x, y in (('a', 'b'), ('a', 'a b'), ('b', 'a b')))
    fail2 = any(len(equalities(data[r])) == 3 for r in hyp if W.own_reverse(r))
    out.append(('the plan\'s first two conditions of failure (two lengths within 1e-6 on a run that is neither; all three different on a run that is its own reverse): %s' % (
        'neither occurs' if not (fail1 or fail2) else 'ONE OCCURS'), not (fail1 or fail2)))
    return out


def table_rows(data):
    head = ['run', 'record_spelling', 'adds', 'power', 'own_reverse', 'closing', 'volume', 'length_a', 'twist_a', 'length_b', 'twist_b',
            'length_ab', 'twist_ab', 'equal', 'largest_ratio', 'record_spelling_length_a', 'record_spelling_length_b', 'record_spelling_length_ab']
    rows = [head]
    for run in unturned_runs(11):
        rt, e = W.root(run)
        base = [run, W.record_spelling(run), str(len(run)), '(%s)^%d' % (rt, e) if e > 1 else 'no', 'yes' if W.own_reverse(run) else 'no']
        if run in data:
            d = data[run]
            ls = [d['least'][c] for c in ORDER]
            cells = []
            for c in ORDER:
                cells += [C.r6(d['least'][c]), C.r6(d['twist'][c])]
            rows.append(base + ['hyperbolic', C.r6(d['volume'])] + cells + [equal_text(equalities(d)), C.r6(max(ls) / min(ls))]
                        + [C.r6(d['record']['least'][c]) for c in ORDER])
        else:
            rows.append(base + ['not hyperbolic: ' + NOT_HYPERBOLIC[run], '-'] + ['-'] * 11)
    return rows


def main():
    data = compute()
    out = ['SnapPy\'s length spectrum up to %.1f from a Dirichlet domain, at high precision; lengths and twists to 6 places.' % CUTOFF, '']
    for run in unturned_runs(11):
        if run not in data:
            out.append('%-11s not hyperbolic: %s; no lengths' % (run, NOT_HYPERBOLIC[run]))
            continue
        d = data[run]
        out.append('%-11s volume %s; closed geodesics up to the cutoff: %d on the bundle\'s own triangulation, %d on the kept one; matchings of the classes under which the two split spectra agree: %d' % (
            run, C.r6(d['volume']), d['count'], d['count_kept'], d['matchings']))
        for c in ORDER + ('0',):
            if d['least'][c] is None:
                out.append('     class of %-3s no closed geodesic up to the cutoff' % c)
                continue
            lst = d['lists'][c]
            nxt = sorted({x[0] for x in lst if x[0] > round(d['least'][c], 6) + 1e-6})
            out.append('     class of %-3s least length %s, twist %s, geodesics of that length: %d; in the class up to the cutoff: %d%s' % (
                c, C.r6(d['least'][c]), twist_text(d['twist'][c]), d['number'][c], len(lst), ('; the next length ' + C.r6(nxt[0])) if nxt else ''))
        ls = [d['least'][c] for c in ORDER]
        out.append('     %s; largest ratio of two of the three %s' % (equal_text(equalities(d)), C.r6(max(ls) / min(ls))))
        rec = d['record']
        out.append('     read as %s (the record\'s spelling), where the names are moved by %s: least lengths in the classes of a, b, a b: %s' % (
            rec['spelling'], W.show_map(rec['map']), ', '.join(C.r6(rec['least'][c]) for c in ORDER)))
    out.append('')
    ok = True
    for text, holds in judge(data):
        out.append(text)
        ok = ok and holds
    (C.H / 'three_lengths_out.txt').write_text('\n'.join(out) + '\n')
    (C.H / 'three_lengths.tsv').write_text('\n'.join('\t'.join(r) for r in table_rows(data)) + '\n')
    print('\n'.join(out))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
