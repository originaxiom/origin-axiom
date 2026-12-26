"""B2107: the programs; growth from inside is crossings from outside; the sizes find themselves, from anywhere; the hidden number; one floor down."""
import pathlib, subprocess, sys
from math import log, pi
import pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
np = pytest.importorskip('numpy')
import counted as c, how_little as h, inside_outside as io, paths_met as p, sizes as z, starts
@pytest.mark.parametrize('name, arg', [('inside_outside', ['45']), ('counted', ['45', '100']), ('other_crowd', [])])
def test_the_programs(name, arg):
    r = subprocess.run([sys.executable, '-B', str(HERE/(name + '.py')), *arg], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/(name + '_out.txt')).read_text(encoding='utf-8')
def test_from_inside_and_from_outside():
    R = c.rings(30); out = c.crossed(c.WHO, R); k = [out[w]/log(io.inside(w)) for w in c.WHO]; assert len(R) > 120 and max(k)/min(k) < 1.02
    assert abs(c.size('llrr') - c.size('llllr')) < 1e-12 and abs(2*log(io.inside('lr')) - c.size('lr')) < 1e-9 and '4,196' in PAGE and '4,200' in PAGE
def test_another_crowd_does_not_do_it():
    import other_crowd as o; v = o.over(o.by_letters(9), 30); w = o.over(c.rings(30)); assert v['llllr'] < .81 and v['lllr'] < .87 and max(w.values()) - min(w.values()) < .02
def test_the_sizes_find_themselves():
    C = np.array([z.curved(s) for s in z.RINGS]); off = []
    for m in (6, 8): off.append(1 - (z.find(m, np.ones(1 << (m + 1)), 25)[-1]/C)[0])
    assert .04 < off[1] < .05 and off[1] < .75*off[0]                                           # what is missing goes away as longer runs are let in
    ends = [z.find(6, f, 55)[-1] for f in starts.four(6).values()]; assert len(ends) == 4 and np.ptp(np.array(ends), axis=0).max() < 1e-8
def test_the_number_that_is_hidden():
    m = 6; W = [z.places(s, m) for s in ('lr', 'llrr')]; f = np.ones(1 << (m + 1)); s = []
    for grow in (.4, .9, .999): f, k = h.solve(grow, m, f); s.append((k, f[W[1]].sum()/f[W[0]].sum()))
    q = z.find(m, np.ones(1 << (m + 1)), 45)[-1]; assert s[0][0] > 50 > 1 > s[2][0] and s[0][1] > 1.95 and abs(s[2][1] - q[3]/q[0]) < 2e-3 < .1 < s[0][1] - q[3]/q[0]
def test_one_floor_down():
    P = p.paths(10); N, k, t, e = p.solve(P, p.begin(P, np.array([[1, .2], [.2, 1.4]]))); s = np.sort(N); assert e < 1e-10 and s[2] - s[0] < 1e-4 and abs(s[0] - 1.9308) < 1e-3 and s[3]/s[0] > 1.8
    N, k, t, e = p.solve(P, p.begin(P, np.diag([.3, 3.]))); s = np.sort(N); assert s[1] - s[0] < 1e-9 and s[2]/s[0] > 1.4                                  # a square agrees with itself as well
    x = np.array([[1, .02], [.02, 1]]); N, k, t, e = p.solve(P, p.begin(P, x)); s = np.sort(N); assert s[2] - s[0] < 1e-4                                  # and does not hold
def test_the_plate():
    import re, plate_met as q
    R = q.table(); k = R[0][2]/R[0][1]; assert len(R) == 7 and all(abs(n/(k*s) - 1) < 2e-3 for _, s, n in R)                    # seven on one straight line through nothing
    P = q.way(); assert abs(P[-1] - P[-2]).max() < 2e-3 and abs(P[-1][3] - P[-1][4]) < .1 < abs(P[0][3] - P[0][4])               # they come to rest, and the two that begin apart come together
    old, new = (HERE.parent/'figures'/'how-often-one-is-met.svg').read_text(encoding='utf-8').strip(), q.svg(P).strip(); N = r'\d+(?:\.\d+)?'
    assert re.sub(N, '', old) == re.sub(N, '', new) and all(abs(float(a) - float(b)) < .11 for a, b in zip(re.findall(N, old), re.findall(N, new)))
def test_nobody_in_the_crowd_matters():
    """Review 102: a third of the rings by lot gives the same proportions, and so do all but the shortest"""
    import none_matters as n; L = n.lines(100); assert (HERE/'none_matters_out.txt').read_text(encoding='utf-8').splitlines() == L and [float(l.split('by ')[-1].split()[0]) for l in L] == [.1, .3, .8, .1]
