"""B2094: the program; order three by hand with cube roots of one; every way of order three; no other order leaves 3 + 2; the plate; the seals."""
import hashlib, itertools, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import every_order as e
def test_the_program():
    r = subprocess.run([sys.executable, '-B', str(HERE/'every_order.py')], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/'every_order_out.txt').read_text(encoding='utf-8')
def test_order_three_by_hand():
    """Brown's sum over the odd powers of T, with complex numbers: each product of letters once, with the sign (-1)^k, whatever the threefold parts are"""
    w = complex(-.5, 3**.5/2)
    for parts in itertools.product(range(3), repeat=5):
        for s in e.SETS:
            v = (-1)**len(s)*w**sum(parts[i] for i in s); total = sum(v**k*sum((-w**j)**k for j in (0, 1, 2)) for k in (1, 3, 5))/3; assert abs(total + (-1)**len(s)) < 1e-9
def test_every_way_of_order_three():
    """seven: the cube roots that multiply to one; two of them 3 + 2, mirror images, and only there do some letters carry a part and the others none"""
    w = e.ways(3); assert len(w) == 7 == sum((sum(p) % 3 == 0) for p in itertools.combinations_with_replacement(range(3), 5)); one_sense = [a for a, *_ in w if 3 in a and len({x for x in a if x != 3}) == 1]; assert sorted(one_sense) == [(1, 1, 1, 3, 3), (3, 3, 5, 5, 5)] and all(o == (1,) and ev == 0 for _, _, o, ev in w)
def test_the_letters_changes():
    """45 of 129 stand on the axis of order three, none with the colour of a quark: 12 of the 24, 10 of the 40-bar, 2 of the 5-bar, 18 of the 45, 3 of the 15-bar; and the run done six times leaves no count alone, for the shortest runs"""
    c, tot = e.letters_changes((1, 1, 1, 3, 3), 3); by = {k: sum(v for (j, r), v in c.items() if j == k) for k in range(5)}; assert tot == 129 and by == {0: 2, 1: 12, 2: 18, 3: 10, 4: 3} and not any(r for (k, r) in c)
    m = lambda s: [M := [[1, 0], [0, 1]]] and [M := [[sum(M[i][k]*({'L': [[1, 1], [0, 1]], 'P': [[0, 1], [1, 0]]}[x])[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)] for x in s][-1]
    for s in ('LP', 'LLP', 'LLLP', 'LPLPLP', 'LLPLPLP'): H = m(s*6); assert (H[0][0] - 1)*(H[1][1] - 1) - H[0][1]*H[1][0] != 0
def test_no_other_order():
    r = {n: e.ways(n) for n in range(1, 13)}; assert [n for n, w in r.items() if any(b == (3, 2) for _, b, _, _ in w)] == [3] and [len(r[n]) for n in r] == [1, 1, 7] + [2]*9 and r[1][0][2] == (3,) and all(o == (1,) for n in range(2, 13) for _, _, o, _ in r[n])
def test_every_order():
    """agy-exp's theorem: the lemma by its rank, and by hand (pairs in triples of five letters: rank ten, so the form has no mixed part); the rule gives the ways that the full search gives, and two for every order above three"""
    assert e.lemma() == 14; pairs = list(itertools.combinations(range(5), 2)); import numpy as np; assert np.linalg.matrix_rank(np.array([[set(p) <= set(t) for p in pairs] for t in itertools.combinations(range(5), 3)], float)) == 10
    for n in range(3, 13): assert sorted(tuple(sorted((2*a + n) % (2*n) for a in r)) for r in e.rule(n)) == sorted(a for a, *_ in e.ways(n))
    assert all(sorted(e.rule(n)) == [(0, 0, 0, 0, 0), (0, 0, 0, 1, n - 1)] for n in range(4, 61))
def test_plate_and_seals():
    import plate_every_order as p; assert '\n'.join(p.svg()) + '\n' == (HERE.parent/'figures'/'two-times-and-six.svg').read_text(encoding='utf-8'); files = sorted((HERE/'sealed').glob('*.md')); assert len(files) == 2 and all(hashlib.sha256(f.read_bytes()).hexdigest() in PAGE for f in files)
def test_the_numbers_of_the_list():
    """343 with one family and 485 with three put in, by B2095's program on this page's list; twelve of the 45 are the force's own kind"""
    import numbers_of_the_list as n; assert n.numbers(False) == [343, 485, 82, 214] and all(x in PAGE for x in ('343', '485')); rows = n.the_list(True) + n.the_list(False); assert not n.the_list(False) and {r[0]: sum(r[2].values()) for r in rows} == {'letters, one to 1, on the constant': 12, 'letters, one to 3, on the constant': 10, 'letters, one to 0, on the volume': 2, 'letters, one to 2, on the volume': 18, 'letters, one to 4, on the volume': 3}
    r = subprocess.run([sys.executable, '-B', str(HERE/'numbers_of_the_list.py')], capture_output=True, text=True, timeout=120); assert r.returncode == 0 and r.stdout == (HERE/'numbers_of_the_list_out.txt').read_text(encoding='utf-8')
