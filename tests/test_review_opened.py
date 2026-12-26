"""M93 (R90-5; P-885) -- a review opened in time, by the gate: from the 34th merge on main's first-parent line since the
last anchor, a push is refused unless docs/progress/REVIEWS.md holds the next review's block, opened, after that anchor."""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts", "gates"))
import gates

HEAD7 = "abcdef1"
PLANTS = "0" * 63 + "f"
BEFORE = "## Review 90 (entered 2026-11-29; B2020)\n\n- [ ] R90-5: x\n\n**anchor-commit: `a2229a93f`**\n"
OPENED = ("\n## Review 91 (opened 2026-12-01)\n\n- **held head:** `%s`\n- **plants, SHA-256:** `%s`\n" % (HEAD7, PLANTS))


def _gate(monkeypatch, merges, text):
    monkeypatch.setenv("OA_REVIEW_MERGES", str(merges))
    real = gates._read
    monkeypatch.setattr(gates, "_read", lambda rel: text if rel == gates.REVIEWS else real(rel))
    git = gates._git    # the held head of these texts is no commit of this clone: merge-base answers yes
    monkeypatch.setattr(gates, "_git", lambda *a: (0, "") if a[:1] == ("merge-base",) else git(*a))
    return gates.gate_review_opened()


def test_registered_reads_history_and_green_on_the_record():
    assert gates.GATES["review-opened"] is gates.gate_review_opened
    assert "review-opened" in gates.READS_HISTORY
    assert gates.REVIEW_OPEN == 34 and gates.REVIEW_HARD == 40      # the 40 stays as it is
    ok, why = gates.gate_review_opened(); assert ok, why


def test_a_push_at_34_without_an_opened_block_is_refused(monkeypatch):
    ok, why = _gate(monkeypatch, 34, BEFORE)
    assert ok is False and "open the review" in why and "no opened block" in why
    assert _gate(monkeypatch, 33, BEFORE)[0] is True                  # below 34 the gate passes, as it did


def test_a_push_at_34_with_the_block_passes_and_so_do_the_reviews_own_commits(monkeypatch):
    for n in (34, 35, 39, 40, 52):
        ok, why = _gate(monkeypatch, n, BEFORE + OPENED); assert ok is True and "Review 91 is open" in why, (n, why)


def test_a_block_with_its_anchor_does_not_count_as_open(monkeypatch):
    # CHANGED 2026-12-26 (P-806): the anchor stood in the opened block itself, and closed it. A review that is entered has a heading that says so (since Review 82), and
    # an anchor in a block that is only open is none
    closed_by_hand = BEFORE + OPENED + "\n- [ ] R91-1: y\n\n**anchor-commit: `1234567`**\n"
    assert gates.review_opened(closed_by_hand)[0] == 91
    entered = BEFORE + OPENED + "\n## Review 91 (entered 2026-12-02; B9)\n\n- [ ] R91-1: y\n\n**anchor-commit: `1234567`**\n"
    ok, why = _gate(monkeypatch, 34, entered); assert ok is False and "no opened block" in why
    # the anchor-commit of the entered review is the last anchor: the block before it is read as entered, not open
    assert gates.review_opened(entered)[0] is None


def test_the_block_must_be_whole_and_for_the_next_review(monkeypatch):
    assert gates.review_opened(BEFORE + OPENED) == (91, [])
    no_head = BEFORE + OPENED.replace("- **held head:** `%s`\n" % HEAD7, "")
    no_plants = BEFORE + OPENED.replace(PLANTS, "f" * 12)
    wrong_n = BEFORE + OPENED.replace("Review 91 (opened", "Review 92 (opened")
    for text, word in ((no_head, "no held head"), (no_plants, "no SHA-256"), (wrong_n, "not the next one, Review 91")):
        ok, why = _gate(monkeypatch, 34, text); assert ok is False and word in why, why
    assert gates.review_opened(BEFORE + OPENED, lambda sha: False)[1][0].endswith("is not a commit this one descends from")


def _repo(tmp_path):
    def git(*a):
        return subprocess.run(["git", "-C", str(tmp_path), "-c", "user.name=t", "-c", "user.email=t@t", *a],
                              capture_output=True, text=True, check=True).stdout.strip()
    git("init", "-q")
    (tmp_path / "REVIEWS.md").write_text(BEFORE); git("add", "-A"); git("commit", "-qm", "held head")
    return git


def test_the_opening_commit_passes_its_held_head_an_ancestor(tmp_path):
    git = _repo(tmp_path)
    held = git("rev-parse", "HEAD")
    is_commit = lambda sha: subprocess.run(["git", "-C", str(tmp_path), "merge-base", "--is-ancestor", sha, "HEAD"],
                                           capture_output=True).returncode == 0
    # the opening commit writes the block in its own tree, naming the commit before it as the held head
    (tmp_path / "REVIEWS.md").write_text(BEFORE + OPENED.replace(HEAD7, held)); git("add", "-A"); git("commit", "-qm", "open")
    assert gates.review_opened((tmp_path / "REVIEWS.md").read_text(), is_commit) == (91, [])
    # a held head that is no commit of this line is refused
    bad = BEFORE + OPENED.replace(HEAD7, "f" * 40)
    assert "is not a commit" in gates.review_opened(bad, is_commit)[1][0]
