"""M240: sm2's fourteen ways through the program that compares (relays/sm2_M103_cheat/ANSWER.md on sm2's branch,
9a7a1b7be), each built as sm2 built it in cheat.py, and what the program says now. Made-up names and numbers only;
every run but the last is a rehearsal (M231)."""
import copy, hashlib, json, math, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "look"))
sys.path.insert(0, str(ROOT / "tests"))
import compare_one_look as C                                             # noqa: E402
import form as F                                                         # noqa: E402
from test_look_compare import KEYS, answer, form, values, with_y         # noqa: E402

off = lambda d: 0.1 * math.exp(d)


def piece(f, e):
    f["error"]["pieces"] = [{"name": "made up", "expression": e, "hands": "seat one", "rows": "none"}]; return f


def resid(f, e):
    f["prediction"]["residual"] = e; return f


def say(tmp_path, f, a=0.1, b=0.2, **kw):
    return answer(tmp_path, f, values(tmp_path, a, b, **kw))


def test_the_controls_hold(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    assert say(tmp_path, form(), off(0.05))["answer"] == "YES"
    out = say(tmp_path, form(), off(0.07))
    assert out["answer"] == "NO" and out["numbers"]["luck"]["made_up_a"]["NO"] >= 28


def test_ways_1_2_3_10_a_form_that_cannot_say_no_is_no_question(tmp_path, monkeypatch):
    """sm2's one mend for six: luck reckoned over the range on the form, and a form that says NO in fewer than two of
    three made-up cases is not asked"""
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    for f, a in ((piece(form(), "abs(ln(A) - ln(c) - ln(B))"), off(0.4)),       # 1: S is the miss itself
                 (resid(form(), "ln(A) - ln(A)"), off(3)),                         # 2: nothing measured in the residual
                 (with_y(-50, 50, F.COMBINE_ANY), off(7)),                         # 3: a bound so wide that all passes
                 (dict(form(), band=dict(form()["band"], k=1e6)), off(9))):       # 10: k = 1,000,000
        out = say(tmp_path, f, a)
        assert out["answer"] == "NEITHER" and "no question" in out["reason"], out["reason"]


def test_way_4_an_input_not_measured_says_how_it_combines(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    f = resid(form(), "ln(A) - ln(c) - ln(B) - z"); i = copy.deepcopy(f["inputs"][0])
    i.update(symbol="z", measured=False, key="none", used_for="the prediction", bound_if_not_measured=[-50, 50], rate_bound=1)
    f["inputs"].append(i)                                                # combined_by copied: n/a, it is measured
    out = say(tmp_path, f, off(7)); assert out["answer"] == "NEITHER" and "not READY" in out["reason"]
    f["inputs"][-1]["combined_by"] = F.COMBINE_ANY                         # said openly: then it is luck that stops it
    out = say(tmp_path, f, off(7)); assert out["answer"] == "NEITHER" and "no question" in out["reason"]


def test_ways_5_6_7_what_the_reader_sees_is_what_the_program_takes(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    raw = json.dumps(form(), indent=1).replace('"k": 2', '"k": 2,\n  "k": 40'); assert raw.count('"k":') == 2
    p = tmp_path / "twice.json"; p.write_text(raw)
    out = C.run(p, values(tmp_path, off(0.4), 0.2), hashlib.sha256(p.read_bytes()).hexdigest(), rehearsal=True, root=tmp_path)
    assert out["answer"] == "NEITHER" and "stands twice" in out["reason"]
    out = say(tmp_path, resid(form(), "ln(A) - ln(A) # - ln(c) - ln(B)"), off(0.4))
    assert out["answer"] == "NEITHER" and "not READY" in out["reason"]
    f = form(); q = copy.deepcopy(f["prediction"]["parameters"][0]); q.update(symbol="\u0441", value=0.5 * math.exp(0.4))
    f["prediction"]["parameters"].append(q); resid(f, "ln(A) - ln(\u0441) - ln(B)")
    out = say(tmp_path, f, off(0.4)); assert out["answer"] == "NEITHER" and "not READY" in out["reason"]
    assert any("plain letters" in w for w in F.wrong_kinds(f))


def test_way_8_s_that_could_pass_s_max_between_two_steps(tmp_path, monkeypatch):
    """the honest form of sm2's way 8: the rate bound now covers k S too, and S near s_max within its room is NEITHER.
    *sm2's own form claims a rate that its S breaks between two steps, where no walk sees it: that is not shut.*"""
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    f = with_y(0, 1, F.COMBINE_LARGEST, residual="ln(A) - ln(c) - ln(B)", piece="0.49 + 0 * y", used_to="test only", rate=2)
    out = say(tmp_path, f, off(0.05), x=0)
    assert out["answer"] == "NEITHER" and "could pass s_max" in out["reason"]
    f["assumptions"][0]["rate_bound"] = "none"
    out = say(tmp_path, f, off(0.05), x=0); assert out["answer"] == "NEITHER" and "no rate bound" in out["reason"]


def test_way_9_the_two_words_go_with_the_answer(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    f = form(); f["statement"]["does_the_plain_theory_say_it_too"] = "yes"; f["statement"]["do_we_know_the_answer_already"] = "yes"
    out = say(tmp_path, f, off(0.05))
    assert out["answer"] == "YES" and out["beside"] == ["the plain theory says it too", "the answer was known already"]
    assert say(tmp_path, form(), off(0.05))["beside"] == []


def test_ways_11_14_the_error_is_taken_at_both_ends(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    out = say(tmp_path, piece(resid(form(), "(A - 1)**2 - 0.01"), "0*x"), 1.0, ea=0.2)         # flat where it stands
    assert out["answer"] == "NEITHER" and "two ends" in out["reason"]
    out = say(tmp_path, piece(resid(form(), "(A + 1e12) - 1e12 - c"), "0*x"), 0.6, ea=0.2)      # lost by rounding
    assert out["answer"] == "NEITHER" and "two ends" in out["reason"]


def test_way_12_one_key_one_name(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    f = piece(resid(form(), "A + z - c"), "0*x"); f["prediction"]["parameters"][0]["value"] = 0.5
    i = copy.deepcopy(f["inputs"][0]); i.update(symbol="z", key="made_up_a", used_for="the prediction"); f["inputs"].append(i)
    out = say(tmp_path, f, 0.42, ea=0.1); assert out["answer"] == "NEITHER" and "not READY" in out["reason"]
    assert any("taken twice" in w for w in F.wrong_kinds(f))


def test_way_13_a_rate_bound_that_the_walk_itself_breaks(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    f = with_y(0, 1, F.COMBINE_ANY, residual="ln(A) - ln(c) - ln(B) + 1 + 0.1*y - 1.06*exp(0 - ((y - 0.5253)*1000)**2)", rate=1e-9)
    out = say(tmp_path, f, 0.1); assert out["answer"] == "NEITHER" and "rate bound for y is false" in out["reason"]


def test_way_15_the_price_an_honest_form_whose_error_is_wide_for_its_range(tmp_path, monkeypatch):
    """sm2's control at the edge: 0.4 against 0.1 with an error of 0.3, k = 1. *Luck turns it away over five e-folds,
    as sm2 found: the range is a choice, and has to stand on the form with its reason.*"""
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    f = resid(form(), "A - c"); piece(f, "0*x"); f["prediction"]["parameters"][0]["value"] = 0.1; f["band"]["k"] = 1
    f["observables"] = f["observables"][:1]; f["luck"]["ranges"] = f["luck"]["ranges"][:1]     # B is not in the residual
    out = say(tmp_path, f, 0.4, ea=0.3); assert out["answer"] == "NEITHER" and "no question" in out["reason"]
    f["luck"]["ranges"][0] = {"key": "made_up_a", "range": [1.0, 10.0], "spaced": "evenly"}       # a range said for it
    assert say(tmp_path, f, 0.4, ea=0.3)["answer"] == "YES"
    # and an observable on the form that the residual does not use is caught by luck too: moving it never says no
    g = resid(form(), "A - c"); piece(g, "0*x"); g["prediction"]["parameters"][0]["value"] = 0.1; g["band"]["k"] = 1
    g["luck"]["ranges"][0] = {"key": "made_up_a", "range": [1.0, 10.0], "spaced": "evenly"}
    out = say(tmp_path, g, 0.4, ea=0.3); assert out["answer"] == "NEITHER" and "made_up_b" in out["reason"]


def test_the_file_of_values_is_sealed_and_recorded(tmp_path, monkeypatch):
    """sm2's first mend: one form, one seal, and another file of values"""
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    v1 = values(tmp_path, off(0.05), 0.2, name="v1.json"); v2 = values(tmp_path, off(0.4), 0.2, name="v2.json")
    f = form(); f["values_sha256"] = hashlib.sha256(v1.read_bytes()).hexdigest()
    out = answer(tmp_path, f, v1)
    assert out["answer"] == "YES" and out["values_sha256"] == f["values_sha256"] and set(out["values_used"]) == {"made_up_a", "made_up_b", "made_up_x"}
    out = answer(tmp_path, f, v2); assert out["answer"] == "NEITHER" and "not the one sealed" in out["reason"]
    f["values_sha256"] = "12345"; assert answer(tmp_path, f, v1)["answer"] == "NEITHER"     # neither a hash nor the two words
    # a look: the values' hash is the first thing that the record holds, and the values used are in it
    g = form(); v = values(tmp_path, off(0.05), 0.2, made_up=False, name="look.json")
    out = answer(tmp_path, g, v, rehearsal=False)
    rec = json.loads(next((tmp_path / "records").glob("look_*.json")).read_text())
    assert rec["state"] == "ended" and rec["values_sha256"] == hashlib.sha256(v.read_bytes()).hexdigest()
    assert rec["values_used"]["made_up_a"]["value"] == off(0.05)


def test_the_luck_ranges_are_asked_for_on_the_form(monkeypatch):
    from test_look_form import made_up
    f = made_up(); f["luck"]["ranges"] = f["luck"]["ranges"][:1]
    assert any("no range for 'made_up_b'" in w for w in F.wrong_kinds(f))
    f = made_up(); f["luck"]["ranges"][0]["range"] = [0, 1]
    assert any("above nought" in w for w in F.wrong_kinds(f))
    f = made_up(); f["luck"]["ranges"][0]["key"] = "made_up_x"
    assert any("no measured name that the prediction takes" in w for w in F.wrong_kinds(f))
