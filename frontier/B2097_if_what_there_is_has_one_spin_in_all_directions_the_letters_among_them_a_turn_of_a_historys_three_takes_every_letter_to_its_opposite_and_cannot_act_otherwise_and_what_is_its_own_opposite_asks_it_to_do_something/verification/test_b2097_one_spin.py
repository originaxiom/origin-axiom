"""B2097: the program; theorem 1 by another road, through what the turn does to a product of letters written out; theorem 2 by counting signs; the seal."""
import functools, hashlib, itertools, pathlib, subprocess, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import one_spin as o
def test_the_program():
    r = subprocess.run([sys.executable, '-B', str(HERE/'one_spin.py')], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/'one_spin_out.txt').read_text(encoding='utf-8') and 'False' not in r.stdout
def test_products_of_letters():
    """start from what no letter is in, put k letters in, and turn: (-1)^k beside the start, for every product of five letters"""
    far, near, let = o.setting(4, 5); T = near[0] @ near[1] @ near[2]; put = [(let[2*a] + 1j*let[2*a + 1])/2 for a in range(5)]; take = [(let[2*a] - 1j*let[2*a + 1])/2 for a in range(5)]
    empty = np.eye(len(T), dtype=complex)
    for a in range(5): empty = empty @ (take[a] @ put[a])                                   # what is empty of every letter
    assert np.linalg.matrix_rank(empty) == len(T)//32
    for k in range(6):
        for s in itertools.combinations(range(5), k):
            fill = lambda w: functools.reduce(lambda u, a: put[a] @ u, s, w)
            assert np.allclose(T @ fill(empty), (-1)**k*fill(T @ empty)) and np.abs(fill(empty)).max() > 0
def test_odd_numbers():
    """three directions and m letters, the opposite and the turn: the same sign for a thing and its opposite just for odd m; and the volume with the letters' integral"""
    for N in range(2, 9):
        ok = [m for m in range(N + 1) if all((-1)**(p + 1 + sum(i < m for i in s)) == (-1)**(3 - p + 1 + sum(i < m for i in range(N) if i not in s)) for p in range(4) for r in range(N + 1) for s in itertools.combinations(range(N), r))]
        assert ok == [m for m in range(N + 1) if m % 2] == [m for m in range(N + 1) if (-1)**(3 + m) == 1]
def test_seal():
    (f,) = (HERE/'sealed').glob('*.md'); assert hashlib.sha256(f.read_bytes()).hexdigest() in PAGE
