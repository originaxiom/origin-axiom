"""B2103: the three programs; the shares for lengths taken at random; the closed histories: one round, two rounds, one side and the shape of the end."""
import math, pathlib, random, subprocess, sys
import pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import closed_rounds as c, path_shares as s
@pytest.mark.parametrize('name', ['path_shares', 'set_out', 'closed_rounds'])
def test_the_programs(name):
    p = subprocess.run([sys.executable, '-B', str(HERE/(name + '.py'))], capture_output=True, text=True, timeout=600); assert p.returncode == 0 and p.stdout == (HERE/(name + '_out.txt')).read_text(encoding='utf-8')
def test_the_shares_add_up_for_any_lengths():
    rnd = random.Random(4)
    for _ in range(6):
        x = rnd.uniform(2.3, 5); y = rnd.uniform(max(2.3, 2.2*x/math.sqrt(x*x - 4)), 9); A, B, z, W = s.surface(x, y); H = s.all_paths(A, B, 24.0); assert abs(sum(s.share(u) for u, v in H.values()) - 1) < 1e-5
        spans = sorted((a % W, a % W + b - a) for u, v in H.values() if s.share(u) > 1e-5 for a, b in s.gaps(u, v, W)); assert len(spans) > 40 and all(q[0] > p[1] - 1e-6 for p, q in zip(spans, spans[1:]))      # no direction ends in two paths
def test_closed_histories():
    for w in c.BEGIN:
        one, two, side, end = c.one(w); assert abs(one.real) < 1e-6 and abs(two) < 1e-6 and abs(abs(side*end) - 1) < 1e-6 and abs(one) > 1e-3
    one, _, _, end = c.one('L'); assert abs(abs(one) - 1/(2*3**0.5)) < 1e-8 and abs(abs(end) - 2*3**0.5) < 1e-8
def test_the_table_counts_in_half_shares():
    """sm3's M62: theorem 1's share is twice the one that closed_rounds.py adds up; so one side is two over the shape of the end"""
    import numpy as np
    for x in (2.5, 3.0, 4.7): assert abs(s.share(np.array([[x, 0.0], [0.0, 0.0]])) - 2*c.share(x)) < 1e-12          # a motion with the trace x
    _, _, side, end = c.one('LL'); assert abs(abs(2*side*end) - 2) < 1e-6 and 'give two over the shape of the end' in PAGE and 'In half shares.' in PAGE
def test_closed_in_this_way_and_in_others():
    """closed along the turn done twice one side of all paths is a part of a turn; closed otherwise it has a real part, and it is the way along l both times"""
    import other_closings as o; L, N, a, b = o.close('LLL', 0, 3); assert abs(o.turns(a) - 2j*math.pi/3) < 1e-7 and abs(abs(L) - 3.411362) < 1e-5
    L, N, a, b = o.close('LL', 4); assert abs(o.turns(a - N)) < 1e-7 and abs(N + 4*L - 2j*math.pi) < 1e-8 and o.turns(a).real > .7
def test_with_their_signs_and_by_snappy():
    """Review 102: one side times the shape of the end is 1, with its sign; and SnapPy's cusp shapes of the four spaces are the ones over the page's"""
    import pytest; sys.path.insert(0, str(HERE)) if str(HERE) not in sys.path else None
    import closed_rounds as c; keep = {}
    for r in c.BEGIN: s1, s2, side, s = c.one(r); assert abs(side*s - 1) < 1e-6 and side.imag < 0 < s.imag; keep[r] = s
    snappy = pytest.importorskip('snappy')
    for r in ('L', 'LL', 'LLL', 'LLLL'): assert abs(complex(snappy.Manifold('b++' + r + c.exchanged(r)).cusp_info(0)['shape']) - 1j/abs(keep[r])) < 1e-6
