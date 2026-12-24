"""2026-12-23 (main's M141; register row P-885): scripts/waves/bundles.py and zero_modes.py, the bundles of the figure-eight's
finite quotients by character theory, and their zero modes.

Held here: the groups and their representations at levels 2, 4 and 8; the solver, against B2041's committed values; the turn
and the walls, against B2045's; the mirror's signs, against B2041's census and, at level 8, the table of 24 committed before that
census was run; a wave of each sort at level 8; the families; and the command. The census of level 8 itself takes a quarter of
an hour and is not run here. No data."""
import glob
import importlib.util
import json
import pathlib
import subprocess
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOOL = ROOT / "scripts" / "waves" / "zero_modes.py"
spec = importlib.util.spec_from_file_location("zero_modes_for_m141", TOOL)
Z = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(Z)
B, F = Z.B, Z.F
B2041 = json.loads(pathlib.Path(glob.glob(str(ROOT / "frontier/B2041_*/verification/level4.json"))[0]).read_text(encoding="utf-8"))
SMALL = dict(nx=9, ny=30, height=0.74, more=0.0)                                   # a coarser horocycle, for the tests' time


@pytest.fixture(scope="module")
def level():
    kept = {}

    def get(n):
        if n not in kept:
            q = B.Quotient(n)
            kept[n] = q, [q.irrep(i) for i in range(len(q.dims))]
        return kept[n]
    return get


@pytest.fixture(scope="module")
def names():
    return B.families()


@pytest.mark.parametrize("n, order, dims", [(2, 10, {1: 2, 2: 2}), (4, 320, {1: 4, 2: 4, 5: 12}),
                                            (8, 20480, {1: 4, 2: 4, 4: 12, 5: 60, 8: 12, 10: 36, 20: 36})])
def test_the_group_and_its_representations(level, n, order, dims):
    q, irreps = level(n)
    assert q.order == order == int((q.dims ** 2).sum()) == int(q.sizes.sum())
    assert dict(zip(*(v.tolist() for v in np.unique(q.dims, return_counts=True)))) == dims
    assert abs((q.chi * q.sizes) @ q.chi.conj().T / order - np.eye(len(q.dims))).max() < 1e-10
    rng = np.random.default_rng(n)
    words = ["".join(rng.choice(list("abAB"), size=rng.integers(2, 15))) for _ in range(12)]
    for i, r in enumerate(irreps):
        m = B.images(r)
        assert max(abs(g @ g.conj().T - np.eye(len(g))).max() for g in m.values()) < 1e-12
        assert abs(np.array([np.trace(F.word(w, m)) for w in words]) - q.character(i, words)).max() < 1e-9, i


def test_a_representation_that_is_not_what_it_should_be_is_refused(level):
    """main's M142: the checks that decide are the relation, the character and irreducibility, not a level for rounding"""
    q, irreps = level(8)
    q._check(19, irreps[19])                                                      # the one that main's machine refused
    r = irreps[19]
    for wrong, words in (({"a": r["a"], "b": r["a"] @ r["b"]}, "relation"), ({"a": -r["a"], "b": -r["b"]}, "character")):
        with pytest.raises(ArithmeticError, match=words):
            q._check(19, wrong)
    chi = q.chi[19].copy()
    q.chi[19] = q.chi[19] + q.chi[18]
    try:
        with pytest.raises(ArithmeticError, match="irreducibility"):
            q._check(19, r)
    finally:
        q.chi[19] = chi
    q.dims[19] -= 1                                                               # a rank that is not where the gap is
    try:
        with pytest.raises(ArithmeticError, match="vectors span"):
            q.irrep(19)
    finally:
        q.dims[19] += 1


def test_one_job_starts_no_pool(monkeypatch):
    def none(*a):
        raise AssertionError("a pool was asked for")
    monkeypatch.setattr(Z.multiprocessing, "get_context", none)
    with Z._workers(1) as run:
        assert list(run(len, ["ab", "c"])) == [2, 1]
    with pytest.raises(AssertionError, match="a pool was asked for"), Z._workers(2):
        pass


def test_the_characters_are_sharp_whatever_the_eigenvectors_carry(level):
    """main's M142 and M150: rounding over the gap between two eigenvalues left 1e-8 in the table on main's machine, and 5e-8 in the
    knot's relation. A mixture of 1e-8 of the other rows put into every row falls below 1e-11 after one square"""
    q, irreps = level(8)
    one = q.cls[q.index(q.one)]
    assert abs(q.chi[:, one] - q.dims).max() < 1e-11
    x, rng = q.chi / q.dims[:, None], np.random.default_rng(3)
    mixed = x + 1e-8 * (rng.normal(size=(len(x),) * 2) + 1j * rng.normal(size=(len(x),) * 2)) @ x
    mixed = mixed / mixed[:, [one]]
    assert abs(mixed - x).max() > 1e-8
    assert abs(q._sharpen(mixed, one) - x).max() < 1e-11
    relation = [abs(F.word(B.RELATION[0], B.images(r)) - F.word(B.RELATION[1], B.images(r))).max() for r in irreps]
    assert max(relation) < 1e-11
    gram = (q.chi * q.sizes) @ q.chi.conj().T / q.order
    assert abs(gram - np.eye(len(q.dims))).max() < 1e-11


def test_the_cusp_s_characters_are_roots_of_unity_whatever_the_eigenvectors_carry(level):
    """main's M151: they were off by up to 3e-7 on main's machine, and that came out as 5e-8 in the knot's relation"""
    q, irreps = level(8)
    q.irrep(0)
    h, lam, _ = q._h
    rng = np.random.default_rng(4)
    off = lam * (1 + 4e-7 * (rng.normal(size=lam.shape) + 1j * rng.normal(size=lam.shape)))
    assert abs(off - lam).max() > 1e-6 and abs(q._roots(h, off) - lam).max() < 1e-14
    products = lam[:, [int(k) for k in np.searchsorted(q.key(h), q.key(q.times(h, h[1])))]]
    assert abs(products - lam * lam[:, [1]]).max() < 1e-13                                    # they are characters
    with pytest.raises(ArithmeticError, match="told apart"):
        q._roots(h, lam * np.exp(0.02j))


def test_the_families_of_2t_have_the_record_s_names(names):
    w = F.W
    assert [len(names[k]["a"]) for k in ("1", "1'", "1''", "2", "2'", "2''", "3")] == [1, 1, 1, 2, 2, 2, 3]
    want = {"1": 1, "1'": w, "1''": w * w, "2": -1, "2'": -w, "2''": -w * w, "3": 0}
    assert all(abs(np.trace(names[k]["a"]) - v) < 1e-9 for k, v in want.items())


def test_the_solver_gives_b2041_s_values(level, names):
    """every bundle of rank at most 3, and the four of rank 10 and 15 that carry waves; told apart by their values, since the
    two enumerations number level 4 differently"""
    q, irreps = level(4)
    got, want = {}, {}
    for f in names:
        for i, r in enumerate(irreps):
            if len(r["a"]) * len(names[f]["a"]) <= 3:
                got.setdefault((f, len(r["a"])), []).append(sorted(Z.singular(B.tensor(names[f], r), 5)))
    for o in B2041:
        want.setdefault((o["family"], o["dimension"]), []).append(sorted(o["s"]))
    assert len(got) == 10 and sum(map(len, got.values())) == 40
    order = lambda v: sorted(v, key=lambda s: tuple(np.round(s, 5)))
    for k, v in got.items():
        assert abs(np.array(order(v)) - np.array(order(want[k]))).max() < 1e-7, k
    signs = B.mirror_signs(q, names, irreps)
    for f, s, n in (("2", 2, 1), ("3", 0, 2)):
        found = [i for (g, i), v in signs.items() if g == f and len(irreps[i]["a"]) == 5 and v[0] == s
                 and (Z.singular(B.tensor(names[f], irreps[i]), 3) < Z.FLOOR).sum() == n]
        assert len(found) == 1, (f, found)


def test_the_mirror_s_signs_at_level_4_and_the_24_committed_first_at_level_8(level, names):
    waves = {}
    for o in B2041:
        waves.setdefault((o["family"], o["dimension"]), []).append(o["zero modes"])
    for n, kept, two in ((4, 56, 6), (8, 168, 24)):
        q, irreps = level(n)
        signs = B.mirror_signs(q, names, irreps)
        held = {k for k, v in signs.items() if v[0] == 2}
        assert len(signs) == kept and len(held) == two and all(v[0] <= 2 for v in signs.values())
        assert all(signs[k][2] == 0 for k in held)                               # none of them stands at a wall
        if n == 4:
            for k in {(f, len(irreps[i]["a"])) for f, i in signs}:                # as many as B2041 has lone waves, kind by kind
                assert sum((k[0], len(irreps[i]["a"])) == k for f, i in held if f == k[0]) == sum(w == 1 for w in waves[k]), k
    assert held == {("2", 0), ("2'", 3), ("2''", 2), ("2", 25), ("2'", 69), ("2''", 62), ("1", 19), ("1'", 8), ("1''", 13),
                    ("1''", 14), ("1'", 14), ("1", 163), ("1'", 130), ("1''", 143), ("1''", 146), ("1'", 146), ("2", 23),
                    ("2'", 70), ("2''", 59), ("2", 24), ("2'", 66), ("2''", 63), ("3", 19), ("3", 163)}      # EXPECTATIONS.md


def test_the_mirror_on_a_bundle(level, names):
    q, irreps = level(4)
    r = B.tensor(names["2"], irreps[0])
    m, x = B.images(r), B.mirror(r)
    assert abs(x @ x - m["a"]).max() < 1e-9 and abs(x @ m["b"] - m["b"] @ m["a"] @ m["B"] @ x).max() < 1e-9
    assert B.cusp_signs(r, x)[0] == -B.cusp_signs(r, -x)[0] != 0
    assert B.mirror(irreps[4]) is None                                            # of dimension 2: not kept
    with pytest.raises(ArithmeticError, match="not irreducible"):
        B.mirror({g: np.kron(np.eye(2), names["2"][g]) for g in "ab"})


def test_the_turn_and_the_walls_of_b2045_s_small_family(level, names):
    q, irreps = level(4)
    for f, i, below, above in (("2", 0, -1 / 6, 1 / 6), ("2''", 2, -1 / 12, 1 / 4), ("2'", 3, -1 / 4, 1 / 12)):
        r = B.tensor(names[f], irreps[i])
        assert np.allclose(B.walls(r), (below, above), atol=1e-8)
        near = lambda x: Z.singular(B.turned(r, x), 1, SMALL)[0]
        for x in (0, below + 0.01, above - 0.01):
            assert near(x) < 1e-4, (f, x)
        assert near(below - 0.01) > 0.5 and near(above + 0.01) > 0.5
    assert B.walls(names["1"]) is None                                            # no line of the trivial bundle opens
    assert B.walls(B.turned(B.tensor(names["2"], irreps[0]), 1 / 6)) == (0.0, 0.0)


def test_level_8_has_lone_waves_that_a_turn_removes_and_the_mirror_does_not_keep_them(level, names):
    q, irreps = level(8)
    signs = B.mirror_signs(q, names, irreps)
    values, (wave,) = Z.waves(irreps[47], 3, SMALL)                                 # 1 x 47, rank 5
    assert values[0] < 1e-4 < 0.3 < values[1] and ("1", 47) not in signs
    got = F.flow(irreps[47]["a"], irreps[47]["b"], wave, n=10, tol=1e-4)
    assert abs(abs(got["flow"]) - 0.2774792) < 1e-5
    lifted = Z.singular(B.turned(irreps[47], 0.02), 1, SMALL)[0]
    assert lifted > 10 * Z.FLOOR
    # beside it one the mirror keeps, 1 x 19 of rank 4: no flow, and it holds
    values, (wave,) = Z.waves(irreps[19], 3, SMALL)
    assert signs["1", 19][0] == 2 and abs(F.flow(irreps[19]["a"], irreps[19]["b"], wave, n=10, tol=1e-4)["flow"]) < 1e-6
    assert Z.singular(B.turned(irreps[19], 0.02), 1, SMALL)[0] < 1e-3


def test_the_families(level, names):
    """B2045's two families of three, and that level 8 puts no bundle on their circles between the twelfths"""
    for n, small, large in ((4, ("2", 0), ("2", 9)), (8, ("2", 0), ("2", 25))):
        q, irreps = level(n)
        signs = B.mirror_signs(q, names, irreps)
        rings = B.circles(q, names, [small, large])
        assert len(rings) == 2 and all(len(c) == 12 for c in rings)
        unit = 3 * n
        for c in rings:
            assert all(len(x) == 1 and x[0] * 12 % unit == 0 for x in c.values())
            held = {k: x[0] * 12 // unit for k, x in c.items() if signs.get(k, (0,))[0] == 2}
            assert sorted(held.values()) == [-1, 0, 1] and {f for f, _ in held} == {"2", "2'", "2''"}


def test_the_command_writes_what_it_found(tmp_path):
    r = subprocess.run([sys.executable, "-B", str(TOOL), "--level", "4", "--out", str(tmp_path), "--jobs", "2", "--only", "2:0",
                        "1:1", "1:0"], capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stderr[-500:]
    alone = subprocess.run([sys.executable, "-B", str(TOOL), "--level", "4", "--out", str(tmp_path / "one"), "--jobs", "1", "--only",
                            "2:0", "1:1", "1:0"], capture_output=True, text=True, timeout=300)
    assert alone.stdout == r.stdout                                               # with no pool, the same
    assert "level 4: 3 bundles; by the number of zero modes: {0: 1, 1: 1, 2: 1}; held under a turn: 1, on 1 circles" in r.stdout
    rows = json.loads((tmp_path / "census.json").read_text())["bundles"]
    assert [(x["family"], x["number"], x["waves"]) for x in rows] == [("1", 0, 0), ("1", 1, 2), ("2", 0, 1)]
    pair, lone = json.loads((tmp_path / "waves.json").read_text())["bundles"]
    assert np.allclose(pair["flows"], [-1.3873959736, 1.3873959736], atol=1e-6) and pair["mirror"]["signs"] == 0
    assert all(min(v) > 0.1 for v in pair["turned"].values()) and not Z.lone_and_held(pair)
    assert not Z.lone_and_held({"waves": 2, "turned": {"0.02": [1e-6, 1e-6]}})             # a pair that stayed would not be lone
    assert abs(lone["flows"][0]) < 1e-8 and lone["mirror"]["signs"] == 2 and Z.lone_and_held(lone)
    assert all(v["inside"] < 1e-4 < 0.5 < v["outside"] for v in lone["at the walls"].values()) and len(lone["at the walls"]) == 2
