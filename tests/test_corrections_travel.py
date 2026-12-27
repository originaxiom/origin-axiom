"""P-821: a correction that stands on an arc's page and not in its verdict file is listed, unless it was read that the line does not need it."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "checks"))
import corrections_travel as ct


def page(tmp, name, text, line):
    d = tmp / "frontier" / name; d.mkdir(parents=True); (d / "FINDINGS.md").write_text(text); (d / "arc_verdict.json").write_text(json.dumps({"id": name.split("_")[0], "claim_one_line": line}))


def test_the_list_names_what_did_not_travel_and_nothing_else(tmp_path):
    note = "# x\n\nIt is seven. [CORRECTED 2026-12-20 (a reader): it is six.]\n"
    page(tmp_path, "B9001_a", note, "IT IS SEVEN. 0 of 19."); page(tmp_path, "B9002_b", note, "[CORRECTED 2026-12-20: six] IT IS SEVEN. 0 of 19.")
    page(tmp_path, "B9003_c", "# x\n\nIt is seven, corrected in my head.\n", "IT IS SEVEN."); page(tmp_path, "B9004_d", note, "ANOTHER MATTER.")
    assert ct.to_read(tmp_path, read={"B9004": "another matter"}) == [("B9001", 3)]


def test_the_nine_that_needed_it_carry_it_and_the_list_of_the_read_is_not_stale():
    has = {f.parent.name.split("_")[0]: f for f in (ROOT / "frontier").glob("B*/arc_verdict.json")}
    for a in ("B92", "B436", "B523", "B529", "B766", "B725", "B1935", "B2003", "B2005"):
        assert json.loads(has[a].read_text())["claim_one_line"].startswith("[") and ct.carried(has[a].read_text()), a
    for a in ct.READ: assert ct.ON_THE_PAGE.search((has[a].parent / "FINDINGS.md").read_text(encoding="utf-8")), (a, "no mark on its page any more")
