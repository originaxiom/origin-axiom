"""B2046's checks, read from its committed outputs (seconds; no solver is run here; turn_m141.py runs the solver).

Each check can fail: a planted holonomy breaks the knot's relation, a planted non-representation is refused, and the
turn's verdicts are read against the solver's floor with the controls that must leave."""
import hashlib
import json
import pathlib
import re

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
REPS = np.load(HERE / "reps.npz")
DECIDING = ["1|19", "1'|8", "1'|14", "1''|13", "1''|14", "2|23", "2|24", "2'|66", "2'|70", "2''|59", "2''|63", "3|19",
            "1|163", "1'|130", "1'|146", "1''|143", "1''|146"]
CONTROLS = {"1|47": "line", "2|98": "square"}
LEVEL4 = {("2", 0), ("2'", 3), ("2''", 2), ("2", 25), ("2'", 69), ("2''", 62)}     # level 4's six, in level 8's numbers
FLOOR = 2e-4
W = np.exp(2j * np.pi / 3)


def word(s, a, b):
    m = {"a": a, "b": b, "A": np.linalg.inv(a), "B": np.linalg.inv(b)}
    out = np.eye(len(a), dtype=complex)
    for c in s:
        out = out @ m[c]
    return out


def relation(a, b):
    return np.abs(word("AbaBa", a, b) - word("bAbaB", a, b)).max()


def commutant_dim(a, b):
    i = np.eye(len(a))
    m = np.vstack([np.kron(i, x) - np.kron(x.T, i) for x in (a, b)])
    s = np.linalg.svd(m, compute_uv=False)
    return int((s < 1e-8 * s[0]).sum())


def test_the_relation_holds_on_the_exact_holonomy_and_fails_on_a_wrong_one():
    a0, b0 = np.array([[1, 1], [0, 1]], complex), np.array([[1, 0], [-W, 1]], complex)
    assert relation(a0, b0) < 1e-12
    assert relation(a0, np.array([[1, 0], [-0.5, 1]], complex)) > 0.1            # not a holonomy of the knot


def test_every_bundle_is_a_unitary_irreducible_representation_of_the_knot_group():
    assert sorted(REPS.files) == sorted(DECIDING + list(CONTROLS))
    for k in REPS.files:
        a, b = REPS[k]
        d = len(a)
        assert max(np.abs(x @ x.conj().T - np.eye(d)).max() for x in (a, b)) < 1e-12, k
        assert relation(a, b) < 1e-6, k
        assert commutant_dim(a, b) == 1, k


def test_a_planted_non_representation_is_refused():
    rng = np.random.default_rng(3)
    q = [np.linalg.qr(rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)))[0] for _ in range(2)]
    assert relation(*q) > 0.1


def _turns():
    t = {}
    for r in json.loads((HERE / "turn_m141.json").read_text()):
        t.setdefault(r["bundle"], {})[r["x"]] = r["s"][0]
    return t


def test_every_deciding_bundle_stays_at_zero_under_every_turn_and_the_controls_leave():
    t = _turns()
    assert len(t) == 19 and all(len(v) == 5 for v in t.values())
    for k in DECIDING:
        assert max(t[k].values()) < FLOOR, (k, t[k])
    for k, how in CONTROLS.items():
        assert t[k][0.0] < FLOOR and min(t[k][0.04], t[k][-0.04]) > 1e-2, (k, t[k])
        ratio = t[k][0.04] / t[k][0.02]
        assert (1.5 < ratio < 3.0) if how == "line" else (3.0 < ratio < 5.0), (k, ratio)


def test_the_deciding_bundles_are_new_at_level_eight_and_the_renumbered_ones_of_level_four_are_not():
    out = (HERE / "level_check_out.txt").read_text()
    got = dict(re.findall(r"irrep +(\d+) dim +\d+: .* -> (LEVEL 4|new at level 8)", out))
    for k in DECIDING + list(CONTROLS):
        assert got[k.split("|")[1]] == "new at level 8", k
    for i in ("25", "62", "69", "44"):
        assert got[i] == "LEVEL 4", i


def test_the_builders_outputs_are_the_ones_copied():
    root = HERE.parents[2]
    for line in (HERE / "builder_m141" / "SHA256SUMS").read_text().splitlines():
        h, name = line.split()
        assert hashlib.sha256((root / name).read_bytes()).hexdigest() == h, name


def test_the_census_counts_24_and_main_recomputed_17_of_its_18_new_ones():
    d = json.loads((HERE / "builder_m141" / "waves.json").read_text())
    held = {(e["family"], e["number"]) for e in d["bundles"]
            if e["waves"] == 1 and e.get("turned") and all(v[0] < d["floor"] for v in e["turned"].values())}
    assert len(held) == 24 and LEVEL4 <= held
    new = held - LEVEL4
    mine = {(k.split("|")[0], int(k.split("|")[1])) for k in DECIDING}
    assert mine <= new and new - mine == {("3", 163)}


def test_the_lone_flows_cancel_with_their_conjugate_bundles():
    m = re.search(r"lone waves with a flow: (\d+); each cancelled by its conjugate bundle, \|f \+ f_conj\| <= ([0-9.e+-]+)",
                  (HERE / "conjugate_flows_out.txt").read_text())
    assert m and int(m.group(1)) == 34 and float(m.group(2)) < 1e-4
