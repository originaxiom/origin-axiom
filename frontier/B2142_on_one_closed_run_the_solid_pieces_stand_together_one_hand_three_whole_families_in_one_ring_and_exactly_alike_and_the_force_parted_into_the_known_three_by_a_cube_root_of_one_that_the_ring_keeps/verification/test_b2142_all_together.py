"""B2142: the ring keeps as many phases as its trace; one light thing for each sign and each power of the cube root; none of the force's; the letters; the kept output; the page."""
import itertools, pathlib, subprocess, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
import light_with_a_cube_root as C


def test_the_ring_keeps_t_phases():
    """counted one by one, for [[0, 1], [1, m]], which is odd and has the trace m"""
    for m in (1, 3, 5, 7, 9):
        assert sum((q - p) % m == 0 and (p + m * q - q) % m == 0 for p in range(m) for q in range(m)) == m
        assert [((0 * x + 1 * y) % 2, (1 * x + m * y) % 2) for x, y in ((1, 0), (0, 1), (1, 1))] == [(0, 1), (1, 1), (1, 0)]


def test_what_is_light():
    H, ring = C.run("LLLP" * 3), C.run("LLLP"); s = [(1, C.P - 1), (C.P - 1, 1), (C.P - 1, C.P - 1)]; moved = {x: tuple(C.fox(w, x)[1] for w in ring) for x in s}
    assert set(moved.values()) == set(s) and all(moved[x] != x for x in s)
    cubes = [(C.root(3, i), C.root(3, j)) for i in range(3) for j in range(3) if (i, j) != (0, 0) and tuple(C.fox(w, (C.root(3, i), C.root(3, j)))[1] for w in ring) == (C.root(3, i), C.root(3, j))]; assert len(cubes) == 2
    for x in s: assert C.light(H, x) == (0, 0, 1, 0) and all(C.light(H, tuple(u * v % C.P for u, v in zip(x, c))) == (0, 0, 1, 0) for c in cubes)
    assert all(C.light(H, c)[1] == 0 for c in cubes) and C.light(H, (1, 1)) == (1, 0, 0, 0)


def test_a_phase_that_is_not_kept_is_refused():
    import pytest
    with pytest.raises(AssertionError, match="does not keep"): C.light(C.run("LP" * 3), (C.root(3, 1), 1))
    assert C.light(C.run("LP" * 3), (1, C.P - 1)) == (0, 0, 1, 0)


def test_the_letters():
    w = np.exp(2j * np.pi / 3); g = np.diag([w, w, w, 1, 1]); assert abs(np.linalg.det(g) - 1) < 1e-12
    left = 25 - np.linalg.matrix_rank(np.kron(g, np.eye(5)) - np.kron(np.eye(5), g)) - 1; assert left == 12
    ways = {tuple(sorted((k.count(0), k.count(1), k.count(2)), reverse=True)) for k in itertools.product(range(3), repeat=5) if sum(k) % 3 == 0 and len(set(k)) > 1}; assert ways == {(3, 2, 0), (4, 1, 0), (3, 1, 1), (2, 2, 1)}


def test_the_kept_output():
    out = subprocess.run([sys.executable, "-B", "light_with_a_cube_root.py"], cwd=HERE, capture_output=True, text=True, timeout=300); assert out.returncode == 0 and out.stdout == (HERE / "light_with_a_cube_root_out.txt").read_text(encoding="utf-8")


def test_a_ring_does_not_make_equal_weights():
    import a_ring_and_the_weights as W
    I, w = W.I, W.W; T = (I, (2, 0), (1, 1)); assert W.kept_by_ring(W.round_table(*T)) and len(set(W.values(*T)[1])) == 3 and W.sorted_by_the_roots(*T)      # the ring whole, three unlike, none turns into another
    assert not W.kept_by_ring(((I, w, I), (I, I, w), (I, w, I))) and not W.kept_by_signs(W.round_table(*T))                                               # controls
    assert len(set(W.values(T[0], W.O, W.O)[1])) == 1                                                                                                    # each sign kept by itself: alike
    own, other = W.at_a_point(I, (2, 1), W.bar((2, 1))), W.at_a_point(I, (2, 0), W.O); val = lambda M: W.values(M[0][0], M[1][0], M[2][0])[1]
    assert W.kept_by_ring(own) and W.kept_by_ring(other) and len(set(val(own))) == 2 and len(set(val(other))) == 3
    out = subprocess.run([sys.executable, "-B", "a_ring_and_the_weights.py"], cwd=HERE, capture_output=True, text=True, timeout=120); assert out.returncode == 0 and out.stdout == (HERE / "a_ring_and_the_weights_out.txt").read_text(encoding="utf-8")


def test_the_page():
    for s in ("It need not move a cube root.", "It was found by looking for it.", "The ring does not say how the three weigh.", "of e two stay alike", "nothing holds it still", "0 of 19"): assert s in PAGE, s
