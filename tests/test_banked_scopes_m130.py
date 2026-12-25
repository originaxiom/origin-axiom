"""2026-12-03 (main's M130; register row P-885): a VERIFIED card's scope as verified, beside it in the banked view.

A VERIFIED card entered the record through docs/views/BANKED_BY_JOINT.md by its title alone; when a peer note, a banking
verdict or a relay narrowed what was verified, nothing carried the narrowing beside the card. Q0125's effect field claims
a global flat-bundle conclusion, and its banking verified only the primitive-fibre roster and covariance at the declared
modulus and collar; main carried the scope into docs/RELAY_LEDGER.md by hand. Now main writes it in queue/SCOPES.json,
the view shows it beside the card's title, "as verified", wherever the card is listed, and the gate queue-schema refuses
an entry for a card that is not VERIFIED and an entry without a source."""
import copy
import importlib.util
import json
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


BQ = _load("banked_for_m130", "scripts/queue/banked.py")
sys.path.insert(0, str(ROOT / "scripts" / "gates"))
import gates as G  # noqa: E402

GOOD = {"card": "Q0002", "scope": "the roster at the declared modulus only, not the global reading",
        "source": {"kind": "banking verdict", "path": "relays/banking/Q0002.json"}, "commit": "a" * 40}


def _g(repo, *a):
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=repo, check=True,
                          capture_output=True, text=True).stdout.strip()


def _card(cid, status, touches):
    return ({"id": cid, "status": status, "title": "the card %s" % cid, "refiles": [], "seat_code": "fam2-v5-high-01"},
            "# CLAIM CARD — t\n\n- card id: new\n- touches: %s\n- effect: conditions — the row\n" % touches)


def _repo(tmp_path, scopes, cards=(("Q0001", "VERIFIED", "A01"), ("Q0002", "VERIFIED", "A01; P-882"),
                                   ("Q0003", "AT_BANKING", "A02"))):
    """a repository with a queue's branch holding `cards`, and on main queue/SCOPES.json and the banked view built from
    the queue's commit; (repo, the queue's commit)"""
    repo = tmp_path / "repo"
    (repo / "queue" / "cards").mkdir(parents=True)
    (repo / "queue" / "claims").mkdir()
    for cid, status, touches in cards:
        rec, text = _card(cid, status, touches)
        (repo / "queue" / "cards" / ("%s.json" % cid)).write_text(json.dumps(rec))
        (repo / "queue" / "claims" / ("%s.md" % cid)).write_text(text)
    _g(repo, "init", "-q", "-b", "queue")
    _g(repo, "add", "-A")
    _g(repo, "commit", "-q", "-m", "the queue")
    commit = _g(repo, "rev-parse", "HEAD")
    _g(repo, "checkout", "-q", "--orphan", "main")
    _g(repo, "rm", "-rq", "--cached", ".")
    for p in (repo / "queue").rglob("*.md"):
        p.unlink()
    for p in (repo / "queue" / "cards").glob("*.json"):
        p.unlink()
    (repo / "queue" / "SCOPES.json").write_text(json.dumps({"note": "n", "scopes": scopes}))
    (repo / "docs" / "views").mkdir(parents=True)
    (repo / "docs" / "views" / BQ.VIEW).write_text(BQ.build(repo, commit)[0])
    return repo, commit


def test_the_view_shows_a_scope_beside_the_title_wherever_the_card_is_listed(tmp_path):
    repo, commit = _repo(tmp_path, [GOOD])
    text = BQ.build(repo, commit)[0]
    rows = [ln for ln in text.splitlines() if ln.startswith("| Q0002 |")]
    assert len(rows) == 2                                   # under A01 and under P-882
    for ln in rows:                                         # on main's head the title stands alone
        assert ln.endswith("“the card Q0002” — **as verified:** the roster at the declared modulus only, not the global "
                           "reading (source: banking verdict, relays/banking/Q0002.json at aaaaaaaaa) |"), ln
    assert [ln for ln in text.splitlines() if ln.startswith("| Q0001 |")] == ["| Q0001 | conditions | A01 | “the card Q0001” |"]
    assert "carries it beside its title, \"as verified\" (1 card(s))" in text
    # no file, or no entry: the view as it was
    (repo / "queue" / "SCOPES.json").unlink()
    assert "as verified" not in BQ.build(repo, commit)[0]


@pytest.mark.parametrize("change, words", [
    ({"card": "Q0003"}, "Q0003 is AT_BANKING on the queue's branch, not VERIFIED"),
    ({"card": "Q0009"}, "Q0009 is not a card on the queue's branch, not VERIFIED"),
    ({"source": None}, "it names no source"),
    ({"source": ""}, "it names no source"),
    ({"source": {}}, "it names no source"),
    ({"source": "relays/banking/Q0002.json"}, "its source holds exactly kind and path"),
    ({"source": {"kind": "a hunch", "path": "x"}}, "is not peer note, banking verdict or relay"),
    ({"source": {"kind": "relay", "path": "  "}}, "its source names no path"),
    ({"scope": "narrow"}, "it states no scope"),
    ({"commit": "main"}, "is not a commit's hash"),
    ({"commit": "983307d7e on main"}, "is not a commit's hash"),
    ({"why": "x"}, "it holds only card, commit, scope, source, not why"),
])
def test_an_entry_out_of_form_without_a_source_or_for_a_card_not_verified_is_refused(tmp_path, change, words):
    entry = dict(copy.deepcopy(GOOD), **change)
    repo, commit = _repo(tmp_path, [entry])
    statuses = {"Q0001": "VERIFIED", "Q0002": "VERIFIED", "Q0003": "AT_BANKING"}
    scopes, bad = BQ.read_scopes(repo, statuses)
    assert scopes == {} and len(bad) == 1 and words in bad[0], bad
    assert "as verified" not in BQ.build(repo, commit)[0]             # a refused entry is never shown
    ok, sentence = G.gate_queue_schema(_cards={}, _log="", _root=repo)
    assert not ok and "queue/SCOPES.json" in sentence and words in sentence, sentence


def test_the_gate_passes_a_good_entry_and_says_when_it_cannot_read_the_cards_status(tmp_path):
    repo, commit = _repo(tmp_path, [GOOD])
    ok, sentence = G.gate_queue_schema(_cards={}, _log="", _root=repo)
    assert ok and "1 scope(s) in queue/SCOPES.json hold theirs, each on a VERIFIED card" in sentence, sentence
    # the queue's commit the view names cannot be read here: the form alone is checked, and the sentence says so
    view = repo / "docs" / "views" / BQ.VIEW
    view.write_text(view.read_text().replace(commit, "f" * 40))
    (repo / "queue" / "SCOPES.json").write_text(json.dumps({"note": "n", "scopes": [dict(GOOD, card="Q0003")]}))
    ok, sentence = G.gate_queue_schema(_cards={}, _log="", _root=repo)
    assert ok and "their cards' status not read" in sentence, sentence
    (repo / "queue" / "SCOPES.json").write_text(json.dumps({"note": "n", "scopes": [dict(GOOD, source=None)]}))
    assert not G.gate_queue_schema(_cards={}, _log="", _root=repo)[0]          # the form is read all the same


def test_a_card_with_two_entries_shows_neither_and_a_file_out_of_form_is_refused(tmp_path):
    repo, commit = _repo(tmp_path, [GOOD, dict(GOOD, scope="another reading of the same banking, longer")])
    scopes, bad = BQ.read_scopes(repo, {"Q0002": "VERIFIED"})
    assert scopes == {} and len(bad) == 2 and all("two entries, so neither is shown" in b for b in bad)
    (repo / "queue" / "SCOPES.json").write_text("{")
    assert BQ.read_scopes(repo, {}) == ({}, ["queue/SCOPES.json is not JSON"])
    (repo / "queue" / "SCOPES.json").write_text(json.dumps({"scopes": {"Q0002": GOOD}}))
    assert BQ.read_scopes(repo, {})[1] == ['queue/SCOPES.json holds a list under "scopes"']
    (repo / "queue" / "SCOPES.json").write_text(json.dumps({"scopes": [["Q0002"], dict(GOOD, card="0002")]}))
    assert BQ.read_scopes(repo, None)[1] == ["scope 1 is not an entry", "scope 2: its card '0002' is not a card's id"]


def test_main_s_first_entry_is_q0125_s_from_the_relay_ledger():
    d = json.loads((ROOT / "queue" / "SCOPES.json").read_text(encoding="utf-8"))
    scopes, bad = BQ.read_scopes(ROOT, None)
    assert bad == [] and list(scopes)[0] == "Q0125"                      # main's first entry; others have followed since (Q0010, the trial's plant, 2026-12-23)
    e = scopes["Q0125"]
    assert e["source"] == {"kind": "relay", "path": "docs/RELAY_LEDGER.md"} and d["scopes"][0] == e
    for words in ("primitive-fibre roster", "declared modulus and collar only", "global conclusion about flat bundles"):
        assert words in e["scope"]
    # the commit holds the relay ledger's row the scope was carried from
    r = subprocess.run(["git", "show", "%s:docs/RELAY_LEDGER.md" % e["commit"]], cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        pytest.skip("the commit %s is not in this clone" % e["commit"][:9])
    row = [ln for ln in r.stdout.splitlines() if "Q0125_BANKING_SCOPE" in ln]
    assert len(row) == 1 and "primitive-fibre roster" in row[0] and "declared modulus and collar only" in row[0]
    # and the view on main carries it on every row of Q0125
    view = (ROOT / "docs" / "views" / BQ.VIEW).read_text(encoding="utf-8")
    rows = [ln for ln in view.splitlines() if ln.startswith("| Q0125 ")]
    assert rows and all("— **as verified:** the finite primitive-fibre roster" in ln for ln in rows)
