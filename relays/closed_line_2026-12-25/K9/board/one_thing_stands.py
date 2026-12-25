"""K9.4: is there one sentence for the five, the four and 'nothing runs along the history'? For every N count what stands in MORE THAN TWO further dimensions, the
number of dimensions and the field along the history counted together, for closed histories with no axis and with axes of order 2 and 3. Uses this
folder's first computation (../first/decisive.py). No data."""
import importlib.util, itertools, pathlib, sys
s = importlib.util.spec_from_file_location("k9_first", pathlib.Path(__file__).resolve().parents[1] / "first" / "decisive.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
def fields(N, order):                                     # exponents up to permutation, sum 0 modulo the order
    for c in itertools.combinations_with_replacement(range(order), N):
        if sum(c) % order == 0: yield c
unique = {}
for n, top in ((1, 11), (2, 8), (3, 7)):
    order = 2 * n; S = m.setup(order); print('axis of order %d:' % n if n > 1 else 'no axis:')
    for N in range(1, top + 1):
        got = [(D, c) for D in range(4, max(2 * N + 3, 6), 2) for c in fields(N, order) if m.stands(c, order, D, S)]
        unique.setdefault(n, []); unique[n] += [N] if len(got) == 1 else []
        print('   N = %2d: %3d%s' % (N, len(got), '' if len(got) != 1 else '  in D = %d, %s' % (got[0][0], 'no field' if not any(got[0][1]) else got[0][1])), flush=True)
print('exactly one thing stands: %s' % ', '.join('N = %s (%s)' % (v, 'no axis' if n == 1 else 'axis %d' % n) for n, v in unique.items()))
sys.exit(0 if all(v == [5] for v in unique.values()) else 1)
