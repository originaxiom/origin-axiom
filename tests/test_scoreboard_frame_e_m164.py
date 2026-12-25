"""2026-12-25 (main's M164, M166 and M170; register rows P-915, P-885): frame E, the closed histories, on the inputs scoreboard. It
claims no row of the nineteen, so it is counted by all it puts in; the counts are kept, one line for each change, with what went out and
what came in, so that a trade asks for a line as a saving does.

The list is main's to change, and these tests hold the machinery on a made-up line in its place (`with_a_made_up_frame`). [M170: they
said so from the first and leaned on the list all the same: when S01 and E11 went out, main had to change them in nine places.] Of the
board as it is they ask only what no change of the list can turn: that it is valid, that its first counts are kept, that its page, the
cards and the closure map have what it has."""
import copy
import importlib.util
import json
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


SB = _load("scoreboard_for_m166", "scripts/checks/inputs_scoreboard.py")
CF = _load("card_form_for_m166", "scripts/queue/card_form.py")


def _spoil(how):
    d, reg, lm = SB.with_a_made_up_frame()
    how(d["frames"]["E"], d)
    return " ".join(SB.validate(d, reg, lm))


def _line(fr, **kw):
    """one more line of the counts, the numbers as they were unless said"""
    last = fr["counts"][-1]
    fr["counts"].append({"date": "2099-01-01", "choices": last["choices"], "numbers": last["numbers"], "basis": "B9999", "in": {}, "out": [], **kw})


def _said(d):
    """what the headline says of frame E"""
    (s,) = [s for s in SB.headline(d, SB.tally(d)).split(" | ") if s.startswith("frame E ")]
    return s


# ------------------------------------------------------------------------------------- the board as it is
def test_the_board_is_valid_and_its_first_counts_are_kept():
    d, reg, lm = SB.load()
    fr = d["frames"]["E"]
    assert SB.validate(d, reg, lm) == [] and "D" not in d["frames"] and fr["claims"] == []
    # B2064, B2065, B2071, S01 counted in (M166), and the four gone out (B2075): what was counted then stays as it was
    assert [(c["choices"], c["numbers"]) for c in fr["counts"][:5]] == [(17, 3), (16, 2), (14, 2), (15, 2), (15, 1)]
    now = SB.put_in(fr, d)
    assert (fr["counts"][-1]["choices"], fr["counts"][-1]["numbers"]) == now
    line, page = _said(d), SB.PAGE.read_text(encoding="utf-8")
    assert "no row claimed, %s put in" % SB._words(*now) in line and "**Put in: %s**" % SB._words(*now) in page
    assert all("| %s |" % c in page for c in SB.held(fr, d))


def test_a_card_can_name_every_entry_of_frame_e():
    ids = {j["id"] for j in SB.load()[0]["frames"]["E"]["joints"]}
    assert ids <= set(CF.scoreboard_joints()) and all(CF.codes("removes %s, a choice" % i) >= {i} for i in ids)
    assert not {"E4", "E8"} & CF.codes("the algebra E8 and door rule E4")


def test_the_closure_map_holds_the_frame_with_its_count():
    nodes = json.loads(next(ROOT.glob("frontier/B1858_*/NODES.json")).read_text(encoding="utf-8"))
    (n,) = [n for n in nodes if n["id"] == "E:FRAME"]
    d = SB.load()[0]
    fr = d["frames"]["E"]
    assert n["grade"] == "RECORD" and n["weave_or_thread"] == "weave" and "It puts in " + SB._words(*SB.put_in(fr, d)) in n["text"]
    edges = {e["dst"] for e in json.loads(next(ROOT.glob("frontier/B1858_*/EDGES.json")).read_text(encoding="utf-8")) if e["src"] == "E:FRAME"}
    grammar = {"G:" + g for j in fr["joints"] for g in re.findall(r"\((GM\d+[a-z]?)\)", j["name"])}
    assert edges == grammar | {"S:" + s for s in fr["shared"]}


# ------------------------------------------------------------------------------------- the machinery, on a made-up line
def test_the_count_and_its_course_are_printed_and_the_other_frames_are_as_they_were():
    d, reg, lm = SB.with_a_made_up_frame()
    assert SB.validate(d, reg, lm) == []
    t = SB.tally(d)
    page = SB.render(d, t)
    assert _said(d) == ("frame E (a made-up line): no row claimed, 4 choices and 1 whole number put in, S01 of the shared block among them "
                         "[6 and 2, then 3 and 2, then 4 and 2 (counted late), now 4 and 1]")
    assert "**Put in: 4 choices and 1 whole number**" in page and "frames A, B, C stand on it; frame E on S01 alone" in page
    assert page.index("## Frame E") < page.index("*Nothing is meant by it.*") < page.index("| S01 | (shared") < page.index("| E01 |") < page.index("| seven |")
    assert [[c.strip() for c in l.split("|")[2:-1]] for l in page.splitlines() if l.startswith("| 2026-01-0")] == [
        ["6", "2", "", "", "B1"], ["3", "2", "", "", "B2"], ["4", "2", "", "S01 (counted late)", "B3"], ["4", "1", "eight", "", "B4"]]
    d["frames"]["E"]["shared"] = []
    assert "frame E on none of it" in SB.render(d, SB.tally(d))
    without = copy.deepcopy(d)
    del without["frames"]["E"]
    assert {k: v for k, v in t.items() if k != "E"} == SB.tally(without)
    assert SB._words(1, 1) == "1 choice and 1 whole number"


@pytest.mark.parametrize("how, says", [
    (lambda fr, d: fr["joints"].pop(1), "out ['E02'], in {}"),                                                      # the refusal names the line that is owed
    (lambda fr, d: fr["joints"].append(dict(fr["joints"][0], id="E99", name="one more")), "in {'E99': 'one more'}"),
    (lambda fr, d: fr["numbers"].pop(), "out ['seven']"),
    (lambda fr, d: fr.update(shared=[]), "out ['S01']"),
    (lambda fr, d: fr.update(shared=["S01", "S02"]), "in {'S02'"),
    # a trade: the count is the same, by a new code, by the old code with other words, and of one number for another
    (lambda fr, d: fr["joints"][1].update(id="E99"), "out ['E02'], in {'E99'"),
    (lambda fr, d: fr["joints"][1].update(name="another choice"), "out ['E02'], in {'E02': 'another choice'}"),
    (lambda fr, d: fr["numbers"][0].update(id="five", name="how many places the level has"), "out ['seven'], in {'five'"),
    # and lines that do not say what happened
    (lambda fr, d: _line(fr), "neither what went out nor what came in"),
    (lambda fr, d: _line(fr, out=["E77"]), "E77 goes out on 2099-01-01 and was not in the list"),
    (lambda fr, d: _line(fr, **{"in": {"eight": "how wide it is"}}), "the code eight comes in on 2099-01-01 and was used before"),
    (lambda fr, d: fr["counts"][-1].update(numbers=0), "its list holds"),
    (lambda fr, d: fr["counts"][1].pop("list"), "gives the whole list, and 0 do"),
    (lambda fr, d: fr["counts"].insert(0, dict(fr["counts"][0], date="2098-01-01")), "stands after one of"),
    (lambda fr, d: fr["counts"][0].update(basis="main's word"), "names no arc"),
    (lambda fr, d: fr["numbers"][0].update(of="E99"), "which is not in the list"),
    (lambda fr, d: fr["joints"][0].update(feeds=[1]), "the frame claims none"),
    (lambda fr, d: fr.update(claims=[1]), "counted as one that claims none"),
    (lambda fr, d: fr.update(counts=[]), "nothing of it would be seen"),
    (lambda fr, d: fr.update(shared=["S09"]), "not in the shared block"),
])
def test_what_would_hide_a_change_is_refused(how, says):
    assert says in _spoil(how)


def test_a_trade_with_its_line_passes_and_is_called_a_trade():
    d, reg, lm = SB.with_a_made_up_frame()
    fr = d["frames"]["E"]
    fr["joints"][1].update(id="E98", name="another choice")
    _line(fr, out=["E02"], **{"in": {"E98": "another choice"}})
    assert SB.validate(d, reg, lm) == [] and _said(d).endswith("then 4 and 1, now 4 and 1 (a trade: 1 out, 1 in)]")
    assert "| **a trade:** E02 | E98 |" in SB.render(d, SB.tally(d))


def test_a_choice_that_comes_off_is_seen_to_fall():
    d, reg, lm = SB.with_a_made_up_frame()
    fr = d["frames"]["E"]
    fr["joints"].pop(1)
    _line(fr, choices=3, out=["E02"])
    assert SB.validate(d, reg, lm) == [] and _said(d).endswith("then 4 and 1, now 3 and 1]")
    # the last whole number may go as well
    fr["numbers"].pop()
    _line(fr, numbers=0, out=["seven"])
    assert SB.validate(d, reg, lm) == [] and _said(d).endswith("now 3 and 0]")
    # and one that a theorem earns comes off, though it stays on the list
    d, reg, lm = SB.with_a_made_up_frame()
    d["frames"]["E"]["joints"][0].update(type="VERIFIED-BY-MAIN", basis="T-FA-NORM")
    assert SB.put_in(d["frames"]["E"], d) == (3, 1) and "out ['E01']" in " ".join(SB.validate(d, reg, lm))


def test_the_list_may_change_and_these_tests_stand(tmp_path, monkeypatch):
    """main's M170, tried: half of frame E goes out and another entry comes in, with its line; the board is valid, and the selftest and the
    made-up line do not hear of it"""
    d, reg, lm = SB.load()
    fr = d["frames"]["E"]
    out = [j["id"] for j in fr["joints"][::2]] + [n["id"] for n in fr["numbers"]]
    fr["joints"], fr["numbers"] = [j for j in fr["joints"] if j["id"] not in out] + [dict(fr["joints"][0], id="E97", name="a new choice")], []
    fr["counts"].append({"date": "2099-01-01", "choices": SB.put_in(fr, d)[0], "numbers": 0, "basis": "B9999", "out": out, "in": {"E97": "a new choice"}})
    assert SB.validate(d, reg, lm) == []
    changed = tmp_path / "board.json"
    changed.write_text(json.dumps(d), encoding="utf-8")
    monkeypatch.setattr(SB, "DATA", changed)
    SB.selftest()
    assert SB.with_a_made_up_frame()[0]["frames"]["E"]["name"].startswith("a made-up line")
