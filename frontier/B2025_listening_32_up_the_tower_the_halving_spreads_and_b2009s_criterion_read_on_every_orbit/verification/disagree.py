"""Listening 32: the orbits where the cheap law (image of order 3, C fixing points) predicts (a) and the record says no
halving, at mod 27 and 81, with their size, leaf, seed and whether the character fits the orbit's group.
    python3 -B disagree.py"""
import collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent
cl = {'__file__': str(HERE / 'cheap_law.py')}; exec(compile(open(HERE / 'cheap_law.py').read().split('for N in (27, 81, 243):')[0], 'cheap', 'exec'), cl)
rf = {}; exec(compile(open(HERE / 'rho_factors.py').read().split('cases = [')[0], 'rho', 'exec'), rf)
for N in (27, 81):
    marks, limit = cl['halving'](N)
    for size, k, v in cl['ns']['all_orbits'](N):
        phi, image, cfix, sfix, pred = cl['law'](N, v)
        if pred == 'a' and not any(m in phi for m in marks) and size <= limit:
            n, kk, gh, verdict = rf['test'](N, v)
            print('mod %d: %d points, leaf %d, through %s, C fixes %d, sigma fixes %d, |G|, |H| = %s: %s'
                  % (N, size, k, v, cfix, sfix, gh, verdict), flush=True)
