"""B2096: the program; opposites by hand; the second variation by its trace; the weights; what books have for the same fields; the trap of the places."""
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
def test_what_books_have():
    """for the force and the letters' three kinds alone 36, for the plain force and its 5 alone 3 (the SM seat, M117), by B2089's program"""
    import importlib.util; f = next((HERE.parent.parent).glob('B2089_*'))/'verification'/'numbers_in_books.py'; s = importlib.util.spec_from_file_location('nib_b2096', f); n = importlib.util.module_from_spec(s); s.loader.exec_module(n)
    assert n.count('', {}, {}, {'5bar': 1, '45': 1, '15bar': 1}, 0, False) == 36 and n.count('', {}, {}, {'5': 1}, 0, False) == 3 and '| **36** | 3 |' in PAGE
def test_the_trap_of_the_places():
    """every odd change of places leaves d standing, however it varies: polynomials in three places, exact"""
    def pm(a, b, c=1):
        out = dict(a)
        for k, v in b.items(): out[k] = out.get(k, 0) + c*v
        return {k: v for k, v in out.items() if v}
    def mul(a, b):
        out = {}
        for k, v in a.items():
            for l, w in b.items(): m = tuple(i + j for i, j in zip(k, l)); out[m] = out.get(m, 0) + v*w
        return {k: v for k, v in out.items() if v}
    diff = lambda f, i: {tuple(e - (j == i) for j, e in enumerate(k)): v*k[i] for k, v in f.items() if k[i]}
    def wedge(a, b):
        out = {}
        for s, f in a.items():
            for u, g in b.items():
                if not set(s) & set(u): l = s + u; c = (-1)**sum(l[i] > l[j] for i in range(len(l)) for j in range(i + 1, len(l))); k = tuple(sorted(l)); out[k] = pm(out.get(k, {}), mul(f, g), c)
        return out
    def d(a):
        out = {}
        for s, f in a.items():
            for i in range(3):
                if i not in s: k = tuple(sorted((i,) + s)); out[k] = pm(out.get(k, {}), diff(f, i), (-1)**sum(j < i for j in s))
        return out
    def put_in(K, a):
        out = {}
        for i in range(3):
            c = {tuple(j for j in s if j != i): {k: v*(-1)**s.index(i) for k, v in f.items()} for s, f in a.items() if i in s}
            for k, v in wedge(K[i], c).items(): out[k] = pm(out.get(k, {}), v)
        return out
    add = lambda a, b, c: {k: pm(a.get(k, {}), b.get(k, {}), c) for k in set(a) | set(b)}; rng = random.Random(6); poly = lambda: {tuple(rng.randrange(3) for _ in range(3)): rng.randrange(-4, 5) or 1 for _ in range(3)}
    for _ in range(6):
        K = [{(j,): poly() for j in range(3)} for _ in range(3)]; change = lambda a: add(put_in(K, d(a)), d(put_in(K, a)), -1); some = False
        for a in ({(): poly()}, {(0,): poly(), (2,): poly()}, {(0, 1): poly()}):
            assert not any(add(d(change(a)), change(d(a)), 1).values()); some |= any(change(a).values())
        assert some
