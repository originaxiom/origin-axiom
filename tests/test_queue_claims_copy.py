"""2026-11-30 (main's M101; the framework's thin path; register row P-885): the card's text on the queue's branch.

A banking seat needs only the claim card, and a cloud seat's session refused to fetch a producer's branch as access to
another seat's work. The runner copies each card's text, as it stands at the card's sealed commit, to the queue's branch
(queue/claims/<id>.md), its SHA-256 in the record (claim_sha256); each round checks the copy against the commit, and a
card whose copy differs is held, said, and its copy not rewritten. The listener points a banking seat at the copy."""
import hashlib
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


PT = _load("peer_tests_for_m101", "tests/test_queue_peer_note.py")
IN = PT.IN
LS = _load("listen_for_m101", "scripts/seats/listen.py")


def _filed(tmp_path):
    """a card reproduced by a round whose queue is written with the card's copy, then offered to the peer"""
    tmp_path.mkdir(parents=True, exist_ok=True)
    repo, q, cid, g = PT._setup(tmp_path)
    cards, log = IN.read_queue_dir(q)
    IN.write(q, cards, log, {}, root=repo)
    return repo, q, cid, g, cards[cid]


def test_a_cards_text_at_its_sealed_commit_is_copied_with_its_sha256_in_the_record(tmp_path):
    repo, q, cid, g, rec = _filed(tmp_path)
    text = subprocess.run(["git", "show", "%s:%s" % (rec["commit"], rec["card_path"])], cwd=repo, capture_output=True,
                          text=True).stdout
    copy = q / "claims" / ("%s.md" % cid)
    assert copy.read_text() == text and rec["claim_sha256"] == hashlib.sha256(text.encode()).hexdigest()
    assert IN.manifest_problems(q) == []                         # the copy is one of the files the round wrote
    assert IN.QS.queue_problems({k: json.dumps(v) for k, v in IN.read_queue_dir(q)[0].items()}) == []


def test_a_card_whose_copy_differs_from_its_commit_is_held_and_its_twin_moves(tmp_path):
    repo, q, cid, g, rec = _filed(tmp_path / "held")
    (q / "claims" / ("%s.md" % cid)).write_text("# CLAIM CARD — not the card that was sealed\n")
    PT._file_note(repo, g, PT._note(cid, rec["commit"]))
    cards, _, _, report, status = PT._round(repo, q)
    assert status == 0 and cards[cid]["status"] == "OFFERED", report        # held: it moved nothing
    assert any("its copy queue/claims/%s.md differs from the card at its sealed commit" % cid in r for r in report)
    assert (q / "claims" / ("%s.md" % cid)).read_text().startswith("# CLAIM CARD — not the card")   # not rewritten
    repo, q, cid, g, rec = _filed(tmp_path / "twin")
    PT._file_note(repo, g, PT._note(cid, rec["commit"]))
    cards, _, _, report, _ = PT._round(repo, q)
    assert cards[cid]["status"] in ("PEERED", "AT_BANKING"), report


def test_a_record_whose_claim_sha256_is_not_the_commits_is_held(tmp_path):
    repo, q, cid, g, rec = _filed(tmp_path)
    cards, log = IN.read_queue_dir(q)
    cards[cid]["claim_sha256"] = "0" * 64
    IN.write(q, cards, log, {})
    PT._file_note(repo, g, PT._note(cid, rec["commit"]))
    cards, _, _, report, _ = PT._round(repo, q)
    assert cards[cid]["status"] == "OFFERED" and any("its record's claim_sha256 is 0000" in r for r in report), report


def test_each_card_has_its_own_copy_and_a_missing_one_is_written(tmp_path):
    repo, q, cid, g, rec = _filed(tmp_path)
    (q / "claims" / ("%s.md" % cid)).unlink()
    cards, log = IN.read_queue_dir(q)
    IN.write(q, cards, log, {}, root=repo)
    assert (q / "claims" / ("%s.md" % cid)).is_file()
    assert sorted(p.stem for p in (q / "claims").glob("*.md")) == sorted(cards)


def test_a_banking_seat_is_pointed_at_the_copy():
    cards = {"Q0001": {"status": "AT_BANKING", "seat_code": "fam2-v5-high-01",
                       "history": [{"status": "AT_BANKING", "note": "to banking"}]}}
    banking = {"V1": {"code": "fam1-v1-unset-04", "branch": "sm/banking"}, "V2": {"code": "fam1-v1-unset-05", "branch": "b"}}
    asks = LS.queue_asks(cards, [], "fam1-v1-unset-04", banking)
    assert "the card's text is queue/claims/Q0001.md on the queue's branch" in asks["banking:Q0001"]


def test_the_round_s_line_at_banking_names_the_copy(tmp_path):
    repo, q, cid, g, rec = _filed(tmp_path)
    PT._file_note(repo, g, PT._note(cid, rec["commit"]))
    cards, _, _, report, _ = PT._round(repo, q)
    assert any(r.startswith("%s AT_BANKING" % cid) and "its card's text: queue/claims/%s.md" % cid in r for r in report), report


def test_claim_sha256_holds_its_form_and_never_changes(tmp_path):
    rec = json.loads(json.dumps(IN.read_queue_dir(_filed(tmp_path / "a")[1])[0]["Q0001"]))
    assert IN.QS.card_problems(rec, "Q0001") == []
    assert any("claim_sha256 is not 64 hex" in b for b in IN.QS.card_problems(dict(rec, claim_sha256="x"), "Q0001"))
    r = tmp_path / "hist"
    r.mkdir()
    g = PT._g(r)
    g("init", "-q", "-b", "queue")
    (r / "queue" / "cards").mkdir(parents=True)
    (r / "queue" / "SIGHTINGS.jsonl").write_text("")
    for sha in (rec["claim_sha256"], "1" * 64):
        (r / "queue" / "cards" / "Q0001.json").write_text(json.dumps(dict(rec, claim_sha256=sha)))
        g("add", "-A")
        g("commit", "-q", "-m", "c")
    assert any("changes its claim_sha256" in b for b in IN.CU.history_problems(r, "queue"))
