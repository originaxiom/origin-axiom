"""B2106: the programs; one after the other; where two meet, in the letters and in the acts; three add a sign, four nothing."""
import itertools, pathlib, random, subprocess, sys
import pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import one_two_three as o, two_meet as q
@pytest.mark.parametrize('name, arg', [('one_two_three', []), ('two_meet', ['6'])])
def test_the_programs(name, arg):
    p = subprocess.run([sys.executable, '-B', str(HERE/(name + '.py')), *arg], capture_output=True, text=True, timeout=600); assert p.returncode == 0 and p.stdout == (HERE/(name + '_out.txt')).read_text(encoding='utf-8')
def test_one_after_the_other_whatever_the_acts_are():
    random.seed(5); act = lambda: tuple(tuple(random.randint(-9, 9) for _ in range(2)) for _ in range(2))           # any acts of whole numbers, those that exchange as well
    for _ in range(300):
        M, N = act(), act(); A, B = q.own(M), q.own(N); n, C = q.two(A, B); m, C2 = q.two(B, A); t = M[0][0] + M[1][1]
        assert n == m and C2 == tuple(tuple(-x for x in r) for r in C) and n*n - q.D(C) == q.D(A)*q.D(B) and q.D(A) == t*t - 4*(M[0][0]*M[1][1] - M[0][1]*M[1][0])
    assert q.D(q.own(((1, 1), (1, 0)))) == 5 and 'The tick has 5.' in PAGE
def test_where_they_meet_by_another_road():
    """the ends of the two lines, as numbers: they cross just if they stand between one another"""
    from math import sqrt
    def ends(M): (a, b), (c, d) = M; r = sqrt((a + d)**2 - 4); return sorted(((a - d - r)/(2*c), (a - d + r)/(2*c)))
    R = [w for w in q.rings(5)]; seen = 0
    for x, y in itertools.product(R, R):
        for sign, z, i, k, (a, b), before in q.pairs(x, y):
            s, t = ends(q.act(x[i:] + x[:i])), ends(q.act(z[k:] + z[:k])); cross = (s[0] < t[0] < s[1]) != (s[0] < t[1] < s[1]); assert cross == (a != b); seen += cross
    assert seen > 1000
def test_three_and_no_fourth():
    ring = [q.own(q.act(w)) for w in ('lr', 'llr', 'lrr', 'llrr')]; t = o.trip(*ring[:3]); G = [[q.two(a, b)[0] for b in ring] for a in ring]
    assert t == -o.trip(ring[0], ring[2], ring[1]) == o.trip(ring[1], ring[2], ring[0]) and t*t == -o.det([r[:3] for r in G[:3]]) and o.det(G) == 0
def test_done_less_undone():
    """the whole number is what the second leaves when it is done, less what it leaves when it is undone"""
    tr = lambda M: M[0][0] + M[1][1]; inv = lambda M: ((M[1][1], -M[0][1]), (-M[1][0], M[0][0]))
    for x, y in itertools.product(q.rings(5), repeat=2):
        M, N = q.act(x), q.act(y); a, b = tr(q.mul(M, N)), tr(q.mul(M, inv(N))); assert a - b == q.two(q.own(M), q.own(N))[0] and a + b == tr(M)*tr(N)
