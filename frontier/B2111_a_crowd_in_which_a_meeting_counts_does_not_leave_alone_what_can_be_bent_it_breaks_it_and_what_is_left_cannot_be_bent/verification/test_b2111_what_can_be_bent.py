"""B2111: the rule is the law of rest of a crowd with a price for each meeting; a bending comes back as more than there was; it runs to the end; which shape a crowd likes least."""
import hashlib, pathlib, sys
from math import exp, log
import pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
np = pytest.importorskip('numpy'); pytest.importorskip('scipy')
import bent as b, which_shape as w
def test_the_rule_is_a_law_of_rest():
    """any list of rings with any crossings: where n = e^-s and s = K times the crossings with all, E has no slope, and a small part of the way goes downhill"""
    r = np.random.default_rng(2); I = r.integers(0, 5, (7, 7)); I = I + I.T; K = .7; E = lambda n: (n*(np.log(n) - 1)).sum() + K/2*n@I@n; s = np.ones(7)
    for _ in range(4000): s = .9*s + .1*K*I@np.exp(-s)
    n = np.exp(-s); assert abs(s - K*I@n).max() < 1e-10 and all(abs((E(n*(1 + 1e-5*(np.arange(7) == j))) - E(n*(1 - 1e-5*(np.arange(7) == j))))/2e-5) < 1e-8 for j in range(7))
    s = np.ones(7)*2; e = [E(np.exp(-s))]
    for _ in range(60): s = .9*s + .1*K*I@np.exp(-s); e.append(E(np.exp(-s)))
    assert all(x > y - 1e-12 for x, y in zip(e, e[1:]))
W = b.World(4)
def test_a_bending_comes_back_as_more():
    for K, part in ((30., 1.958), (10., 1.625)):
        f = b.even(W, K); assert abs(f - K*W.crossed(f))[:, 1:-1].max() < 1e-9; v = b.bending(W, K, f); assert abs(v - part).max() < 2e-3 and '1.96' in PAGE and '1.63' in PAGE
def test_it_runs_to_the_end():
    K = 30.; f = b.even(W, K); s = b.run(W, K, f, 37); assert np.ptp(s[0]) < 5e-3 and s[-1].min() < .3*s[0].min() and np.sort(s[-1])[1] > 3*s[0].max()
    s = b.run(W, K, f, 30, start=0); assert np.ptp(s[-1]) < 1e-6                                                       # and left alone it stays, on the point of a needle
def test_which_shape_it_likes_least():
    R = w.rings(100); assert len(R) == 1214 and all(t >= 3 for p, t in R); t = w.table(R); near = [v - t[0] for v in t[1:3]]; assert all(x[0] > 0 for x in near) and abs(near[1][0] - .0219) < 2e-3
    e = w.the_end(R) - t[0]; assert 1.01 < e[2] < e[1] < e[0] < 1.06
    assert abs(w.size(w.way(((1, 1),), (0., 0., 0.), 0, 1)) - w.size(3)) < 1e-12 and w.on_the_ball(((1, 1),)) == 3 and w.on_the_ball(((2, 2),)) == 1 and w.rounds(((2, 1),)) == 6
def test_the_sealed_pages():
    h = lambda n: hashlib.sha256((HERE/'sealed'/n).read_bytes()).hexdigest(); assert h('NOTHING_COSTS_BUT_A_MEETING.md').startswith('331fc9fe99ac') and h('WHAT_A_CROWD_DOES_TO_WHAT_CAN_BE_BENT.md').startswith('b0f3736db31b')
def test_how_far_the_run_may_be_read():
    """Review 102: from step 60 on, at K = 10 with runs of up to four, the sum over all rings has no end; the page's last column is step 59"""
    import how_far as h; L = (HERE/'how_far_out.txt').read_text(encoding='utf-8').splitlines(); got = h.lines(4, 10); assert got == L[3:6] and 'step  59' in got[1] and '595.224 598.497' in got[1] and '595, 598' in PAGE


def test_what_a_crowd_adds_up_to_one_step_past_its_law_of_rest():
    """what is left over goes like one over N, on three crowds; without the linear part, or if each pays for itself, it does not"""
    import importlib.util
    import pathlib
    p = pathlib.Path(__file__).resolve().parent / "what_comes_next_in_a_crowd.py"
    s = importlib.util.spec_from_file_location(p.stem, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    for _, a, z in m.CASES: assert abs(m.over(a, z, 40) - m.over(a, z, 160)) < 0.002
    _, a, z = m.CASES[1]
    assert abs(m.over(a, z, 40, True)) > 30 and abs(m.over(a, z, 40, False, False)) > 30 and abs(m.over(a, z, 40, True, False) - m.over(a, z, 160, True, False)) < 0.002


def test_plain_cost_is_cheapest_at_the_open_end_and_with_signs_it_is_not():
    """agy's (row 2483), made again: along the right-angled shapes"""
    import importlib.util
    import math
    import pathlib
    p = pathlib.Path(__file__).resolve().parent / "crowd_with_signs.py"
    s = importlib.util.spec_from_file_location(p.stem, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    row = [m.energy(*m.shape(math.radians(d)), T=600)[0] for d in (45, 31, 24.6, 14.5, 7, 5)]; hexagon = m.energy(3, 3, 3, T=600)[0]
    plain = [e[0] for e in row]; assert plain == sorted(plain, reverse=True) and min(plain) > 0                          # it only falls toward the end
    for q in (2, 3): v = [e[q - 1] for e in row]; assert 0 < v.index(min(v)) < 5 and max(v) < 0                             # lowest inside, and nought is above
    for q in (4, 5): assert hexagon[q - 1] < min(e[q - 1] for e in row)                                                       # lowest where three are alike
