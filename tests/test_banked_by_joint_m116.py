"""2026-12-02 (main's M116; the roadmap's step 1; register rows P-885 and P-887): the banked cards by joint, generated,
so that the count cannot miss one.

On 2026-12-01 main's hand-kept count draft had missed three banked cards for days (Q0001, Q0010, Q0034). The view
docs/views/BANKED_BY_JOINT.md lists every VERIFIED card under each joint or row its `touches` names, "none" for a card
naming none, a refile chain on its newest banked card; an advisory check names each listed card, but those under none,
that the count's draft does not cite, in the round's report and in views-generated's passing sentence."""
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


BQ = _load("banked_for_m116", "scripts/queue/banked.py")


def _text(touches, effect="supports — the row"):
    return "# CLAIM CARD — t\n\n- card id: new\n- touches: %s\n- effect: %s\n" % (touches, effect)


def _cards(*specs):
    """(cards, texts) from (id, status, touches or None for no text, refiles)"""
    cards, texts = {}, {}
    for cid, status, touches, refiles in specs:
        cards[cid] = {"id": cid, "status": status, "title": "the card %s" % cid, "refiles": list(refiles),
                      "seat_code": "fam2-v5-high-01"}
        texts[cid] = _text(touches) if touches is not None else None
    return cards, texts


def test_a_banked_card_the_draft_does_not_cite_is_reported():
    cards, texts = _cards(("Q0001", "VERIFIED", "P-882; LISTENING 26", ()), ("Q0010", "VERIFIED", "A01", ()),
                          ("Q0034", "VERIFIED", "none", ()), ("Q0035", "VERIFIED", None, ()),
                          ("Q0036", "AT_BANKING", "A02", ()))
    rows = BQ.entries(cards, texts)
    assert [r["id"] for r in rows] == ["Q0001", "Q0010", "Q0034", "Q0035"]          # VERIFIED only
    draft = "The count: Q0001 carries the listening row."
    # Q0034 names none, so it is listed under none and needs no citation; Q0035 cannot be read, and is asked for
    assert BQ.uncited(rows, draft) == ["Q0010", "Q0035"]
    line = BQ.advisory(rows, draft)
    assert "does not cite 2 banked card(s): Q0010, Q0035" in line and "advisory" in line
    assert BQ.advisory(rows, draft + " Q0010 and Q0035 too.") is None
    assert BQ.uncited(rows, "Q0001, Q00100 and Q0035x") == ["Q0010", "Q0035"]     # another id, or an id in a word, cites none
    g = BQ.groups(rows)
    assert [r["id"] for r in g["none"]] == ["Q0034"] and [r["id"] for r in g["unread"]] == ["Q0035"]
    assert [r["id"] for r in g["LISTENING 26"]] == ["Q0001"] and [r["id"] for r in g["P-882"]] == ["Q0001"]


def test_a_refile_is_listed_once_with_its_chain():
    """Q0119 (VERIFIED) refiles Q0110 (VERIFIED), which refiles Q0045: one row, Q0119's, its chain shown; a draft citing
    any card of the chain cites it. A banked card refiled by a card that is not banked stays listed itself"""
    cards, texts = _cards(("Q0045", "RETURNED", "A01", ()), ("Q0110", "VERIFIED", "A01", ("Q0045",)),
                          ("Q0119", "VERIFIED", "A01; P-887", ("Q0110",)), ("Q0050", "VERIFIED", "A02", ()),
                          ("Q0171", "OFFERED", "A02", ("Q0050",)))
    rows = BQ.entries(cards, texts)
    assert [(r["id"], r["chain"]) for r in rows] == [("Q0050", []), ("Q0119", ["Q0110", "Q0045"])]
    text = BQ.render("0" * 40, rows)
    assert text.count("Q0110") == 2 and "| Q0119 (refiles Q0110 ← Q0045) |" in text     # under A01 and under P-887
    assert sum(1 for line in text.splitlines() if line.startswith("| Q0119")) == 2
    assert BQ.uncited(rows, "Q0045 and Q0050") == []


def test_a_card_touching_c10_appears_under_c10():
    cards, texts = _cards(("Q0181", "VERIFIED", "C10 (the cusp depth, B1945); P-887", ()))
    rows = BQ.entries(cards, texts)
    g = BQ.groups(rows)
    assert [r["id"] for r in g["C10"]] == ["Q0181"]
    assert "## C10 (1)" in BQ.render("0" * 40, rows)


def test_the_view_names_its_queue_commit_and_the_order_of_its_headings():
    cards, texts = _cards(("Q0001", "VERIFIED", "P-882", ()), ("Q0002", "VERIFIED", "none", ()), ("Q0003", "VERIFIED", None, ()),
                          ("Q0004", "VERIFIED", "A01 | a bar", ()), ("Q0005", "VERIFIED", "the Yukawas", ()))
    text = BQ.render("a" * 40, BQ.entries(cards, texts))
    assert BQ.pinned(text) == "a" * 40 and "DO NOT EDIT BY HAND" in text
    heads = [l for l in text.splitlines() if l.startswith("## ")]
    assert heads == ["## A01 (1)", "## P-882 (1)", "## the 19: yukawa (1)", "## none (1)", "## unread (1)"], heads
    assert "A01 \\| a bar" in text                     # a table cell keeps its bar escaped


def _repo(tmp_path, draft):
    """a repository with an origin/queue holding three cards, and a count's draft on its own tree"""
    repo = tmp_path / "r"
    repo.mkdir()
    g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=repo, check=True,
                                  capture_output=True, text=True).stdout
    g("init", "-q", "-b", "queue")
    cards, texts = _cards(("Q0001", "VERIFIED", "A01", ()), ("Q0002", "VERIFIED", "C10", ()), ("Q0003", "OFFERED", "A02", ()))
    for cid in cards:
        (repo / "queue" / "cards").mkdir(parents=True, exist_ok=True)
        (repo / "queue" / "claims").mkdir(parents=True, exist_ok=True)
        (repo / "queue" / "cards" / ("%s.json" % cid)).write_text(json.dumps(cards[cid]))
        (repo / "queue" / "claims" / ("%s.md" % cid)).write_text(texts[cid])
    g("add", "-A")
    g("commit", "-q", "-m", "the queue")
    g("update-ref", "refs/remotes/origin/queue", "HEAD")
    (repo / "relays").mkdir()
    (repo / "relays" / "THE_COUNT_2026-11-30_DRAFT.md").write_text(draft)
    return repo, g("rev-parse", "HEAD").strip()


def test_the_gate_s_advisory_reads_the_queue_as_fetched_and_never_refuses(tmp_path):
    G = _load("gates_for_m116", "scripts/gates/gates.py")
    repo, commit = _repo(tmp_path, "the count cites Q0001")
    got = G.banked_advisory(repo)
    assert any("does not cite 1 banked card(s): Q0002" in w for w in got), got
    assert any("holds 2 banked card(s) docs/views/BANKED_BY_JOINT.md does not list: Q0001, Q0002" in w for w in got), got
    (repo / "docs" / "views").mkdir(parents=True)
    (repo / "docs" / "views" / BQ.VIEW).write_text(BQ.build(repo)[0])
    got = G.banked_advisory(repo)
    assert got == ["the count's draft (relays/THE_COUNT_*.md) does not cite 1 banked card(s): Q0002 (main's M116; "
                   "advisory: main keeps the prose)"], got
    assert BQ.pinned((repo / "docs" / "views" / BQ.VIEW).read_text()) == commit
    (repo / "relays" / "THE_COUNT_2026-11-30_DRAFT.md").write_text("Q0001, Q0002")
    assert G.banked_advisory(repo) == []
    assert G.banked_advisory(tmp_path) == []                     # no repository, no queue: nothing said, nothing refused
    assert "views-generated" in G.PRINTS_ITS_SENTENCE
    assert G.result_line("views-generated", True, "ok (8 views current); advisory: x").startswith("  PASS  views-generated: ok")


def test_the_round_reports_a_banked_card_the_draft_does_not_cite(tmp_path):
    BT = _load("banking_tests_for_m116", "tests/test_queue_banking.py")
    IN = BT.IN
    rec, att, report = BT._bank(tmp_path / "b", {"V1": "ACCEPT", "V2": "ACCEPT"})
    assert rec["status"] == "VERIFIED"
    q, repo = tmp_path / "b" / "queue", tmp_path / "b" / "repo"
    main = tmp_path / "main"
    (main / "relays").mkdir(parents=True)
    (main / "relays" / "THE_COUNT_2026-11-30_DRAFT.md").write_text("no card cited yet")
    subprocess.run(["git", "init", "-q", str(main)], check=True)
    refs = [("a", "origin/seat/a")] + [(v, "origin/" + s["branch"]) for v, s in BT.SEATS.items()]
    out = IN.round_(q, root=repo, record_root=main, refs=refs, codes=BT.PT.CODES, at="2026-11-27T10:00:00Z", limit=60,
                    allow_static=True, seats_file=tmp_path / "b" / "BANKING_SEATS.json")
    line = [r for r in out[3] if "does not cite" in r]
    assert line == ["the count's draft (relays/THE_COUNT_*.md) does not cite 1 banked card(s): %s (main's M116; "
                    "advisory: main keeps the prose)" % rec["id"]], out[3]
    assert out[4] == 0 and out[3].index(line[0]) < len(out[3]) - 1       # before the round's last line, and no refusal
    (main / "relays" / "THE_COUNT_2026-11-30_DRAFT.md").write_text("%s is carried" % rec["id"])
    out = IN.round_(q, root=repo, record_root=main, refs=refs, codes=BT.PT.CODES, at="2026-11-27T11:00:00Z", limit=60,
                    allow_static=True, seats_file=tmp_path / "b" / "BANKING_SEATS.json")
    assert not any("does not cite" in r for r in out[3])


def test_the_view_on_main_is_what_its_queue_commit_gives():
    """the committed view is rebuilt from the commit it names, as the gate rebuilds it, where that commit is here"""
    text = (ROOT / "docs" / "views" / BQ.VIEW).read_text(encoding="utf-8")
    pin = BQ.pinned(text)
    assert pin
    built = BQ.build(ROOT, pin)[0]
    if built is not None:
        assert built == text


def test_views_generated_carries_the_advisory_in_its_passing_sentence(monkeypatch):
    G = _load("gates_for_m116_sentence", "scripts/gates/gates.py")
    monkeypatch.setattr(G, "banked_advisory", lambda root=None: ["the count's draft does not cite Q9999"])
    # CHANGED 2026-12-02 (main's M123): the figures' advisory shares the sentence, so it is held quiet here
    monkeypatch.setattr(G, "figures_advisory", lambda root=None: [])
    ok, detail = G.gate_views_generated()
    assert ok and detail.endswith("; advisory: the count's draft does not cite Q9999"), detail


def test_the_generator_builds_the_view_from_its_pinned_commit_for_the_gate(monkeypatch):
    """generate.py --as-pinned (the gate) rebuilds from the queue's commit the view names; without it, from origin/queue"""
    V = _load("generate_for_m116", "scripts/views/generate.py")
    asked = []

    class Fake:
        VIEW = BQ.VIEW
        pinned = staticmethod(BQ.pinned)

        @staticmethod
        def build(root, ref=BQ.REF):
            asked.append(ref)
            return ("built from %s" % ref, [])
    monkeypatch.setattr(V, "_banked", lambda: Fake)
    pin = BQ.pinned((ROOT / "docs" / "views" / BQ.VIEW).read_text(encoding="utf-8"))
    assert V.view_banked_by_joint(as_pinned=True) == "built from %s" % pin and asked == [pin]
    assert V.view_banked_by_joint() == "built from origin/queue" and asked[-1] == BQ.REF
