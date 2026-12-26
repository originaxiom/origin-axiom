"""B2080: three ticks and any further adds, exactly; the count of waves on curved histories; the numbers of the two waves; the page against its outputs."""
import hashlib, pathlib, re, sys
import pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import three_ticks as tt
PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
def test_the_two_relations_by_hand():
    """Theorem 1, the space: for each m the relations are v v = (y x^m)^2 and v^-1 y v = y x^m, and the level is the odd part of m^2 + 1"""
    for m in range(2, 15): h = tt.by_hand(m); assert tt.level('L'*(m - 2) + 'FFF') == tt.odd(m*m + 1) and tt.trace('L'*(m - 2) + 'FFF') == 2*m
    with pytest.raises(AssertionError): assert tt.H('LFFLF') == {'x': 'yxxxyxx', 'y': 'xyxx'}          # a control: another run of three ticks has other relations
def test_level_five_is_there_twice():
    assert [m for m in range(2, 20001) if tt.odd(m*m + 1) == 5] == [2, 3]
def test_without_the_line_it_is_the_disc():
    """as many homomorphisms to permutations as the group of the disc has, and not as many as that of a disc with another turn inside"""
    for m, n in ((2, 3), (2, 4), (3, 3), (3, 4), (4, 4), (5, 4)): a, b = tt.pair(m, n); assert a == b, (m, n)
    assert tt.pair(3, 4)[0] != tt.homs(['TT', 'xx', 'rr', 'TxrXTr'], 4, 'r')
def test_the_surface_can_be_built():
    """for m > 2 and each distance of the two turning points beyond a least one the relations of the disc hold, with r a mirror, and the shift grows with the distance: one free shape"""
    for m in (3, 4, 5, 8):
        L = [tt.built(m, s) for s in (2.5, 3, 3.5, 4)]; assert all(e < 1e-9 and tr > 2 and det < 0 for e, tr, det in L) and all(a[1] < b[1] for a, b in zip(L, L[1:]))
    assert tt.built(3, .1)[1] < 2                        # a control: too near, and T x is a turn and no shift
def test_two_places_two_pieces():
    """Theorem 1b: the group of the closed two-sided space, and the group of two pieces with a torus in common, have as many homomorphisms to permutations; a wrong power has not"""
    for a, b in ((1, 1), (2, 1), (2, 2), (3, 2), (2, 3), (5, 2)): got, told = tt.two_places(a, b); assert got == told, (a, b)
    assert tt.two_places(2, 2)[0] != tt.two_places(3, 2)[1]
def test_the_line_and_the_crystal():
    """the line can change in one way, its length; on F F F so can each edge; of the 24 numbers of a field with a direction the crystal's turns keep three, all of degree one"""
    assert all(tt.h1(tt.relations('L'*(m - 2) + 'FFF'), {'x': 1, 'y': -1, 'T': -1}) == 1 for m in range(2, 12))
    assert [tt.h1(tt.relations('FFF'), {g: tt.SIGNS[g][k] for g in 'xyT'}) for k in range(3)] == [1, 1, 1] and tt.kept() == [0, 3, 0, 0]
    with pytest.raises(AssertionError): tt.h1(tt.relations('FFFFF'), {'x': 1, 'y': -1, 'T': -1})          # a control: five ticks keep no such line
def test_the_shape_is_held_and_the_size_is_not():
    """section 6, point 5: no half-turn and not minus one has a trace on the 24 numbers; there are more fermions than bosons; equal edges are where the sum has no slope and curves up both ways"""
    import what_holds_the_shape as w
    assert [w.trace24(d) for d in ((1, -1, -1), (-1, 1, -1), (-1, -1, 1), (-1, -1, -1))] == [0]*4 and w.trace24((1, 1, 1)) == 24 and w.FERMIONS > w.BOSONS
    f, e = w.box(0, 0, 8), .05; assert abs(w.box(e, 0, 8) - w.box(-e, 0, 8)) < .05*(w.box(e, 0, 8) - f) + 1e-2*f*e and all(w.box(*p, 8) > f for p in ((e, 0), (-e, 0), (0, e), (0, -e), (e, -e), (e, e), (.7, -.2), (-.5, .9)))
def test_with_the_turns_the_sign_is_the_other_way():
    """section 6, point 5, corrected: the shifts alone push, all motions together pull; three copies are too few by far; equal edges are not the least"""
    import with_the_turns as t; assert t.energy(1, 1, 1) < 0 and t.energy(1, 1, 1, parted=True) < 0 and t.energy(1, 1, 1, twice=True) < 0 and 3*256*t.shifts(1, 1, 1) - (24*5 + 14)*t.shifts(1, 1, 1) > 0
    assert [next(n for n in range(60) if t.energy(1, 1, 1, families=n, parted=p) > 0) for p in (False, True)] == [20, 7] and t.energy(1.2, 1/1.2, 1) < t.energy(1, 1, 1)
def test_which_are_curved():
    """the rule read off the letters, on the committed list of all odd histories of up to ten adds; two of them made again if SnapPy is here"""
    import which_curved as wc
    L = (HERE/'which_curved_out.txt').read_text().splitlines(); assert L[-1] == '124 histories, 0 against the rule'
    got = {l.split()[0]: l.split()[-1] != 'no' for l in L[:-1]}; assert set(got) == {r for n in range(1, 11) for r in wc.runs(n)} and all(wc.rule(r) == v for r, v in got.items()) and '124 odd histories of up to ten adds' in PAGE
    assert [wc.places(r) for r in ('F', 'LFFF', 'LFLFF', 'LLFLFLF')] == [[1], [1, 1, 2], [2, 1, 2], [2, 2, 3]]
    pytest.importorskip('snappy'); assert wc.met('LFLFF') == 0 and abs(wc.met('LFLFLF') - 5.33349) < 1e-4
def test_how_many_waves():
    rows = [re.match(r'(\w+)\s+(odd|EVEN)\s+volume ([\d.]+)\s+with space-time: (\d)\s+\((\S+) over (\S+)\)\s+with the motions: (\d)', l).groups() for l in (HERE/'how_many_out.txt').read_text().splitlines()]
    assert len([r for r in rows if r[1] == 'odd']) == 14 and all((r[3], r[6]) == ('2', '0') and float(r[4]) > 1e8*float(r[5]) for r in rows if r[1] == 'odd') and [r[3] for r in rows if r[1] == 'EVEN'] == ['0']
def table():
    out = {}
    for l in (HERE/'two_waves_out.txt').read_text().splitlines():
        m = re.match(r'\s+(\w+) \| one wave ([\d.]+) to ([\d.]+) \| both together ([\d.]+) \| both, least and greatest against the mean ([\d.]+) to ([\d.]+)', l)
        if m: out.setdefault(m.group(1), []).append(m.groups()[1:])
    return out
def test_the_numbers_hold_still_and_are_on_the_page():
    """two orders of the expansion agree; no number is 1; the page's table is the output's"""
    T = table(); assert len(T) == 10 and all(len(v) == 2 for v in T.values())
    for run, (a, b) in T.items():
        assert abs(float(a[2]) - float(b[2])) < 5e-4 and float(b[2]) > 1.006 and float(b[0]) > 1.01, run
        line = next(l for l in PAGE.splitlines() if l.startswith('| %s |' % ' '.join(run))); assert b[2] in line and b[0] in line and '| %d |' % tt.level(run) in line and '%.2f to %.2f' % (float(b[3]), float(b[4])) in line; assert tt.level(run) != 5
def test_five_ticks_again():
    """the waves and the number of five ticks, made again if SnapPy is here"""
    pytest.importorskip('snappy'); import how_many as hm, two_waves as tw
    M, G, S = hm.structure('FFFFF'); assert hm.h1(G.generators(), G.relators(), {k: hm.space_time(m) for k, m in S.items()}, 4)[0] == 2
    n = tw.numbers(tw.Space('FFFFF'), 12, 5, 8); assert n['low'][1] < n['low'][2]/50 and abs(n['one'][0] - 1.01365) < 4e-4 and abs(n['one'][1] - 1.01365) < 4e-4 and abs(n['both'] - 1.00662) < 3e-4 and n['trace'] < 1e-6
def test_the_seals():
    """main's notes are the ones whose hashes stood in the record before the blind answer"""
    H = {'FREE_LENGTHS_OF_THREE_TICKS.md': '4e6b3c71ab499db93c3135960ce56c3727280f931e4354d1352205ea127fd2eb', 'THREE_FREE_LENGTHS.md': 'bb6996dc51a2ef28d25c3849f9029cdfd7c1c33d8b2f118d7ca9b339b362af6b',
         'MATTER_IS_WHAT_CAN_BE_DONE.md': '41d0f204d00bca1085e05b6ac20fbfa4869c02ea9181ec4718e6f06e5e5ad4bf', 'TWICE_IS_NOTHING.md': '8bf5b0a89ef89ef28eeeea45f7b3ba1ef3452568f50877d13699ca8a6de4f6d3',
         'EMPTY_SPACE_AND_THE_LIST.md': 'adb7781016d14a3dcd19e9b4b2c02dd2b9089c14f1ac6ae4ec8a4c762c9141fa',
         'WHICH_ARE_CURVED.md': '46cdb174215016879de2b15a14fd9f3ecd088ef5f7dc1aa96f8ba9a141039982'}
    assert all(hashlib.sha256((HERE/'sealed'/f).read_bytes()).hexdigest() == h for f, h in H.items())
def test_empty_space_with_a_constant():
    """section 4: the sign of the constant goes with the history, and without the word flat three ticks is not alone (agy-002, M147)"""
    import empty_space as es
    B = {k: es.beside(c) for k, c in es.KINDS.items()}; round_, flat, curved, product_ = B.values()
    assert round_[2] > 0 and flat[1:] == (0, 0) and curved[2] == -5 and curved[1] == es.Q(-2, 3) and product_ is None and '| **16 choices and 1 whole number** | | 15 or 16, and none | **18, and none** |' in PAGE
def test_the_two_kinds_that_the_proof_had_passed_over():
    """sm2, M38: the disc's group < T, x, r | TT, x^m, rr, (T x) r = r (T x) > has no first cohomology with the plain sign, nor with the line's; and a differential odd at the two half-turns has too few poles"""
    for m in range(2, 12): assert [tt.h1(['TT', 'x'*m, 'yy', 'TxyXTY'], {'x': 1, 'y': 1, 'T': s}) for s in (1, -1)] == [0, 0]          # r written as y
    assert tt.h1(['TT', 'xx', 'yy'], {'x': -1, 'y': -1, 'T': -1}) == 2                        # a control: three half-turns alone, set out along a line
    assert 2*(-1/2) + 2*(-1) > -4 and 4*(-1) == -4 and '-3 in all, and it needs -4' in PAGE and '**a change of the history has no charge.**' in PAGE
def test_the_three_lengths():
    """M67 and M174: they run, on the argument's list and with B2101's scalars; and what a table of traces says is light has to be what is light"""
    import do_the_lengths_rest as t
    assert [t.light(x) for x in (t.force(False), t.force(True), t.GRAV, t.matter(3), t.scalars((33, 0), (0, 32), -1), t.scalars((33, 0), (0, 32), 1))] == [48, 24, 5, 96, 130, 0]
    how = {n: t.rest(t.BARE() - s if c is None else c, starts=3)[0] for n, c, s in t.CASES}; assert [n for n in how if how[n] == 'rests'] == ['the same, without the mirrors', 'thirteen', 'the 33 on the volume, letters not turned', 'all 65 on the volume, letters not turned']
    assert 'it rests at 0.942, 0.730, 1.454' in (HERE/'do_the_lengths_rest_out.txt').read_text(encoding='utf-8') and 'thirteen rest at 0.942, 0.730 and 1.454' in PAGE
