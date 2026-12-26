"""2026-12-26 (main's M176): whoever comes in by the README, by the document map or by the working rules is sent to where the work stands, and to
no page of an earlier state as if it were of today."""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
NOW = ("docs/THE_ARGUMENT.md", "docs/THE_PATH.md", "docs/THE_ROADMAP_2026-12-01.md", "docs/MAIN_GOAL.md")
THEN = ("THE_FINAL_ATTACK_2026-10-29.md", "THE_LADDER.md", "THE_FRAMEWORK.md", "THE_CLAIM.md", "THE_SM_VERDICT.md", "MASTERPLAN.md", "ROADMAP.md", "THE_CAMPAIGN.md")


def _part(rel, start, end):
    t = (ROOT / rel).read_text(encoding="utf-8")
    assert t.count(start) == 1, (rel, start)
    return t.split(start)[1].split(end)[0]


def _parts():
    return {"README": _part("README.md", "## Start here\n", "\n## "),
            "INDEX, to read first": _part("docs/INDEX.md", "| **anything at all, first session** |", "Older entries, kept"),
            "INDEX, living": _part("docs/INDEX.md", "## Living (", "\n## "),
            "WORKING_RULES": _part("WORKING_RULES.md", "**The reading list since 2026-12-26**", "**The pre-compute protocol")}


def _old(text):
    return [n for n in THEN if re.search(r"(?<![A-Z_])" + re.escape(n), text)]


def test_each_way_in_leads_to_where_the_work_stands():
    for name, text in _parts().items():
        assert [n for n in NOW if n not in text] == [], name


def test_no_way_in_gives_an_earlier_state_as_today():
    assert {name: _old(text) for name, text in _parts().items() if _old(text)} == {}
    assert _old("`docs/THE_FRAMEWORK.md` is living") and _old("see ROADMAP.md") and not _old("`docs/THE_ROADMAP_2026-12-01.md`")


def test_every_page_the_map_names_is_there():
    t = (ROOT / "docs/INDEX.md").read_text(encoding="utf-8")
    named = {m for m in re.findall(r"`((?:docs/|scripts/|papers/)?[A-Za-z0-9_./-]+\.(?:md|py|json))`", t) if "*" not in m}
    gone = [n for n in named if not (ROOT / n).exists() and not (ROOT / "docs" / n).exists() and not (ROOT / "papers" / n).exists() and n != "adoption/amend.py"]
    assert len(named) > 40 and gone == [], gone
