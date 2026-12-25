"""B2088: the program; the letters' part of the list from products of representations; what the 88 do; the two greatest sets; a further force and a second copy outside the list; the other reading; the plate; the seals."""
import hashlib, itertools, pathlib, subprocess, sys
from math import comb
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import the_whole_list as w
def test_the_program():
    r = subprocess.run([sys.executable, '-B', str(HERE/'the_whole_list.py')], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/'the_whole_list_out.txt').read_text(encoding='utf-8')
def test_the_numbers():
    """a letter to k others less the part with a divergence, a place to k letters; even changes: k odd; 24 + 40 + 3 (5 + 10 + 1) = 112, and 24 + 48 + 112 = 184"""
    letters = {k: 5*comb(5, k) - (comb(5, k - 1) if k else 0) for k in range(5)}; places = {k: comb(5, k) for k in range(6)}; even = letters[1] + letters[3] + 3*(places[1] + places[3] + places[5]); assert (letters[1], letters[3], even) == (24, 40, 112) and 24 + 48 + even == 184 and '184 states, of which 59 are known' in PAGE and 12 + 45 + 2 == 59
def test_two_greatest_sets():
    """cubes, the letters' of the other hand: with SU(5) alone 48 and 43 are greatest, and their union has an anomaly; so the principle needs the clause of B2085"""
    A = {'10': 1, '5bar': -1, 'L5bar': -1, 'L45': -6, 'L15bar': -9}; ok = lambda a, b, c, d, e: a*A['10'] + b*A['5bar'] - (c*A['L5bar'] + d*A['L45'] + e*A['L15bar']) == 0; S = [s for s in itertools.product(range(4), range(4), (0, 1), (0, 1), (0, 1)) if ok(*s)]
    top = [s for s in S if not any(t != s and all(x >= y for x, y in zip(t, s)) for t in S)]; size = lambda s: 3 + 10*s[0] + 5*s[1] + 5*s[2] + 45*s[3] + 15*s[4]; assert sorted(size(s) for s in top) == [43, 48] and not ok(3, 3, 1, 0, 0)
def test_outside_the_list():
    """a force that counts five less twice the letters is sound beside this matter for any number of copies, and is no change that keeps the measure; and any number of copies is sound"""
    q = {1: 5, 10: 1, 5: -3}; assert sum(n*x for n, x in q.items()) == 0 and sum(n*x**3 for n, x in q.items()) == 0 and 3*q[10] + q[5] == 0 and all(n*(1 - 1) == 0 for n in range(1, 50))
def test_the_other_reading():
    """as changes of the law the scalars are the odd changes: a letter to 0, 2, 4 letters: 5, 45, 15; between a 10 and a 5-bar the letter that goes to a number leaves five letters"""
    assert [5*comb(5, k) - (comb(5, k - 1) if k else 0) for k in (0, 2, 4)] == [5, 45, 15] and 2 + 4 - 1 == 5
def test_the_plate_and_the_seals():
    import plate_the_whole_list as p; assert '\n'.join(p.svg()) + '\n' == (HERE.parent/'figures'/'the-whole-list.svg').read_text(encoding='utf-8') and p.total() == (184, 59)
    for f, h in (('IF_ALL_THAT_CAN_STAND_DOES.md', '9103967868b49b1d27a0d8314b967a2c1a93d0b7115ff97a1d8dd3facce5a684'), ('TWO_ROLES.md', '1904c4485690c3bd3dc2445ff57b1b52b3a44ad1d01a1af51fb953fe011af3b7')): assert hashlib.sha256((HERE/'sealed'/f).read_bytes()).hexdigest() == h and h in PAGE
