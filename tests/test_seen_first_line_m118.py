"""2026-12-02 (main's M118; register row P-885): a seen-first advisory for an arc in a numbered line.

B2025 (Listening 32) cited B2017, B2011 and B2005 as seen first; main had not read B2004 or B2009, the same line's
earlier arcs, which already held its reduction and its clean case, and re-derived both. The gate seen-first now lists,
in its passing sentence, for the newest arc of each numbered line, the line's earlier arcs that its "Seen first" section
and its depends_on do not name. Never a refusal."""
import importlib.util
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _gates():
    spec = importlib.util.spec_from_file_location("gates_for_m118", ROOT / "scripts" / "gates" / "gates.py")
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


G = _gates()


def _arc(root, n, slug, title, seen="- Swept: nothing. The literature: none.\n", depends=()):
    d = root / "frontier" / ("B%d_%s" % (n, slug))
    d.mkdir(parents=True)
    (d / "FINDINGS.md").write_text("# B%d — %s\n\n**Verdict: PROVED.**\n\n## Seen first\n\n%s\n## Result\n\nx\n" % (n, title, seen))
    (d / "arc_verdict.json").write_text(json.dumps({"id": "B%d" % n, "depends_on": list(depends)}))
    return d


def test_the_newest_arc_of_a_line_is_told_the_earlier_arcs_it_does_not_name(tmp_path):
    _arc(tmp_path, 3001, "listening_1", "Listening 1: the first")
    _arc(tmp_path, 3002, "listening_2", "Listening 2 — the second")
    _arc(tmp_path, 3003, "listening_3", "LISTENING 3: the third", seen="- Read: B3001. Swept; the literature: none.\n")
    _arc(tmp_path, 3004, "other", "A study of 3 things: not a line")
    lines = G.numbered_lines(tmp_path)
    assert list(lines) == ["listening"] and [a for _, a, _ in lines["listening"]] == ["B3001", "B3002", "B3003"]
    assert G.seen_first_line_advisory(tmp_path) == [
        "listening 3 (B3003) names 1 of its line's 2 earlier arcs in its Seen first or depends_on; not named: B3002"]
    # an arc is read against the arcs before it in the line, never those after
    line = lines["listening"]
    assert G.line_gaps(line[1][2], line) == ["B3001"] and G.line_gaps(line[0][2], line) == []


def test_depends_on_names_an_arc_and_a_line_fully_named_says_nothing(tmp_path):
    _arc(tmp_path, 3001, "review_60", "REVIEW 60: a")
    _arc(tmp_path, 3002, "review_61", "Review 61 (b)", depends=("B3001",))
    assert G.seen_first_line_advisory(tmp_path) == []
    # a name outside the Seen first section does not count
    _arc(tmp_path, 3003, "review_62", "Review 62: c", seen="- Swept. The literature: none.\n## Elsewhere\n\nB3001 B3002\n")
    assert G.seen_first_line_advisory(tmp_path)[0].endswith("not named: B3001, B3002")


def test_a_version_number_or_a_lone_title_is_no_line_and_an_old_line_is_not_read(tmp_path):
    _arc(tmp_path, 3001, "foundation", "The foundation at version 1.67: the lock")
    _arc(tmp_path, 3002, "foundation2", "The foundation at version 2.0: the lock")
    _arc(tmp_path, 3003, "rung", "Rung 1: alone")
    _arc(tmp_path, 501, "round_3", "Round 3: old")
    _arc(tmp_path, 502, "round_4", "Round 4: old")
    assert "the foundation at version" not in G.numbered_lines(tmp_path) and "rung" not in G.numbered_lines(tmp_path)
    assert "round" in G.numbered_lines(tmp_path) and G.seen_first_line_advisory(tmp_path) == []   # before B1454


def test_b2025_as_it_stood_before_its_disclosure_would_have_been_told_b2004_and_b2009():
    """main's case, on main: had B2025 named only what main read before its runs (B2017, B2005, B2011), the check would
    have listed B2004 and B2009 among the line's earlier arcs"""
    line = G.numbered_lines()["listening"]
    d = next(d for _, a, d in line if a == "B2025")
    before = "# B2025 — Listening 32: up the tower\n\n## Seen first\n\n- Read: B2017, B2005, B2011. Swept. The literature: none.\n"
    gaps = G.line_gaps(d, line, before, ["B2017", "B2005", "B2011"])
    assert "B2004" in gaps and "B2009" in gaps and not {"B2017", "B2005", "B2011"} & set(gaps)
    assert "B2004" not in G.line_gaps(d, line) and "B2009" not in G.line_gaps(d, line)    # as it stands, both named


def test_the_gate_says_it_and_never_refuses(monkeypatch):
    ok, detail = G.gate_seen_first()
    assert ok and detail.startswith("ok")
    # CHANGED 2026-12-02 (main's M122): the heard ledger's advisory shares the sentence, so it is held quiet here
    monkeypatch.setattr(G, "heard_ledger_advisory", lambda root=None, now=None: [])
    monkeypatch.setattr(G, "seen_first_line_advisory", lambda root=None: ["listening 9 (B9) names 0 of 8"])
    ok, detail = G.gate_seen_first()
    assert ok and detail == "ok; advisory: listening 9 (B9) names 0 of 8"

    def boom(root=None):
        raise RuntimeError("x")
    monkeypatch.setattr(G, "seen_first_line_advisory", boom)
    ok, detail = G.gate_seen_first()
    assert ok and "did not run: x" in detail
    assert "seen-first" in G.PRINTS_ITS_SENTENCE
