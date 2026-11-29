"""2026-11-29 (main's M98; R91-1; register row P-885): Review 91's findings in the queue's code, each planted first as a
failing case on main's code, then mended."""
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


PL = _load("plant_tests_for_review91", "tests/test_queue_plants.py")
P = PL.P
SEATS = {"V1": {"code": "fam1-v1-unset-04", "branch": "sm/banking"}, "V2": {"code": "fam1-v1-unset-05", "branch": "sm2/banking"}}


def _measured(tmp_path, stage):
    led = dict(PL._ledger(), plants=[dict(PL._ledger()["plants"][0], stage=stage)])
    g = PL._repo(tmp_path / "r")
    raw = PL._seal(tmp_path / "r", g, led, at="2026-11-28T12:00:00+00:00")
    PL._open(tmp_path / "r", g, led, raw, at="2026-11-28T18:00:00+00:00")
    (tmp_path / "r" / "queue" / "BANKING_SEATS.json").write_text(json.dumps(SEATS))
    (tmp_path / "r" / "queue" / "SEAT_CODES.json").write_text(json.dumps({"codes": {"seat/p": "fam3-v1-high-01"}}))
    return P.measure(PL._queue(tmp_path), root=tmp_path / "r")



def test_b_a_banking_stage_plant_counts_against_the_banking_seats_alone(tmp_path):
    m = _measured(tmp_path, "banking")
    assert m["seats"] == {"fam1-v1-unset-04": [1, 1], "fam1-v1-unset-05": [0, 1]}, m


def test_b_a_peer_stage_plant_counts_against_the_peer_alone(tmp_path):
    m = _measured(tmp_path, "peer")
    assert m["seats"] == {"fam3-v1-high-01": [1, 1]}, m


def test_b_a_plant_for_both_stages_counts_against_both(tmp_path):
    m = _measured(tmp_path, "both")
    assert m["seats"] == {"fam1-v1-unset-04": [1, 1], "fam1-v1-unset-05": [0, 1], "fam3-v1-high-01": [1, 1]}, m


# ---- reader A
IN = _load("intake_for_review91", "scripts/queue/intake.py")
QS, RR, PN = IN.QS, IN.RR, IN.PN


def test_a1_a_card_settled_twice_moves_by_neither_entry_even_when_the_first_is_invalid(tmp_path):
    good = {"card": "Q0001", "branch": "seat/a", "path": "relays/claims/CLAIM_a.md", "outcome": "VERIFIED", "by": "main",
            "why": "VERIFIED: main recomputed the disputed point."}
    f = tmp_path / "SETTLEMENTS.json"
    f.write_text(json.dumps({"note": "n", "settlements": [dict(good, outcome="LANDED"), good]}))
    out, bad = IN.read_settlements(f)
    assert "Q0001" not in out and any("settled twice" in b for b in bad), (out, bad)
    f.write_text(json.dumps({"note": "n", "settlements": [good]}))
    assert "Q0001" in IN.read_settlements(f)[0]


def test_a2_no_page_or_comment_says_mains_cards_go_to_the_first_peer():
    for rel in ("queue/README.md", "scripts/queue/intake.py"):
        text = (ROOT / rel).read_text(encoding="utf-8")
        assert "main's own cards go to the first peer" not in text and "main's cards to the first peer" not in text, rel


def test_a3_a_decisive_count_that_is_a_boolean_is_refused():
    note = {"card": "Q0001", "card_commit": "a" * 40, "peer_code": "fam3-v1-max-01", "finding": "reproduced",
            "script": {"path": "p.py", "sha256": "0" * 16, "run_as": "python3 p.py", "control": "python3 p.py --plant"},
            "decisive": {"lines": True, "sha256": "0" * 16}, "note": "a note"}
    assert any("decisive is not" in b for b in PN.form_problems(note))
    rec = {"id": "Q0001", "branch": "seat/a", "card_path": "c.md", "commit": "a" * 40}
    got = {k: None for k in IN.HEAVY_KEYS}
    got.update(card="Q0001", branch="seat/a", path="c.md", commit="a" * 40, control_exit=1, status="REPRODUCED", reasons=[],
               script={"path": "s.py", "sha256": "0" * 16}, decisive={"lines": True, "sha256": "0" * 16})
    card = ("- decisive script: s.py, SHA-256 %s, depends on the standard library, run as python3 s.py, output SHA-256 %s\n"
            "- decisive lines: 1 lines marked \"DECISIVE:\", SHA-256 %s\n" % ("0" * 16, "0" * 16, "0" * 16))
    assert any("decisive lines" in b for b in IN.heavy_problems(rec, got, "# CLAIM CARD — x\n\n" + card))


def test_a4_a_notice_names_a_card_in_ascii_digits_only():
    assert IN.NOTICE_CARD.match("Q0012 RETURNED")
    assert not IN.NOTICE_CARD.match("Q١٢٣٤ RETURNED")


def test_a5_a_flag_given_last_is_refused_not_raised(tmp_path, capsys):
    assert QS.main(["--dir"]) == 2 and QS.main(["--ref"]) == 2
    assert RR.main(["--record"]) == 2 and RR.main(["--heavy-result"]) == 2
    assert RR.main(["--heavy-result", "Q0001", "--queue-dir"]) == 2
    note = tmp_path / "n.json"
    note.write_text("{}")
    assert PN.main([str(note), "--record"]) == 2 and PN.main([]) == 2
    assert "needs a value" in capsys.readouterr().err


def test_a6_a_title_with_any_line_separator_is_refused():
    base = {"id": "Q0001", "seat_code": "fam2-v5-high-01", "branch": "seat/a", "commit": "a" * 40,
            "card_path": "relays/claims/CLAIM_a.md", "title": "a title", "status": "FILED", "deciding": None,
            "heavy": False, "refiles": [], "history": [{"at": "2026-11-26T12:00:00Z", "status": "FILED", "by": "runner",
                                                        "note": "filed"}]}
    for sep in (" ", " ", "\x0b", "\x0c", "\x1c", "\x1d", "\x1e", "\x85"):
        card = dict(base, title="a%stitle" % sep)
        assert any("title is not one line" in b for b in QS.card_problems(card, "Q0001")), repr(sep)


def test_a7_a_card_file_named_strays_is_a_stray_not_the_strays_list(tmp_path):
    (tmp_path / "(strays).json").write_text(json.dumps({"id": "Q0001"}))
    (tmp_path / "notes.txt").write_text("x")
    cards = QS.read_dir(tmp_path)
    bad = QS.queue_problems(cards)
    assert any("not cards" in b and "(strays).json" in b and "notes.txt" in b for b in bad), bad


def test_a8_a_flag_followed_by_another_flag_is_refused(capsys):
    assert IN.main(["--queue-dir", "q", "--at", "--write"]) == 2
    assert "--at needs a value" in capsys.readouterr().err
    assert IN.main(["--queue-dir", "q", "--at", "yesterday"]) == 2


def test_a9_a_date_that_is_no_date_is_a_problem_not_a_crash(tmp_path, monkeypatch):
    spec = importlib.util.spec_from_file_location("relay_debt_for_r91", ROOT / "scripts" / "checks" / "relay_debt.py")
    RD = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(RD)
    led = tmp_path / "RELAY_LEDGER.md"
    led.write_text("| `CC_TO_SM_2026-10-02_X.md` | OPEN | 2026-13-45 | cc to sm, a relay of some length |\n")
    monkeypatch.setattr(RD, "LEDGER", led)
    fails, stale, counts = RD.check()
    assert any("CC_TO_SM_2026-10-02_X.md" in f and "is not a date" in f for f in fails), fails


# ---- reader B
LS = _load("land_settled_tests_for_review91", "tests/test_queue_land_settled.py")
LT, L = LS.LT, LS.L
GT = _load("gates_for_review91", "scripts/gates/gates.py")


def test_b1_a_landing_whose_card_or_slug_is_not_text_is_refused_not_raised(tmp_path):
    d = LT._landing(tmp_path)
    for k, v in (("card", 7), ("slug", ["a"]), ("title", None)):
        meta = json.loads((d / "LANDING.json").read_text())
        (d / "LANDING.json").write_text(json.dumps(dict(meta, **{k: v})))
        got, bad = L.read_landing(d)
        assert any("one line of text" in b for b in bad), (k, bad)
        (d / "LANDING.json").write_text(json.dumps(meta))


def test_b3_written_again_on_main_as_it_stands_it_rechecks_landed_already(tmp_path, monkeypatch):
    o = LT._origin(tmp_path, monkeypatch)
    cl = (o / "CHANGELOG.md").read_text()
    entry = "# Changelog\n\n## THE COUNT, LANDED BY ANOTHER (B13; queue card Q0001) (2026-11-27)\n\nx.\n\n"
    suite = LT._suite_that_moves_main(o, {"CHANGELOG.md": entry + cl[len("# Changelog\n\n"):]})
    status, report, _ = LT._land(tmp_path, o, LT._landing(tmp_path), suite=suite)
    assert status == 1 and any("is landed already" in r for r in report), report


def test_b3_written_again_on_main_as_it_stands_it_rechecks_the_settlement(tmp_path, monkeypatch):
    o = LS._settled(tmp_path, monkeypatch)
    rec = json.loads(LT._g(o, "show", "queue:queue/cards/Q0001.json"))
    turned = {"note": "n", "settlements": LS._settle(rec, outcome="RETURNED", why="RETURNED: on a second reading it holds.")}
    suite = LT._suite_that_moves_main(o, {"queue/SETTLEMENTS.json": json.dumps(turned)})
    status, report, _ = LT._land(tmp_path, o, LT._landing(tmp_path), suite=suite)
    assert status == 1 and any("settles Q0001 RETURNED, not VERIFIED" in r for r in report), report


def test_b4_the_records_verdict_pair_is_held_to_the_verdicts_derived_again(tmp_path, monkeypatch):
    o = LS._settled(tmp_path, monkeypatch)
    q = LS._queue_copy(tmp_path, "q", lambda r: r["history"][-2].update(note="the banking verdicts: REFUSE and RETURN"))
    status, report, _ = LT._land(tmp_path, o, LT._landing(tmp_path), queue_dir=q)
    assert status == 1 and any("the record's SPLIT reads REFUSE and RETURN" in r for r in report), report


def test_b5_the_landing_tools_exit_codes_say_one_thing_each(tmp_path, monkeypatch, capsys):
    lock = tmp_path / "landing.lock"
    lock.write_text("held")
    status, report, _ = L.land(tmp_path / "nowhere", lock=lock)
    assert status == 3 and "holds the lock" in report[0]                  # the lock: 3; a refusal: 1; a usage error: 2
    assert L.main(["--landing"]) == 2 and L.main([]) == 2
    assert "--lock" in L.__doc__.split("python3 scripts/queue/land.py", 1)[1].split("\n", 1)[0]


def test_b6_a_prepared_arc_with_a_file_that_is_not_utf8_is_refused(tmp_path):
    d = LT._landing(tmp_path)
    (d / "arc" / "data.bin").write_bytes(b"\xff\xfe\x00not text")
    meta, bad = L.read_landing(d)
    assert any("arc/data.bin is not UTF-8 text" in b for b in bad), bad


def test_b7_a_ledgers_name_is_its_round_once_and_a_stray_name_does_not_crash_the_measure(tmp_path):
    assert P.LEDGER_NAME.fullmatch("ROUND_1.json") and not P.LEDGER_NAME.fullmatch("ROUND_01.json")
    assert not P.LEDGER_NAME.fullmatch("ROUND_١.json")
    g = PL._repo(tmp_path / "r")
    raw = PL._seal(tmp_path / "r", g, PL._ledger(), at="2026-11-28T12:00:00+00:00")
    PL._open(tmp_path / "r", g, PL._ledger(), raw, at="2026-11-28T18:00:00+00:00")
    (tmp_path / "r" / P.LEDGERS / "ROUND_01.json").write_bytes(raw)
    (tmp_path / "r" / P.LEDGERS / "ROUND_x.json").write_text("not json")
    assert any("ROUND_01.json is not named ROUND_<n>.json" in b for b in P.problems(tmp_path / "r"))
    m = P.measure(PL._queue(tmp_path), root=tmp_path / "r")
    assert [p["round"] for p in m["plants"]] == [1], m


def test_b8_both_review_gates_fail_closed_when_the_anchor_does_not_resolve(monkeypatch):
    real = GT._read
    monkeypatch.setattr(GT, "_read", lambda rel: "## Review 90 (entered 2026-11-29; B2020)\n\n**anchor-commit: `0123abc`**\n"
                        if rel == GT.REVIEWS else real(rel))
    monkeypatch.delenv("OA_REVIEW_MERGES", raising=False)
    for gate in (GT.gate_review_fires, GT.gate_review_opened):
        ok, why = gate()
        assert ok is False and "0123abc" in why and "does not resolve" in why, (gate.__name__, why)


def test_b9_practices_says_the_review_fires_at_the_40th_merge():
    text = (ROOT / "docs" / "PRACTICES.md").read_text(encoding="utf-8")
    i = text.index("## The review fires")
    assert "Past twice its period — 40 merges" not in text[i:i + 600] and "the 40th merge" in text[i:i + 600]
