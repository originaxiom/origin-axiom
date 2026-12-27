"""P-808, 2026-12-27: a control has to ask its gate and not the gate's helper alone; and a gate that read everything is not printed as skipped for a word in its sentence."""
import importlib.util
import json
import pathlib
import re

import pytest

import gate_carries

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _gates():
    s = importlib.util.spec_from_file_location("gates_for_p808", ROOT / "scripts" / "gates" / "gates.py"); g = importlib.util.module_from_spec(s); s.loader.exec_module(g); return g


def test_a_gate_that_is_dead_or_dumb_is_noticed(tmp_path, monkeypatch):
    """planted: a copy of the gates in which one gate passes whatever its helper found, and one in which it fails and does not say what"""
    src = (ROOT / "scripts" / "gates" / "gates.py").read_text(encoding="utf-8"); (tmp_path / "scripts" / "gates").mkdir(parents=True); (tmp_path / "scripts" / "checks").mkdir()
    old = "    bad = genesis_problems()\n    if bad:\n        return False, \"; \".join(bad[:6])\n"; assert src.count(old) == 1; monkeypatch.setattr(gate_carries, "ROOT", tmp_path)
    for new, said in ((old, None), (old.replace("return False", "return True"), "and passed"), (old.replace('"; ".join(bad[:6])', '"bad"'), "does not say")):
        (tmp_path / "scripts" / "gates" / "gates.py").write_text(src.replace(old, new), encoding="utf-8"); ask = lambda: gate_carries.carries("genesis-cited", "genesis_problems", [gate_carries.WORD])
        if said is None: ask(); continue
        with pytest.raises(AssertionError, match=said): ask()


def test_the_sixteen_ask_their_gate():
    reg = json.loads((ROOT / "tests" / "GATE_CONTROLS.json").read_text(encoding="utf-8")); n = 0
    for gate, ref in reg.items():
        f, fn = ref.split("::"); src = (ROOT / f).read_text(encoding="utf-8"); body = re.split(r"\n(?=\S)", src[src.index("def %s(" % fn):])[0]; n += 'carries("%s"' % gate in body
    assert n == 16


def test_a_word_in_a_sentence_is_no_skip():
    line = lambda d: _gates().result_line("a-gate", True, d).split()[0]
    assert {line(d) for d in ("git unavailable -- skipped", "git unavailable \u2014 skipped", "skipped: no git", "no review anchor yet", "all read; skipped in part: x")} == {"SKIP"}
    assert {line(d) for d in ("ok (none is skipped by a mark)", "ok (3 rows, no test skipped)", "ok; a page that says a source is unavailable", "ok")} == {"PASS"}
