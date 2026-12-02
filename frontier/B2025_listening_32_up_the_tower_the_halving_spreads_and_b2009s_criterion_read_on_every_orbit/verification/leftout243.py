"""Listening 32, the left-out orbits at mod 243 (main, 2026-12-02; data-free): M1 and M2 of EXPECTATIONS.md. For each
chosen orbit: the character's image on a stabilizer and C's fixed points (cheap_law.law), whether the character fits the
orbit's group (rho_factors.test), and B2017's double-precision category (census81.classify_num).
    python3 -B leftout243.py"""
import collections, pathlib, time
HERE = pathlib.Path(__file__).resolve().parent
cl = {'__file__': str(HERE / 'cheap_law.py')}
exec(compile(open(HERE / 'cheap_law.py').read().split('for N in (27, 81, 243):')[0], 'cheap', 'exec'), cl)
rf = {}; exec(compile(open(HERE / 'rho_factors.py').read().split('cases = [')[0], 'rho', 'exec'), rf)
N = 243; t0 = time.time()
orbs = cl['ns']['all_orbits'](N)
print('mod 243: %d orbits [%d s]' % (len(orbs), time.time() - t0), flush=True)
chosen = collections.defaultdict(list)
for size, k, v in orbs:
    if size == 5832 and k % 27 in (0, 18):
        chosen['5832 leaf %d' % (k % 27)].append((size, k, v))
    elif size == 2916 and k % 27 in (4, 22):
        chosen['2916 leaf %d' % (k % 27)].append((size, k, v))
markoff = set(rf['orbit'](N, (3, 3, 3)))
tally = collections.Counter()
for group in ('5832 leaf 0', '5832 leaf 18', '2916 leaf 4', '2916 leaf 22'):
    done = 0
    for size, k, v in chosen[group]:
        phi, image, cfix, sfix, _ = cl['law'](N, v)
        if group == '2916 leaf 4' and not (image == 6 and cfix == 3):
            continue
        if group.startswith('2916') and done >= 9:
            continue
        n, kk, gh, verdict = rf['test'](N, v)
        fits = gh[0] == gh[1]
        pred = "a'" if image == 1 else ('a' if image == 3 and cfix and fits else 'c')
        cat = cl['ns']['classify_num'](N, v)[0].split(' ')[0]
        tag = ' (the Markoff orbit of (3, 3, 3))' if v in markoff else ''
        print('%s: through %s%s, leaf %d, image %d, C fixes %d, |G|, |H| = %s -> predicted %s, found %s%s [%d s]'
              % (group, v, tag, k, image, cfix, gh, pred, cat, '' if cat == pred else '   <-- DISAGREES', time.time() - t0), flush=True)
        tally[(group, pred, cat)] += 1; done += 1
print('summary (group, predicted, found) -> count:', flush=True)
for key, c in sorted(tally.items()):
    print('    %s: %d' % (key, c), flush=True)
