"""2026-11-29 (the framework's thin path; register row P-885; main's M92; R90-1): Review 90's three items in its readers'
own words. The looser patterns and the stale docstrings are planted first as failing cases; the rules no test guarded are
held here, each test failing when its rule is taken out."""
import copy
import importlib.util
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


T = _load("intake_tests_for_r90_words", "tests/test_queue_intake.py")
IN = T.IN
QS = IN.QS
ARABIC = "٠٠٠١"          # 0001 in Arabic-Indic digits


# ---- reader A's three looser patterns
def test_the_schema_s_numbers_are_ascii_digits_r90():
    assert QS.ID.fullmatch("Q0001") and not QS.ID.fullmatch("Q" + ARABIC)
    assert QS.SEAT_CODE.fullmatch("fam1-v1-unset-01") and not QS.SEAT_CODE.fullmatch("fam١-v1-unset-01")
    assert QS.at_ok("2026-11-29T05:00:00Z") and not QS.at_ok("٢٠٢٦-11-29T05:00:00Z")


def test_a_branch_with_dot_dot_anywhere_is_refused_r90():
    assert QS.branch_ok("seat/a.b") and not QS.branch_ok("seat/a..b") and not QS.branch_ok("a../b")


def test_a_title_with_a_carriage_return_is_refused_r90():
    S = _load("schema_tests_for_r90_words", "tests/test_queue_schema.py")
    card = copy.deepcopy(S.TWIN)
    assert QS.card_problems(card, "Q0007", None) == []
    card["title"] = "one line\rand another"
    assert any("title is not one line" in p for p in QS.card_problems(card, "Q0007", None))


# ---- reader A's three stale docstrings
def test_the_schema_s_docstring_names_every_move_that_is_the_runner_s_alone_r90():
    doc = QS.__doc__
    moves = doc[doc.index("THE MOVES."):doc.index("THE MOVES.") + 600]
    for status in QS.RUNNER_ONLY:
        assert status.replace("_", " ") in moves or status in moves, status


def test_relay_debt_s_docstring_says_what_the_gate_does_not_check_r90():
    RD = _load("relay_debt_for_r90_words", "scripts/checks/relay_debt.py")
    i = RD.__doc__.index("A seat may not mark its own relay BANKED")
    assert "not checked by this gate" in RD.__doc__[i:i + 500]


def test_the_intake_s_docstring_tells_the_offer_by_the_rule_the_re_offer_and_the_last_offer_s_clock_r90():
    doc = IN.__doc__
    assert "the round offers it itself by the offers tool's rule" in doc and "re-offer" in doc
    assert "72 hours after the last offer" in doc


# ---- the rules no test guarded
def test_heavy_file_reads_the_author_s_result_as_landed_on_main_with_its_commit_r90(tmp_path):
    g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=tmp_path, check=True,
                                  capture_output=True, text=True).stdout
    g("init", "-q", "-b", "main")
    got, where = IN.heavy_file(tmp_path, "Q0001")
    assert got is None and where == "queue/heavy/Q0001.json"
    (tmp_path / "queue" / "heavy").mkdir(parents=True)
    (tmp_path / "queue" / "heavy" / "Q0001.json").write_text(json.dumps({"card": "Q0001"}))
    g("add", "-A")
    g("commit", "-q", "-m", "a result")
    got, where = IN.heavy_file(tmp_path, "Q0001")
    assert got == {"card": "Q0001"} and where == "queue/heavy/Q0001.json at %s" % g("rev-parse", "--short", "HEAD").strip()
    (tmp_path / "queue" / "heavy" / "Q0001.json").write_text("{not json")
    assert IN.heavy_file(tmp_path, "Q0001")[0] == {}                      # a result that is not JSON holds nothing


def _offered(deciding, hours_ago_offer):
    import datetime
    at = datetime.datetime(2026, 11, 29, 12, 0, 0)
    off = (at - datetime.timedelta(hours=hours_ago_offer)).strftime("%Y-%m-%dT%H:%M:%SZ")
    hist = [{"at": "2026-11-20T10:00:00Z", "status": "FILED", "by": "runner", "note": "n"},
            {"at": "2026-11-20T11:00:00Z", "status": "REPRODUCED", "by": "runner", "note": "n"},
            {"at": off, "status": "OFFERED", "by": "runner", "note": "offered to fam3-v1-high-01 on agy/x (queue/OFFERS.json)"}]
    return {"id": "Q0001", "seat_code": "fam2-v5-high-01", "branch": "seat/a", "commit": "a" * 40,
            "card_path": "relays/claims/CLAIM_x.md", "title": "t", "status": "OFFERED", "deciding": deciding, "heavy": False,
            "refiles": [], "history": hist}, at.strftime("%Y-%m-%dT%H:%M:%SZ")


def _peer_stage(tmp_path, rec, at):
    q = tmp_path / "q"
    (q / "cards").mkdir(parents=True)
    (q / "cards" / "Q0001.json").write_text(json.dumps(rec))
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=repo, check=True)
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "m"], cwd=repo,
                   check=True)
    out = IN.round_(q, root=repo, record_root=repo, refs=[], codes={"seat/a": "fam2-v5-high-01"}, at=at, limit=60,
                    allow_static=True, offers_file=repo / "none", settlements_file=repo / "none")
    return out[0]["Q0001"], out[3]


def test_the_peer_stage_ends_72_hours_after_the_last_offer_at_banking_or_not_banked_r90(tmp_path):
    assert IN.PEER_HOURS == 72
    rec, at = _offered(True, 71)
    assert _peer_stage(tmp_path / "a", rec, at)[0]["status"] == "OFFERED"
    rec, at = _offered(True, 72)
    got, report = _peer_stage(tmp_path / "b", rec, at)
    assert got["status"] == "AT_BANKING" and "no peer check: no note held within 72 hours of the offer" in got["history"][-1]["note"]
    rec, at = _offered(False, 72)
    got, report = _peer_stage(tmp_path / "c", rec, at)
    assert got["status"] == "NOT_BANKED", report


def test_a_banking_seat_s_notices_and_the_own_and_banked_asks_for_returned_r90():
    L = _load("listen_for_r90_words", "scripts/seats/listen.py")
    V1, P = "fam1-v1-unset-04", "fam2-v5-high-01"
    banking = {"V1": {"code": V1, "branch": "sm/banking"}, "V2": {"code": "fam1-v1-unset-05", "branch": "sm2/banking"}}
    hist = [{"status": "FILED", "note": ""}, {"status": "AT_BANKING", "note": "to banking"},
            {"status": "RETURNED", "note": "the banking verdicts: RETURN and RETURN"}]
    card = {"seat_code": P, "status": "RETURNED", "card_path": "relays/claims/CLAIM_x.md", "history": hist}
    notices = [{"card": "Q0001", "at": "t", "text": "Q0001 at banking: both seals first sighted"}]
    assert list(L.notices_for(notices, {"Q0001": card}, V1, banking, set()).values()) == [
        "notice of the round of t: Q0001 at banking: both seals first sighted"]
    assert L.notices_for(notices, {"Q0001": card}, "fam3-v1-high-01", banking, set()) == {}
    asks = L.queue_asks({"Q0001": card}, [], P, banking)
    assert asks["own:Q0001:3"].startswith("Q0001 (your card relays/claims/CLAIM_x.md) is RETURNED, with its reasons")
    assert L.queue_asks({"Q0001": card}, [], V1, banking) == {
        "banked:Q0001:RETURNED": "Q0001, which you bank as V1, is now RETURNED: the banking verdicts: RETURN and RETURN"}


def test_the_settlements_file_s_other_cases_r90(tmp_path):
    ST = _load("settlements_for_r90_words", "tests/test_queue_settlements.py")
    main, q, f, _ = ST._setup(tmp_path / "list", {"Q0001": ST._card("Q0001")}, [ST._s(card=["Q0001"])])
    got, problems = IN.read_settlements(f)                                # a card that is not an id: refused, no crash
    assert got == {} and any("is not a card's id" in p for p in problems), problems
    main, q, f, _ = ST._setup(tmp_path / "unknown", {"Q0001": ST._card("Q0001")}, [ST._s(card="Q0099")])
    cards, _, _, report, _ = ST._round(main, q, f)
    assert any("Q0099" in r and "the queue holds no card" in r for r in report), report     # said, not passed over
    main, q, f, _ = ST._setup(tmp_path / "twice", {"Q0001": ST._card("Q0001")}, [ST._s(), ST._s(outcome="REFUSED")])
    cards, _, _, report, _ = ST._round(main, q, f)
    assert cards["Q0001"]["status"] == "SPLIT" and any("settled twice" in r for r in report)


def test_a_landing_is_refused_when_main_moves_more_than_rebases_times_r90(tmp_path, monkeypatch):
    LT = _load("land_tests_for_r90_words", "tests/test_queue_land.py")
    o = LT._origin(tmp_path, monkeypatch)
    monkeypatch.setattr(LT.L, "REBASES", 0)
    monkeypatch.setattr(LT.L.onto_main_as_it_stands, "__defaults__", (0,))
    suite = LT._suite_that_moves_main(o, {"docs/OTHER.md": "main's\n"})
    status, report, _ = LT._land(tmp_path, o, LT._landing(tmp_path), suite=suite)
    assert status == 1 and any("main moved 1 times while this landing was checked" in r for r in report), report


def test_a_landing_whose_own_file_differs_when_written_again_is_refused_r90(tmp_path, monkeypatch):
    LT = _load("land_tests_for_r90_words_b", "tests/test_queue_land.py")
    o = LT._origin(tmp_path, monkeypatch)
    real, calls = LT.L.write_landing, []

    def write_then_change(clone, d, meta, rec, arc, row, at):
        written = real(clone, d, meta, rec, arc, row, at)
        calls.append(1)
        if len(calls) == 2:                                               # written again on main as it stands
            p = pathlib.Path(clone) / "frontier" / ("B%d_%s" % (arc, meta["slug"])) / "FINDINGS.md"
            p.write_bytes(p.read_bytes() + b" ")
        return written

    monkeypatch.setattr(LT.L, "write_landing", write_then_change)
    suite = LT._suite_that_moves_main(o, {"docs/OTHER.md": "main's\n"})
    status, report, _ = LT._land(tmp_path, o, LT._landing(tmp_path), suite=suite)
    assert status == 1 and any("the landing's own files differ from those checked" in r for r in report), report
