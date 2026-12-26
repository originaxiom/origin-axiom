"""B2096: the program; opposites by hand; the second variation by its trace; the weights; the counts on the page."""
import itertools, pathlib, random, re, subprocess, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import what_costs as w
def test_the_program():
    r = subprocess.run([sys.executable, '-B', str(HERE/'what_costs.py')], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/'what_costs_out.txt').read_text(encoding='utf-8')
def test_opposites_by_hand():
    """a change obeys the rule for products, with the sign for odd things; the opposite of one letter to one does, the opposite of the others does not"""
    def is_change(M, parity):
        one = lambda s: np.eye(w.D)[w.IX[s]]; mult = {s: w.prod(s) for s in w.SETS}; val = lambda v: sum(x*mult[s] for s, x in zip(w.SETS, v) if abs(x) > 1e-12) + 0*np.eye(w.D)
        for a in range(5):
            for t in w.SETS:
                left = M @ (mult[(a,)] @ one(t)); right = val(M @ one((a,))) @ one(t) + (-1)**parity*mult[(a,)] @ (M @ one(t))
                if np.linalg.norm(left - right) > 1e-9: return False
        return True
    for k in range(5):
        x = w.B[k][0]; assert is_change(x, (k + 1) % 2) and is_change(x.T, (k + 1) % 2) == (k == 1), k
def test_second_variation():
    """by its trace: g anticommutes with half of what it does not commute with, so the costs of a kind add up to the sum of |{g, h}|^2 over an orthonormal set; and 9 + 55 + 0 cost nothing"""
    v = w.second_variation(); assert v == {0: {0.: 9, 4.: 1}, 2: {0.: 55, 2.: 12, 3.: 8, 4.: 15}, 4: {2.: 30}}; g = w.P[4] + w.T[4]
    for k, d in v.items():
        tot = sum(np.linalg.norm(g @ h + h @ g)**2/np.linalg.norm(h)**2 for x in w.B[k] for h in (x + x.T, 1j*(x - x.T))); assert abs(tot - sum(c*n for c, n in d.items())) < 1e-6
    assert '9 of the 10 of a letter to nothing' in PAGE and '**55 of the 90 of a letter to two.**' in PAGE and 'Around it 66 of the 130 directions cost something and 64 do not' in PAGE
def test_the_weights():
    """to nothing, two and four letters normalised by their motion; what is left of the weights does not see a stretch of all letters"""
    rng = random.Random(2)
    for _ in range(20):
        w0, w2, w3, w4, s = (rng.uniform(.2, 5) for _ in range(5)); left = lambda w0, w2, w3, w4: (1/(w0*w2), w3/(w0*w4), w3/w2**2); st = lambda k, x: x*s**(2*(k - 1)); assert np.allclose(left(w0, w2, w3, w4), left(st(0, w0), st(2, w2), st(3, w3), st(4, w4)))
    assert np.linalg.matrix_rank(np.array([[-1, -1, 0, 0], [-1, 0, 1, -1], [0, -2, 1, 0]])) == 3 and '| 5 |' in PAGE
