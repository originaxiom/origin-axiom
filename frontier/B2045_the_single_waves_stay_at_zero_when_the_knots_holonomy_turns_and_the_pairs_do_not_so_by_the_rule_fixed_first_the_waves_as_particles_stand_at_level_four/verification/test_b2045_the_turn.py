"""B2045's lock: the sealed rule is the file whose hash S307k committed; the flows and the turn as recorded; one live solve."""
import glob, hashlib, json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..', '..')
def test_the_rule_is_the_sealed_one():
    h = hashlib.sha256(open(os.path.join(HERE, 'window2_rule.md'), 'rb').read()).hexdigest()
    assert h == '26726533d3ffb3b8bbd8e3f78e01c5b977c9ef7299171c3366e3f7413ea9a0ea'
    assert h in open(os.path.join(ROOT, 'CHANGELOG.md')).read()
def test_the_flows():
    F = {r['label']: r for r in json.load(open(os.path.join(HERE, 'flows.json')))}
    t = F['3 x level-4 no. 13']['flows']; assert len(t) == 2 and abs(t[0] + t[1]) < 1e-6 and abs(abs(t[1]) - 0.18901164) < 2e-4
    for k in ("2'' x level-4 no. 15", "2' x level-4 no. 18", '2 x level-4 no. 9', "2'' x level-4 no. 2", "2' x level-4 no. 3"):
        assert len(F[k]['flows']) == 1 and abs(F[k]['flows'][0]) < 1e-5, k
    for r in F.values(): assert r['conservation'] < 1e-9
    tr = json.load(open(os.path.join(HERE, 'flows_trivial_fine.json')))[0]['flows']
    closed = 3*math.gamma(1/3)**6/(8*2**(2/3)*math.pi**3)/2.02988321281930725
    assert abs(abs(tr[0][0]) - closed) < 5e-4 and abs(tr[0][0] + tr[1][0]) < 1e-9
def test_the_turn():
    R = json.load(open(os.path.join(HERE, 'turn_single.json'))) + json.load(open(os.path.join(HERE, 'turn_far.json')))
    for f, i, x, lam, s in R:
        if lam == 0. and abs(x) <= 0.04 + 1e-12: assert s < 2e-4, (f, i, x, s)                    # every single stays at zero within the rule
    gone = {(f, i): s for f, i, x, lam, s in R if lam == 0. and x == 0.5}
    assert all(s > 0.5 for s in gone.values()) and len(gone) == 4                                      # and is gone at the half turn
def test_one_live_solve():
    sys.path.insert(0, glob.glob(os.path.join(ROOT, 'frontier', 'B2035_*', 'verification'))[0])
    from dirac import smallest
    p = np.exp(2j*math.pi*0.02)*np.eye(1); s0 = smallest({'a': np.eye(1), 'b': np.eye(1)}, 0., 14., .74, 10, 30, 2); s1 = smallest({'a': p, 'b': p}, 0., 14., .74, 10, 30, 2)
    assert s0[0] < 1e-5 and s1[0] > 1e-3                                                               # the first wave's pair leaves zero when the holonomy turns
def test_the_walls_and_the_families():
    W = json.load(open(os.path.join(HERE, 'walls_sharp.json'))); F = json.load(open(os.path.join(HERE, 'fam_check.json')))
    pred = {("2''", 15): (0.25, -1/12), ("2", 9): (1/6, -1/6), ("2''", 2): (0.25, -1/12), ("2'", 3): (1/12, -0.25)}
    r = {(f, i, round(x, 4)): s for f, i, x, lam, s in W}
    for (f, i), (up, dn) in pred.items():                                                             # ten walls: inside held, outside gone
        assert r[(f, i, round(up - .01, 4))] < 2e-4 and r[(f, i, round(up + .01, 4))] > .5
        assert r[(f, i, round(dn + .01, 4))] < 2e-4 and r[(f, i, round(dn - .01, 4))] > .5
    g = {(f, i, round(x, 4)): s for f, i, x, lam, s in F}
    assert g[('2', 0, 0.1567)] < 2e-4 and g[('2', 0, -0.1567)] < 2e-4 and g[('2', 0, 0.1767)] > .5 and g[('2', 0, -0.1767)] > .5   # 2 x 0: walls at +-1/6
    for a, b in ((('2', 9, 0.0567), ("2''", 15, 0.14)), (('2', 0, -0.0533), ("2''", 2, 0.03)), (('2', 0, 0.1133), ("2'", 3, 0.03))):
        assert abs(g[a] / g[b] - 1) < 2e-3                                                             # a turn by 1/12 carries one bundle onto the next
    assert '0.166667' in open(os.path.join(HERE, 'walls_run.txt')).read()
