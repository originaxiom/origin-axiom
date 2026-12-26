"""B2104: the four programs; theorem 1 against every arrangement and with a rule that is not convex as a control; theorem 2; growth takes turns to both sides; the surface."""
import itertools, pathlib, subprocess, sys
import pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import it_grows as g, keep_away as k, one_at_a_time as o, three_alike as t
@pytest.mark.parametrize('name', ['keep_away', 'three_alike'])
def test_the_programs(name):
    p = subprocess.run([sys.executable, '-B', str(HERE/(name + '.py'))], capture_output=True, text=True, timeout=600); assert p.returncode == 0 and p.stdout == (HERE/(name + '_out.txt')).read_text(encoding='utf-8')
def test_left_alone():
    for f in k.RULES.values(): assert all(k.best(n, q, f) == {k.ring(k.written(n, q))} for n in range(2, 11) for q in range(1, n))
    assert k.best(9, 3, lambda d: d) != {k.ring(k.written(9, 3))} or len(k.best(9, 3, lambda d: d)) > 1                    # a control: a rule that does not fade less and less leaves it open
    assert k.best(10, 4, lambda d: -1/d) == {'aaaaaabbbb'} != {k.ring(k.written(10, 4))}      # a control: like seeks like, and all stand together
def test_one_more():
    assert k.gaps(k.even(30, 10)) == [3]*10 and k.gaps(k.even(30, 11)).count(2) == 3 and '**3 3 3 2 3 3 3 2 3 3 2.**' in PAGE and ' '.join(map(str, k.gaps(k.even(30, 11)))) == '3 3 3 2 3 3 3 2 3 3 2'
    for s in range(2, 7):
        for p in range(1, s):
            if k.gcd(p, s) == 1: x, y = k.neighbour(p, s); w = k.even(s*9, p*9 + 1); assert k.ring(''.join(k.even(s, p) if c == 'a' else k.even(y, x) for c in k.even(9 - y + s, s))) == k.ring(w)
def test_growth_takes_turns():
    for side in (-1, 1):
        x, pairs = g.grow(g.RULES['1/d^2'], side, stop=8e-3); assert pairs == [[1, 2], [2, 3], [3, 5], [5, 8]] and (x < .5) == (side < 0) and abs(min(x, 1 - x) - .382) < 4e-3
    a, b = (o.grow(o.RULES['1/d'], s, steps=260, last=.12, grid=720, keep=80) for s in (-1, 1)); assert all(abs(p + q - 1) < 2e-3 for p, q in zip(a[2:], b[2:])) and abs(min(a[-1], 1 - a[-1]) - .382) < 8e-3
def test_the_surface():
    for f in t.RULES.values(): x, y = t.least(f); assert abs(x - .5) < 1e-4 and abs(y - 3**.5/2) < 1e-4
def test_the_plate():
    import plate_one_more as q
    assert q.near(k.even(30, 10)) == [] and [d for a, d in q.near(k.even(30, 11))] == [2, 2, 2] and q.svg().strip() == (HERE.parent/'figures'/'one-more-comes-apart.svg').read_text(encoding='utf-8').strip()
