"""B2085: the rule for the law and the measure on polynomials, with its control; what stands on three ticks; the two sorts for every N; every set of pieces for five letters; the table, the plate and the seals."""
import hashlib, itertools, pathlib, re, subprocess, sys
from math import comb
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import which_can_stand as w
PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
def run(f, *a): return subprocess.run([sys.executable, '-B', str(HERE/f), *a], capture_output=True, text=True, timeout=600)
def test_the_programs():
    for f in ('one_algebra', 'which_can_stand', 'letters'): r = run(f + '.py'); assert r.returncode == 0 and r.stdout == (HERE/(f + '_out.txt')).read_text(encoding='utf-8'), f
    assert run('one_algebra.py', '--control').returncode == 1               # a letter sent only to what is closed can spoil nothing
def test_what_stands_on_three_ticks():
    """constants that all eight sign changes of the three directions keep (T turns all three over): with a direction three of degree one, without one the constant alone"""
    signs = list(itertools.product((1, -1), repeat=3)); keep = lambda idx: all(eval('*'.join(['1'] + ['(%d)' % s[i] for i in idx])) == 1 for s in signs)
    forms = [c for k in range(4) for c in itertools.combinations(range(3), k)]; places = [(c, i) for c in forms for i in range(3) if keep(c + (i,))]; letters = [c for c in forms if keep(c)]
    assert places == [((0,), 0), ((1,), 1), ((2,), 2)] and letters == [()]
def test_three_differences_with_a_multiplier_each():
    """on forms with letters, as matrices: the symbols of d1, d2, d3 (multiply by dx_i, times i k_i) and three even elements h: the sum of (1 + h_i) d_i squares to nothing, and with an odd h it does not"""
    import numpy as np, taken_into_itself as u; s = u.Letters(6); m = s.m; rng = np.random.default_rng(3)                       # letters 0, 1, 2 stand for dx1, dx2, dx3, the other three are letters
    mult = lambda a: np.array([[(s_[1] if s_ and s_[0] == c else 0) for b in range(m) for s_ in [((a | b), u.sgn(a, b)) if not a & b else None]] for c in range(m)])
    even = [a for a in range(m) if not a & 7 and u.bits(a) == 2]; D = [mult(1 << i) for i in range(3)]; one = np.eye(m, dtype=int); k = [2, 3, 5]
    H = [one + sum(int(rng.integers(1, 9))*mult(a) for a in even) for _ in range(3)]; L = sum(k[i]*H[i] @ D[i] for i in range(3)); assert not (L @ L).any() and L.any() and not (sum(k[i]*D[i] for i in range(3)) @ sum(k[i]*D[i] for i in range(3))).any()
    B = [one + mult(8), one + 2*mult(16), one + 3*mult(32)]; M = sum(k[i]*B[i] @ D[i] for i in range(3)); assert (M @ M).any()
def test_theorem_3():
    """state by state for N to 8; by closed formulas for every N to 300; and the reason, that the bare number of states is not nothing"""
    for n in range(3, 9): assert w.stand(n, 'letters', 14) == w.stand(n, 'letters, measure kept', 14) == w.stand(n, 'all', 14) == [] and w.stand(n, 'places', 14) == [D for D in range(4, 15, 4) if n % 2 == 0 or D <= 2*n - 6]
    for n in range(4, 300): assert w.cube(n)[:2] == (-2**(n - 1),)*2 and n*2**(n - 1) - (2**(n - 1) - (n % 2)) > 0
    assert w.cube(3)[:2] == (-7, -8)
def test_the_other_half_and_the_trace():
    """the letters' even changes: from four letters on their cube is the same, measure kept or not, and nothing for three with the measure kept; and the trace part for five letters is a generation of the one or the other kind, with no cube (sm2, M40)"""
    for n in range(4, 200): O, E = sum(w.A(n, k) for k in range(1, n + 1, 2)), sum(w.A(n, k) for k in range(0, n, 2)); assert -2**(n - 1) + n*O == -2**(n - 1) + n*O - E == -2**(n - 1)
    assert -4 + 3*(w.A(3, 1) + w.A(3, 3)) - (w.A(3, 0) + w.A(3, 2)) == 0
    import letters as l
    parts = {p: sorted((l.dim(x), l.cubic(x)) for x in l.pieces([l.wt(c) for c in l.half(1 - p) if len(c) < 5])) for p in (0, 1)}; assert parts == {0: [(5, 1), (10, -1)], 1: [(1, 0), (5, -1), (10, 1)]} and all(sum(a for _, a in v) == 0 for v in parts.values())
def test_the_pieces_for_five_letters():
    """the pieces found from the weights (letters.py) are those of the closed formula; two greatest sets, and beside all of the places' changes nothing of the letters'"""
    import letters as l
    P = l.pieces([l.wt(c, a) for c in l.half(0) for a in range(5)]); T = l.pieces([l.wt(c) for c in l.half(1) if len(c) < 5]); [P.remove(t) for t in T]; assert sorted((l.dim(q), l.cubic(q)) for q in P) == [(5, -1), (15, -9), (45, -6)] and w.cube(5)[2] == [-1, -6, -9]
    G = w.greatest(); assert len(G) == 2 and ((3, 3, 3), (0, 0, 0)) in G and ((3, 2, 3), (1, 0, 0)) in G and [m for p, m in w.sets() if p == (3, 3, 3)] == [(0, 0, 0)]
def test_theorem_4():
    """what the ordinary changes alone take into itself, for five letters: a change of a letter brings all above it and the places' with it, a 10 the 5-bar on its own direction; so only whole generations have no anomaly"""
    import taken_into_itself as u; o = u.ordinary(); L, X = 'letter', 'place'
    assert o == {(L, 0, 's'): {(L, 0): 5, (L, 2): 45, (L, 4): 15, (X, 0): 3, (X, 2): 30, (X, 4): 15}, (L, 2, 's'): {(L, 2): 45, (L, 4): 15, (X, 2): 30, (X, 4): 15}, (L, 4, 's'): {(L, 4): 15, (X, 4): 15}, (X, 0, ''): {(X, 0): 1}, (X, 2, ''): {(X, 2): 10, (X, 4): 5}, (X, 4, ''): {(X, 4): 5}}
    sets = [(l, u2, u4) for l in (0, -9, -15, -16) for u2 in range(4) for u4 in range(u2, 4)]; assert [x for x in sets if x[0] - (x[1] - x[2]) == 0] == [(0, k, k) for k in range(4)]
    kept = (HERE/'taken_into_itself_out.txt').read_text(encoding='utf-8'); r = run('taken_into_itself.py', '3', '4'); assert r.returncode == 0 and r.stdout.splitlines()[:-1] == kept.splitlines()[:8] and kept.splitlines()[-1] == r.stdout.splitlines()[-1] == 'all as stated'
def test_closed_sets_for_every_number_of_letters():
    """the enumeration by formula: its pieces are those of the ranks for three and four letters, measure or not; for five the one set more without the measure is three generations; the cubes add up to those of theorem 3"""
    import closed_sets as c, taken_into_itself as u; r = run('closed_sets.py'); assert r.returncode == 0 and r.stdout == (HERE/'closed_sets_out.txt').read_text(encoding='utf-8')
    for n in (3, 4):
        for m in (True, False):
            for (kind, k, part), got in u.ordinary(n, m).items():
                if kind == 'letter': assert all(got.get(('letter', j), 0) == (0 if n == 3 and m else n*u.comb(n, j) - (u.comb(n, j - 1) if m else 0)) for j in range(k + 2, n + (0 if m else 1), 2)) and all(got.get(('place', j), 0) == 3*u.comb(n, j) for j in range(k, n if m else n + 1, 2))
                else: assert set(got) == ({('place', j) for j in range(k, n if m and k < n else n + 1, 2)} if k else {('place', 0)}) and all(d == u.comb(n, j) for (_, j), d in got.items())
    assert c.sets(5, True) == [((), (None,)*3), ((), (None, None, 2)), ((), (None, 2, 2)), ((), (2, 2, 2))] and [x for x in c.sets(5, False) if not c.whole(x)] == [((4, 't'), (4, 2, 2))]
    for n in range(4, 60): assert sum(c.S(n, k) for k in range(0, n, 2)) == -2**(n - 1) == sum(c.S(n, k) for k in range(0, n, 2)) + sum(c.T(n, k) for k in range(2, n + 1, 2))
def test_the_table():
    """a place goes to C(5, k) products of k letters, a letter to 5 C(5, k) less the part with a divergence, C(5, k - 1)"""
    rows = [[re.sub(r'[*]|-bar', '', c).strip() for c in l.split('|')[2:8]] for l in PAGE.splitlines() if l.startswith('| **a place of the history,**') or l.startswith('| **a letter,**')]; assert rows[0] == [str(comb(5, k)) for k in range(6)] and rows[1] == [str(5*comb(5, k) - (comb(5, k - 1) if k else 0)) for k in range(5)] + ['nothing'] and 5*comb(5, 5) - comb(5, 4) == 0
def test_the_seals_and_the_plate():
    for f, h in (('EVERYTHING_THAT_CAN_CHANGE.md', 'ec3ce8dd57a1fec75893157f597597d7cddbb388aba76e71fbadc107ea122aa6'), ('THE_ONE_ALGEBRA_ITS_LAW_AND_ITS_MEASURE.md', 'f3306cfb01917a07c3caea4517d960ccd105f50579007af7ca079b2ff0e6c355')): assert hashlib.sha256((HERE/'sealed'/f).read_bytes()).hexdigest() == h and h in PAGE
    import plate_everything as pe; assert '\n'.join(pe.svg()) + '\n' == (HERE.parent/'figures'/'everything-that-can-change.svg').read_text(encoding='utf-8')
