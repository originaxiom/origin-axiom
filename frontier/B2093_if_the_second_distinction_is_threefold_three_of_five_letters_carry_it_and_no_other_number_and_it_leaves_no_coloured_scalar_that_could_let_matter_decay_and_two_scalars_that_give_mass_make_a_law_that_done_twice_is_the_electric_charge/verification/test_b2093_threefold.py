"""B2093: the program; who can carry a phase; triality by hand on a few pieces; the two scalars; planted errors."""
import itertools, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import threefold as t
def test_the_program():
    r = subprocess.run([sys.executable, '-B', str(HERE/'threefold.py')], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/'threefold_out.txt').read_text(encoding='utf-8')
def test_who_carries_it():
    assert [t.carriers(5, n) for n in (2, 3, 4, 5, 6)] == [[2, 4], [3], [4], [], []]; w = complex(-.5, 3**.5/2); assert [m for m in range(1, 5) if abs(w**m - 1) < 1e-9] == [3]
def test_triality():
    """5 = 3 + 2; 10 = 3-bar, (3, 2), 1; 24 = 8 + 3 + 1 and (3, 2) with its opposite; the 45 has a doublet and an (8, 2)"""
    assert dict(t.pieces(1, False)) == {0: 2, 1: 3} and dict(t.pieces(2, False)) == {0: 1, 1: 6, 2: 3} and dict(t.pieces(1, True)) == {0: 12, 1: 6, 2: 6} and t.pieces(2, True)[0] == 2 + 16 and [t.left(e) for e in t.LISTS.values()] == [(112, 34), (129, 45), (113, 35)]
def test_the_two_scalars():
    b = t.bracket(t.H5, t.H45); assert b == {(1, 0): -1, (2, 1): -1, (4, 2): -1, (8, 3): 3} and not t.bracket(t.H5, t.H5) and not t.bracket(t.H45, t.H45); q = [-1, -1, -1, 3, 0]; assert sum(q) == 0
    wrong = dict(t.H45); k = next(k for k in wrong if k[1] == 3); wrong[k] = 1; assert t.bracket(t.H5, wrong) != b
