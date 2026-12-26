"""B2102: the four programs; Justin's form of the rule; the two orders; Pirillo's theorem against a search that knows nothing of histories; the three middles; what remembers; seeds."""
import itertools, pathlib, random, subprocess, sys
from math import gcd
import pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import break_and_mend as h, reconcile as r, seeds as s, who_remembers as w
before = lambda x, v: ''.join(c if c == x else x + c for c in v)
@pytest.mark.parametrize('name', ['break_and_mend', 'reconcile', 'who_remembers', 'seeds'])
def test_the_programs(name):
    p = subprocess.run([sys.executable, '-B', str(HERE/(name + '.py'))], capture_output=True, text=True, timeout=600); assert p.returncode == 0 and p.stdout == (HERE/(name + '_out.txt')).read_text(encoding='utf-8')
def test_the_rule_and_the_two_orders():
    for n in range(9):
        for c in itertools.product('ab', repeat=n):
            P = h.written(c)[0]; assert P == P[::-1]; m = h.moves(c); assert {m['a'] + m['b'], m['b'] + m['a']} == {P + 'ab', P + 'ba'}
            for x in 'ab': assert h.written((x,) + c)[0] == before(x, P) + x
    assert max(itertools.product('ab', repeat=9), key=lambda c: len(h.written(c)[0])) == tuple('ababababa')
def test_what_makes_the_difference_disappear():
    for n in range(12): A = r.answers(n); assert A == r.histories(n) and len(A) == sum(gcd(k, n + 2) == 1 for k in range(1, n + 2)) and len({(v.count('a'), v.count('b')) for v in A}) == len(A)
    assert '65,535 words' in PAGE and sum(2**n for n in range(16)) == 65535
def test_three_middles_and_no_fourth():
    assert not any(v == v[::-1] and v.count('a') % 2 and v.count('b') % 2 for n in range(1, 12) for v in map(''.join, itertools.product('ab', repeat=n)))
    K = [(0, 0), (1, 0), (0, 1)]; assert [h.middle('a', k) for k in K] == [(1, 0), (0, 0), (0, 1)] and [h.middle('b', k) for k in K] == [(0, 1), (1, 0), (0, 0)]
def test_what_remembers():
    back = lambda v: w.ring(v[::-1]); assert back('aababb') != w.ring('aababb') and all(back(v) == w.ring(v) for n in range(1, 6) for v in w.words(n)) and w.ring(''.join({'a': 'b', 'b': 'a'}[c] for c in 'aababb')) == back('aababb')
    for n in range(1, 11):
        for v in w.words(n):
            if back(v) != w.ring(v): assert min(v.count('a'), v.count('b')) >= 3
            for x in 'ab': assert w.ring(before(x, v)[::-1]) == w.ring(before(x, v[::-1]))
def test_a_seed_and_a_history():
    """undo in every order: the same seed, but that a single letter may be the other one as well"""
    def ends(v):
        u = s.undo(v) if len(set(v)) == 2 else []; return {v} if not u else set().union(*(ends(q) for _, q in u))
    for n in range(1, 11):
        for v in {w.ring(q) for q in w.words(n)}: e = ends(v); k = gcd(v.count('a'), v.count('b')); assert len(e) == 1 or e == {'a'*k, 'b'*k}
        for q in {x for v in map(w.ring, w.words(n)) for x in ends(v)}: assert len(set(q)) == 1 or ('aa' in q + q[0] and 'bb' in q + q[0])
    assert [s.crossings(v) for v in ('a', 'ab', 'aabb', 'aaabb', 'aababb')] == [0, 0, 1, 2, 2]
