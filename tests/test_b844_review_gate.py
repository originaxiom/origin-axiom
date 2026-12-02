"""B844 — locks the continuation-line-aware review-actions gate.

The old block regex matched only a CONTIGUOUS run of "- [.]" lines, so an action item that wrapped
onto a second line truncated the block. For recent reviews it saw ONE item each and reported 0 open
items in superseded blocks when the true count was 13.
"""
import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_S = importlib.util.spec_from_file_location("gates", ROOT / "scripts" / "gates" / "gates.py")
g = importlib.util.module_from_spec(_S)
_S.loader.exec_module(g)
REV = ROOT / "docs" / "progress" / "REVIEWS.md"


def test_the_gate_sees_whole_blocks_not_just_the_first_run(tmp_path, monkeypatch):
    """The defect: a wrapped item truncated the block, so an open item after it was never seen.

    On a register built here: a superseded block whose first item wraps onto a continuation line, with an open item
    after it. The old contiguous-run reading stopped at the wrap and saw one item, none open; the gate must see the open
    one and fail, and pass once it is resolved. [Mended 2026-12-02, main's M125 point 2: this test used to require the
    record's last five blocks to hold four items or more each. That is a fact about the reviews, not the gate: Reviews
    92 to 95 hold 1 to 3 items, the gate reads them whole, and the test failed on main's head.]"""
    reg = tmp_path / "docs" / "progress"
    reg.mkdir(parents=True)
    text = ("## Review 1\n\n### Action items (Review 1)\n"
            "- [x] R1-1: an item long enough that it wraps\n  onto a continuation line (owner: cc)\n"
            "- [x] R1-2: a second item\n  wrapped too\n"
            "- [ ] R1-3: still open, after two wrapped items\n\n"
            "## Review 2\n\n### Action items (Review 2)\n- [ ] R2-1: the live block's item\n")
    (reg / "REVIEWS.md").write_text(text, encoding="utf-8")
    monkeypatch.setattr(g, "ROOT", str(tmp_path))
    ok, msg = g.gate_review_actions()
    assert not ok and "1 open item(s) in a superseded review's block" in msg, msg
    (reg / "REVIEWS.md").write_text(text.replace("- [ ] R1-3", "- [x] R1-3"), encoding="utf-8")
    ok, msg = g.gate_review_actions()
    assert ok and "1 open in the latest block" in msg, msg


def test_the_gate_passes_and_can_still_fail(tmp_path, monkeypatch):
    """The gate passes on the record, and fails on a copy of it with a superseded item reopened. [Mended 2026-12-02,
    main's M127 point 2: this test reopened R34-7 in the real docs/progress/REVIEWS.md and put it back in a finally, so
    a killed run left the record changed. It now reopens it in a copy under a temporary root.]"""
    ok, msg = g.gate_review_actions()
    assert ok, msg
    t = REV.read_text(encoding="utf-8")
    assert "- [x] R34-7:" in t
    copy = tmp_path / "docs" / "progress" / "REVIEWS.md"
    copy.parent.mkdir(parents=True)
    copy.write_text(t.replace("- [x] R34-7:", "- [ ] R34-7:", 1), encoding="utf-8")
    monkeypatch.setattr(g, "ROOT", str(tmp_path))
    bad, m2 = g.gate_review_actions()
    assert not bad and "open item" in m2, "the gate must fail on a reopened superseded item"
    assert REV.read_text(encoding="utf-8") == t                          # the record itself was never touched


def test_carried_items_state_WHY_they_are_carried():
    """A `[>]` with no reason is a deferral wearing a disposition's name.

    The property is that an explanation FOLLOWS the id -- not that any particular word appears.
    An earlier form of this test looked for the literal "CARRIED" and flagged nine items that each
    gave a perfectly good reason in different words: a lock pinned to a magic string rather than
    the invariant, which is the defect class B829/B835 named.
    """
    t = REV.read_text(encoding="utf-8")
    carried = re.findall(r"^- \[>\] (R[\d-]+[^\n]*)", t, re.M)
    assert carried, "no carried items found"
    # The prefix strip must remove the ID and its separator ONLY. An earlier form used
    # `^R[\d-]+[^:]*:?` -- greedy up to a colon -- so a colon-free item had its entire reason
    # eaten by the strip and was then flagged for having no reason: the lock's own regex
    # manufacturing the defect it hunts (first seen 2026-08-29, on two items that each read
    # "R49-N -> folded into R50-M (...)"). Bounded here; the bare-ID control below still fires.
    _ID = r"^R[\d-]+\s*[:\u2192\u2014-]?\s*"
    bare = [c[:60] for c in carried
            if len(re.sub(_ID, "", c).strip()) < 25]
    assert not bare, f"carried items with no substantive reason: {bare}"
    # MB12: the strip must still expose a bare ID, or the lock passes over anything.
    assert len(re.sub(_ID, "", "R99-9").strip()) < 25


def test_no_test_here_writes_the_record():
    """(main's M127 point 2) every write in this file goes to a temporary root, never docs/progress/REVIEWS.md: a run
    killed between a write and its restore would leave the record changed."""
    src = Path(__file__).read_text(encoding="utf-8")
    assert src.count(".write_text(") >= 3                              # the writes it does make, to its copies
    assert not re.search(r"\bREV\.(?:write_text|write_bytes|open\()|open\(\s*REV\b", src)
