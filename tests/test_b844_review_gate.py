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


def test_the_gate_passes_and_can_still_fail():
    ok, msg = g.gate_review_actions()
    assert ok, msg
    # negative control: an open item in a superseded block must fail
    t = REV.read_text(encoding="utf-8")
    try:
        REV.write_text(t.replace("- [x] R34-7:", "- [ ] R34-7:", 1), encoding="utf-8")
        bad, m2 = g.gate_review_actions()
        assert not bad and "open item" in m2, "the gate must fail on a reopened superseded item"
    finally:
        REV.write_text(t, encoding="utf-8")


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
