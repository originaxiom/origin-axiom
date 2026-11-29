"""2026-11-29 (the framework's thin path; register row P-885; main's M88 point 2, "the rest": Review 90's findings that main
had not checked). Each is planted here as a failing case first, then mended; the README of the send says, for any not
mended, why not."""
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


T = _load("intake_tests_for_r90_rest", "tests/test_queue_intake.py")
IN = T.IN
QS, BK = IN.QS, IN.BK


# ---- reader A
def test_a1_a_settlement_cites_the_commit_that_added_its_entry_r90(tmp_path):
    ST = _load("settlements_for_r90_rest", "tests/test_queue_settlements.py")
    main, q, f, first = ST._setup(tmp_path, {"Q0001": ST._card("Q0001")}, [ST._s()])
    d = json.loads(f.read_text())
    d["note"] = "the note of the file, edited later"
    f.write_text(json.dumps(d))
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qam", "the note"], cwd=main, check=True)
    cards, _, _, report, _ = ST._round(main, q, f)
    assert cards["Q0001"]["history"][-1]["note"].startswith("settled in queue/SETTLEMENTS.json at %s:" % first), report


def _heavy_good():
    text = T._card("a count that holds", "good", stated="a" * 40)
    rec = {"id": "Q0001", "branch": "seat/a", "card_path": "relays/claims/CLAIM_good.md", "commit": "a" * 40}
    _t, f, _ = IN.CF.read(text)
    m, d = IN.CF.SCRIPT.match(f["decisive script"]), IN.CF.DECISIVE.fullmatch(f["decisive lines"])
    got = {"at": "t", "branch": "seat/a", "card": "Q0001", "commit": "a" * 40, "control_exit": 1, "guard": "g",
           "path": rec["card_path"], "reasons": [], "status": "REPRODUCED", "versions": {},
           "script": {"path": m.group(1), "sha256": IN.CF.HEX16.search(f["decisive script"]).group(1)},
           "decisive": {"lines": int(d.group(1)), "sha256": d.group(2)}}
    return rec, got, text


def test_a2_a_heavy_result_whose_control_exit_is_true_is_refused_r90():
    rec, got, text = _heavy_good()
    assert IN.heavy_problems(rec, got, text) == []
    assert any("control exited" in p for p in IN.heavy_problems(rec, dict(got, control_exit=True), text))


def test_a3_a_card_is_registered_by_a_row_that_names_its_file_not_one_whose_name_holds_it_r90():
    HD = _load("harvest_for_r90_rest", "scripts/checks/harvest_debt.py")
    card = "relays/claims/CLAIM_a.md"
    assert HD.card_receipts({card: 1}, "s/x", set(), [{"text": "s | CLAIM_a.md | read"}])[1] == [card]
    assert HD.card_receipts({card: 1}, "s/x", set(), [{"text": "s | OLD_CLAIM_a.md.bak | another"}])[2] == [card]


def test_a4_a_notice_s_offer_is_matched_by_the_seat_s_whole_code_r90():
    L = _load("listen_for_r90_rest", "scripts/seats/listen.py")
    me = "fam3-v1-high-01"
    rec = {"seat_code": "fam2-v1-unset-01", "status": "OFFERED", "card_path": "p",
           "history": [{"status": "OFFERED", "note": "offered to fam3-v1-high-011 on x (queue/OFFERS.json)"}]}
    assert L.notices_for([{"card": "Q0001", "at": "t", "text": "Q0001: a notice"}], {"Q0001": rec}, me, {}, set()) == {}


def test_a5_the_rounds_walk_their_cards_in_queue_order_r90():
    src = (ROOT / "scripts" / "queue" / "intake.py").read_text(encoding="utf-8")
    assert "for cid in sorted(cards):" not in src
    assert IN.queue_order({"Q10000": {}, "Q9999": {}}) == ["Q9999", "Q10000"]


def test_a6_offered_peered_and_at_banking_are_the_runner_s_moves_in_the_schema_r90():
    for status in ("OFFERED", "PEERED", "AT_BANKING"):
        moves = {"OFFERED": ["FILED", "REPRODUCED", "OFFERED"], "PEERED": ["FILED", "REPRODUCED", "OFFERED", "PEERED"],
                 "AT_BANKING": ["FILED", "REPRODUCED", "OFFERED", "AT_BANKING"]}[status]
        hist = [{"at": "2026-11-28T1%d:00:00Z" % i, "status": s, "by": "runner", "note": "n"} for i, s in enumerate(moves)]
        hist[-1]["by"] = "main"
        assert any("runner's move" in p for p in QS.history_problems(hist, status, "fam2-v1-unset-01")), status


# ---- reader B
def _land_tests():
    return _load("land_tests_for_r90_rest", "tests/test_queue_land.py")


def test_b1_a_landing_is_refused_when_main_as_it_stands_does_not_descend_from_its_base_r90(tmp_path, monkeypatch):
    LT = _land_tests()
    o = LT._origin(tmp_path, monkeypatch)
    code = ("import subprocess, shlex, sys, pathlib\no = pathlib.Path(%r)\n"
            "subprocess.run(['git', 'commit', '-q', '--amend', '-m', 'main rewritten'], cwd=o, check=True)\n"
            "r = subprocess.run(shlex.split(%r), capture_output=True, text=True)\nprint(r.stdout); sys.exit(r.returncode)\n"
            % (str(o), LT.SUITE))
    status, report, _ = LT._land(tmp_path, o, LT._landing(tmp_path), suite="python3 -c %s" % __import__("shlex").quote(code))
    assert status == 1 and any("does not descend from" in r for r in report), report


def test_b3_a_record_with_no_history_is_refused_not_a_crash_r90():
    L = _load("land_for_r90_rest", "scripts/queue/land.py")
    assert any("history" in p for p in L.card_problems({"status": "VERIFIED"}, "Q0001", ""))
    assert any("history" in p for p in L.card_problems({"status": "VERIFIED", "history": []}, "Q0001", ""))


def test_b4_a_peer_note_sighted_at_the_offer_s_own_time_is_refused_r90(tmp_path):
    R = _load("review90_for_rest", "tests/test_queue_review90.py")
    PT = R.PT
    tmp_path.mkdir(parents=True, exist_ok=True)
    repo, q, cid, g = PT._setup(tmp_path)
    rec = IN.read_queue_dir(q)[0][cid]
    note = PT._note(cid, rec["commit"])
    PT._file_note(repo, g, note)
    commit = g("rev-parse", "origin/seat/p").strip()
    blob = g("rev-parse", "%s:%s" % (commit, R.PN.note_path(cid))).strip()
    offered = [e["at"] for e in rec["history"] if e["status"] == "OFFERED"][-1]
    entries = [{"at": offered, "blob": blob, "branch": "seat/p", "commit": commit, "path": R.PN.note_path(cid), "what": "peer"}]
    out = R.PN.check(repo, note, commit, "seat/p", rec, IN._card_text(repo, rec), entries, limit=60, allow_static=True)
    assert not out["ok"] and any("before the card was offered" in r or "at the time it was offered" in r
                                 for r in out["reasons"]), out


def test_b5_a_seal_round_of_type_bool_is_refused_r90():
    P = _load("plants_for_r90_rest", "scripts/queue/plants.py")
    line = json.dumps({"round": True, "sha256": "a" * 64})
    assert P.read_seals(line)[1] != []


def test_b6_the_plants_measure_reads_a_seat_s_file_by_the_card_s_whole_id_r90():
    P = _load("plants_for_r90_rest_b", "scripts/queue/plants.py")
    assert P.names_card("relays/claims/banking/VERDICT_Q0001.json", "Q0001")
    assert not P.names_card("relays/claims/banking/VERDICT_Q00010.json", "Q0001")
    src = (ROOT / "scripts" / "queue" / "plants.py").read_text(encoding="utf-8")
    assert 'rec["id"] in e.get("path", "")' not in src


def test_b7_a_nonce_used_by_two_rounds_is_refused_r90():
    P = _load("plants_for_r90_rest_c", "scripts/queue/plants.py")
    assert P.nonce_problems({1: "a" * 64, 2: "b" * 64}) == []
    assert P.nonce_problems({1: "a" * 64, 2: "a" * 64}) != []
    src = (ROOT / "scripts" / "queue" / "plants.py").read_text(encoding="utf-8")
    assert "nonce_problems(" in src[src.index("def problems("):]


def test_b8_an_unhashable_known_failure_id_is_reported_not_a_crash_r90():
    BL = _load("baseline_for_r90_rest", "scripts/queue/baseline.py")
    d = {"note": "n", "tests": [{"id": ["a", "list"], "row": "P-1", "why": "w"}], "gates": []}
    assert BL.ids(d) == {"tests": set(), "gates": set()}
    assert any("no id" in p for p in BL.form_problems(d))


def test_b9_two_banking_seats_on_one_branch_bank_nothing_r90(tmp_path):
    f = tmp_path / "B.json"
    f.write_text(json.dumps({"V1": {"code": "fam1-v1-unset-04", "branch": "sm/banking"},
                             "V2": {"code": "fam1-v1-unset-05", "branch": "sm/banking"}}))
    assert BK.seats(f) == {}


def test_b10_a_banking_check_is_kept_only_for_the_same_mode_of_run_r90(monkeypatch):
    monkeypatch.setattr(BK, "_at", lambda root, ref, path: ("x", "blob of " + path))
    rec = {"id": "Q0001"}
    s = {"code": "fam1-v1-unset-04", "branch": "sm/banking"}
    first = BK.check_verdict(ROOT, "Q0001", rec, "", s, [], "t", allow_static=False, run=False)
    cached = dict(first, ok=True, verdict="ACCEPT", reasons=[])
    assert BK.check_verdict(ROOT, "Q0001", rec, "", s, [], "t", allow_static=False, cached=cached, run=False) is cached
    assert BK.check_verdict(ROOT, "Q0001", rec, "", s, [], "t", allow_static=True, cached=cached, run=False) is not cached


def test_b11_a_flag_given_last_without_its_value_is_not_a_crash_r90(capsys):
    for rel, argv in (("scripts/queue/intake.py", ["--queue-dir"]), ("scripts/queue/land.py", ["--landing"]),
                      ("scripts/queue/plants.py", ["--seal"]), ("scripts/queue/baseline.py", ["--compare"])):
        m = _load("cmd_" + pathlib.Path(rel).stem, rel)
        assert m.main(argv) == 2, (rel, argv)          # refused, saying which flag needs a value; no traceback
    assert "needs a value" in capsys.readouterr().err
