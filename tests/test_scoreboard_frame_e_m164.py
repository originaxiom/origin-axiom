"""2026-12-25 (main's M164 and M166; register rows P-915, P-885): frame E, the closed histories, on the inputs scoreboard. It claims no
row of the nineteen, so it is counted by all it puts in; the counts are kept, one line for each change, with what went out and what came
in, so that a trade asks for a line as a saving does. The list is main's to change. These tests hold the wiring and not the list."""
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
    d, reg, lm = SB.load()
    how(d["frames"]["E"], d)
    return " ".join(SB.validate(d, reg, lm))


def _line(fr, **kw):
    """one more line of the counts, the numbers as they were unless said"""
    last = fr["counts"][-1]
    fr["counts"].append({"date": "2099-01-01", "choices": last["choices"], "numbers": last["numbers"], "basis": "B9999", "in": {}, "out": [], **kw})


def test_frame_e_claims_nothing_and_its_first_counts_are_mains():
    d, reg, lm = SB.load()
    fr = d["frames"]["E"]
    assert SB.validate(d, reg, lm) == [] and "D" not in d["frames"] and fr["claims"] == [] and {j["type"] for j in fr["joints"]} == {"CHOSEN"}
    # B2064, B2065, B2071, S01 counted in (M166), and the four gone out (B2075)
    assert [(c["choices"], c["numbers"]) for c in fr["counts"][:5]] == [(17, 3), (16, 2), (14, 2), (15, 2), (15, 1)]
    assert set(fr["counts"][3]["in"]) == {"S01"} and fr["counts"][4]["out"] == ["four"] and "never in the numbers before" in fr["counts"][3]["say"]
    assert d["earned"] == 0 and fr["shared"] == []                                # S01 went out with E16 (main, 2026-12-25, S309v)


def test_the_count_and_its_course_are_printed_and_the_other_frames_are_as_they_were():
    d, _, _ = SB.load()
    t, line = SB.tally(d), SB.headline(d, SB.tally(d))
    fr, now = d["frames"]["E"], SB.put_in(d["frames"]["E"], d)
    assert now[0] == len(fr["joints"]) + len(fr["shared"])                       # a shared entry is counted, as it is for the other frames
    assert "frame E (the closed histories): no row claimed, %s put in [17 and 3, then 16 and 2, " % SB._words(*now) in line
    assert re.search(r"now %d and %d( \([^()]*\))?\]$" % now, line)
    page = SB.render(d, t)
    assert "**Put in: %s**" % SB._words(*now) in page and "frames A, B, C stand on it; frame E on none of it" in page
    assert page.index("## Frame E") < page.index("*Of the foundation only the tick is counted here (E01)") < page.index("| E01 |")
    assert all("| %s |" % j["id"] in page for j in fr["joints"])
    assert len([l for l in page.splitlines() if re.match(r"\| 2\d\d\d-\d\d-\d\d \| \d+ \| \d+ \|", l)]) == len(fr["counts"])
    without = copy.deepcopy(d)
    del without["frames"]["E"]
    assert {k: v for k, v in t.items() if k != "E"} == SB.tally(without)
    assert SB._words(1, 1) == "1 choice and 1 whole number"


@pytest.mark.parametrize("how, says", [
    (lambda fr, d: fr["joints"].pop(1), "out ['E02'], in {}"),                                                      # the refusal names the line that is owed
    (lambda fr, d: fr["joints"].append(dict(fr["joints"][0], id="E99", name="one more")), "in {'E99': 'one more'}"),
    (lambda fr, d: fr["numbers"].pop(), "out ['three']"),
    (lambda fr, d: fr.update(shared=["S02"]), "in {'S02'"),
    # a trade: the count is the same, by a new code, by the old code with other words, and between a choice and a number
    (lambda fr, d: fr["joints"][1].update(id="E99"), "out ['E02'], in {'E99'"),
    (lambda fr, d: fr["joints"][1].update(name="another choice"), "out ['E02'], in {'E02': 'another choice'}"),
    (lambda fr, d: fr["numbers"][0].update(id="five", name="how many places the level has"), "out ['three'], in {'five'"),
    # and lines that do not say what happened
    (lambda fr, d: _line(fr), "neither what went out nor what came in"),
    (lambda fr, d: _line(fr, out=["E77"]), "E77 goes out on 2099-01-01 and was not in the list"),
    (lambda fr, d: _line(fr, **{"in": {"four": "how many further dimensions there are"}}), "the code four comes in on 2099-01-01 and was used before"),
    (lambda fr, d: fr["counts"][-1].update(numbers=0), "its list holds"),
    (lambda fr, d: fr["counts"][2].pop("list"), "gives the whole list, and 0 do"),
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
    d, reg, lm = SB.load()
    fr = d["frames"]["E"]
    old, new = fr["joints"][1]["id"], "E98"
    fr["joints"][1].update(id=new, name="another choice")
    _line(fr, out=[old], **{"in": {new: "another choice"}})
    n = SB.put_in(fr, d)
    assert SB.validate(d, reg, lm) == [] and SB.headline(d, SB.tally(d)).endswith("now %d and %d (a trade: 1 out, 1 in)]" % n)
    assert "| **a trade:** %s | %s |" % (old, new) in SB.render(d, SB.tally(d))


def test_a_choice_that_comes_off_is_seen_to_fall():
    d, reg, lm = SB.load()
    fr = d["frames"]["E"]
    before = SB.put_in(fr, d)
    gone = fr["joints"].pop(1)["id"]
    _line(fr, choices=before[0] - 1, out=[gone])
    assert SB.validate(d, reg, lm) == [] and SB.tally(d)["E"]["choices"] == before[0] - 1
    assert re.search(r"then %d and %d( \([^()]*\))?, now %d and %d\]$" % (*before, before[0] - 1, before[1]), SB.headline(d, SB.tally(d)))
    # and one that a theorem earns comes off as well, though it stays on the list
    d2, reg, lm = SB.load()
    d2["frames"]["E"]["joints"][0].update(type="VERIFIED-BY-MAIN", basis="T-FA-NORM")
    assert SB.put_in(d2["frames"]["E"], d2) == (before[0] - 1, before[1]) and "out ['E01']" in " ".join(SB.validate(d2, reg, lm))


def test_a_card_can_name_an_entry_of_frame_e():
    ids = {j["id"] for j in SB.load()[0]["frames"]["E"]["joints"]}
    assert ids <= set(CF.scoreboard_joints()) and CF.codes("removes E04, the forms") >= {"E04"}
    assert not {"E4", "E8"} & CF.codes("the algebra E8 and door rule E4")


def test_the_closure_map_holds_the_frame_with_its_count():
    nodes = json.loads(next(ROOT.glob("frontier/B1858_*/NODES.json")).read_text(encoding="utf-8"))
    (n,) = [n for n in nodes if n["id"] == "E:FRAME"]
    d = SB.load()[0]
    assert n["grade"] == "RECORD" and n["weave_or_thread"] == "weave" and "It puts in " + SB._words(*SB.put_in(d["frames"]["E"], d)) in n["text"]
    edges = json.loads(next(ROOT.glob("frontier/B1858_*/EDGES.json")).read_text(encoding="utf-8"))
    assert {e["dst"] for e in edges if e["src"] == "E:FRAME"} >= {"G:GM5c"}
