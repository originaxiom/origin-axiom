"""2026-12-23 (main's M134; Review 98, B2043, reader A; register row P-885): Review 98's three items for the builder, each
with a test that fails on main's head before this patch.

R98-1 a seat whose remotes name a disabled remote is an integrity failure of harvest_debt's own run, so the gate
harvest-debt refuses it, not its test alone; R98-2 a log axis carries at most LOG_TICKS ticks whatever its ends (0.1 to
1e13 gave nine); R98-3 the last assertion of tests/test_review97_m131.py reads the entry from a file, as its comment says."""
import importlib.util
import inspect
import json
import math
import pathlib
import re
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


def test_r98_1_the_gate_s_own_run_refuses_a_seat_on_a_disabled_remote(monkeypatch, capsys):
    H = _load("harvest_debt_for_m134", "scripts/checks/harvest_debt.py")
    line = "planted: its remotes name a disabled remote (codeberg; R68-2)"
    # a seat this clone cannot reach, so that nothing else is said of it
    seat = {"key": "planted", "label": "a planted seat", "branch": "none", "cell": ("planted",)}
    monkeypatch.setattr(H, "SEATS", [dict(seat, remotes=("nowhere", "codeberg"))])
    assert H.run()["integrity"] == [line]                                  # on main's head: []
    monkeypatch.setattr(sys, "argv", ["harvest_debt.py", "--quiet"])
    assert H.main() == 1 and "INTEGRITY: " + line in capsys.readouterr().out     # the command the gate runs
    monkeypatch.setattr(H, "SEATS", [dict(seat, remotes=("nowhere",))])
    assert H.run()["integrity"] == []


def test_r98_2_a_log_axis_never_carries_more_than_its_ticks():
    ST = _load("style_for_m134", "scripts/figures/style.py")
    assert ST.log_ticks(0.1, 1e13) == [1e-3, 1.0, 1e3, 1e6, 1e9, 1e12, 1e15]      # on main's head: nine ticks

    def count(a, b, k):
        return math.ceil(b / k) - math.floor(a / k) + 1
    for a in range(-20, 21):
        for b in range(a + 1, 41):
            t = [round(math.log10(x)) for x in ST.log_ticks(10.0 ** a, 10.0 ** b)]
            k = t[1] - t[0]
            assert len(t) <= ST.LOG_TICKS and t[0] <= a and t[-1] >= b, (a, b, t)
            assert all(y - x == k for x, y in zip(t, t[1:])) and all(x % k == 0 for x in t), (a, b, t)
            assert all(count(a, b, j) > ST.LOG_TICKS for j in range(1, k)), (a, b, t)      # k the fewest that fits


def test_r98_2_no_plate_on_main_carries_more_than_its_ticks():
    """the weave frontier's plate carried nine (1e-16 to 1); drawn again, it carries six"""
    ST = _load("style_for_m134_plates", "scripts/figures/style.py")
    seen = []
    for f in sorted((ROOT / "docs" / "figures").glob("*.svg")):
        # the y axis's labels: one power of ten each, against the axis
        ticks = re.findall(r'<text x="68" [^>]*text-anchor="end"[^>]*>([^<]+)</text>', f.read_text(encoding="utf-8"))
        d = json.loads(f.with_suffix(".data.json").read_text(encoding="utf-8"))
        if d["y"].get("scale") == "log":
            assert all(math.log10(float(x)).is_integer() for x in ticks), (f.name, ticks)
            assert 2 <= len(ticks) <= ST.LOG_TICKS, (f.name, ticks)
            seen.append(f.stem)
    assert "weave-frontier-tracked-threads" in seen


def test_r98_3_the_m131_test_reads_its_entry_from_a_file(tmp_path, monkeypatch):
    """the test of R97-4 fails when read_scopes takes no entry from the file; on main's head it passed all the same"""
    M = _load("review97_for_m134", "tests/test_review97_m131.py")
    test = M.test_r97_4_a_hidden_card_s_scope_is_shown_on_its_refile_s_row_naming_it
    args = [tmp_path / "ok"] if inspect.signature(test).parameters else []
    test(*args)

    def refusing(root, statuses):
        """as read_scopes, refusing every entry (its docstring is all the old assertion read)"""
        return {}, ["the entry is refused"]
    monkeypatch.setattr(M.BQ, "read_scopes", refusing)
    with pytest.raises(AssertionError):
        test(*[tmp_path / "broken" for _ in args])
