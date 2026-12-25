"""2026-12-25 (main's M169, Review 100, R100-8; register row P-885): the gate `asked-and-in` names a line that says a reading is asked
under a card's number when the harvest ledger has the row that answers it. The four rows are the law map's as they stood before the
review entered (the ends of their lines, with their arcs' numbers), beside the ledger's rows as they are."""
import importlib.util
import json
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


AI = _load("asked_and_in_under_test", "scripts/checks/asked_and_in.py")
LEDGER = """| row | seat | item | its words | path | disposition | main arc | date |
| 1979 | chat1 | W-B3 (M78): FRAME D1 AT THE NORMS | "x" | relays/a.md @ 0 | **READ** | B1962 | 2026-11-19 |
| 2179 | agy-002 | M121, A HOSTILE READING OF B2061, AND THOUGHTS ON ITS WALL | "x" | relays/a.md @ 0 | **VERIFIED** | P-901 | 2026-12-24 |
| 2184 | agy-002 | M122, THE HOSTILE READING OF B2063 | "x" | relays/a.md @ 0 | **VERIFIED** | P-901 | 2026-12-24 |
| 2196 | advisor (the builder) | M157, WHAT IT EXPECTS AND HAS BY HAND, BEFORE ANY CODE | "x" | docs/a.md @ 0 | **READ** | P-905 | 2026-12-24 |
| 2220 | agy-002 | M131, THE HOSTILE READING OF B2068 | "x" | relays/a.md @ 0 | **VERIFIED** | B2068 | 2026-12-25 |
| 2221 | agy-002 | M132, THE HOSTILE READING OF B2069 | "x" | relays/a.md @ 0 | **VERIFIED** | B2069 | 2026-12-25 |
| 2235 | agy-exp | M107, BLIND: IN HOW MANY VERSIONS MAY MATTER STAND? (P-914) | "x" | relays/a.md @ 0 | **VERIFIED** | P-914 | 2026-12-25 |
| 2238 | sm3 | M35, HOSTILE: B2073, NO DIAL LEFT ON A CLOSED HISTORY | "x" | relays/a.md @ 0 | **VERIFIED** | B2073 | 2026-12-25 |
"""
FOUR = """| **THREE COPIES IN A RING (B2061)** | ... | PROVED (that the tick keeps the matter; found blind by agy-exp; hostile reading asked, M121) |
| **THE PHASE IS A QUARTER (B2063)** | ... | PROVED (a gauge group and representation the moves do not touch; found blind by agy-exp; hostile reading asked, M122) |
| **EXACTLY TWO CLOSED ODD HISTORIES ARE FLAT (B2068)** | ... | PROVED (the SM seat's; made again by main; hostile reading asked, M131) |
| **THE FORCES' OWN FERMIONS (B2069)** | ... | PROVED for the case by hand; that nothing else passes is the builder's (blind), sampled by main; hostile reading asked, M132 |
"""


@pytest.fixture
def record(tmp_path):
    def make(law="", points="", leads="", findings="", verdict=None, ledger=LEDGER):
        for rel, text in (("docs/HARVEST_LEDGER.md", ledger), ("docs/LAW_MAP.md", law), ("docs/POINT_REGISTER.md", points), ("docs/OPEN_LEADS.md", leads),
                          ("frontier/B2068_flat/FINDINGS.md", findings), ("frontier/B2068_flat/arc_verdict.json", json.dumps(verdict or {}))):
            (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / rel).write_text(text, encoding="utf-8")
        return tmp_path
    return make


def test_the_gate_refuses_the_four_rows_as_they_stood(record, monkeypatch):
    gates = _load("gates_for_m169", "scripts/gates/gates.py")
    monkeypatch.setattr(gates, "ROOT", str(record(law=FOUR)))
    ok, said = gates.GATES["asked-and-in"]()
    assert ok is False and all("docs/LAW_MAP.md:%d says that M%d is asked" % x in said for x in ((1, 121), (2, 122), (3, 131), (4, 132)))
    assert "row 2179 of the harvest ledger" in said
    mended = FOUR
    for card, row in ((121, 2179), (122, 2184), (131, 2220), (132, 2221)):
        mended = mended.replace("M%d" % card, "M%d; in, row %d" % (card, row))
    monkeypatch.setattr(gates, "ROOT", str(record(law=mended)))
    assert gates.GATES["asked-and-in"]()[0] is True


def test_the_record_as_it_is():
    late, waiting = AI.scan(ROOT)
    assert late == [], AI.problems(ROOT)
    r = subprocess.run([sys.executable, str(ROOT / "scripts/checks/asked_and_in.py"), "--waiting"], capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout.count("waiting  M") == len(waiting)


@pytest.mark.parametrize("where, line", [
    ("points", "| P-901 | ... It takes the three with it. A hostile reading of B2063 is asked (M122); closed] |"),
    ("points", "| P-901 | ... a hostile reading of B2063 is asked (M122)] [2026-12-25: a hostile reading of it is asked again (M122)] |"),
    ("leads", "> - in how many versions matter may stand, is asked blind (P-914, M107);"),
    ("findings", "The second computation is asked of the web seat, M78). Main, 2026-11-19."),
    ("findings", "- **The second computation is asked** of the web seat, on its own stage-3 code (M78). Until it is made"),
    ("findings", "A hostile reading of the page is asked (M35 to sm3)."),
    ("findings", "Two hostile readings are asked, M99 (sm2) and M35 (sm3)."),
    ("findings", "The hostile reading is still owed (agy-002, M131)."),
    ("findings", "Its hostile reading is pending: M131 to agy-002."),
    ("verdict", "PROVED; the hostile reading is asked (M131 to agy-002)"),
    ("verdict", "PROVED; hostile reading asked, M131"),                       # the arc's own number is its folder's
])
def test_asked_and_in(record, where, line):
    root = record(**{where: {"scope": [line]} if where == "verdict" else line})
    assert len(AI.problems(root)) == 1, (line, AI.scan(root))


@pytest.mark.parametrize("where, line", [
    ("points", "| P-901 | ... A hostile reading of B2063 is asked (M122)] [2026-12-25: read hostilely (M122): it stands] |"),      # answered further on
    ("points", "| P-901 | ... A hostile reading of B2063 is asked (M122)] [2026-12-25: it is in, row 2184] |"),
    ("points", "| P-901 | ... A hostile reading of B2063 is asked (M122; in, row 2184); closed] |"),
    ("findings", "agy-002 was asked to break the page on six points (M122, B2063)."),                                                # what happened
    ("findings", "The SM seat asked for this table (M91, M93); agy-002 asked what the words leave out in B2068 (M131)."),              # it asks, and is not asked
    ("findings", "A hostile reading of the page is asked (M35 to sm2)."),                                                              # sm3's M35 is another card
    ("findings", "Two hostile readings are asked, M35 (sm2) and M142 (agy-002)."),
    ("points", "| P-905 | ... asked blind of the builder (M157), exactly if it can be done |"),                                       # its row holds expectations
    ("law", "| **ANOTHER THING (B2010)** | ... | PROVED (hostile reading asked, M121) |"),                                            # no seat named, another arc
    ("findings", "A hostile reading is asked of agy-002. Its card M131 stands on another matter."),                                   # another sentence
    ("findings", "The hostile reading (agy-002, M131) is in, at the foot of this page."),
])
def test_what_is_as_it_should_be(record, where, line):
    root = record(**{where: line})
    assert AI.problems(root) == [], line


def test_a_card_with_no_row_yet_waits(record):
    late, waiting = AI.scan(record(law="| **ONE WAVE (B2076)** | ... | PROVED (the page's hostile reading is asked, M38 to sm3) |"))
    assert late == [] and [(w[2], w[3]) for w in waiting] == [(38, "sm3")]
