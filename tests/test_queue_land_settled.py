"""2026-11-29 (main's M94; the framework's thin path; register row P-885): a card VERIFIED by a settlement lands.

The author ruled that main reads the opened verdicts of a seat's split card and settles it; a split settled VERIFIED is
moved there by the round (main's M87 B). The landing tool banked only two ACCEPTs, so such a card could not be landed. Now
it lands with its settlement as its banking record: both opened verdicts derived again (they must split), the settlement
derived again from queue/SETTLEMENTS.json on main as the round reads it, and the entry's commit, its reason and its settler
written into the arc's chain of evidence, BANKING_RECORD.json, beside the two opened verdicts. A card VERIFIED by neither
path is refused, as before; so is each settlement that the file on main does not bear out."""
import importlib.util
import json
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("land_tests_for_m94", ROOT / "tests" / "test_queue_land.py")
LT = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(LT)
L, _g = LT.L, LT._g

WHY = "VERIFIED: the returning verdict does not hold; main recomputed the disputed count, twelve."


def _settle(rec, **over):
    return [dict({"card": rec["id"], "branch": rec["branch"], "path": rec["card_path"], "outcome": "VERIFIED", "by": "main",
                  "why": WHY}, **over)]


def _settled(tmp_path, monkeypatch, **over):
    return LT._origin(tmp_path, monkeypatch, verdicts={"V1": "ACCEPT", "V2": "RETURN"},
                      settle=lambda rec: _settle(rec, **over))


def _queue_copy(tmp_path, name, edit=None):
    """the runner's queue folder after the settlement's round, copied to be read by --queue-dir, edited by `edit`"""
    d = tmp_path / name
    shutil.copytree(tmp_path / "b" / "queue", d)
    if edit:
        f = d / "cards" / "Q0001.json"
        rec = json.loads(f.read_text())
        edit(rec)
        f.write_text(json.dumps(rec))
    return d


def test_a_split_settled_verified_lands_with_its_settlement_as_its_banking_record(tmp_path, monkeypatch):
    o = _settled(tmp_path, monkeypatch)
    added = _g(o, "log", "-1", "--format=%H", "main", "--", "queue/SETTLEMENTS.json").strip()
    rec = json.loads(_g(o, "show", "queue:queue/cards/Q0001.json"))
    assert rec["status"] == "VERIFIED" and rec["history"][-1]["by"] == "main" and rec["history"][-2]["status"] == "SPLIT"
    assert L.verified_by(rec) == "settlement"
    status, report, clone = LT._land(tmp_path, o, LT._landing(tmp_path))
    assert status == 0, report
    assert any(r.startswith("the VERIFIED derived again: both sealed verdicts hold and split (ACCEPT and RETURN), and "
                            "main's settlement in queue/SETTLEMENTS.json at %s makes it VERIFIED" % added[:9])
               for r in report), report
    chain = json.loads((clone / "frontier" / "B13_the_count" / "BANKING_RECORD.json").read_text())
    assert chain["banked_by"] == "a SPLIT settled VERIFIED" and chain["card"] == "Q0001"
    assert chain["settlement"] == {"file": "queue/SETTLEMENTS.json", "commit": added, "by": "main", "outcome": "VERIFIED",
                                   "why": WHY}
    v = chain["verdicts"]
    assert (v["V1"]["verdict"], v["V2"]["verdict"]) == ("ACCEPT", "RETURN")
    for k, s in LT._banking_tests().SEATS.items():
        assert (v[k]["code"], v[k]["branch"], v[k]["file"]) == (s["code"], s["branch"], L.BK.paths("Q0001")["verdict"])
        assert v[k]["commit"] == _g(o, "log", "-1", "--format=%H", s["branch"], "--", v[k]["file"]).strip()
        assert len(v[k]["seal"]) == 64 and v[k]["reason"]
    rows = [l for l in (clone / "docs" / "HARVEST_LEDGER.md").read_text().splitlines() if l.startswith("| 8 |")]
    m = re.search(r"\*\*VERIFIED\*\* \(a SPLIT of ACCEPT and RETURN in the queue, settled by main in queue/SETTLEMENTS\.json "
                  r"at ([0-9a-f]{7,9}), card Q0001; landed by the landing tool\)", rows[0])
    assert m and added.startswith(m.group(1)), rows
    assert "frontier/B13_the_count/BANKING_RECORD.json" in _g(clone, "show", "--name-only", "--format=", "HEAD")


def test_two_accepts_land_as_before_with_their_chain_of_evidence(tmp_path, monkeypatch):
    o = LT._origin(tmp_path, monkeypatch)
    status, report, clone = LT._land(tmp_path, o, LT._landing(tmp_path))
    assert status == 0, report
    chain = json.loads((clone / "frontier" / "B13_the_count" / "BANKING_RECORD.json").read_text())
    assert chain["banked_by"] == "two banking ACCEPTs" and chain["settlement"] is None
    assert [chain["verdicts"][k]["verdict"] for k in ("V1", "V2")] == ["ACCEPT", "ACCEPT"]


def test_a_verified_by_neither_path_is_refused(tmp_path, monkeypatch):
    o = _settled(tmp_path, monkeypatch)
    cases = {
        # a VERIFIED by main in the settlement's words, with no SPLIT before it
        "no split": lambda r: r["history"].pop(-2),
        # the entry before it in the SPLIT's words, but not a SPLIT
        "not a split": lambda r: r["history"][-2].update(status="AT_BANKING"),
        # a VERIFIED by main whose note is not the round's on a settlement
        "a hand": lambda r: r["history"][-1].update(note="the banking verdicts: ACCEPT and ACCEPT"),
        # the runner's move, but on a split
        "the runner": lambda r: r["history"][-1].update(by="runner"),
        # a SPLIT whose two words are the same
        "no split words": lambda r: r["history"][-2].update(note="the banking verdicts: ACCEPT and ACCEPT"),
    }
    for i, (name, edit) in enumerate(cases.items()):
        q = _queue_copy(tmp_path, "q%d" % i, edit)
        status, report, _ = LT._land(tmp_path, o, LT._landing(tmp_path, "l%d" % i), "w%d" % i, queue_dir=q)
        assert status == 1 and any("nor the round's on a settlement of its SPLIT" in r for r in report), (name, report)


def test_a_settlement_main_does_not_bear_out_is_refused(tmp_path, monkeypatch):
    o = _settled(tmp_path, monkeypatch)
    first = _g(o, "rev-list", "--max-parents=0", "main").split()[0]
    for i, (edit, why) in enumerate((
            (lambda r: r["history"][-1].update(note=r["history"][-1]["note"].replace(
                r["history"][-1]["note"].split(" at ", 1)[1].split(":", 1)[0], first[:9])), "the record's entry names"),
            (lambda r: r["history"][-1].update(by="author"), "the record's settler is author"),
            (lambda r: r["history"][-1].update(note=r["history"][-1]["note"] + " And more."), "does not give the settlement's reason"))):
        q = _queue_copy(tmp_path, "q%d" % i, edit)
        status, report, _ = LT._land(tmp_path, o, LT._landing(tmp_path, "l%d" % i), "w%d" % i, queue_dir=q)
        assert status == 1 and any("the settlement, derived again" in r and why in r for r in report), (why, report)
    # the file on main changed after the round: the entry taken out, or its outcome turned
    for i, (entries, why) in enumerate((([], "holds no settlement of Q0001"),
                                        (None, "settles Q0001 RETURNED, not VERIFIED"))):
        rec = json.loads(_g(o, "show", "queue:queue/cards/Q0001.json"))
        f = o / "queue" / "SETTLEMENTS.json"
        f.write_text(json.dumps({"note": "n", "settlements": entries if entries is not None else
                                 _settle(rec, outcome="RETURNED", why="RETURNED: on a second reading the return holds.")}))
        _g(o, "commit", "-qam", "main changes the settlement %d" % i)
        status, report, _ = LT._land(tmp_path, o, LT._landing(tmp_path, "m%d" % i), "v%d" % i)
        assert status == 1 and any(why in r for r in report), (why, report)


def test_the_verdicts_must_split_and_the_record_is_the_tools_alone(tmp_path, monkeypatch):
    o = _settled(tmp_path, monkeypatch)
    real = L.BK.outcome
    monkeypatch.setattr(L.BK, "outcome", lambda *a, **k: ("VERIFIED", "the banking verdicts: ACCEPT and ACCEPT"))
    status, report, _ = LT._land(tmp_path, o, LT._landing(tmp_path, "both"), "wb")
    assert status == 1 and any("not the SPLIT a settlement settles" in r for r in report), report
    monkeypatch.setattr(L.BK, "outcome", real)
    status, report, _ = LT._land(tmp_path, o, LT._landing(tmp_path, "own", extra={"arc/BANKING_RECORD.json": "{}"}), "wo")
    assert status == 1 and any("which the tool writes itself" in r for r in report), report
