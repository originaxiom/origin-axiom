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
def test_what_it_hangs_on():
    """sm3's reading: the ways the turn has; every letter over and none differ by half a turn in each letter's plane; when a thing is its own opposite, by signs and by the square of a product; names alone; waves on three ticks"""
    import its_own_opposite as w; r = subprocess.run([sys.executable, '-B', str(HERE/'its_own_opposite.py')], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/'its_own_opposite_out.txt').read_text(encoding='utf-8')
    assert [w.thing(3, N)[0] for N in range(1, 7)] == [1, 1, -1, -1, 1, 1] and all(w.thing(3, N)[1] == -w.thing(3, N)[0] and w.thing(3, N)[3] == -w.thing(3, N)[2] for N in range(1, 9)) and [w.thing(k, 5)[0] for k in (1, 3, 5, 7)] == [-1, 1, 1, -1] and w.thing(3, 5)[3] == 1
    assert all(o.own_opposite(4, N)[0] == (w.thing(3, N)[0] == 1) for N in range(1, 7)) and w.waves() == (0, 1, 3) and all(w.names(N) == [m for m in range(N + 1) if m % 2] for N in range(1, 8)) and all(w.none_over(N) for N in (1, 2, 3)) and w.free(1) == (4, 2, 1)
    for s in ('| the least thing with a spin in all directions is its own opposite | truly | truly | up to a sign | up to a sign | **truly** | truly |', '| with the history\'s own spin beside | up to a sign | up to a sign | truly | truly | **up to a sign** | up to a sign |'): assert s in PAGE
