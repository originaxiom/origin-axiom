"""The number of inputs that docs/THE_SM_VERDICT.md states is the one the ledger of identifications gives (P-757, 2026-12-27). The certificate that compares them was
run by nothing, and the page had stood at 13 since three rows were added."""
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = "outside_bench/certificates/the_price_is_twelve.py"


def _run(where):
    r = subprocess.run([sys.executable, "-B", SCRIPT], cwd=where, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def test_the_page_states_the_number_that_the_ledger_gives():
    code, said = _run(ROOT)
    assert code == 0, said[-900:]
    assert "LIVE PRICE: 4 axioms + 10 irreducible sources = 14" in said, said[-900:]


def test_the_certificate_notices_a_page_that_is_behind(tmp_path):
    for rel in (SCRIPT, "docs/IDENTIFICATION_LEDGER.md", "docs/IDENTIFICATION_BASELINE.json", "docs/THE_SM_VERDICT.md", "docs/THE_END_TO_END_CHAIN.md", "docs/THEOREM_LEDGER.md", "scripts/checks/forcedness_census.py"):
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True); shutil.copy(ROOT / rel, tmp_path / rel)
    assert _run(tmp_path)[0] == 0, _run(tmp_path)[1][-900:]
    page = tmp_path / "docs/THE_SM_VERDICT.md"; page.write_text(page.read_text(encoding="utf-8").replace("4 + 10 = 14", "4 + 9 = 13"), encoding="utf-8")
    code, said = _run(tmp_path)
    assert code == 1 and "4 + 10 = 14" in said
