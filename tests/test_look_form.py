"""The empty form for one look (M229, tool 1): the template is all blanks; a form filled with made-up answers is READY;
and each kind of fault is seen. No measured number is used anywhere here."""
import copy, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "look"))
import form as F                                              # noqa: E402

TEMPLATE = json.loads(F.TEMPLATE.read_text(encoding="utf-8"))
KEYS = {"made_up_a", "made_up_b", "made_up_x"}             # a made-up list of what is measured


def made_up():
    """A form filled with made-up answers: the statement A = c B, of a made-up history."""
    f = copy.deepcopy(TEMPLATE)
    f["statement"].update(text="A = c B (made up)", said_of="the made-up history H0", how_it_can_turn_out_wrong="A far from c B",
                          does_the_plain_theory_say_it_too="no", do_we_know_the_answer_already="no")
    f["history"].update(name="H0", sign="00", chosen_because="made up", chosen_on="2026-12-30", rows="none",
                        others_reckoned_and_not_asked="none", price_of_standing_still="none, made up")
    f["observables"] = [
        {"symbol": "A", "words": "a made-up angle", "entries": ["made_up_a"], "taken_as": "a sine", "at_size": "1, made up",
         "carried_there_by": "nothing"},
        {"symbol": "B", "words": "a made-up ratio", "entries": ["made_up_b"], "taken_as": "a ratio of weights", "at_size": "1, made up",
         "carried_there_by": "nothing"}]
    f["prediction"] = {"residual": "ln(A) - ln(c) - ln(B)",
                       "parameters": [{"symbol": "c", "value": 0.5, "hand": "seat one", "rows": "none",
                                       "other_hands_and_their_values": "none"}]}
    f["error"] = {"pieces": [{"name": "once round", "expression": "abs(3 * x)", "hands": "seat one", "rows": "none"}],
                  "summed": "linear, each piece by its size", "measurement_error": "in S", "spread_between_hands": "not in S"}
    f["inputs"] = [{"symbol": "x", "measured": True, "key": "made_up_x", "used_for": "the error only", "bound_if_not_measured": "n/a"}]
    f["assumptions"] = [{"name": "the second break", "symbol": "y", "bound": [-0.5, 0.9], "used_to": "move the prediction",
                         "if_the_test_fails": "n/a", "combined_by": "the worst case"}]
    f["band"] = {"rule": {"file": "made_up_rule.md", "commit": "0" * 9, "sha256": "a" * 64, "written_before_the_number": True},
                 "k": 2, "s_max": 0.5}
    f["ties"] = {"said": 1, "of_the_same_form": 1, "what_they_change_in_the_band": "nothing"}
    f["ways_out_named"] = ["a made-up way out"]
    f["look"].update(who_allows_it="the author", who_runs_it="a seat that did not make it",
                     program={"file": "scripts/look/compare.py", "sha256": "b" * 64})
    return f


def test_the_template_is_all_blanks_and_says_so():
    state, b, w = F.report(TEMPLATE)
    assert state == "BLANKS" and not w and len(b) >= 50
    for must in ("history.price_of_standing_still", "error.measurement_error", "ties.what_they_change_in_the_band",
                 "observables[0].at_size", "band.rule.sha256", "look.program.sha256"):
        assert must in b, must
    assert TEMPLATE["what_is_not_on_this_form_when_it_is_sealed_counts_as_not_there"] is True
    assert "whatever is found afterwards" in TEMPLATE["look"]["once"]


def test_a_made_up_form_is_ready():
    state, b, w = F.report(made_up(), KEYS)
    assert (state, b, w) == ("READY", [], [])


def test_each_kind_of_fault_is_seen():
    def faults(change):
        f = made_up(); change(f); return F.report(f, KEYS)
    s, b, w = faults(lambda f: f["error"].update(measurement_error=None))
    assert s == "BLANKS" and b == ["error.measurement_error"]
    s, b, w = faults(lambda f: f["error"].update(summed="somehow"))
    assert s == "BLANKS" and any("error.summed" in x for x in w)
    s, b, w = faults(lambda f: f["prediction"].update(residual="ln(A) - ln(c) - ln(Z)"))
    assert any("'Z'" in x for x in w)
    s, b, w = faults(lambda f: f["prediction"].update(residual="__import__('os')"))
    assert any("prediction.residual" in x for x in w)
    s, b, w = faults(lambda f: f["band"]["rule"].update(sha256="not a hash"))
    assert any("band.rule.sha256" in x for x in w)
    s, b, w = faults(lambda f: f["band"]["rule"].update(written_before_the_number=False))
    assert any("written_before_the_number" in x for x in w)
    s, b, w = faults(lambda f: f["band"].update(k=-1))
    assert any("band.k" in x for x in w)
    s, b, w = faults(lambda f: f.update(ways_out_named=[]))
    assert b == ["ways_out_named"]
    s, b, w = faults(lambda f: f["observables"][0].update(entries=["not_on_the_list"]))
    assert any("not on the list of what is measured" in x for x in w)
    s, b, w = faults(lambda f: f["inputs"][0].update(key="not_on_the_list"))
    assert any("inputs[0].key" in x for x in w)


def test_what_is_not_on_the_form_counts_as_not_there():
    """Review 104: a form with nothing on it was READY, and so was one from which a whole question had been taken out"""
    def left(change):
        f = made_up(); change(f); return F.report(f, KEYS)
    assert F.report({}, KEYS)[0] == "BLANKS" and set(F.report({}, KEYS)[1]) == set(TEMPLATE)
    for part in TEMPLATE:
        assert left(lambda f: f.pop(part))[:2] == ("BLANKS", [part]), part
    assert left(lambda f: f["band"].pop("s_max"))[:2] == ("BLANKS", ["band.s_max"])
    assert left(lambda f: f["observables"][1].pop("at_size"))[:2] == ("BLANKS", ["observables[1].at_size"])
    s, b, _ = left(lambda f: f.update(observables=[{}])); assert s == "BLANKS" and "observables[0].symbol" in b


def test_an_answer_that_only_looks_like_one():
    def wrong(change, words):
        f = made_up(); change(f); s, _, w = F.report(f, KEYS); return s == "BLANKS" and any(words in x for x in w)
    assert wrong(lambda f: f["error"].update(summed=["somehow"]), "error.summed: one answer")
    assert wrong(lambda f: f["inputs"][0].update(measured=1, key="not_on_the_list"), "inputs[0].measured")
    assert wrong(lambda f: f["band"].update(k=True), "band.k") and wrong(lambda f: f["band"].update(k=float("inf")), "band.k")
    assert wrong(lambda f: f["band"]["rule"].update(sha256="a" * 64 + "\n"), "band.rule.sha256")
    assert wrong(lambda f: f["verdicts"].update(no="never"), "verdicts.no: these words are fixed")
    assert wrong(lambda f: f["prediction"].update(residual="exp(c.real)"), "prediction.residual: not allowed")


def test_the_real_list_is_read_by_default():
    f = made_up()
    f["observables"][0]["entries"] = ["V_td", "V_ts"]; f["observables"][1]["entries"] = ["m_d", "m_b"]; f["inputs"][0]["key"] = "alpha_s"
    assert F.report(f) == ("READY", [], [])
    assert {"V_td", "V_ts", "m_d", "m_b", "alpha_s"} <= F.measured_keys()


def test_the_page_asks_the_nine_questions():
    page = (ROOT / "docs" / "look" / "THE_EMPTY_FORM.md").read_text(encoding="utf-8")
    assert page.count("\n1. **") == 1 and "\n9. **What is a look?**" in page
    assert "It holds no measured number" in page
