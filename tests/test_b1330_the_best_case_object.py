"""B1330's lock (M222; it had none): the best-case object for the chirality index exists and is named, and the page holds
its zero. The half that can be made again here is made again: the four named members are one-cusped, chiral, and of a volume that is
a whole number of regular ideal tetrahedra, as the class of Q(sqrt-3) asks (consistent with it, not a proof of it). The
index itself is not re-run: the arc's scripts import from a scratch folder outside the record (their first line), so the
lock holds the page's table and says so."""
import glob, json, pathlib
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
ARC = pathlib.Path(glob.glob(str(ROOT / "frontier" / "B1330_*"))[0])
V_TET = 1.0149416064096536                      # the regular ideal tetrahedron's volume; m004 is two of them
FOUR = ("s958", "v2873", "t12833", "t12835")


def test_the_four_members_are_one_cusped_chiral_and_in_the_class():
    snappy = pytest.importorskip("snappy")
    for name in FOUR:
        M = snappy.Manifold(name)
        assert M.num_cusps() == 1, name
        assert not M.symmetry_group().is_amphicheiral(), name
        n = float(M.volume()) / V_TET
        assert abs(n - round(n)) < 1e-9 and round(n) in (6, 8), (name, n)


def test_the_verdict_and_the_table_stand_as_banked():
    v = json.loads((ARC / "arc_verdict.json").read_text(encoding="utf-8"))
    assert v["verdict"] == "NEGATIVE" and all(n in v["claim_one_line"] for n in FOUR)
    page = (ARC / "FINDINGS.md").read_text(encoding="utf-8")
    assert "952 in-domain sectors" in page and "**680 sectors at `t_0 >= 2`**" in page
    for row in ("| 1 | 272 | 0 |", "| 2 | 272 | 0 |", "| 3 | 272 | 0 |", "| **4** | **136** | **0** |"):
        assert row in page, row
