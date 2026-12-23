"""B2048's checks, read from its committed outputs (seconds; turn16.py runs the solver). Each can fail: a planted
non-representation is refused, the turn is read against the floor, the copies against their hashes."""
import hashlib
import json
import pathlib

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
TEN = ["1|300", "1|301", "1'|151", "1'|179", "1'|320", "1'|321", "1''|150", "1''|178", "1''|320", "1''|321"]
FLOOR = 2e-4


def word(s, a, b):
    m = {"a": a, "b": b, "A": np.linalg.inv(a), "B": np.linalg.inv(b)}
    out = np.eye(len(a), dtype=complex)
    for c in s:
        out = out @ m[c]
    return out


def relation(a, b):
    return np.abs(word("AbaBa", a, b) - word("bAbaB", a, b)).max()


def test_the_ten_bundles_are_unitary_irreducible_new_at_level_16_and_keep_the_knots_relation():
    z = np.load(HERE / "bundles16.npz")
    assert sorted(z.files) == sorted(TEN)
    for k in TEN:
        a, b = z[k]
        d = len(a)
        assert d == 10
        assert max(np.abs(x @ x.conj().T - np.eye(d)).max() for x in (a, b)) < 1e-12
        assert relation(a, b) < 1e-9
        i = np.eye(d); m = np.vstack([np.kron(i, x) - np.kron(x.T, i) for x in (a, b)])
        s = np.linalg.svd(m, compute_uv=False)
        assert int((s < 1e-8 * s[0]).sum()) == 1, k


def test_the_level_16_parts_are_new_at_level_16():
    z = np.load(HERE / "builder_m142" / "the_24_representations.npz")
    for k in TEN:
        n = int(k.split("|")[1]); a = np.asarray(z["%d_a" % n], complex); i = np.eye(len(a))
        assert np.abs(np.linalg.matrix_power(a, 8) - i).max() > 1.0, k     # a^8 = 1 mod 8 acts: not of level 8
        assert np.abs(np.linalg.matrix_power(a, 16) - i).max() < 1e-9, k    # a^16 = 1: of level 16


def test_a_planted_non_representation_is_refused():
    rng = np.random.default_rng(5)
    q = [np.linalg.qr(rng.normal(size=(10, 10)) + 1j * rng.normal(size=(10, 10)))[0] for _ in range(2)]
    assert relation(*q) > 0.1


def test_every_one_holds_at_zero_under_every_turn_with_a_gap_above():
    rows = json.loads((HERE / "turn16.json").read_text())
    assert len(rows) == 50
    for k in TEN:
        mine = [r for r in rows if r["bundle"] == k]
        assert sorted(r["x"] for r in mine) == [-0.04, -0.02, 0.0, 0.02, 0.04]
        assert max(r["s"][0] for r in mine) < FLOOR, k
        assert min(r["s"][1] for r in mine) > 0.5, k


def test_the_ten_are_among_the_builders_24_and_the_copies_are_the_ones_hashed():
    root = HERE.parents[2]
    for line in (HERE / "builder_m142" / "SHA256SUMS").read_text().splitlines():
        h, name = line.split()
        assert hashlib.sha256((root / name).read_bytes()).hexdigest() == h, name
    the24 = {"%s|%d" % (e["family"], e["number"]): e["rank"] for e in json.loads((HERE / "builder_m142" / "the_24.json").read_text())}
    assert len(the24) == 24 and all(the24[k] == 10 for k in TEN)


def test_the_reading_fixed_before_the_run_says_one_is_enough():
    reading = next(HERE.parents[1].glob("B2046_*/verification/window2_level16_reading.md")).read_text()
    assert "one counted zero mode in a bundle new at level 16 is enough" in reading.replace("\n", " ").replace("  ", " ")
