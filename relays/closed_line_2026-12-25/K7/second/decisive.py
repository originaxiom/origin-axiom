"""K7, second computation: the lines the result rests on, computed again. Each is printed on a line that starts 'DECISIVE:'.

What is computed again here, from the group < a, b | psi(psi(a)) = a, psi(psi(b)) = b > of each run:
 - the list of unturned runs (quaternion test) and the two first homologies named in the task;
 - for each of the nine hyperbolic closings: the two relators solved as matrices at 50 digits (the character kept in
   holonomy.tsv is the starting point only); the Dirichlet polyhedron about the fixed point of T and Poincare's theorem on
   it; its volume; its first homology; the complete search; the three least lengths with their classes and twists;
 - the symmetries as exact identities between automorphisms of the free group, and what they do to the three classes;
 - PLAN_K7.md's expectations.
SnapPy is used here for ONE number per run, the volume of N, against which the polyhedron's volume is laid; its length
spectrum and its Dirichlet domain are not used. Everything else is numpy, scipy (convex hull), mpmath and the standard
library. Output: decisive_out.txt. Under 20 minutes."""
import pathlib, sys, warnings
warnings.filterwarnings('ignore')
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import k7lib as K
import find_holonomy as FH
import three_lengths as TL
import symmetries as SY

HYPERBOLIC = ['LLFLLFLLF', 'FFLFLFFLL', 'LFFLFFFFF', 'FFFFFFFFF',
              'FFFLFLLLFLL', 'FFFLLFLLLFL', 'FFFFLLLFLLL', 'FFLLFLFLFLL', 'FFFFLFLFLFL']
NAMES = ('a', 'b', 'ab')
CL = {'a': (1, 0), 'b': (0, 1), 'ab': (1, 1)}
# what PLAN_K7.md's exploration gave, as multisets (it did not name the classes); nine ticks was given to four places
PLAN_SEEN = {'LLFLLFLLF': (0.533736, 0.533736, 0.533736), 'LFFLFFFFF': (0.550048, 0.550048, 1.386878),
             'FFLFLFFLL': (0.264114, 0.621884, 0.621884), 'FFFFFFFFF': (1.0969, 1.0969, 1.0969),
             'FFFLFLLLFLL': (0.344619, 0.503094, 1.400180), 'FFFFLLLFLLL': (0.259123, 0.259123, 0.748978),
             'FFLLFLFLFLL': (0.383811, 0.383811, 1.620543), 'FFFFLFLFLFL': (0.7313, 0.7313, 0.948819)}

def compute(run):
    """Everything about one run, again. Returns a dict (see three_lengths.analyse) with the SnapPy volume added."""
    hol = TL.load_holonomy()
    o = TL.analyse(run, hol[run])
    o['snappy_volume'] = FH.snappy_volume(run)
    return o

def triple(o):
    """{'a': (length at 50 digits, twist), ...} from the words found."""
    return {n: (o['classes'][CL[n]]['length50'], o['classes'][CL[n]]['twist50']) for n in NAMES}

def run_ok(o):
    """Do all the checks of one run hold?"""
    p = o['poincare']
    h, free = o['h1']
    return bool(o['relators'] and o['rigid'] > 0.01 and o['fixed_point'] and o['symmetric']
                and p['worst_angle'] < 1e-9 and p['worst_prod'] < 1e-9 and p['vertices'] - p['edges'] + p['faces'] == 2
                and o['generators_in'] and o['gen_class_ok'] and o['classes_hom']
                and o['volume_agree'] < 1e-8 and abs(o['volume'] - o['snappy_volume']) < 1e-6
                and free == 0 and tuple(h) == tuple(o['h1_expected']) and o['least_any'] > 1e-6
                and all(o['classes'][c]['word_parity'] and o['classes'][c]['agree'] < 1e-9 and
                        o['classes'][c]['length'] <= o['ell_star'] for c in CL.values()))

def symmetry_says(run):
    """What the run's shape gives: ('ring',) for a power of a third-turn run; ('pair', c1, c2, kept) for a run that is its
    own reverse and not such a power; ('none',) otherwise. Exact (words)."""
    base, k = K.root(run)
    if k > 1:
        pm = SY.perm_mod2(K.psi_words(base))
        if len(set(pm.values())) == 3 and pm['a'] != 'a' and pm['b'] != 'b':
            return ('ring',)
    r = SY.reversal(run)
    if r is not None:
        theta, kk, checks, j, n = r
        if not all(ok for _, ok in checks):
            return ('broken',)
        pm = SY.perm_mod2(theta)
        moved = [c for c in NAMES if pm[c] != c]
        kept = [c for c in NAMES if pm[c] == c]
        if len(moved) == 2:
            return ('pair', moved[0], moved[1], kept[0])
        return ('all kept',)
    return ('none',)

def symmetry_agrees(run, t):
    """Are the equalities among the three lengths exactly those the symmetry gives? Equal: to 1e-9; different: by 1e-6."""
    says = symmetry_says(run)
    L = {n: float(t[n][0]) for n in NAMES}
    def eq(p, q): return abs(L[p] - L[q]) < 1e-9
    def ne(p, q): return abs(L[p] - L[q]) > 1e-6
    if says[0] == 'ring':
        return eq('a', 'b') and eq('b', 'ab')
    if says[0] == 'pair':
        return eq(says[1], says[2]) and ne(says[1], says[3])
    if says[0] == 'none':
        return ne('a', 'b') and ne('a', 'ab') and ne('b', 'ab')
    return False

def main():
    import multiprocessing
    out = []
    def say(text):
        out.append('DECISIVE: ' + text)
        print(out[-1], flush=True)

    # 1. the runs
    unturned = [r for n in range(1, 13) for r in K.classes(n) if K.unturned(r)]
    say('runs that leave the cube unturned, up to 12 adds: %d classes, by adds %s; the lifts do what the definition asks: %s' % (
        len(unturned), ' '.join('%d:%d' % (n, sum(1 for r in unturned if len(r) == n)) for n in sorted({len(r) for r in unturned})),
        K.lifts_are_right()))
    neither = [r for r in unturned if len(r) <= 11 and K.root(r)[1] == 1 and K.reverse_class(r) not in K.rotations(r)]
    say('of those of up to 11 adds, neither a power nor their own reverse: %s' % ', '.join(neither))
    say('H_1(N) from the presentation: F F F Z/%d + Z/%d; L L F L L F L L F Z/%d + Z/%d (K2: Z/4 + Z/4 and Z/36 + Z/36)' % (
        K.homology_of_closing('FFF') + K.homology_of_closing('LLFLLFLLF')))

    # 2. the nine closings
    with multiprocessing.Pool(2) as pool:
        results = dict(zip(HYPERBOLIC, pool.map(compute, HYPERBOLIC, chunksize=1)))
    triples, all_ok = {}, True
    for run in HYPERBOLIC:
        o = results[run]
        if 'error' in o:
            say('%s: NO POLYHEDRON (%s)' % (run, o['error']))
            all_ok = False
            continue
        ok = run_ok(o)
        all_ok = all_ok and ok
        t = triple(o)
        triples[run] = t
        say('%s: relators solved, T fixes the base point, Poincare passes, a and b in the face pairings, classes a homomorphism, '
            'homology Z/%d + Z/%d, no finite order, words read back: %s; volume %s against SnapPy %s' % (
                run, o['h1_expected'][0], o['h1_expected'][1], ok, TL.f6(o['volume']), TL.f6(o['snappy_volume'])))
        say('%s: search complete to length %s (every element moving the base point by at most %s; circumradius %s). a: %s twist +-%s; b: %s twist +-%s; ab: %s twist +-%s' % (
            run, TL.f6(o['ell_star']), TL.f6(o['D']), TL.f6(o['R']),
            TL.f6(t['a'][0]), TL.f6(t['a'][1]), TL.f6(t['b'][0]), TL.f6(t['b'][1]), TL.f6(t['ab'][0]), TL.f6(t['ab'][1])))
    say('all nine closings pass every check: %s' % all_ok)

    # 3. the symmetries
    say('the identities on the letters (d L d = L^-1, d P d = P h, h L = L h, P h P h = 1, ...): all hold: %s' % all(
        ok for _, ok in SY.letter_identities()))
    sym_ok = True
    for run in HYPERBOLIC:
        if run not in triples:
            sym_ok = False
            continue
        says = symmetry_says(run)
        agrees = symmetry_agrees(run, triples[run])
        sym_ok = sym_ok and agrees
        what = {'ring': 'a power of a third-turn run: the three classes turned in a ring',
                'pair': 'its own reverse: theta exchanges %s and %s and keeps %s' % (says[1:] if says[0] == 'pair' else ('', '', '')),
                'none': 'neither a power nor its own reverse', 'all kept': 'its own reverse, theta keeps all three',
                'broken': 'an exact check failed'}[says[0]]
        say('%s: %s; the equalities among the three lengths are exactly these: %s' % (run, what, agrees))
    say('on every run the lengths that are equal are those a symmetry exchanges, and no others: %s' % sym_ok)

    # 4. the two mirror runs
    r1, r2 = 'FFFLFLLLFLL', 'FFFLLFLLLFL'
    mirror_ok = False
    if r1 in triples and r2 in triples:
        theta, kk, checks, j, n = SY.reversal(r1, r2)
        pm = SY.perm_mod2(theta)
        mirror_ok = all(ok for _, ok in checks) and all(
            abs(float(triples[r1][c][0]) - float(triples[r2][pm[c]][0])) < 1e-9 for c in NAMES)
        say('%s and %s: theta is an isomorphism of the two groups (exact checks hold: %s); it sends a, b, ab to %s, %s, %s; the '
            'lengths agree class by class to 1e-9: %s' % (r1, r2, all(ok for _, ok in checks), pm['a'], pm['b'], pm['ab'], mirror_ok))

    # 5. PLAN_K7.md's expectations
    if len(triples) == len(HYPERBOLIC):
        L = {run: sorted(float(triples[run][n][0]) for n in NAMES) for run in HYPERBOLIC}
        off = {run: max(abs(x - y) for x, y in zip(L[run], sorted(v))) for run, v in PLAN_SEEN.items()}
        say('against the triples PLAN_K7.md had seen before (as multisets; nine ticks and F F F F L F L F L F L were given there '
            'to four places): largest difference per run: %s' % '; '.join('%s %.6f' % (run, off[run] + 0.0) for run in PLAN_SEEN))
        e2 = all(symmetry_says(r)[0] != 'ring' or symmetry_agrees(r, triples[r]) for r in HYPERBOLIC)
        e3 = all(symmetry_says(r)[0] != 'pair' or symmetry_agrees(r, triples[r]) for r in HYPERBOLIC)
        e4 = symmetry_agrees(r1, triples[r1]) and symmetry_agrees(r2, triples[r2]) and mirror_ok
        say('expectation 2 (all equal on a third power of a third-turn run): %s; 3 (two equal, one different, on a run that is '
            'its own reverse and not such a power): %s; 4 (all different on the two that are neither, one triple): %s' % (e2, e3, e4))
        odd = {}
        for r in HYPERBOLIC:
            s = symmetry_says(r)
            if s[0] == 'pair':
                kept, pair = float(triples[r][s[3]][0]), float(triples[r][s[1]][0])
                odd[r] = (s[3], 'longer' if kept > pair else 'shorter')
        say('expectation 5, recorded: the odd class on each reversible run: %s' % '; '.join(
            '%s %s (%s)' % (r, v[0], v[1]) for r, v in odd.items()))
        fail1 = any(abs(a - b) < 1e-6 for r in (r1, r2) for a, b in ((L[r][0], L[r][1]), (L[r][1], L[r][2])))
        fail2 = any(symmetry_says(r)[0] == 'pair' and L[r][1] - L[r][0] > 1e-6 and L[r][2] - L[r][1] > 1e-6 for r in HYPERBOLIC)
        say('fails-if: two lengths agree to 1e-6 on a run that is neither: %s; all three differ on a run that is its own reverse: %s' % (
            fail1, fail2))
    text = '\n'.join(out) + '\n'
    (HERE / 'decisive_out.txt').write_text(text)
    return 0 if (all_ok and sym_ok and mirror_ok) else 2

if __name__ == '__main__':
    sys.exit(main())
