"""2026-12-01 (main's M110 point 3; the roadmap's count, P-887): the cusp depth gets a code, C10, typed CHOSEN, register
B1945, a joint of frame C at one point only. Frame C on the whole stays at twelve borrowed joints (C01 to C09, S01 to S03)
and at one point has thirteen; the scoreboard, its check and its page say so, and the rule-4 form reads C10. A test fails
if C10 is ever counted in frame C on the whole."""
import copy
import importlib.util
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


SB = _load("scoreboard_for_m110", "scripts/checks/inputs_scoreboard.py")
CF = _load("card_form_for_m110", "scripts/queue/card_form.py")


def test_c10_is_the_cusp_depth_at_one_point_chosen_on_b1945():
    d = json.loads((ROOT / "docs" / "total_inputs_scoreboard.json").read_text(encoding="utf-8"))
    point = d["frames"]["C"]["at_one_point"]["joints"]
    assert [(j["id"], j["name"], j["type"], j["register"]) for j in point] == [
        ("C10", "the cusp depth (B1945)", "CHOSEN", "B1945")]


def test_frame_c_counts_twelve_on_the_whole_and_thirteen_at_one_point():
    d, reg, lm = SB.load()
    assert SB.validate(d, reg, lm) == []
    t = SB.tally(d)["C"]
    assert t["borrowed"] == 12 and t["at_one_point"] == {"borrowed": 13, "added": ["C10"]}
    assert "C10" not in {j["id"] for j in d["frames"]["C"]["joints"]}
    assert "; at one point 13 (C10 added)" in SB.headline(d, SB.tally(d))
    assert "**At one point: 13 borrowed joints**" in SB.render(d, SB.tally(d))
    assert all("at_one_point" not in v for k, v in SB.tally(d).items() if k != "C")


def test_c10_counted_in_frame_c_on_the_whole_fails():
    d, reg, lm = SB.load()
    p = copy.deepcopy(d)
    p["frames"]["C"]["joints"].append(copy.deepcopy(p["frames"]["C"]["at_one_point"]["joints"][0]))
    assert "frame C: C10 is a joint at one point and also of the frame on the whole" in SB.validate(p, reg, lm)
    p["frames"]["C"]["at_one_point"]["joints"] = []                # moved, not copied: the whole would count 13
    assert SB.tally(p)["C"]["borrowed"] == 13 != SB.tally(d)["C"]["borrowed"]


def test_the_page_is_the_data_s():
    d, reg, lm = SB.load()
    assert SB.PAGE.read_text(encoding="utf-8") == SB.render(d, SB.tally(d))


def test_the_rule_4_form_reads_c10():
    assert "C10" in CF.scoreboard_joints()
    assert CF.codes("removes C10, the depth") >= {"C10"}
    assert CF.touches_problems({"touches": "C10"}) == []
