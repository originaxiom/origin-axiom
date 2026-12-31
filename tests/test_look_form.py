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
    f["history"].update(name="H0", sign="00", chosen_because="made up", chosen_on="2026-12-30", rows="none", sizes_with_a_unit="none",
                        others_reckoned_and_not_asked="none", price_of_standing_still="none, made up")
    f["observables"] = [
        {"symbol": "A", "words": "a made-up angle", "entries": ["made_up_a"], "from_entries": "made_up_a", "taken_as": "a sine",
         "under_a_change_of_basis": "unchanged", "basis_named": "none",
         "at_size": "1, made up", "carried_there_by": "nothing", "carry_factor": "1",
         "carrying_benchmark": {"case": "none", "file": "none", "sha256": "none"}},
        {"symbol": "B", "words": "a made-up ratio", "entries": ["made_up_b"], "from_entries": "made_up_b", "taken_as": "a ratio of weights",
         "under_a_change_of_basis": "unchanged", "basis_named": "none",
         "at_size": "1, made up", "carried_there_by": "nothing", "carry_factor": "1",
         "carrying_benchmark": {"case": "none", "file": "none", "sha256": "none"}}]
    f["values_edition"] = "a made-up edition"
    f["values_sha256"] = "recorded first"
    f["luck"] = {"ranges": [{"key": "made_up_a", "range": [0.1 * 2.718281828459045 ** -5, 0.1 * 2.718281828459045 ** 5], "spaced": "evenly in its logarithm"},
                            {"key": "made_up_b", "range": [0.2 * 2.718281828459045 ** -5, 0.2 * 2.718281828459045 ** 5], "spaced": "evenly in its logarithm"}],
                 "reason": "made up: five e-folds either way, as sm2 took", "given_by": "made up, by nobody who made the statement"}
    f["prediction"] = {"residual": "ln(A) - ln(c) - ln(B)",
                       "parameters": [{"symbol": "c", "value": 0.5, "hand": "seat one", "rows": "none",
                                       "other_hands_and_their_values": [{"hand": "seat two", "value": 0.5}]}]}
    f["error"] = {"pieces": [{"name": "once round", "expression": "abs(3 * x)", "hands": "seat one", "rows": "none"}],
                  "summed": "linear, each piece by its size", "measurement_error": "in S", "spread_between_hands": "not in S"}
    f["inputs"] = [{"symbol": "x", "measured": True, "key": "made_up_x", "used_for": "the error only", "bound_if_not_measured": "n/a",
                    "combined_by": "n/a, it is measured",
                    "rate_bound": "none"}]
    f["assumptions"] = [{"name": "the second break", "symbol": "y", "bound": [-0.5, 0.9], "used_to": "move the prediction",
                         "if_the_test_fails": "n/a", "combined_by": F.COMBINE_LARGEST, "rate_bound": 1}]
    f["band"] = {"rule": {"file": "made_up_rule.md", "commit": "0" * 9, "sha256": "a" * 64, "written_before_the_number": True},
                 "k": 2, "s_max": 0.5}
    f["ties"] = {"said": 1, "of_the_same_form": 1, "what_they_change_in_the_band": "nothing"}
    f["ways_out_named"] = ["a made-up way out"]
    f["look"].update(who_allows_it="the author", who_runs_it="a seat that did not make it",
                     program={"file": "scripts/look/compare_one_look.py", "sha256": "b" * 64, "checker_sha256": "c" * 64},
                     records="docs/look/records")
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
    # M231: true is no positive number, and a number without end is no number
    for bad in (True, float("inf"), float("nan")):
        s, b, w = faults(lambda f: f["band"].update(k=bad))
        assert s == "BLANKS" and any("band.k" in x for x in w), bad
        s, b, w = faults(lambda f: f["band"].update(s_max=bad))
        assert s == "BLANKS" and any("band.s_max" in x for x in w), bad
        s, b, w = faults(lambda f: f["prediction"]["parameters"][0].update(value=bad))
        assert s == "BLANKS" and any("parameters[0].value" in x for x in w), bad
        s, b, w = faults(lambda f: f["assumptions"][0].update(bound=[0, bad]))
        assert s == "BLANKS" and any("assumptions[0].bound" in x for x in w), bad
    s, b, w = faults(lambda f: f.update(ways_out_named=[]))
    assert b == ["ways_out_named"]
    s, b, w = faults(lambda f: f["observables"][0].update(entries=["not_on_the_list"]))
    assert any("not on the list of what is measured" in x for x in w)
    s, b, w = faults(lambda f: f["inputs"][0].update(key="not_on_the_list"))
    assert any("inputs[0].key" in x for x in w)
    s, b, w = faults(lambda f: f["observables"][0].update(from_entries="made_up_a * made_up_b"))
    assert any("not its entries" in x for x in w)
    # M232, fault 7: one symbol is one thing
    s, b, w = faults(lambda f: f["inputs"][0].update(symbol="c"))
    assert any("'c' is two things" in x for x in w)
    # M232, fault 4: "for the error only" and "test only" bind
    def err_in_res(f):
        f["prediction"]["residual"] = "ln(A) - ln(c) - ln(B) + x"
    s, b, w = faults(err_in_res)
    assert any("for the error only, and stands in the prediction" in x for x in w)
    def only_tests_in_res(f):
        f["assumptions"][0]["used_to"] = "test only"; f["prediction"]["residual"] = "ln(A) - ln(c) - ln(B) - y"
    s, b, w = faults(only_tests_in_res)
    assert any("to test only, and moves the prediction" in x for x in w)
    s, b, w = faults(lambda f: f["assumptions"][0].update(combined_by="the worst case"))
    assert any("combined_by" in x for x in w)                            # the old word, which said nobody's risk
    s, b, w = faults(lambda f: f["look"]["program"].update(checker_sha256=None))
    assert b == ["look.program.checker_sha256"]
    for bad in (-1, 0, True, float("inf"), "fast"):                     # M236: a rate bound is positive, finite, or none
        s, b, w = faults(lambda f: f["assumptions"][0].update(rate_bound=bad))
        assert any("rate_bound" in x for x in w), bad
    s, b, w = faults(lambda f: f["assumptions"][0].update(rate_bound="none"))
    assert (s, b, w) == ("READY", [], [])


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
    f["observables"][0].update(entries=["V_td", "V_ts"], from_entries="sqrt(V_td**2 + V_ts**2)")
    f["observables"][1].update(entries=["m_d", "m_b"], from_entries="m_d / m_b"); f["inputs"][0]["key"] = "alpha_s"
    # M240: a range for luck on every name the prediction takes; a neutral range of six powers of ten, which says
    # nothing of any value (no measured number is used here)
    f["luck"]["ranges"] = [{"key": k, "range": [1e-3, 1e3], "spaced": "evenly in its logarithm"} for k in ("V_td", "V_ts", "m_d", "m_b")]
    assert F.report(f) == ("READY", [], [])
    assert {"V_td", "V_ts", "m_d", "m_b", "alpha_s"} <= F.measured_keys()


def test_the_page_asks_the_nine_questions():
    page = (ROOT / "docs" / "look" / "THE_EMPTY_FORM.md").read_text(encoding="utf-8")
    # CHANGED 2026-12-31 (Review 105, R105-4): it looked for the first and the ninth only; each of the nine now, once and in order
    places = [page.find("\n%d. **" % i) for i in range(1, 10)]
    assert all(page.count("\n%d. **" % i) == 1 for i in range(1, 10)), [page.count("\n%d. **" % i) for i in range(1, 10)]
    assert places == sorted(places) and min(places) > 0 and "\n9. **What is a look?**" in page
    assert "It holds no measured number" in page


def test_m237_the_three_fields():
    """a change of basis, a benchmark for whatever carries a value, one size with a unit at the most"""
    def faults(change):
        f = made_up(); change(f); return F.report(f, KEYS)
    assert faults(lambda f: None)[0] == "READY"
    s, b, w = faults(lambda f: f["observables"][0].update(under_a_change_of_basis="changed"))
    assert any("so its basis is named" in x for x in w)
    s, b, w = faults(lambda f: f["observables"][0].update(under_a_change_of_basis="changed", basis_named="the mass basis, made up"))
    assert s == "READY", w
    s, b, w = faults(lambda f: f["observables"][0].update(basis_named="the flavour basis, made up"))
    assert any("so its basis is none" in x for x in w)
    s, b, w = faults(lambda f: f["observables"][0].update(under_a_change_of_basis="sometimes"))
    assert any("under_a_change_of_basis" in x for x in w)
    s, b, w = faults(lambda f: f["observables"][0].update(carried_there_by="a made-up running"))
    assert any("so a benchmark is named" in x for x in w)
    s, b, w = faults(lambda f: f["observables"][0].update(carried_there_by="a made-up running",
                                                          carrying_benchmark={"case": "a made-up case", "file": "bench.py", "sha256": "ab" * 32}))
    assert s == "READY", w
    s, b, w = faults(lambda f: f["observables"][0].update(carried_there_by="a made-up running",
                                                          carrying_benchmark={"case": "a made-up case", "file": "bench.py", "sha256": "abc"}))
    assert any("carrying_benchmark.sha256" in x for x in w)
    s, b, w = faults(lambda f: f["observables"][0].update(carrying_benchmark={"case": "a made-up case", "file": "bench.py", "sha256": "ab" * 32}))
    assert any("it is not carried" in x for x in w)
    assert faults(lambda f: f["history"].update(sizes_with_a_unit=["one made-up size, in GeV"]))[0] == "READY"
    s, b, w = faults(lambda f: f["history"].update(sizes_with_a_unit=["one made-up size, in GeV", "another, in GeV"]))
    assert any("one size with a unit at the most, and 2 are set" in x for x in w)
    s, b, w = faults(lambda f: f["observables"][0].pop("carrying_benchmark"))
    assert s == "BLANKS" and "observables[0].carrying_benchmark" in b
