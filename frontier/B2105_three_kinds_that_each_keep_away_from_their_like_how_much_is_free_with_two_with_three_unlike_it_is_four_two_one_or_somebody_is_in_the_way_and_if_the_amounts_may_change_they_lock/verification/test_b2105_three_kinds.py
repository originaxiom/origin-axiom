"""B2105: the programs; three kinds that all stand evenly; steady beats and the partner of the slowest; the amounts lock, and with no pull they are alike."""
import pathlib, subprocess, sys
from fractions import Fraction as F
import pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import three_kinds as k, they_lock as t, one_after_the_other as o
@pytest.mark.parametrize('name', ['three_kinds', 'they_lock', 'one_after_the_other'])
def test_the_programs(name):
    p = subprocess.run([sys.executable, '-B', str(HERE/(name + '.py'))], capture_output=True, text=True, timeout=600); assert p.returncode == 0 and p.stdout == (HERE/(name + '_out.txt')).read_text(encoding='utf-8')
def test_three_that_are_all_unlike():
    A = k.amounts(3, 13); assert {a for a in A if len(set(a)) == 3} == {(4, 2, 1)} and k.same_names(A[(4, 2, 1)]) == ['aabacab'] and 'a b a c a b a' in PAGE
    assert (3, 2, 1) not in A and (2, 1, 1) in A and (1, 1, 1) in A and {a for a in k.amounts(2, 9)} >= {(5, 4), (5, 2), (7, 2)}
def test_beats():
    assert k.beats(3, 30) == [(2, 4, 4), (3, 3, 3)] and all(b[-1] == b[-2] for n in (2, 3, 4) for b in k.beats(n, 24))
def test_they_lock():
    T = t.table(t.RULES['e^-d'], 9); assert min(T, key=T.get) == (F(1, 3),)*3; R = t.patches(T, .97, 120); assert max(R, key=R.get) == (F(1, 2), F(1, 4), F(1, 4)) and R[(F(1, 2), F(1, 4), F(1, 4))] > .3 > .15 > R.get((F(4, 7), F(2, 7), F(1, 7)), 0) > .02
    f = lambda p: T[tuple(sorted(p, reverse=True))]; P = [q for q in T]; pulls = (0.30, 0.02, -0.02); best = min(((f(q) - sum(a*float(b) for a, b in zip(pulls, r)), r) for q in P for r in __import__('itertools').permutations(q)))[1]; assert best == (F(1, 2), F(1, 4), F(1, 4))       # unequal pulls, equal amounts
def test_the_plate():
    import plate_patches as q
    s = q.shares(q.patches()); assert [round(100*s[k]) for k in ('2:1:1', '3:2:1', '1:1:1', '4:2:1')] == [33, 15, 5, 5]                       # by straight cuts, the same as they_lock.py's grid of points
    import re; old, new = (HERE.parent/'figures'/'where-sizes-lock.svg').read_text(encoding='utf-8').strip(), q.svg().strip(); N = r'\d+(?:\.\d+)?'      # the committed plate is the program's own, to a tenth of a dot
    assert re.sub(N, '', old) == re.sub(N, '', new) and all(abs(float(a) - float(b)) < .11 for a, b in zip(re.findall(N, old), re.findall(N, new)))
