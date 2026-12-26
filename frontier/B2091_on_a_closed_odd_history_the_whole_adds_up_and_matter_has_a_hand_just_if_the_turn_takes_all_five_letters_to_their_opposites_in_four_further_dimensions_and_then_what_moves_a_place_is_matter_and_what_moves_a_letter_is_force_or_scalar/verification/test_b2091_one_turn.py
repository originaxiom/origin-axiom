"""B2091: the programs; the table by products of sinh and cosh; one sign for all changes; two letters turned; the greatest group; the plate; the seals."""
import hashlib, itertools, pathlib, subprocess, sys
from fractions import Fraction as F
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import one_turn as o, greatest_group as gg
def test_the_programs():
    for n in ('one_turn', 'greatest_group'): r = subprocess.run([sys.executable, '-B', str(HERE/(n + '.py'))], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/(n + '_out.txt')).read_text(encoding='utf-8')
def test_the_table():
    t = o.table(5, changes=True); assert t == {0: [4], 1: [], 2: [4], 3: [], 4: [2, 4], 5: [4]} and [m for m in t if m % 2 and t[m]] == [5]; e = o.table(5); assert e == {0: [4], 1: [2], 2: [], 3: [], 4: [2], 5: [4]}
def test_by_products():
    """in four dimensions, by hand: the product of (1 - e^x) over m letters and (1 + e^x) over the others, charges adding up to nothing; its parts of degree one and three vanish just for m even or five"""
    x = [F(v) for v in (1, 2, 4, -3, -4)]
    def low(m):
        p = [F(1), F(0), F(0), F(0)]
        for i, v in enumerate(x):
            s = -1 if i < m else 1; q = [1 + s, s*v, s*v*v/2, s*v**3/6]; p = [sum(p[j]*q[k - j] for j in range(k + 1)) for k in range(4)]
        return p[1] == 0 and p[3] == 0
    assert [m for m in range(6) if low(m)] == [0, 2, 4, 5]
def test_one_sign():
    for d, N in itertools.product((1, 2, 3), (4, 5, 7)): assert set(o.at_the_point(d, N)) == {('a place', 'odd'), ('a letter', 'even')}
    r = o.stand(True); assert {w for w, *_ in r['odd']} == {'a place'} and not any(w == 'a place' for w, *_ in r['even']) and sum(n*[1, 5, 10, 10, 5, 1][k] for w, k, d, n in r['odd']) == 96 and any(w == 'a thing' for w, *_ in o.stand(False)['odd'])
def test_two_turned():
    """one generation of the Standard Model, each state once: colours, weak, six times the charge"""
    assert o.two_turned() == sorted([(3, 2, 1), (3, 1, -4), (3, 1, 2), (1, 2, -3), (1, 1, 6), (1, 1, 0)])
def test_the_greatest_group(): assert [gg.run(N) for N in (3, 4, 5)] == [(471, 76, 12, False), (2060, 1664, 0, True), (10280, 1664, 0, True)]
def test_plate_and_seals():
    import plate_the_turn as p; assert '\n'.join(p.svg()) + '\n' == (HERE.parent/'figures'/'what-the-turn-does.svg').read_text(encoding='utf-8'); t = o.table(5, changes=True); w = {'none': [], 'four': [4], 'two or four': [2, 4]}; assert all(w[c[1]] == t[c[0]] and c[2] == bool(c[0] % 2) for c in p.COL)
    for f in sorted((HERE/'sealed').glob('*.md')): assert hashlib.sha256(f.read_bytes()).hexdigest() in PAGE, f.name
    assert len(list((HERE/'sealed').glob('*.md'))) == 3
