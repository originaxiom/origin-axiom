"""B2084: the exact part; the kept numbers against the page and against the tables of the two seats that made them apart; the rule for a run that is its own reverse; the returning directions; one history made again."""
import hashlib, pathlib, re, subprocess, sys
import numpy as np, pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import returning as rt
PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8'); T = rt.table()
def test_the_exact_part():
    r = subprocess.run([sys.executable, '-B', str(HERE/'by_hand.py')], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/'by_hand_out.txt').read_text(encoding='utf-8') and r.stdout.count('| True') == 15
def ring(run): i = run.index('F'); return run[i:] + run[:i]
def own_reverse(run): r = run[::-1]; return any(r[k:] + r[:k] == run for k in range(len(run)))
def test_the_page_has_the_numbers_and_the_angle_goes_by_the_letters():
    """Theorem 1 on the list: 0 or a half just for the runs that are their own reverse; Theorem 2: nothing on five and seven ticks, no b on a third power"""
    assert len(T) == 16 and T['LLFLFFFF'][:2] == T['FFFFLFLL'][:2]
    for run, (a, b, g) in T.items():
        if run == 'FFFFLFLL': continue
        line = next(l for l in PAGE.splitlines() if l.startswith('| ' + ' '.join(run)) and l[len(' '.join(run)) + 2:][:2] in (' |', ', ')); c = [x.strip().strip('*') for x in line.split('|')]
        assert (c[2], c[3]) == tuple('0' if v == 0 else '%.4f' % v for v in (a, b)), (run, c)
        if a and b: assert (min(g, .5 - g) < 5e-4) == own_reverse(run) and (c[4] == ('0' if g < .01 else 'half') if own_reverse(run) else abs(float(c[4]) - g) < 6e-4), (run, g, c[4])
    assert T['FFFFF'][:2] == T['FFFFFFF'][:2] == (0, 0) and T['LFLFLF'][1] == 0 < T['LFLFLF'][0]
def test_two_orders_agree():
    L = (HERE/'the_volume_answers_out.txt').read_text().splitlines(); v = [tuple(map(float, re.search(r'\|a\| ([\d.]+) \| \|b\| ([\d.]+)', l).groups())) for l in L if '|a|' in l]
    assert len(v) == 32 and all(abs(p[i] - q[i]) < 2e-4 for p, q in zip(v[::2], v[1::2]) for i in (0, 1))
def test_the_two_other_tables():
    """as the web seat's referee (sealed, A168, opened in A169) and the closed line (K10, three programs) gave them"""
    seat = {'FFFFF': (0, 0), 'FFFFFFF': (0, 0), 'LFLFLF': (.121, 0), 'LLFLFLF': (.108, .026), 'LLFFFFF': (.050, .084), 'LFFLFFF': (.025, .114)}
    line = {'FFFFF': (0, 0, 0), 'LFLFLF': (.1211, 0, 0), 'LLFLFLF': (.1081, .0260, 0), 'LLFFFFF': (.0502, .0837, 0), 'LLLLFLFLF': (.0907, .0553, 0), 'LFFLFFF': (.0254, .1141, np.pi), 'LLFLLFLF': (.0929, .0601, np.pi), 'LLFLFFFF': (.1008, .0322, 1.30),
            'FFFFFFF': (0, 0, 0), 'LFLFLFFF': (.0922, .0356, np.pi), 'LFFFFFFF': (.0450, .0449, 0)}
    assert all(abs(T[r][i] - v[i]) < 6e-4 for r, v in seat.items() for i in (0, 1)); assert all(abs(T[r][i] - v[i]) < 1.1e-4 for r, v in line.items() for i in (0, 1)) and all(abs(2*np.pi*T[r][2] - v[2]) < 6e-3 for r, v in line.items() if v[1])
def test_the_directions():
    """six beside the size on each shape that has a form, the formula held against the matrix inside returning(); the sum of the three is 8 Re(b w); the middle one is never below 0.16 of the greatest"""
    assert (HERE/'returning_out.txt').read_text().splitlines() == list(rt.lines()); n = 0
    for run, (a, b, g) in T.items():
        if a == 0: continue
        R = rt.returning(a, b, g); assert len(R) == 6; n += 1; assert all(s[1] > .16*s[0] for _, s, _ in R)
    assert n == 14 and [len(rt.returning(1/(3*6**.5), 0, 0))] == [6]; R = np.random.default_rng(3)
    for _ in range(200): a, b, g = R.uniform(0, .13), R.uniform(0, .13), R.uniform(0, 1); v = R.normal(size=3); assert abs(np.trace(rt.matrix(v, a, b, g)) - 8*b*v[1]) < 1e-9
def test_another_coupling():
    """tr abc in the volume's place: along the size 1 : 1 : 1, and on three ticks the scalar's own values"""
    S = lambda v: np.array([[np.trace(v @ a @ b + a @ v @ b)/2 for b in E] for a in E]); E = [np.diag(e).astype(float) for e in np.eye(3)]; v = np.diag([.3, .7, 1.9]); assert np.allclose(S(v), v) and np.allclose(S(np.eye(3)), np.eye(3))
def test_the_seal_and_the_plate():
    b = (HERE/'sealed'/'HOW_THE_VOLUME_ANSWERS.md').read_bytes(); h = hashlib.sha256(b).hexdigest(); assert h == '7cb1768e67068e8f306abaa43c8d3ce9c195881ba6d839a6ffb5f4ea0f22dce7' and h in PAGE
    import plate_numbers as pn; assert '\n'.join(pn.svg()) + '\n' == (HERE.parent/'figures'/'three-pure-numbers.svg').read_text(encoding='utf-8')
def test_one_history_again():
    """L F L F L F made again if SnapPy is here: a third power, so b is nothing"""
    pytest.importorskip('snappy'); import the_volume_answers as va
    r = va.answer(va.Space('LFLFLF'), 11, 5, 7); assert abs(r['a'] - T['LFLFLF'][0]) < 1.5e-3 and r['b'] < 1e-3 and r['even'] < 1e-9
def test_the_widest_spread():
    """section 4a: at each v kept in the output the ratio is what is printed; the closed line's table (K11, two routes of its own) is the same; no v drawn at random does better; and with separate turns there is one coupling"""
    import widest as w
    L = [l.split(' | ') for l in (HERE/'widest_out.txt').read_text().splitlines()[1:]]; got = {}
    for name, real, cplx in L:
        run = name.strip(); C = w.forms(1/(3*6**.5), 0, 0) if run == 'three ticks' else w.forms(*T[run])
        for k, (s, f) in enumerate(((real, float), (cplx, lambda z: complex(z.replace('i', 'j'))))): m, v = s.split(' at '); assert abs(w.ratio(C, np.array([f(z) for z in v.split()]))[0] - float(m)) < 2e-3; got[run, k] = float(m)
        R = np.random.default_rng(1); assert min(w.ratio(C, R.normal(size=3) + 1j*R.normal(size=3))[0] for _ in range(400)) > got[run, 1] - 1e-4
    line = {'three ticks': (.5, .5), 'FFFFF': (.5, .25), 'FFFFFFF': (.5, .25), 'LFLFLF': (.5, .474), 'LLFLFLF': (.411, .411), 'LLFLFFFF': (.395, .395), 'LLFLLFLF': (.378, .377), 'LFLFLFFF': (.426, .4), 'LLLLFLFLF': (.314, .314), 'LFFFFFFF': (.302, .276),
            'LLFFFFF': (.191, .191), 'LFFLFFF': (.147, .131), 'LFLFFFF': (.435, .4), 'LLLFLFFFF': (.374, .374), 'LFLLFLLLF': (.295, .295), 'LLFFLFFF': (.1, .1)}
    assert len(L) == 16 and all(abs(got[r, k] - v[k]) < 2e-3 for r, v in line.items() for k in (0, 1)) and min(got.values()) > .099
def test_the_three_lists():
    '''section 4b: the program gives what is kept; the table of the page is the line; and a tone with another n than the line has is off by the difference'''
    import three_lists as tl
    L = tl.lines(); assert (HERE/'three_lists_out.txt').read_text(encoding='utf-8').splitlines() == L and L[-1].endswith('True')
    row = lambda name: [c.strip() for c in next(l for l in PAGE.splitlines() if l.startswith('| ' + name)).split('|')[2:5]]
    line = lambda j: ['%g' % ((j + .5)**2 - n*n) if n <= j + .5 else '' for n in (0, 1, 2)]
    assert row('matter, own spin 1/2') == line(.5) == row('the force;') and row('matter, own spin 3/2') == line(1.5) == ['4', '3', '0']
    X = tl.squared(1.5, 1.0, .7j); assert np.allclose(X, (4 - 1 + .49)*np.eye(2)) and not np.allclose(X, (4 + .49)*np.eye(2))
