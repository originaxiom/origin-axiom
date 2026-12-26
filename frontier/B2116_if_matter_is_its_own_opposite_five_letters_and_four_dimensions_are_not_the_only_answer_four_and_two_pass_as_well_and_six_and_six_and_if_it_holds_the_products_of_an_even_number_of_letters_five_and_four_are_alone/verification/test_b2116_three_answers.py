"""B2116: the program gives what is kept, and the page's table; the two theorems as rules of whole numbers; for five letters both readings are one; B2091 had the counter-example in its own output."""
import pathlib, sys
import pytest
np = pytest.importorskip('numpy')
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8'); OUT = (HERE/'which_numbers_out.txt').read_text(encoding='utf-8').splitlines()
import which_numbers as w
T, E = w.table(), w.even_half()
def test_the_kept_run_and_the_page():
    row = lambda name: {int(l.split('|')[0]): l.split('|')[1].strip() for l in OUT[OUT.index(next(x for x in OUT if x.startswith(name))) + 1:][:7]}
    a, b = row('letters |'), row('if matter is instead'); say = lambda v: ', '.join(map(str, v)) or 'none'
    assert a == {N: say(v) for N, v in T.items()} and b == {N: say(v) for N, v in E.items()}
    for N in T: c = [x.strip().strip('*') for x in next(l for l in PAGE.splitlines() if l.startswith('| %d |' % N) or l.startswith('| **%d** |' % N)).split('|')[1:4]]; assert c == [str(N), say(T[N]), say(E[N])], c
    assert [N for N, v in T.items() if len(v) == 1] == [4, 5, 6] and [N for N, v in E.items() if len(v) == 1] == [5] and all(T[N] == [2*N - 6] for N in (4, 5, 6))
def test_the_theorems_as_rules():
    """a field: N odd, all turned where four divides D and none elsewhere; N even, D = 2 N - 6 modulo eight, both turns. The sums: D at most 2 N - 6"""
    for N in range(3, 11):
        for D in range(2, 15, 2):
            assert w.fields(N, D) == (([1] if D % 4 == 0 else [0]) if N % 2 else ([0, 1] if (D - 2*N + 6) % 8 == 0 else [])), (N, D)
            for u in w.fields(N, D): assert w.sums(N, u, D) == bool(u and D <= 2*N - 6), (N, D, u)
def test_five_letters_are_one_way():
    """with five letters and four dimensions the half with an even number of letters, freely, is all that the field with all products and its own opposite holds"""
    import itertools
    q = [1, 1, 1, 1, -4]; even = sorted(sum(s) for k in (0, 2, 4) for s in itertools.combinations(q, k)); odd = sorted(-sum(s) for k in (1, 3, 5) for s in itertools.combinations(q, k)); assert even == odd and len(even) == 16
def test_it_was_in_the_folder():
    out = (next((ROOT/'frontier').glob('B2091_*'))/'verification'/'one_turn_out.txt').read_text(encoding='utf-8'); assert '4 letters  0 none  1* 2  2 none  3* 2  4 2' in out
