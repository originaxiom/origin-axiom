"""The program that compares (M229, tool 3, mended by M232's seven faults), tried on made-up values alone.
Each of M232's faults has its test here, and so do M231's three cases. No measured number is used anywhere here,
and no file of values is made but made-up ones in a scratch folder (M231)."""
import copy, hashlib, json, math, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "look"))
sys.path.insert(0, str(ROOT / "tests"))
import compare_one_look as C                                             # noqa: E402
import form as F                                                         # noqa: E402
from test_look_form import made_up                                       # noqa: E402

KEYS = {"made_up_a", "made_up_b", "made_up_x"}
PROGRAM = {"file": "scripts/look/compare_one_look.py", "sha256": C.sha(C.__file__), "checker_sha256": C.sha(F.__file__)}


def form(**change):
    """A = c B with c = 0.5; S = |3 x| (+ the entries' tiny made-up errors); k = 2; s_max = 0.5; no assumption."""
    f = made_up()
    f["assumptions"] = "none"
    f["look"]["program"] = dict(PROGRAM)
    f["look"]["records"] = "records"
    f.update(change)
    return f


def with_y(lo, hi, how, residual="ln(A) - ln(c) - ln(B) - y", piece="abs(3 * x)", used_to="move the prediction", rate=1):
    f = form()
    f["prediction"]["residual"] = residual
    f["error"]["pieces"] = [{"name": "made up", "expression": piece, "hands": "seat one", "rows": "none"}]
    f["assumptions"] = [{"name": "made up", "symbol": "y", "bound": [lo, hi], "used_to": used_to,
                         "if_the_test_fails": "n/a", "combined_by": how, "rate_bound": rate}]
    return f


def values(tmp_path, a, b, x=0.01, ea=1e-9, eb=1e-9, made_up=True, edition="a made-up edition", name="values.json", more=None):
    p = tmp_path / name
    v = {"made_up_a": {"value": a, "error": ea}, "made_up_b": {"value": b, "error": eb}, "made_up_x": {"value": x, "error": 0}}
    v.update(more or {})
    p.write_text(json.dumps({"made_up": made_up, "edition": edition, "values": v}))
    return p


def sealed(tmp_path, f, name="form.json"):
    p = tmp_path / name
    p.write_bytes(json.dumps(f, indent=1).encode())
    return p, hashlib.sha256(p.read_bytes()).hexdigest()


def answer(tmp_path, f, vals, rehearsal=True, seal=None):
    p, s = sealed(tmp_path, f)
    return C.run(p, vals, seal or s, rehearsal=rehearsal, root=tmp_path)


def test_m231_three_cases_known_beforehand(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    f = form()                                                           # the band is 0.06 on either side
    assert answer(tmp_path, f, values(tmp_path, 0.1 * math.exp(0.05), 0.2))["answer"] == "YES"
    assert answer(tmp_path, f, values(tmp_path, 0.1 * math.exp(0.07), 0.2))["answer"] == "NO"
    assert answer(tmp_path, f, values(tmp_path, 0.1, 0.2, x=0.2))["answer"] == "NEITHER"      # S = 0.6 > s_max
    blank = copy.deepcopy(f); blank["ties"]["what_they_change_in_the_band"] = None
    out = answer(tmp_path, blank, values(tmp_path, 0.1, 0.2))
    assert out["answer"] == "NEITHER" and "1 blank(s)" in out["reason"]
    p = values(tmp_path, 0.1, 0.2, name="one_missing.json"); v = json.loads(p.read_text()); del v["values"]["made_up_b"]; p.write_text(json.dumps(v))
    out = answer(tmp_path, f, p); assert out["answer"] == "NEITHER" and "made_up_b" in out["reason"]


def test_the_edge_of_the_band_from_both_sides(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    f = form()
    assert answer(tmp_path, f, values(tmp_path, 0.1 * math.exp(0.0599), 0.2))["answer"] == "YES"
    assert answer(tmp_path, f, values(tmp_path, 0.1 * math.exp(0.0601), 0.2))["answer"] == "NO"


def test_fault_1_a_root_between_two_steps_of_the_walk_is_found(tmp_path, monkeypatch):
    """M232's own case: y in [0, 1] moves the prediction, S = 0.01, k = 2, the truth at y = 0.525. The old walk said NO."""
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    v = values(tmp_path, 0.1 * math.exp(0.525), 0.2, x=0.01 / 3, ea=0, eb=0)
    for how in (F.COMBINE_LARGEST, F.COMBINE_ANY):
        f = with_y(0, 1, how); f["error"]["measurement_error"] = "not in S"
        assert answer(tmp_path, f, v)["answer"] == "YES", how
    far = values(tmp_path, 0.1 * math.exp(1.3), 0.2, x=0.01 / 3, ea=0, eb=0, name="far.json")   # no root in [0, 1]
    f = with_y(0, 1, F.COMBINE_ANY); f["error"]["measurement_error"] = "not in S"
    assert answer(tmp_path, f, far)["answer"] == "NO"
    # Review 105, R105-1: a root in a pair of steps that the old walk never compared (0.10 to 0.15 on [0, 1]), with the
    # smallest values of the grid far from it, near 0.9, so that nothing but the comparison of that pair can find it
    v0 = values(tmp_path, 0.1, 0.2, x=0.0001 / 3, ea=0, eb=0, name="root_in_a_missed_pair.json")
    for how in (F.COMBINE_LARGEST, F.COMBINE_ANY):
        f = with_y(0, 1, how, residual="ln(A) - ln(c) - ln(B) + 2 * (y - 0.125) * ((y - 0.9)**2 + 0.001)", rate=2.5)
        f["error"]["measurement_error"] = "not in S"
        assert answer(tmp_path, f, v0)["answer"] == "YES", how


def test_fault_2_a_power_that_is_no_real_number_is_neither(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    f = form(); f["error"]["pieces"] = [{"name": "made up", "expression": "abs((0 - x) ** 0.5)", "hands": "one", "rows": "none"}]
    out = answer(tmp_path, f, values(tmp_path, 0.1, 0.2))
    assert out["answer"] == "NEITHER" and "broken exponent" in out["reason"]
    assert C.ev("(0 - 2) ** 2", {}) == 4.0                               # an integer power of a negative is a number


def test_fault_3_a_look_is_begun_before_the_values_are_opened(tmp_path, monkeypatch):
    """No file of values is made: the look's values path does not exist, so the run fails after it has begun.
    The record says begun and then ended, and a second run is refused.
    CHANGED 2026-12-31 (Review 105, R105-4): the test did not show what it is named for, that the record is begun
    *before* the values are opened. It looks now at the moment the file of values is read."""
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    p, s = sealed(tmp_path, form())
    seen = []
    real_read = pathlib.Path.read_bytes
    def watching(self):
        if self.name == "made_up_for_a_look.json":
            rec = tmp_path / "records" / f"look_{s}.json"
            seen.append(rec.exists() and json.loads(rec.read_text())["state"])
        return real_read(self)
    monkeypatch.setattr(pathlib.Path, "read_bytes", watching)
    v = values(tmp_path, 0.1, 0.2, made_up=False, name="made_up_for_a_look.json")
    C.run(p, v, s, rehearsal=False, root=tmp_path)
    assert seen == ["begun"], seen                                            # begun, before the values were read
    monkeypatch.setattr(pathlib.Path, "read_bytes", real_read)
    g = form(); g["history"]["chosen_because"] = "made up, a second form"        # another form, so another seal
    p, s = sealed(tmp_path, g, name="form2.json")
    out = C.run(p, tmp_path / "there_is_no_such_file.json", s, rehearsal=False, root=tmp_path)
    assert out["answer"] == "NEITHER" and "the program failed" in out["reason"]
    rec = json.loads((tmp_path / "records" / f"look_{s}.json").read_text())
    assert rec["state"] == "ended"
    again = C.run(p, tmp_path / "there_is_no_such_file.json", s, rehearsal=False, root=tmp_path)
    assert again["answer"] == "NEITHER" and "second look is refused" in again["reason"]


def test_fault_5_the_form_must_name_this_program(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    f = form(); f["look"]["program"]["sha256"] = "d" * 64
    out = answer(tmp_path, f, values(tmp_path, 0.1, 0.2))
    assert out["answer"] == "NEITHER" and "another program" in out["reason"]
    g = form(); g["look"]["program"]["checker_sha256"] = "d" * 64
    assert "another program" in answer(tmp_path, g, values(tmp_path, 0.1, 0.2))["reason"]


def test_fault_6_the_folder_of_records_is_the_forms(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    assert "--records" not in (ROOT / "scripts" / "look" / "compare_one_look.py").read_text()
    p, s = sealed(tmp_path, form(look={**form()["look"], "records": "elsewhere"}))
    C.run(p, tmp_path / "no_file.json", s, rehearsal=False, root=tmp_path)
    assert (tmp_path / "elsewhere" / f"look_{s}.json").exists() and not (tmp_path / "records").exists()


def test_faults_4_and_7_are_refused_by_the_form(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    f = with_y(0, 1, F.COMBINE_ANY, used_to="test only")                 # y stands in the residual
    assert "not READY" in answer(tmp_path, f, values(tmp_path, 0.1, 0.2))["reason"]
    g = form(); g["inputs"][0]["symbol"] = "c"                            # c is a parameter and an input
    assert "not READY" in answer(tmp_path, g, values(tmp_path, 0.1, 0.2))["reason"]


def test_each_way_of_combining_says_whose_risk_it_carries(tmp_path, monkeypatch):
    """y in [0, 0.2] widens the error, S(y) = 0.03 + y, and does not move the prediction; the residual is 0.3.
    The largest S (0.23) favours a yes: 2 S = 0.46 >= 0.3, YES. One case passing: y >= 0.12 passes, YES.
    Every case: y = 0 fails and y = 0.2 passes, so NEITHER. A residual of 0.5 fails every case: NO under all three."""
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    v = values(tmp_path, 0.1 * math.exp(0.3), 0.2)
    mk = lambda how: with_y(0, 0.2, how, residual="ln(A) - ln(c) - ln(B)", piece="abs(3 * x) + y", used_to="test only", rate=2)
    assert answer(tmp_path, mk(F.COMBINE_LARGEST), v)["answer"] == "YES"
    assert answer(tmp_path, mk(F.COMBINE_ANY), v)["answer"] == "YES"
    out = answer(tmp_path, mk(F.COMBINE_EVERY), v); assert out["answer"] == "NEITHER" and "some cases pass" in out["reason"]
    far = values(tmp_path, 0.1 * math.exp(0.5), 0.2, name="far.json")
    for how in (F.COMBINE_LARGEST, F.COMBINE_ANY, F.COMBINE_EVERY):
        assert answer(tmp_path, mk(how), far)["answer"] == "NO", how
    near = values(tmp_path, 0.1 * math.exp(0.03), 0.2, name="near.json")
    assert answer(tmp_path, mk(F.COMBINE_EVERY), near)["answer"] == "YES"
    for how in (F.COMBINE_LARGEST, F.COMBINE_ANY, F.COMBINE_EVERY):
        assert "favours" in how


def test_neither_for_each_other_reason(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    f = form()
    assert "not the sealed one" in answer(tmp_path, f, values(tmp_path, 0.1, 0.2), seal="0" * 64)["reason"]
    assert "edition" in answer(tmp_path, f, values(tmp_path, 0.1, 0.2, edition="another"))["reason"]
    assert "made-up" in answer(tmp_path, f, values(tmp_path, 0.1, 0.2, made_up=False))["reason"]
    assert "cannot be reckoned" in answer(tmp_path, f, values(tmp_path, -0.1, 0.2))["reason"]
    for bad in (True, float("inf")):
        p = values(tmp_path, bad, 0.2, name="bad.json")
        assert answer(tmp_path, f, p)["answer"] == "NEITHER", bad


def test_the_measurements_error_and_the_spread_count_only_if_the_form_says_so(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    a = 0.1 * math.exp(0.1)
    v = values(tmp_path, a, 0.2, ea=0.1 * a)                             # with its error, S = 0.03 + 0.1 linearly
    assert answer(tmp_path, form(), v)["answer"] == "YES"
    g = form(); g["error"]["measurement_error"] = "not in S"; assert answer(tmp_path, g, v)["answer"] == "NO"
    w = values(tmp_path, a, 0.2, name="w.json")
    h = form(); h["prediction"]["parameters"][0]["other_hands_and_their_values"] = [{"hand": "seat two", "value": 0.6}]
    assert answer(tmp_path, h, w)["answer"] == "NO"
    h["error"]["spread_between_hands"] = "in S"; assert answer(tmp_path, h, w)["answer"] == "YES"


def test_a_rehearsal_leaves_no_record(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "measured_keys", lambda: KEYS)
    assert answer(tmp_path, form(), values(tmp_path, 0.1, 0.2))["answer"] == "YES"
    assert not (tmp_path / "records").exists()


def test_the_program_reads_the_form_the_values_and_its_own_two_files_and_nothing_else():
    """CHANGED 2026-12-31 (Review 105, R105-4): the test was named *reads the form and nothing else* and looked for four
    strings. It reads the program's syntax now: every read is of the form, of the file of values, or of a file whose
    hash it takes (this program and form.py); it opens nothing else, runs nothing, and writes only its record."""
    import ast
    src = (ROOT / "scripts" / "look" / "compare_one_look.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    reads = sorted({ast.unparse(n.func.value) for n in ast.walk(tree) if isinstance(n, ast.Call)
                    and isinstance(n.func, ast.Attribute) and n.func.attr in ("read_bytes", "read_text")})
    assert reads == ["pathlib.Path(form_path)", "pathlib.Path(path)", "pathlib.Path(values_path)"], reads
    sha_reads = [n for f in ast.walk(tree) if isinstance(f, ast.FunctionDef) and f.name == "sha" for n in ast.walk(f)
                 if isinstance(n, ast.Attribute) and n.attr == "read_bytes"]
    assert len(sha_reads) == 1                                                # pathlib.Path(path) is the hash's, in sha()
    calls = {n.func.id for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
    assert not calls & {"open", "eval", "exec", "compile", "__import__"}, calls & {"open", "eval", "exec", "compile", "__import__"}
    imports = {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names} | \
              {(n.module or "").split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    assert not imports & {"os", "subprocess", "socket", "urllib", "requests", "shutil"}, imports
    writes = sorted({ast.unparse(n.func.value) for n in ast.walk(tree) if isinstance(n, ast.Call)
                     and isinstance(n.func, ast.Attribute) and n.func.attr in ("write_text", "write_bytes")})
    assert writes == ["record"], writes
    assert "measured.json" not in src


def test_m236_1_a_measured_inputs_own_error_is_in_s(tmp_path, monkeypatch):
    """Main's case: the residual is off by 0.3 through an input z that is measured and stands in the prediction, known
    to 0.5. With the measurement's error in S it is a YES; the old program left z's error out and said NO."""
    f = form()
    f["prediction"]["residual"] = "ln(A) - ln(c) - ln(B) - z"
    f["inputs"].append({"symbol": "z", "measured": True, "key": "made_up_z", "used_for": "the prediction",
                        "bound_if_not_measured": "n/a", "rate_bound": "none", "combined_by": "n/a, it is measured"})
    f["luck"]["ranges"].append({"key": "made_up_z", "range": [-5, 5], "spaced": "evenly"})     # M240: it stands in the prediction
    v = values(tmp_path, 0.1 * math.exp(0.3), 0.2, more={"made_up_z": {"value": 0.0, "error": 0.5}})
    assert "above s_max" in answer(tmp_path, f, v)["reason"]             # S = 0.03 + 0.5 is above 0.5: not asked at all
    f["band"]["s_max"] = 1.0
    assert answer(tmp_path, f, v)["answer"] == "YES"
    g = copy.deepcopy(f); g["error"]["measurement_error"] = "not in S"
    assert answer(tmp_path, g, v)["answer"] == "NO"                      # what the old program said with the error in S
    missing = values(tmp_path, 0.1, 0.2, name="noerr.json", more={"made_up_z": {"value": 0.0}})
    assert "no finite error" in answer(tmp_path, f, missing)["reason"]


def test_m236_2_a_no_over_a_bound_needs_a_rate_bound(tmp_path, monkeypatch):
    """A NO over a walked bound is said only if nothing between two steps could turn it: without a rate bound it is
    NEITHER; with a rate bound that leaves room, NEITHER; with one that does not, NO."""
    v = values(tmp_path, 0.1 * math.exp(1.3), 0.2, x=0.01 / 3, ea=0, eb=0)   # the residual runs from 1.3 to 0.3 over y
    for how in (F.COMBINE_LARGEST, F.COMBINE_ANY, F.COMBINE_EVERY):
        f = with_y(0, 1, how, rate="none"); f["error"]["measurement_error"] = "not in S"
        out = answer(tmp_path, f, v); assert out["answer"] == "NEITHER" and "rate bound" in out["reason"], how
        f = with_y(0, 1, how, rate=1); f["error"]["measurement_error"] = "not in S"
        assert answer(tmp_path, f, v)["answer"] == "NO", how                 # margin 0.025, the least miss 0.28
        f = with_y(0, 1, how, rate=20); f["error"]["measurement_error"] = "not in S"
        assert answer(tmp_path, f, v)["answer"] == "NEITHER", how            # margin 0.5: a pass between steps is possible


def test_m236_3_a_rehearsal_takes_no_name_of_the_list(tmp_path):
    """A look cannot be dressed as a rehearsal: real names on the form, made-up values, no record."""
    f = form()
    f["observables"][0]["entries"] = ["V_td", "V_ts"]; f["observables"][0]["from_entries"] = "sqrt(V_td**2 + V_ts**2)"
    out = answer(tmp_path, f, values(tmp_path, 0.1, 0.2))
    assert out["answer"] == "NEITHER" and "takes no name of the list" in out["reason"] and "V_td" in out["reason"]
    assert not (tmp_path / "records").exists()
