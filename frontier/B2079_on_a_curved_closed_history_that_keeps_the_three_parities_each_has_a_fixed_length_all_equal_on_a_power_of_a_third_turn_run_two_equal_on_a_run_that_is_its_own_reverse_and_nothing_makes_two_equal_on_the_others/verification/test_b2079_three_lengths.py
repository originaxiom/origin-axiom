"""B2079: the rule of which parities have the same length, from the words alone; main's lengths against the session's table; the page's tables against the outputs."""
import pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import parity_rule as rule
OUT = {m.group(1): [float(v) for v in m.groups()[1:]] for m in (re.match(r'(\w+)\s+volume ([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)$', l) for l in (HERE/'three_lengths_out.txt').read_text().splitlines()) if m}
SESSION = {r[0]: r for r in (l.split('\t') for l in (HERE/'session/three_lengths_final.tsv').read_text().splitlines()[1:]) if r[4] == 'hyperbolic'}
def same(run): v = OUT[run][1:]; return {1: 'all three', 2: 'two', 3: 'none'}[len(set(v))]
def test_the_word_says_which_are_equal():
    """Theorem 1 on every run whose lengths are computed: the word knows, and where it knows of no reason the lengths differ"""
    assert len(OUT) == 12 and all(rule.alike(r) == same(r) for r in OUT)
    assert [rule.alike(r) for r in rule.RUNS] == ['all three']*2 + ['two']*5 + ['none']*2
def test_every_reversal_is_one_exchange():
    """the parity argument of part b: on every odd run that keeps the parities each reversal has an odd number of letters (asserted inside alike), and there are both kinds"""
    seen = {rule.alike(r) for a in range(3, 12, 2) for r in rule.odd_runs(a)}; assert seen == {'all three', 'two', 'none'}
    w = 'LFFF'.replace('F', 'LP'); assert rule.order(w) == 2                      # a control: this one does not keep the three parities
def test_the_nine_are_all():
    """up to eleven adds: 13 unturned runs, the nine and four that are not curved; 47 that keep each parity, on 26 of which no reason holds"""
    R = [r for a in range(1, 12) for r in rule.odd_runs(a)]; U = [r for r in R if rule.cube(r.replace('F', 'LP')) == 1]; ring = lambda r, s: len(r) == len(s) and r in s + s
    assert (len(R), len(U), sum(rule.alike(r) == 'none' for r in R)) == (47, 13, 26); rest = [r for r in U if not any(ring(r, s) for s in rule.RUNS)]
    assert len(rest) == 4 and all(any(ring(r, s) for r in rest) for s in ('FFF', 'LLLLFFF', 'LLLLLLLLFFF', 'FFLLLLFLLLL'))
    assert min(len(r) for r in R if rule.alike(r) == 'none') == 9 and min(len(r) for r in U if rule.alike(r) == 'none') == 11
def test_main_and_the_session_agree():
    assert set(SESSION) == set(rule.RUNS)
    for r, s in SESSION.items():
        assert abs(OUT[r][0] - float(s[5])) < 2e-6 and all(abs(a - b) < 2e-6 for a, b in zip(OUT[r][1:], sorted(float(s[k]) for k in (6, 8, 10)))), r
def test_none_has_level_five():
    assert all(rule.level(r) != 5 for r in OUT) and rule.level('FFF') == 5 and [rule.level(r) for r in rule.RUNS] == [325, 1445, 485, 901, 1157, 2117, 4901, 1765, 1765]
def test_the_page_says_what_the_outputs_say():
    page = (HERE.parent/'FINDINGS.md').read_text()
    for r, v in OUT.items():
        if r == 'LLLFFFFLF': continue
        assert '| %s | %d | %d | %d | %.6f | %s |' % (' '.join(r), len(r), rule.trace(r), rule.level(r), v[0], ', '.join('%.6f' % x for x in v[1:])) in page, r
    assert 'there are 47 and not 13; 36 of them are curved, and not nine. On 26 of the 47, and on 22 of the curved,' in page
def test_one_length_again():
    """the shortest run again, if SnapPy is here"""
    import pytest; pytest.importorskip('snappy'); from three_lengths import lengths
    v, l = lengths('LFLFFFF'); assert abs(v - 8.260902) < 1e-5 and rule.alike('LFLFFFF') == 'two' and abs(l[0] - l[1]) < 1e-9 and abs(l[2] - 0.833469) < 1e-5
def test_how_many_are_curved():
    """by the rule read off the letters (B2080): three ticks with adds at every place, or five ticks and more; 36 of the 47 and 9 of the 13, and 22 of the 26 without a reason (agy-002, M146)"""
    def places(r): i = r.index('F'); w = r[i + 1:] + r[:i + 1]; return [len(x) + 1 for x in w.split('F')[:-1]]
    R = [r for a in range(1, 12) for r in rule.odd_runs(a)]; C = [r for r in R if len(places(r)) >= 5 or (len(places(r)) == 3 and min(places(r)) > 1)]
    assert (len(C), sum(rule.alike(r) == 'none' for r in C), sum(rule.cube(r.replace('F', 'LP')) == 1 for r in C)) == (36, 22, 9); ring = lambda r, s: len(r) == len(s) and r in s + s
    assert all(any(ring(r, s) for s in C) for r in OUT)
def test_the_reversal_keeps_the_closed_space():
    """the step that was missing: the four identities on the free group, and the map F on every way of reversing the odd runs of up to seven adds that keep the parities"""
    import reversal as rv
    assert all(rv.identities().values()); turn = lambda w: [w[i:] + w[:i] for i in range(len(w))]
    ways = [(U, V) for k in range(3, 8) for r in rule.odd_runs(k) for v in turn(r.replace('F', 'LP')) for U, V in rule.parts(v) if V]; assert len(ways) == 58 and all(rv.kept(U, V) for U, V in ways)
    assert not rv.kept('LLPLP', 'LP')                                             # a control: these two parts are not their own reverse
