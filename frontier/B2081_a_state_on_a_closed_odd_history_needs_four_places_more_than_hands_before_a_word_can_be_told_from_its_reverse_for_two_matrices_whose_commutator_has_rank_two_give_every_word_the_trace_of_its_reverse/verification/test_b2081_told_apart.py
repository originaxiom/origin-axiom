"""B2081: the lemma on exact pairs, the identity for size three, the count of places and hands on states that stand on closed odd histories, and the page against its output."""
import pathlib, random, re, sys
from fractions import Fraction as Q
import pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import told_apart as ta
def test_rank_two_never_tells():
    rng = random.Random(11)
    for n in (3, 4, 5, 6):
        for _ in range(2): a, b = ta.pair(n, 2, rng); assert ta.rank(ta.commutator(a, b)) == 2 and ta.tells(a, b, 8) is None
def test_a_control_of_higher_rank_tells_with_six_letters():
    rng = random.Random(5)
    for n in (4, 5): a, b = ta.pair(n, n, rng); assert ta.rank(ta.commutator(a, b)) > 2 and ta.tells(a, b, 6) == 'aababb'
def test_size_three_turned_round():
    """tr aababb - tr bbabaa = -det(ab - ba), on pairs of whole numbers"""
    rng = random.Random(3); tr = lambda m: sum(m[i][i] for i in range(3)); det = lambda m: sum(m[0][i]*(m[1][(i + 1) % 3]*m[2][(i + 2) % 3] - m[1][(i + 2) % 3]*m[2][(i + 1) % 3]) for i in range(3))
    def word(w, a, b):
        r = [[Q(int(i == j)) for j in range(3)] for i in range(3)]
        for c in w: r = ta.mul(r, a if c == 'a' else b)
        return r
    for _ in range(20): a, b = ([[Q(rng.randint(-5, 5)) for _ in range(3)] for _ in range(3)] for _ in 'ab'); assert tr(word('aababb', a, b)) - tr(word('bbabaa', a, b)) == -det(ta.commutator(a, b))
def test_the_second_proof():
    """agy-exp's: with a diagonal and different entries, S = diag(c) makes both S a and S b symmetric, and the commutator has rank two at most"""
    rng = random.Random(8); assert all(ok and k <= 2 for n in (3, 4, 5, 6) for ok, k in (ta.symmetric_both(n, rng) for _ in range(5)))
def test_states_that_stand():
    """on closed runs with no axis: three places have a commutator of rank two and tell nothing; four with no hand and five with one hand do tell, and the rank is places less hands"""
    pytest.importorskip('scipy'); three = ta.state('LLLP', 3, 1); assert three[0] < 1e-9 and three[1:3] == (1.0, 2) and three[3] < 1e-9
    for n, hand in ((4, 0.0), (5, 1.0)): r, h, k, far = ta.state('LPLLPLLLP', n, 1); assert r < 1e-9 and h == hand and k == n - hand == 4 and far > 1e-3
def test_the_page():
    page, out = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8'), (HERE/'told_apart_out.txt').read_text()
    assert 'at least |h| + 4 places' in page and re.search(r'size 4 on LPLLPLLLP.*hand 0, rank of ab - ba 4', out) and re.search(r'size 5 on LPLLPLLLP.*hand 1, rank of ab - ba 4', out)
