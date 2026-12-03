"""2026-12-03 (main's M132; register row P-885): a warning before the review gate refuses.

Main missed opening Reviews 96 and 97 in time: both were opened only when the gate review-opened refused a push, at the
34th and the 38th landing since the anchor, in nights of many small landings, and nothing warned before 34. From
REVIEW_WARN = REVIEW_OPEN - 4 merges since the last anchor, while no review is open, the gate runner prints one line, a
warning and never a failure: "review due in N landings: open it now (python3 -B scripts/review/open_review.py ...)", N
the landings left before REVIEW_OPEN. It comes from the runner's advisory list, so it shows at every push
(scripts/gates/prepush.py runs gates.py and prints what it prints) and in gates.py's own run. The gate still refuses at
34."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts", "gates"))
import gates  # noqa: E402

BEFORE = "## Review 90 (entered 2026-11-29; B2020)\n\n- [ ] R90-5: x\n\n**anchor-commit: `a2229a93f`**\n"
OPENED = "\n## Review 91 (opened 2026-12-01)\n\n- **held head:** `abcdef1`\n- **plants, SHA-256:** `%s`\n" % ("0" * 64)


def _at(monkeypatch, merges, text=BEFORE):
    monkeypatch.setenv("OA_REVIEW_MERGES", str(merges))
    real = gates._read
    monkeypatch.setattr(gates, "_read", lambda rel: text if rel == gates.REVIEWS else real(rel))
    git = gates._git
    monkeypatch.setattr(gates, "_git", lambda *a: (0, "") if a[:1] == ("merge-base",) else git(*a))


def test_the_threshold_is_four_before_the_gate_s_and_read_from_it():
    assert gates.REVIEW_OPEN == 34 and gates.REVIEW_WARN == 30
    src = open(os.path.join(ROOT, "scripts", "gates", "gates.py"), encoding="utf-8").read()
    assert re.search(r"^REVIEW_WARN = REVIEW_OPEN - 4$", src, re.M)         # one number, so the two cannot drift
    assert not re.search(r"^REVIEW_WARN = [0-9]", src, re.M)


def test_from_30_to_33_the_runner_warns_with_the_landings_left(monkeypatch):
    for n, left in ((30, 4), (31, 3), (32, 2), (33, 1)):
        _at(monkeypatch, n)
        line = "review due in %d landings: open it now (python3 -B scripts/review/open_review.py ...)" % left
        assert gates.review_warning() == line, n                          # on main's head: no such line
        assert gates.advisory_lines() == [line]
        assert gates.warn_line(line) == "  WARN  " + line
        assert gates.gate_review_opened()[0] is True                      # a warning, never a failure


def test_below_30_at_34_and_with_a_review_open_there_is_no_warning(monkeypatch):
    for n in (0, 11, 29):
        _at(monkeypatch, n)
        assert gates.review_warning() is None and gates.advisory_lines() == [], n
    _at(monkeypatch, 34)
    assert gates.review_warning() is None
    ok, why = gates.gate_review_opened()
    assert ok is False and "open the review" in why                       # the gate still refuses at 34, as now
    for n in (30, 33):
        _at(monkeypatch, n, BEFORE + OPENED)                              # opened in time: nothing to warn of
        assert gates.review_warning() is None, n


def test_an_advisory_that_crashes_is_a_warning_too(monkeypatch):
    def boom():
        raise RuntimeError("no count")
    monkeypatch.setattr(gates, "ADVISORIES", (boom, lambda: None, lambda: "a line"))
    assert gates.advisory_lines() == ["boom did not run: no count", "a line"]
    lines = [gates.warn_line(x) for x in gates.advisory_lines()]
    assert lines == ["  WARN  boom did not run: no count", "  WARN  a line"]


def test_the_runner_prints_the_advisory_list_and_prepush_shows_it():
    src = open(os.path.join(ROOT, "scripts", "gates", "gates.py"), encoding="utf-8").read()
    main = src[src.index('if __name__ == "__main__":'):]
    gates_loop = main.index("print(result_line(name, ok, detail))")              # the gates' lines, as before
    warn_loop = main.index("for line in advisory_lines():")
    assert gates_loop < warn_loop and main.index("print(warn_line(line))", warn_loop) < main.index("sys.exit(worst)")
    assert gates.review_warning in gates.ADVISORIES
    pre = open(os.path.join(ROOT, "scripts", "gates", "prepush.py"), encoding="utf-8").read()
    assert 'subprocess.run(cmd, cwd=cwd).returncode' in pre                # gates.py's output is not captured
