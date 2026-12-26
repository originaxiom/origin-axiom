"""B2095: the program; the formula to a hundred letters; the parts by hand; what stands; the page's table; the hostile readers' cases; the plate."""
import pathlib, random, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import one_number as o
def test_the_program():
    r = subprocess.run([sys.executable, '-B', str(HERE/'one_number.py')], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/'one_number_out.txt').read_text(encoding='utf-8') and 'and it does something: [(5, 2, 4)]' in r.stdout
def test_the_only_cases():
    """by the formula, to a hundred letters: four, and one with an even number turned that is not nothing"""
    one = [(N, m) for N in range(2, 101) for m in range(N + 1) if o.claim(N, m) == 1]; assert one == [(4, 1), (4, 3), (5, 0), (5, 2)] and [x for x in one if x[1] % 2 == 0 and x[1]] == [(5, 2)]
def test_the_parts():
    """five letters, two turned: no part of degree one or three, and one of degree two, so D = 4 is free and D = 2 is not; with four turned the part of degree two is gone as well.  Four letters, one turned: no part of degree two, and one of degree one"""
    rng = random.Random(3); x = o.charges(5, rng); f = lambda x, m: [a + b for a, b in zip(o.series(x, [-1]*len(x), 4), o.series(x, [-1]*m + [1]*(len(x) - m), 4))]
    p, q = f(x, 2), f(x, 4); assert p[1] == p[3] == 0 != p[2] and q[1] == q[2] == q[3] == 0 != q[4]
    y = o.charges(4, rng); r = f(y, 1); assert r[2] == 0 != r[1] and r[4] != 0
def test_what_stands():
    r = o.stands(2); assert r['places', 'odd', 1] == r['places', 'odd', 2] == 24 and r['letters', 'odd', 0] + r['letters', 'odd', 3] == 65 and r['letters', 'even', 0] == 32
    left = sorted((3 if 0 < c < 3 else 1, 2 if w == 1 else 1, (-2*c + 3*w)*(1 if k % 2 == 0 else -1)) for k in range(6) for c in range(4) for w in [k - c] if 0 <= w <= 2 and (k % 2 == 0) == (w % 2 == 0)); assert left == sorted([(3, 2, 1), (3, 1, -4), (3, 1, 2), (1, 2, -3), (1, 1, 6), (1, 1, 0)])
def test_the_page():
    """its table against the formula, and the measure: three directions and m letters turned"""
    assert '| **4** | **5** | **2** | **yes** | **yes** | up to a sign |' in PAGE and '| 2 | 4 | 1 or 3 | no | yes | **on the history itself** |' in PAGE and all((3 + m) % 2 == 0 for m in (1, 3)) and all((3 + m) % 2 for m in (0, 2))
def test_two_points():
    """if something else runs along the history: the program; seven letters, two of them turned at the second point alone, by hand: six families' worth of five letters, free in four dimensions and not in eight; and five letters in four dimensions only with nothing else"""
    r = subprocess.run([sys.executable, '-B', str(HERE/'two_points.py')], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/'two_points_out.txt').read_text(encoding='utf-8'); import two_points as t
    rng = random.Random(9); xs = [o.charges(7, rng) for _ in range(2)]; m = t.matter(7, set(), {0, 1}); assert len(m) == 32 and all(h == 1 and len(s) % 2 == 0 == len({0, 1} & set(s)) % 2 for s, h in m) and t.dimensions(m, xs, 16) == [4]
    lines = r.stdout.splitlines()[1:]; four = [l for l in lines if l.split(';')[2].strip() == '4']; assert len(lines) == 9 and [l.split(';')[0].strip() for l in four] == ['5', '5', '7', '7', '7'] and all('nothing else' in l for l in four[:2]) and '| **7** | 0; 0; 2, and 1; 1; 1, and 2; 0; 2 | **4** |' in PAGE and '| 5 | 3; 1; 1 | 2 |' in PAGE
def test_the_whole_list():
    """what stands with two letters turned, by the Standard Model's force: 112 ordinary changes as many as the other count says, five doublets, three coloured triples; matter as by hand"""
    r = subprocess.run([sys.executable, '-B', str(HERE/'whole_list_two.py')], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/'whole_list_two_out.txt').read_text(encoding='utf-8'); import whole_list_two as w
    n = lambda part, ordinary: sum(times*sum(W.values()) for what, times, W in w.the_list(ordinary) if what.startswith(part)); s = o.stands(2); assert (n('letters', True), n('places', True), n('letters', False), n('places', False)) == (64, 48, 65, 48) == tuple(sum(v for (part, p, d), v in s.items() if part == a and p == b) for a, b in (('letters', 'even'), ('places', 'even'), ('letters', 'odd'), ('places', 'odd')))
    assert '2 of letters and 3 of places\n' in r.stdout and '0 of letters and 3 of places\n' in r.stdout and w.kinds(w.letters(0, 1)) == {(1, '1', 2, -3): 1} and sum(w.colour(1, 1).values()) == 8 and sum(w.colour(2, 0).values()) == 6
def test_what_is_matter():
    """sm3's cases, main's own program: with the even half, with the letters' own changes, with a hand asked, and one folded direction; the page's table"""
    r = subprocess.run([sys.executable, '-B', str(HERE/'what_is_matter.py')], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/'what_is_matter_out.txt').read_text(encoding='utf-8')
    for row in ('| the even half of the letters, as things | five, none: four; five, four: two; **seven, two: four;** seven, four: two |', '| **all odd changes, the letters\' own as well** | **five, four: four;** seven, four: four |'): assert row in PAGE
    for case in ('[(5, 0, 4), (5, 4, 2), (7, 2, 4), (7, 4, 2)]', '[(5, 4, 4), (7, 4, 4)]', '[(4, 4, 2), (5, 0, 4), (5, 2, 4), (6, 4, 2), (8, 4, 2)]', '(5, 5, 4)', '{0: [4], 2: [4], 4: [2, 4]} ; states with two turned: 16'): assert case in r.stdout
def test_closed_sets():
    """sm2's step, main's own program: 76 closed sets of the letters' pieces, none of the closed sets that holds one is free of anomalies, the greatest free one is 48 states; the sizes that a piece brings, by hand for two of them"""
    import contextlib, io, re, runpy; said = io.StringIO()
    with contextlib.redirect_stdout(said): c = runpy.run_path(str(HERE/'closed_sets_two.py'), run_name='__main__')          # run once, and its tables kept
    said = said.getvalue(); assert said == (HERE/'closed_sets_two_out.txt').read_text(encoding='utf-8')
    last = said.splitlines()[-1]; assert "on all three directions): 76" in said and '((48, 0), 1)' in last and '((49' not in last; assert all(b == '0' for a, b in re.findall(r'\(\((\d+), (\d+)\)', last)) and max(int(a) for a, b in re.findall(r'\(\((\d+), (\d+)\)', last)) == 48
    bring = {(k, c['SIZE'][i]): sum(c['SIZE'][j]*(3 if c['PIECES'][j][0][0] == 'P' else 1) for j in c['close']({i})) for i, (k, _, V) in enumerate(c['PIECES'])}; assert bring['L0', 9] == 56 and bring['L3', 2] == 2 and bring['L3', 12] == 12
def test_how_many_numbers():
    """the two counting programs; the page's table; the opened seal; and the letters' own part of the count by another road, terms of order two: a pair for each kind and its opposite"""
    import hashlib; (sealed,) = (HERE/'sealed').glob('*.md'); assert hashlib.sha256(sealed.read_bytes()).hexdigest() in PAGE
    for f in ('numbers_two', 'laws_two'): r = subprocess.run([sys.executable, '-B', str(HERE/(f + '.py'))], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/(f + '_out.txt')).read_text(encoding='utf-8'), r.stderr[-400:]
    out = (HERE/'numbers_two_out.txt').read_text(encoding='utf-8'); assert all(('free %6d' % n) in out and ('**{:,}**'.format(n)) in PAGE for n in (20748, 27001, 23743, 28265)); import whole_list_two as w
    from collections import Counter; kinds = Counter()
    for what, times, W in w.the_list():
        for (d, name, tt, y), n in w.kinds(W).items(): kinds[(d, tt, abs(y), None if y else 'own', (name.endswith('bar') == (y > 0)) if d in (3, 6) else None)] += times*n
    assert sum(n*(n + 1)//2 if k[3] else n*n for k, n in kinds.items()) == 91            # terms of order two among the scalars: n(n+1)/2 for a real kind that is there n times, n^2 for a complex one
def test_the_plate():
    import plate_one_number as p; assert '\n'.join(p.svg()) + '\n' == (HERE.parent/'figures'/'exactly-one.svg').read_text(encoding='utf-8') and [(N, m) for N in p.ROWS for m in p.COLS if p.cell(N, m) == '1'] == [(4, 1), (4, 3), (5, 0), (5, 2)]
