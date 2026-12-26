"""B2098: the two programs; theorem 1 by counting signs; theorem 2 on exchanged letters; theorem 3 for odd orders; the first and the third way's matter are one; the table of what stands with a sign."""
import itertools, pathlib, subprocess, sys
from collections import Counter
import pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import a_field_behind_it as f, with_the_sign as w
@pytest.mark.parametrize('name', ['a_field_behind_it', 'with_the_sign', 'what_is_carried', 'the_tick_and_its_signs', 'three_to_make_one', 'the_sign_is_taken_up'])
def test_the_programs(name):
    r = subprocess.run([sys.executable, '-B', str(HERE/(name + '.py'))], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/(name + '_out.txt')).read_text(encoding='utf-8')
def test_when_all_that_is_left_is_odd():
    for N in range(1, 7):
        for m in range(N + 1):
            for S in ([s for k in range(N + 1) for s in f.sub(N, k)], [s for k in range(0, N + 1, 2) for s in f.sub(N, k)]):
                assert all(p == 1 for *_, p in f.waves(m, N, S)) == all((-1)**sum(i >= N - m for i in s) == (-1)**len(s) for s in S)
    assert [m for m in range(6) if all(p for *_, p in f.waves(m))] == [5] and [m for m in range(6) if all(p for *_, p in f.waves(m, 5, [s for k in (0, 2, 4) for s in f.sub(5, k)]))] == [0, 5]
def test_the_charges_that_take_one_letter_away():
    """what a multiplet has of a charge less its opposite does not change under an exchange of letters; a family has the charge once and its opposite never; so the turn's signs on them are alike just for none or all"""
    fam = f.family(); away = [f.charge([i], 5, -1) for i in range(5)]; assert all(fam[q] == 1 and fam[tuple(-x for x in q)] == 0 for q in away)
    for shape in [(1,), (2,), (1, 1), (2, 1), (1, 1, 1), (3,), (2, 1, 1), (1, 1, 1, 1), (2, 2, 1)]:
        W = Counter()
        for v, n in f.weights(shape, 5).items(): W[tuple(x - v[-1] for x in v[:-1])] += n
        assert len({W[q] - W[tuple(-x for x in q)] for q in away}) == 1
    assert [m for m in range(6) if len({(-1)**(i >= 5 - m) for i in range(5)}) == 1] == [0, 5] == [m for m in range(6) if f.can(m)[1]]
def test_the_first_and_the_third_way_have_one_field():
    """the even half with no letter turned, and all products with all letters turned, half of them told by the opposite"""
    half = [s for k in (0, 2, 4) for s in f.sub(5, k)]; first = f.waves(0, 5, half); third = [x for x in f.waves(5) if len(x[0]) % 2 == 0]; assert first == third
    other = [x for x in f.waves(5) if len(x[0]) % 2]; assert sorted((tuple(i for i in range(5) if i not in s), -h) for s, h, _ in other) == sorted((s, h) for s, h, _ in third)
def test_odd_orders():
    for n in (1, 3, 5, 7, 9):
        for a in itertools.combinations_with_replacement(range(1, 2*n, 2), 5):
            r = f.axis(a, n); assert all((d if len(s) % 2 else u) == 0 for s, (u, d) in r.items())
def test_with_the_sign():
    m = w.matter(); tot = Counter(); [tot.update({s: n}) for (s, p, h), n in m.items()]; assert set(tot.values()) == {3} and len(tot) == 32 and all(h == (1 if len(s) % 2 == 0 else -1) for (s, p, h) in m)
    assert {p: n for (s, p, h), n in m.items() if s == ()} == {1: 3} and {p: n for (s, p, h), n in m.items() if s == (0, 3)} == {1: 2, 3: 1}
    rows, z = w.changes(), w.w; assert sum(sum(W.values()) for *_, W in rows) == 129 and [(p, k) for p, k, W in rows for (d, _, t, y), n in z.kinds(W).items() if d == 1 and t == 2 and abs(y) == 3 for _ in range(n)] == [(1, 0), (1, 2)] and [(p, k) for p, k, W in rows for (d, _, t, y), n in z.kinds(W).items() if d == 3 and t == 1 and abs(y) == 2 for _ in range(n)] == [(3, 0), (3, 2)]
    assert {N: f.dimensions(N, 24) for N in (3, 5, 7, 9)} == {3: [], 5: [4], 7: [4, 8], 9: [4, 8, 12]} and '129 changes, once each' in PAGE and 'add up to 96' in PAGE
def test_what_sm3_has_shown():
    """one family with doubled charges; the waves with one direction and with two, with an axis and without; sixty ways of 243; an even number of points hears a sign"""
    import what_is_carried as c; sizes, net = c.the_five_multiplets(); assert sizes == [10, 50, 5, 15, 45] and net == {tuple(2*x for x in q): n for q, n in f.net(f.family()).items()} and c.cubes(net) == [0, 0]
    total = lambda what, k, t, axis: sum(c.waves(what, k, t, axis)); assert [total(x, 0, 0, False) for x in c.CARRIED] == [1, 3, 9, 6, 3] and all([total(x, k, t, True) for t in range(3)] == [n]*3 for x, n in (('one direction', 1), ('two directions', 3), ('two without order', 2), ('an area', 1)) for k in (0, 1))
    assert all(len({p % 2 for p, n in enumerate(c.waves('two directions', k, t, True)) if n}) == 1 for k in (0, 1) for t in range(3)) and [c.signs(x)[0] for x in ('the box', 'the box with one screw', 'three ticks')] == [8, 4, 2]
    assert all(n % 2 == 0 for x in ('the box', 'the box with one screw', 'three ticks') for n in c.signs(x)[1]) and sorted(c.signs('three ticks')[1]) == [0]*4 and sorted(c.signs('the box')[1]) == [0] + [4]*7
def test_the_tick_takes_the_three_signs_in_a_ring():
    """and every run with an odd trace does; a direction and a sign are there three times on the tick closed flat; the thirds on the three letters leave two doublets and no coloured triple"""
    import the_tick_and_its_signs as k; assert k.on_signs(k.run('LP')) == (3,) and k.on_signs(k.run('LP'*3)) == (1, 1, 1) and k.on_signs(k.run('LLP')) == (1, 2)
    assert [k.waves(k.signs, 0, t) for t in range(3)] == [(0, 3)]*3 and [k.waves(k.signs, 1, t) for t in range(3)] == [(3, 0)]*3 and [k.waves(k.one, 0, t) for t in range(3)] == [(0, 1)]*3
    assert k.letters((1, 1, 1, 3, 3)) == (45, {'doublets': 2, 'triples': 0, 'with the colour of a quark': 0})
def test_on_the_tick_it_takes_three():
    """the three kinds of a plain field: together a family for each of the sixty ways, and the conditions have rank two"""
    import three_to_make_one as m; ways = [w for w in itertools.product(range(3), repeat=5) if sorted(w.count(v) for v in set(w)) == [2, 3]]; assert len(ways) == 60 and all(m.conditions(w) == (2, True) for w in ways)
    assert m.names((1, 1, 1, 0, 0)) == [['L', 'e', 'n'], ['d', 'u'], ['Q']] and all(sorted(s for j in range(3) for s in m.stands(w, j)) == sorted(s for k in (0, 2, 4) for s in itertools.combinations(range(5), k)) for w in ways[:9])
def test_the_own_spin_takes_a_sign_up():
    """sm3's correction: with the own spin beside, the ring of three signs is the three plain kinds, and a direction with it nine plain fields; and main's sealed note is the one that was public by its hash"""
    import hashlib, numpy as np, the_sign_is_taken_up as u; assert u.falls_into(lambda g: 1) == [1, 0, 0] and u.falls_into(lambda g: np.trace(u.ring(g))) == [1, 1, 1] and u.falls_into(lambda g: np.trace(u.turned(g))*np.trace(u.ring(g))) == [3, 3, 3]
    assert all(u.same(u.inv(x) @ q @ x, u.sign(q, a)*q) for a, x in enumerate(u.units) for q in u.EIGHT) and len(u.TWENTY_FOUR) == 24
    (n,) = (HERE/'sealed').glob('*.md'); assert hashlib.sha256(n.read_bytes()).hexdigest() in PAGE
