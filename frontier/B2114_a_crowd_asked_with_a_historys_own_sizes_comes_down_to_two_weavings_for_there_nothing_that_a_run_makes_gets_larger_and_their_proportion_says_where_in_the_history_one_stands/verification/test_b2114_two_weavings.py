"""B2114: how often a ring crosses a simple one; one ring, one size in the tick's space; what runs make of a ring goes to the weaving; the kept run made again up to eight letters; the place of rest and the quarter turn."""
import pathlib, sys
import pytest
np = pytest.importorskip('numpy')
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8'); OUT = (HERE/'two_weavings_out.txt').read_text(encoding='utf-8').splitlines()
import two_weavings as w
BACK = w.ways_back(); WORDS = w.words()
def meets(r): return np.array([w.meets_a(w.put_in(r, A, B)) for A, B in BACK])
def tick(r): return w.put_in(r, [0, 2], [0])                                             # a to a b, b to a
def test_crossings():
    """simple rings cross each other |p s - q r| times; the ring round the hole crosses nobody; the other direction and another beginning change nothing"""
    for r, v in zip(WORDS, w.SIMPLE): assert list(meets(r)) == [w.cross(v, u) for u in w.SIMPLE]
    assert not meets((0, 2, 1, 3)).any()
    for r in ((0, 0, 2, 0, 3), (0, 2, 2, 1, 2, 0, 3)): assert list(meets(r)) == list(meets(w.opposite(r))) == list(meets(r[2:] + r[:2])) and meets(r).any()
def test_one_ring_one_size_in_the_tick():
    for r in ([0], [0, 0, 2], [0, 0, 2, 0, 3], [0, 2, 2, 1, 2, 0, 3]):
        s = [w.size(r, w.TICK)]; long = [w.size(r, w.EVEN)]
        for _ in range(4): r = tick(r); s.append(w.size(r, w.TICK)); long.append(w.size(r, w.EVEN))
        assert max(s) - min(s) < 1e-7 and s[0] > .1 and long[4] > long[2] > long[0]
def test_what_runs_make_of_a_ring():
    """after j runs a ring crosses x as often as the weaving does, K^j times something: the proportions settle, and each run multiplies by K"""
    r = [0, 0, 2, 0, 3]
    for _ in range(9): last = meets(r); r = tick(r)
    now = meets(r); assert abs(now/last - w.PHI).max() < .03; along = now/w.WEAVE[:, 0]; other = now/w.WEAVE[:, 1]; assert min(along.max()/along.min(), other.max()/other.min()) < 1.05
def test_the_kept_run_and_the_page():
    L = w.lines(8); assert OUT[:len(L)] == L; rows = {int(l.split('|')[0]): l for l in OUT[1:]}
    v = {n: [float(x) for x in l.replace('in 100', '').replace(';', ' ').replace('|', ' ').split()] for n, l in rows.items()}; assert v[13][1] < v[8][1] < v[5][1] < v[4][1] and all(x[2] > 1.1*x[1] and x[5] > 10*x[4] for x in v.values()) and .95 < v[13][3] < 1
    for n in (4, 5, 8, 13): line = next(l for l in PAGE.splitlines() if l.startswith('| %d |' % n) or l.startswith('| **%d** |' % n)); assert ['%.1f' % v[n][k] for k in (1, 2, 4, 5)] == [c.strip().strip('*') for c in line.split('|')[2:6]]
def test_the_quarter_turn_and_one_run():
    """on the even surface with a and b equally short and at a right angle a quarter turn exchanges the two weavings (that the least sum of lengths for equal parts is there follows, and is not computed here); one run changes the proportion by K x K, and two log K is the size of the tick done twice, halved"""
    q = np.array([[0, -1], [1, 0]]); assert abs(w.cross(q @ np.array([w.PHI, 1]), (1, -w.PHI))) < 1e-12
    A = np.array([[1, 1], [1, 0]]); assert np.allclose(A @ [w.PHI, 1], w.PHI*np.array([w.PHI, 1])) and np.allclose(A @ [1, -w.PHI], -1/w.PHI*np.array([1, -w.PHI])); assert abs(2*np.arccosh(3/2) - 2*2*np.log(w.PHI)) < 1e-12
