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
