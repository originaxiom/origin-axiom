"""B2089: the counts in the language of books, by the program and in part by hand; the laws beside d; the states that can have no mass; the plate; the seals."""
import hashlib, pathlib, subprocess, sys
from math import comb
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import numbers_in_books as nb, laws_beside_d as lb
def same(name): r = subprocess.run([sys.executable, '-B', str(HERE/(name + '.py'))], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/(name + '_out.txt')).read_text(encoding='utf-8'); return r.stdout
def test_in_books():
    assert [w for w in (sum(c.values()) for c in nb.R.values())] == [1, 5, 10, 10, 5, 24, 40, 45, 15] and nb.table(False) == [23, 4, 1693, 2546, 2618, 3726] and all(x in PAGE for x in ('1,693', '2,618', '2,546', '3,726')); same('numbers_in_books')
def test_by_hand():
    """plain: 2 + 30 + 9 - 18; order two of the list with real neutral ones: 24, 40, three 5, three 10, three neutral; order three: neutral cubed, neutral times squares, and the eight kinds left"""
    assert 2 + 2*15 + (2 + 2 + 5) - (9 + 9 + 1 - 1) == 23 and 2 + 2*6 - (27 - 17) == 4
    two = 1 + 1 + 9 + 9 + comb(4, 2); three = comb(5, 3) + 3*(two - comb(4, 2)) + 1 + 9 + 9 + 2 + 2*9 + 2*18 + 2*9 + 2*3; assert (two, three) == (26, 169) and 2 + 12 + 2*126 + 26 + 169 + 1281 - (27 + 9 + 9 + 1 + 3) == 1693
def test_beside_d():
    out = same('laws_beside_d'); a, b, c = 2, 3, 7; assert len(lb.O) == 65 and len(lb.Ev) == 64 and lb.count('', lb.diag(a, b, c, -(a + b + c)), False) == (2, 3) and lb.count('', {}, False) == (45, 65) and 'always nothing: True' in out
def test_a_bracket_is_a_law():
    """a letter to two letters, done twice, is Jacobi: nothing for so(3), and not nothing for a bracket that fails it"""
    so3 = lb.law({(0, 1): {2: 1}, (1, 2): {0: 1}, (2, 0): {1: 1}}); bad = lb.law({(0, 1): {2: 1}, (2, 3): {4: 1}, (0, 3): {0: 1}}); assert not lb.br(so3, so3) and lb.br(bad, bad)
def test_the_one_bracket():
    """the brackets in which one letter turns the others and colour and the electric charge are left alone: the turned numbers are alike on the colours and add up to nothing"""
    q = (-1, -1, -1, 3, 0); found = [d for d in ((x, x, x, y) for x in range(-3, 4) for y in range(-9, 10)) if sum(d) == 0 and any(d)]; assert all(d[3] == -3*d[0] for d in found) and sum(q) == 0 and not lb.br(lb.diag(1, 1, 1, -3), lb.diag(1, 1, 1, -3))
def test_no_mass():
    out = same('what_has_no_mass'); assert '12 + 45 = 57' in out and 'without it 0' in out and 'so 16 come with it' in out and 3 + 9 + 4 + 2 + 1 == 19 and 24 + 48 + 112 == 184
def test_plate_and_seals():
    import plate_the_numbers as p; assert '\n'.join(p.svg()) + '\n' == (HERE.parent/'figures'/'how-many-numbers.svg').read_text(encoding='utf-8') and p.values() == [19, 23, 1693, 2546, 2618, 3726, 4, 0, 2, 3]
    for f, h in (('HOW_MANY_NUMBERS_STAY_FREE.md', '05589d86993b203d212fe379b1c2dfe3dac60507078618a969fbc3f4a995fd21'), ('WHAT_STAYS_LIGHT_AND_WHOSE_NUMBERS_THEY_ARE.md', 'ff428301136410eacc93df7db62845036c5e7a646429b3c2671b11a3fe7e4a88'), ('THE_LAWS_NEAR_D.md', '2b290a46cb5a7a25729b5505bbad8538fc80c301e6bdf17c1aaab74ef3077a8c'), ('A_WAY_FROM_THE_ONE_LANGUAGE_TO_THE_OTHER.md', 'e8a01f9e195c0f3ca8c08fc685b437cc13ffb8453e631fe7a82e4d36d38278f7')): assert hashlib.sha256((HERE/'sealed'/f).read_bytes()).hexdigest() == h and h in PAGE
