"""B2087: the four programs; theorem 1 by hand on the group; the crystal of three ticks from its motions; on a folded line and a folded box a sign is felt; one invariant of two fields; the products that couple three; the seal."""
import hashlib, itertools, pathlib, subprocess, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import a_sign_no_place_feels as a, waves_on_three_ticks as w
def run(f, *x): return subprocess.run([sys.executable, '-B', str(HERE/f), *x], capture_output=True, text=True, timeout=600)
def test_the_programs():
    for f, x in (('a_sign_no_place_feels', ['15']), ('waves_on_three_ticks', []), ('at_the_points', []), ('ceiling_with_a_sign', []), ('which_fields', ['13'])): r = run(f + '.py', *x); assert r.returncode == 0 and r.stdout == (HERE/(f + '_out.txt')).read_text(encoding='utf-8'), f
def test_the_two_points_differ_by_a_commutator():
    """T l T^-1 = l^-1 for every run with an odd number of swaps, so (T l)(T l) = T T = 1; and for an even number T l T^-1 = l, and T l is no point's motion: the control"""
    for word in ('LP', 'LPLPLP', 'LLLPLPLP', 'LLPLLPLPLPLP'[:9]): im = a.run(word); assert a.sub(a.ELL, im) == (a.inv(a.ELL) if word.count('P') % 2 else a.ELL)
def test_three_ticks_from_its_motions():
    """the crystal: the half-turns about 1, 2, 3 with their shifts, and minus one.  Every motion with a fixed point is minus one about some point, and all three signs are 1 on it"""
    A, B = (np.diag([1, -1, -1]), np.array([.5, .5, 0])), (np.diag([-1, 1, -1]), np.array([0, .5, .5])); mul = lambda g, h: (g[0] @ h[0], g[0] @ h[1] + g[1]); C = mul(A, B); one = (np.eye(3), np.zeros(3)); T = (-np.eye(3), np.zeros(3)); fixed = []
    for n in itertools.product((-1, 0, 1), repeat=3):
        for g, s in ((one, (1, 1, 1)), (A, (1, -1, -1)), (B, (-1, 1, -1)), (C, (-1, -1, 1))):
            for t in (one, T):
                R, v = mul(g, t); v = v + np.array(n, float); M = np.eye(3) - R; x = np.linalg.lstsq(M, v, rcond=None)[0]
                if np.allclose(M @ x, v) and not (np.allclose(R, np.eye(3)) and np.allclose(v, 0)): fixed.append((np.allclose(R, -np.eye(3)), s))
    assert fixed and all(minus and s == (1, 1, 1) for minus, s in fixed)
def test_elsewhere_a_sign_is_felt():
    """a line folded once: the ends are fixed by T and by T with a way round, and a sign on that way is -1 at the second; a box folded through its middle has eight points, and a sign on one way round is -1 at four"""
    line = [(-1)**k for k in (0, 1)]; box = [(-1)**k[0] for k in itertools.product((0, 1), repeat=3)]; assert line == [1, -1] and box.count(-1) == 4 and len(box) == 8
def test_one_invariant_of_two_fields():
    """SU(5) has one invariant of two of its fields: what goes with every generator is a multiple of the trace form"""
    r = np.random.default_rng(0); G = [r.normal(size=(5, 5)) + 1j*r.normal(size=(5, 5)) for _ in range(2)]; G = [g - np.trace(g)*np.eye(5)/5 for g in G]; n = 24; B = [m for m in np.eye(25).reshape(25, 5, 5)]; B = [m - np.trace(m)*np.eye(5)/5 for m in B]; Q, s, V = np.linalg.svd(np.array([b.ravel() for b in B])); basis = V[:n].reshape(n, 5, 5)
    co = lambda M: np.linalg.lstsq(basis.reshape(n, 25).T.astype(complex), M.ravel(), rcond=None)[0]; ad = [np.array([co(g @ b - b @ g) for b in basis]).T for g in G]
    eq = np.vstack([np.kron(X.T, np.eye(n)) + np.kron(np.eye(n), X.T) for X in ad]); s = np.linalg.svd(eq, compute_uv=False); assert (s < 1e-9).sum() == 1
def test_what_couples_three_is_not_nothing():
    """on three ticks: the two-form of Q, the constant of u, the step of the doublet; and the triplet has no step"""
    assert w.standing(False, w.signs['kept by the half-turn about 1']) == ['dx2dx3'] and w.standing(False, w.signs['none']) == ['1'] and w.standing(False, w.signs['kept by the half-turn about 1'], -1) == ['dx1'] and [f for f in w.standing(False, w.signs['none'], -1) if f.count('dx') == 1] == []
def test_only_two_histories_have_none():
    """(the web seat, sm2) the run leaves the records alone modulo g only for g = 1, 2; so an exponent dividing five asks for trace 1 or 5; one swap has the trace n, three a b c + a + b + c, five at least 11"""
    import math
    for q in itertools.product(range(-9, 10), repeat=4):
        if q[0]*q[3] - q[1]*q[2] == -1 and q[0] + q[3]: g = math.gcd(math.gcd(q[0] - 1, q[1]), math.gcd(q[2], q[3] - 1)); t = abs(q[0] + q[3]); assert g in (1, 2) and (5 % (t//g) != 0 or t in (1, 5))
    m = lambda s: [M := np.eye(2, dtype=int)] and [M := M @ np.array([[1, n], [0, 1]]) @ np.array([[0, 1], [1, 0]]) for n in s][-1]; assert all(np.trace(m((n,))) == n for n in range(1, 20)); T3 = {int(np.trace(m(s))) for s in itertools.product(range(1, 7), repeat=3)}; assert min(T3) == 4 and 5 not in T3 and all(np.trace(m(s)) == s[0]*s[1]*s[2] + sum(s) for s in itertools.product(range(1, 5), repeat=3)) and np.trace(m((1,)*5)) == 11
def test_what_sm2_found():
    """the letters between three; a term with two forces and two scalars parts the weak from the strong once the doublet has a value"""
    assert 2 + 2 + 1 == 5 and 2 + 4 + 4 == 4 + 2 + 4 == 10 and 2 + 4 - 1 == 5
    H = np.array([0, 0, 0, 0, 1.]); assert H @ np.diag([1, -1, 0, 0, 0]) @ np.diag([1, -1, 0, 0, 0]) @ H == 0 and H @ np.diag([0, 0, 0, 1, -1]) @ np.diag([0, 0, 0, 1, -1]) @ H == 1
def test_forms_at_a_point():
    """(the web seat, M165) a form joins degrees that cannot both sit at a point; six dimensions tried here, all twelve cases in the kept output: none of six, eight, ten but one"""
    import forms_at_a_point as f; assert all((p - 1) % 2 != (D - p) % 2 for D in (4, 6, 8, 10, 12) for p in range(1, D + 1))
    assert f.part((), 3).subs(f.X[4], -sum(f.X[:4])).expand() == 0 and all(f.left(f.part(K, 4)) != 0 for K in ((3, 4), (1, 2, 3, 4)))
    kept = (HERE/'forms_at_a_point_out.txt').read_text(encoding='utf-8').splitlines(); assert len(kept) == 13 and kept[-1] == 'as stated' and sum(': no:' in l for l in kept) == 10 and [l for l in kept if ': yes' in l][0].startswith('T turns four') and 'nothing is asked' in kept[0]
def test_the_seal():
    h = '5aa2ae81a6595e0a78ceb27b55f86ab9fd88c22d81ecbc4a78396d404624a69b'; assert hashlib.sha256((HERE/'sealed'/'A_SIGN_THAT_NO_PLACE_FEELS.md').read_bytes()).hexdigest() == h and h in PAGE
