"""B2086: the program and its table; the ranks at other places; the strand's nine by a second way; the plate; the seal."""
import hashlib, pathlib, subprocess, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import ceiling as c
def test_the_program_and_the_table():
    r = subprocess.run([sys.executable, '-B', str(HERE/'ceiling.py')], capture_output=True, text=True, timeout=300); assert r.returncode == 0 and r.stdout == (HERE/'ceiling_out.txt').read_text(encoding='utf-8')
    assert '| **0** | 0; and 2 (1 with running)' in PAGE and '| 0; *or 4, that nothing mixes,' in PAGE and '(sm3)* | 12 (11 with running)' in PAGE and '| **0,** if a field carries its split | **5** (4 with running) |' in PAGE
def test_the_plain_theorys_five_are_the_five():
    """at any constants the lowest terms give equal strengths and d, s, b like e, mu, tau; one insertion of the 24 parts them"""
    p = np.random.default_rng(11).normal(size=97); x = c.plain(p[:41], False); assert np.allclose(x[0], x[1]) and np.allclose(x[1], x[2]) and np.allclose(x[6:9], x[9:12])
    y = c.plain(p, False, every=True); assert not np.isclose(y[0], y[1]) and not np.allclose(y[6:9], y[9:12])
    # tr(24 F F) on hypercharge, the weak and the strong force: -1, -3, 2
    s = np.diag([2, 2, 2, -3, -3]); Y = np.diag([-1/3]*3 + [1/2]*2); T3 = np.diag([0, 0, 0, 1, -1]); L = np.diag([1, -1, 0, 0, 0]); assert [round(float(np.trace(s @ G @ G)/np.trace(G @ G)), 9) for G in (Y, T3, L)] == [-1, -3, 2]
def test_one_strand_makes_every_matrix():
    """by a second way: with constant waves along the three directions their parts along the strand, across it and the parting of the two across are three independent numbers, so products of them fill the nine"""
    parts = np.array([[*c.invariants(np.diag(e), np.diag([1., 0, 0]), np.diag([1., 0, 0]))[[0, 4]], (np.diag(e)[1, 1] - np.diag(e)[2, 2])/2] for e in np.eye(3)]); assert abs(np.linalg.det(parts)) > .1
    rng = np.random.default_rng(1); H = [c.bent(rng) for _ in range(12)]; w = [[np.eye(3)]*12] + [[c.bent(rng) for _ in range(12)] for _ in range(2)]; assert c.strand(w, H) == (14, 9)
    w[0] = [c.bent(rng) for _ in range(12)]; assert c.strand(w, H) == (14, 4)               # the control: three waves without a trace, and four matrices are all there are; it is the size beside the bendings that opens the rest
    g = lambda S, t: (lambda R: R @ S @ R.T)(np.array([[1, 0, 0], [0, np.cos(t), -np.sin(t)], [0, np.sin(t), np.cos(t)]])); A, B, C = (c.bent(rng) for _ in range(3)); assert np.allclose(c.invariants(A, B, C), c.invariants(*(g(S, .7) for S in (A, B, C)))) and np.linalg.matrix_rank(np.array([c.invariants(*(c.bent(rng) + rng.normal()*np.eye(3) for _ in range(3))) for _ in range(40)])) == 14
def test_two_down_type_couplings():
    """matter twice, h even in the one and odd in the other, a scalar in the odd version: the ten and the five-bar come from different ones, d with the ten odd, e with the ten even"""
    P = [1, 1, 1, -1, -1]; s = lambda I: int(np.prod([P[i] for i in I])); assert (s((0, 3)), s((1, 2, 3, 4))) == (-1, 1) and (s((3, 4)), s((0, 1, 2, 4))) == (1, -1)
def test_what_sm3_found():
    """(M47) the bosons at a point where T goes with P: 5, 5, 5 for T alone, 1, -1, -5 with the half-turn; a scalar along the size makes five of the nine on one strand, and eight on the three strands of three ticks; under a run
    done k times the size and the two bendings have three charges, and a term told by the history joins each with just one"""
    gens = [np.diag([1, -1, 0, 0, 0])/2, np.diag([0, 0, 0, 1, -1])/2, np.sqrt(3/5)*np.diag([-1/3]*3 + [1/2]*2)]
    w = lambda P: [round(sum(P[i]*P[j]*(g[i, i] - g[j, j])**2 for i in range(5) for j in range(5)), 9) for g in gens]; assert w([1]*5) == [5, 5, 5] and w([1, 1, 1, -1, -1]) == [1, -1, -5]
    rng = np.random.default_rng(2); W = [[np.eye(3)]*12] + [[c.bent(rng) for _ in range(12)] for _ in range(2)]; assert c.strand(W, [np.eye(3)]*12) == (14, 5)
    M = [np.array([[c.invariants(*(Q.T @ S @ Q for S in (np.diag(a), np.diag(b), np.eye(3)))) for b in np.eye(3)] for a in np.eye(3)]).reshape(9, -1) for Q in (np.roll(np.eye(3), k, axis=0) for k in range(3))]; assert np.linalg.matrix_rank(np.hstack(M), tol=1e-9) == 8
    for k in (3, 5, 7): assert [(a, b) for a in (0, 1, -1) for b in (0, 1, -1) if (a + b) % k == 0] == [(0, 0), (1, -1), (-1, 1)]
def test_the_plate_and_the_seal():
    import plate_ceiling as pc; assert '\n'.join(pc.svg()) + '\n' == (HERE.parent/'figures'/'the-ceiling.svg').read_text(encoding='utf-8') and [sum(r[2]) for r in pc.ROWS] == [0, 2, 12, 0, 5]
    h = 'c5485cd612b2ca855f6833f2c808a11828f607054416cf8043486cdce5ea45ae'; assert hashlib.sha256((HERE/'sealed'/'THE_CEILING_OF_THIS_ROAD.md').read_bytes()).hexdigest() == h and h in PAGE
