#!/usr/bin/env python3
"""The documents read, room by room: step 7 of the review's protocol, with a period and a gate (the author's ruling of 2026-12-25; P-885).

    python3 scripts/review/documents.py             the work list: every room's documents, how old each is, and the documents in no room
    python3 scripts/review/documents.py --form N    an empty reading for Review N, to be filled in and put into docs/progress/DOCUMENT_READINGS.md

The step stands in docs/progress/REVIEWS.md since 2026-08-09: no document of the repository may misrepresent the state, and a review says so
after reading them. It was never in docs/progress/REVIEW_TEMPLATE.md, by which the reviews are run, and no gate asked for it. The last review
with a trace of it is 57 (2026-09-14). The redesign of 2026-11-11 is about what is new and does not mention it, and neither did the builder's
read of that redesign, nor the gates built since, which ask whether a review opens in time and not whether it does all it should.

THE RULE NOW. (1) A full reading for Review 100, and one for every tenth review after it (EVERY). (2) From Review 101 the entry of each
review names every declared debt of scripts/checks/doc_currency.py that is older than two reviews; a debt is not an exemption.

A READING is a block of docs/progress/DOCUMENT_READINGS.md:

    ## The documents read for Review <n> (<YYYY-MM-DD>)
    - **held head:** `<commit>`
    - **readers:** <who; none reads what it wrote>
    ### <room>
    - `<document>`: current | mended (<where>) | owed (<what, by whom>) | retired (<to where>). <one sentence>
    ### In no room
    - <number> documents; <what was done about them>

The gate `documents-read` holds the form: the reading that is due is there, and in it every document of every room has its line with one of the
four words. WHAT IT CANNOT SEE: whether the document was read, and whether the word is true.
"""
import datetime
import os
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
READINGS = "docs/progress/DOCUMENT_READINGS.md"
REVIEWS = "docs/progress/REVIEWS.md"
FROM, EVERY = 100, 10                                      # the first reading is Review 100's, then every tenth
WORDS = ("current", "mended", "owed", "retired")
# the rooms of step 7b, with the documents where they stand today; a folder ends in "/" and is read as one. Retired pages are in none (2026-12-26)
ROOMS = {
    "claims": ("docs/THEOREM_REGISTRY.md", "docs/LAW_MAP.md", "docs/IDENTIFICATION_LEDGER.md", "docs/SM_SPECIFICATION_LEDGER.md", "docs/FALSIFIER_REGISTER.md", "docs/WHAT_WOULD_COUNT.md",
               "docs/THE_BAR.md"),
    "the chain": ("GENESIS.md", "docs/UNIQUENESS_THEOREM.md", "docs/THE_WEAVE.md", "docs/TOTAL_INPUTS_SCOREBOARD.md"),
    "the negatives": ("docs/RETRACTED_PHRASES.md", "docs/RETRACTIONS.md"),
    "method": ("WORKING_RULES.md", "GOVERNANCE.md", "METHOD.md", "docs/PRACTICES.md", "docs/TOOLBOX_LIVE.md", "docs/progress/REVIEW_TEMPLATE.md",
               "docs/BANKING_PROTOCOL.md", "PROVENANCE.md", "REPRODUCIBILITY.md"),
    "speculation and philosophy": ("docs/archive/speculations/", "docs/archive/philosophy/", "docs/archive/story/", "knowledge/"),
    "interpretation and easy reading": ("README.md", "docs/INDEX.md", "docs/MAIN_GOAL.md", "docs/THE_PATH.md", "docs/THE_ARGUMENT.md", "docs/THE_ROADMAP_2026-12-01.md",
                                        "docs/CAMPAIGN_STATUS.md", "docs/THE_PROGRAMME_IN_SHORT.md", "TERMINOLOGY.md"),
    "logs": ("CHANGELOG.md", "PROGRESS_LOG.md"),
}
# sealed texts at a page's place: finished, and no line may be put at their heads
SEALED = ("docs/EDGE_PREREG_SPEC.md", "docs/EDGE_PREREG_SPEC_ADDENDUM_B8146.md", "docs/THE_FINAL_ACTS_BAR_2026-10-29.md")
HEAD = re.compile(r"^## The documents read for Review (\d+) \((\d{4}-\d{2}-\d{2})\)[ \t]*$", re.M)
ENTERED = re.compile(r"^#{1,2} Review (\d+)\b(?! \(opened)[^\n]*?(\d{4}-\d{2}-\d{2})", re.M)       # as gates.py has it: a heading with a dash is a review entered too (R101-2)
FROZEN = re.compile(r"^<!-- doc-currency: frozen -->[ \t]*$", re.M)                                  # the mark on a line of its own, not a sentence that speaks of it (R101-2)
LINE = r"^- `%s`: (?:\*\*)?(?:" + "|".join(WORDS) + r")\b"


def entered(text):
    """[(review, day it was entered, its text)], in order"""
    ms = list(ENTERED.finditer(text or ""))
    return sorted((int(m.group(1)), m.group(2), text[m.start():(ms[i + 1].start() if i + 1 < len(ms) else len(text))]) for i, m in enumerate(ms))


def due(review):
    """the review whose reading has to be there when `review` is entered, or None before the rule"""
    return review - review % EVERY if review > FROM else None


def reading_problems(text, review, rooms=None):
    """what is wrong with the reading for this review, [] if nothing"""
    ms = list(HEAD.finditer(text or ""))
    at = [i for i, m in enumerate(ms) if int(m.group(1)) == review]
    if not at:
        return ["%s holds no reading of the documents for Review %d" % (READINGS, review)]
    i = at[-1]
    block = text[ms[i].end():(ms[i + 1].start() if i + 1 < len(ms) else len(text))]
    bad = ["it has no line **%s:**" % k for k in ("held head", "readers") if not re.search(r"^- \*\*%s:\*\*[ \t]*\S" % k, block, re.M)]
    for room, docs in (rooms or ROOMS).items():
        part = re.search(r"^### %s[ \t]*$(.*?)(?=^### |\Z)" % re.escape(room), block, re.M | re.S)
        if not part:
            bad.append("the room %s is missing" % room)
            continue
        bad += ["%s has no line with one of the words %s" % (d, ", ".join(WORDS)) for d in docs if not re.search(LINE % re.escape(d), part.group(1), re.M)]
    if not re.search(r"^### In no room[ \t]*$\s*- \d+ document", block, re.M):
        bad.append("it does not say how many documents stand in no room")
    return ["the reading for Review %d: %s" % (review, b) for b in bad]


def old_debts(reviews, debts):
    """the declared debts older than two reviews when the latest was entered: {document: the day it was declared}"""
    if len(reviews) < 3:
        return {}
    before = reviews[-3][1]
    return {p: v[1] for p, v in debts.items() if v[1] < before}


def problems(root=ROOT, debts=None, rooms=None):
    root = pathlib.Path(root)
    read = lambda rel: (root / rel).read_text(encoding="utf-8") if (root / rel).is_file() else ""
    reviews = entered(read(REVIEWS))
    if not reviews or reviews[-1][0] <= FROM:
        return []
    n, _, text = reviews[-1]
    if debts is None:
        debts = _debts()
    bad = reading_problems(read(READINGS), due(n), rooms)
    bad += ["Review %d does not name the debt of %s, declared %s and older than two reviews" % (n, p, day) for p, day in sorted(old_debts(reviews, debts).items()) if p not in text]
    return bad


def _debts():
    import importlib.util
    spec = importlib.util.spec_from_file_location("doc_currency_for_documents", ROOT / "scripts" / "checks" / "doc_currency.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.DECLARED_DEBT


# ------------------------------------------------------------------------------------------------ the work list
def missing(root=ROOT, rooms=None):
    """documents that a room names and that are not there: the rooms have to follow a move"""
    return [d for docs in (rooms or ROOMS).values() for d in docs if not (pathlib.Path(root) / d).exists()]


def in_no_room(root=ROOT):
    """the pages at the root and in docs/ that stand in no room and are not marked frozen"""
    root, named = pathlib.Path(root), {d for docs in ROOMS.values() for d in docs}
    pages = [p.relative_to(root).as_posix() for p in sorted([*root.glob("*.md"), *root.glob("docs/*.md")])]
    frozen = lambda p: FROZEN.search((root / p).read_text(encoding="utf-8", errors="replace")[:4000])
    return [p for p in pages if p not in named and p not in SEALED and not frozen(p)]


def _age(path):
    r = subprocess.run(["git", "-C", str(ROOT), "log", "-1", "--format=%ad", "--date=short", "--", path], capture_output=True, text=True)
    return r.stdout.strip() or "never"


def _newest_arc(path):
    p = ROOT / path
    if p.is_dir():
        return ""
    ns = [int(n) for n in re.findall(r"\bB(\d{3,4})\b", p.read_text(encoding="utf-8", errors="replace")) if int(n) < 5000]
    return "newest arc B%d" % max(ns) if ns else "names no arc"


def main(argv):
    if "--form" in argv:
        n = int(argv[argv.index("--form") + 1])
        head = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short=9", "HEAD"], capture_output=True, text=True).stdout.strip()
        print("## The documents read for Review %d (%s)\n\n- **held head:** `%s`\n- **readers:** " % (n, datetime.date.today().isoformat(), head))
        for room, docs in ROOMS.items():
            print("\n### %s\n" % room)
            print("\n".join("- `%s`: " % d for d in docs))
        print("\n### In no room\n\n- %d documents; " % len(in_no_room()))
        return 0
    debts = _debts()
    for room, docs in ROOMS.items():
        print(room)
        for d in docs:
            print("  %-34s last changed %-11s %-18s %s" % (d, _age(d), _newest_arc(d) if (ROOT / d).exists() else "NOT THERE", "DEBT since " + debts[d][1] if d in debts else ""))
    rest = in_no_room()
    print("in no room, and not marked frozen: %d" % len(rest))
    for d in rest:
        print("  %-60s last changed %-11s %-18s %s" % (d, _age(d), _newest_arc(d), "DEBT since " + debts[d][1] if d in debts else ""))
    for p in problems():
        print("MISSING: " + p)
    return 1 if missing() or problems() else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
