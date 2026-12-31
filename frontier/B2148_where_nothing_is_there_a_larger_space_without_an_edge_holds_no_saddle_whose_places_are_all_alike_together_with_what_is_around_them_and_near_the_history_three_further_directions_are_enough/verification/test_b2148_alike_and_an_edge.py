"""B2148: the example without a formula for its slopes, with a plant; the stretch in every set of motions of the saddle; the page."""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")


def test_the_example_its_plant_and_the_stretch():
    P = [subprocess.Popen([sys.executable, "-B", "alike_and_an_edge.py", *a], cwd=HERE, stdout=subprocess.PIPE, text=True) for a in ([], ["plant"])]
    a, b = (p.communicate(timeout=900)[0] for p in P)
    assert a.split() == (HERE / "alike_and_an_edge_out.txt").read_text(encoding="utf-8").split() and "the same: True" in a.split("\n")[0]
    assert "the same: False" in b.split("\n")[0] and a.count("stretches by 1.0") == 4 and "no stretch: True True" in a


def test_the_edge_by_hand():
    import mpmath as mp
    P = lambda w: (mp.mpf(3)/2*(w - mp.sin(w)*mp.cos(w)))**(mp.mpf(1)/3)              # the way out: half the root of dP/dw, dP/dw = sin^2 w / P^2
    way = mp.mpf('0.0005') + mp.quad(lambda w: mp.sin(w)/P(w)/2, [mp.mpf('0.001'), 1, mp.pi])      # it begins with a half for each w
    assert abs(way - mp.mpf('1.046358')) < 1e-5


def test_the_page():
    for s in ("The web seat's", "made to measure", "Two kinds of even", "**The larger space has lengths only, and the time stands beside it.**", "It says more than its title", "0 of 19"): assert s in PAGE, s


def grows(B):
    """does some motion of the set stretch? the eigenvalues of [x, .] on the set itself"""
    import numpy as np
    M = np.array([b.flatten() for b in B], float).T; rng = np.random.default_rng(3); top = 0
    for _ in range(40):
        x = sum(c*b for c, b in zip(rng.normal(size=len(B)), B)); A = np.array([np.linalg.lstsq(M, (x@b - b@x).flatten(), rcond=None)[0] for b in B]).T
        assert all(np.allclose(M@A[:, i], (x@b - b@x).flatten()) for i, b in enumerate(B)); top = max(top, abs(np.linalg.eigvals(A).real).max())
    return bool(top > 1e-6)


def test_which_even_spaces_of_three_directions_it_shuts_out():
    """for each the least set of motions that reaches every place, as tables; sm2, M107"""
    import numpy as np
    def e(n, *w):
        m = np.zeros((n, n))
        for i, j, v in w: m[i, j] = v
        return m
    sol = [e(3, (0, 0, 1), (1, 1, -1)), e(3, (0, 2, 1)), e(3, (1, 2, 1))]; nil = [e(3, (0, 1, 1)), e(3, (1, 2, 1)), e(3, (0, 2, 1))]
    flat = [e(4, (i, 3, 1)) for i in range(3)]; saddle = [e(3, (0, 0, 1), (1, 1, 1)), e(3, (0, 2, 1)), e(3, (1, 2, 1))]
    plane_saddle_and_line = [e(4, (0, 0, 1)), e(4, (0, 1, 1)), e(4, (2, 3, 1))]; twisted = [e(2, (0, 0, 1), (1, 1, -1)), e(2, (0, 1, 1)), e(2, (1, 0, 1))]
    round_ = [e(3, (i, j, 1), (j, i, -1)) for i, j in ((0, 1), (0, 2), (1, 2))]
    assert [grows(B) for B in (saddle, plane_saddle_and_line, twisted, sol)] == [True]*4 and [grows(B) for B in (flat, nil, round_)] == [False]*3


def test_the_word_that_was_missing():
    """empty flat space with a time: a change of speed carries the saddle of places at one time-distance along, and nothing is there; so the theorem is said of lengths only"""
    import numpy as np
    eta = np.diag([-1., 1, 1, 1]); s = .7; L = np.eye(4); L[0, 0] = L[1, 1] = np.cosh(s); L[0, 1] = L[1, 0] = np.sinh(s); o = np.array([1., 0, 0, 0]); p = L@o
    assert np.allclose(L.T@eta@L, eta) and np.isclose(p@eta@p, -1) and not np.allclose(p, o)
