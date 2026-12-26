"""B2113: the program gives what is kept; the signs that a history has room for; one way by the closed form and by the integral; two against four; the page's table; the shortest ways by SnapPy's double covers; the sealed page."""
import hashlib, pathlib, sys, warnings
import pytest
np = pytest.importorskip('numpy'); pytest.importorskip('scipy')
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8'); OUT = (HERE/'cheapest_out.txt').read_text(encoding='utf-8').splitlines()
import cheapest as c
T = c.table()
def test_the_kept_run():
    for r, l in zip(T, OUT[1:]): assert l.startswith("%-8s %d%d | %.3f, %3.0f | %8.0f %8.0f | %9.0f %7.0f | %-12s" % (r[0], *r[1], *r[2:9])), l
    assert len(T) == 10 and all(r[8] in ('the whole', 'four and one') for r in T) and {r[0] for r in T if r[8] == 'four and one'} == {'FLFLFLLL', 'LLFFLFFF', 'LLFLLFLF'}
def test_the_signs_that_the_run_leaves_as_they_are():
    for run, signs in c.SIGNS.items(): assert signs == [s for s in ((0, 1), (1, 0), (1, 1)) if tuple(np.array(s) @ c.act(run) % 2) == s], run
def test_one_way_by_the_closed_form():
    """all times together, a way of length l that turns by x: 24 sqrt(pi)/l^5 times f or m, by the integral over the times"""
    from scipy.integrate import quad
    for l, x in ((.3, 1.2), (.7, 2.1), (1.5, 3.0)):
        h = lambda t: t**-3.5*np.exp(-l*l/(4*t)); e = lambda t: np.exp(-t)
        F = quad(lambda t: h(t)*(3*e(t) + 2*np.cos(x)), 0, np.inf, limit=400)[0]; M = quad(lambda t: h(t)*(2*e(t) + 2*np.cos(x) + 2*e(t)**4 + 4*e(t)**3*np.cos(x) + 2*np.cos(2*x)), 0, np.inf, limit=400)[0]; k = 24*np.pi**.5/l**5
        assert abs(F/k - c.f(l, x)) < 1e-6 and abs(M/k - c.m(l, x)) < 1e-6
def test_two_against_four_and_the_turn_that_decides():
    count = lambda k: ((5 - 2*k)**2 - 1, 64 if k == 0 else 0); assert [count(k) for k in (0, 2, 4)] == [(24, 64), (0, 0), (8, 0)]
    assert all(c.f(l, x) > 0 for l in np.linspace(.01, 1.70, 60) for x in np.linspace(0, np.pi, 60)) and c.f(1.75, np.pi) < 0 and '1.709' in PAGE
    flip = lambda l: np.degrees(next(x for x in np.linspace(1.2, 2.6, 14001) if 16*c.f(l, x) - 64*c.m(l, x) > 0)); assert abs(flip(.01) - 106.7) < .1 and abs(flip(.6) - 101.1) < .1 and abs(flip(1.) - 93.6) < .1
def test_the_page_has_the_table():
    for r in T:
        if r[0] == 'LFLFFFF': continue
        line = next(l for l in PAGE.splitlines() if l.startswith('| ' + ' '.join(r[0]) + ' |')); n = [x.strip().strip('*').replace(',', '').replace('- ', '-') for x in line.split('|')[4:6]]
        assert '%.3f' % r[2] in line and all(abs(float(a) - b) <= .006*abs(b) for a, b in zip(n, r[6:8])) and r[8] in line, (line, r)
def test_a_field_that_goes_as_the_force_does():
    """section 4: one more field in the 24 with the history's own spin and no direction counts 4 e^-t + 4 cos x where the force counts 3 e^-t + 2 cos x; two of them turn the force's part round on every history of the table"""
    W = c.ways(); one = two = 0
    for run, signs in c.SIGNS.items():
        for s in signs:
            X = W[run]; F, _, S = c.sums(X, s); l, x, over, a, b, n = X[(s[0]*X[:, 3] + s[1]*X[:, 4]) % 2 == 1].T; keep = over == 0; u, w = np.polynomial.legendre.leggauss(120); lo = np.log(1e-3); B = 0
            for t, q in zip(np.exp(lo*(1 - u)/2), -w/2*lo): B += (n*l/(2*(np.cosh(l) - np.cos(x)))*keep*np.exp(-l*l/(4*t))/np.sqrt(4*np.pi*t)*q/t**2*(4*np.exp(-t) + 4*np.cos(x))).sum()
            one += F - B < 0; two += F - 2*B < 0
    assert one == 7 and two == 10
def test_the_shortest_ways_by_double_covers():
    """F F F F F L if SnapPy is here: two ways of length 0.4313 for one direction, and under each of the three signs none, one and one with a plus, since a way with a plus is there twice in the double cover and one with a minus is not"""
    snappy = pytest.importorskip('snappy'); warnings.filterwarnings('ignore'); run, w, flip = 'FFFFFL', '', False
    for ch in run*2: w += 'R' if flip else 'L'; flip ^= ch == 'F'
    M = snappy.Manifold('b++' + w); M.dehn_fill((0, 1)); assert abs(M.volume() - 6.08964964) < 1e-6
    def short(X):
        N = snappy.ManifoldHP(X)
        for _ in range(80):
            try:
                if abs(float(N.dirichlet_domain().volume()) - float(X.volume())) < 1e-6: return sum(abs(float(g['length'].real()) - .431277) < 1e-4 for g in N.length_spectrum(.45, grouped=False))
            except Exception: pass
            N.randomize()
        pytest.skip('no small domain found')
    X = c.ways()[run]; X = X[abs(X[:, 0] - .431277) < 1e-4]; mine = sorted(sum(r[5] for r in X if (r[3]*a + r[4]*b) % 2 == 0)/2 for a, b in ((0, 1), (1, 0), (1, 1)))
    assert short(M) == 2 == X[:, 5].sum()/2 and sorted(short(C)/2 for C in M.covers(2)) == mine == [0, 1, 1]
def test_the_sealed_page():
    b = (HERE/'sealed'/'WHICH_PARTING_IS_THE_CHEAPEST.md').read_bytes(); h = hashlib.sha256(b).hexdigest(); assert h == 'a93c0cafbfab9bbf41b5eda03fea557388c5fe0accdec465476a6b62ea35171c' and h in PAGE
def test_the_plate():
    """section 2 as a map: the countries by the closed form, the eight dots by the table, and the picture is what the program draws"""
    import plate_parting as q
    assert (HERE.parent/'figures'/'what-a-way-round-speaks-for.svg').read_text(encoding='utf-8') == q.svg() + '\n' and 'figures/what-a-way-round-speaks-for.svg' in PAGE
    d = q.dots(); assert len(d) == 8 and {r for r, v in d.items() if v[2] == 1} == {'FLFLFLLL', 'LLFFLFFF', 'LLFLLFLF'} and not any(v[2] == 2 for v in d.values())
    assert all(int(q.speaks(l, x)) == k for r, (l, x, k) in d.items() if r != 'FFFFFL') and int(q.speaks(*d['FFFFFL'][:2])) == 1      # one history whose shortest way says the other thing than all together
    e, w = q.bands(1.2); assert w == [1, 0, 1] and abs(e[1] - 89.7) < .1 and abs(e[2] - 161.3) < .1 and q.bands(.6)[1] == [1, 0] and q.bands(2.2)[1] == [1, 0, 2]
