"""Review 105, R105-5: four lines of scripts/views/generate.py and the list of writes in scripts/queue/land.py, each red on
the code as it stood."""
import importlib.util, os, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(rel, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def test_r105_5_no_share_is_typed_beside_one_that_is_counted():
    src = (ROOT / "scripts" / "views" / "generate.py").read_text(encoding="utf-8")
    assert "about **two-thirds**" not in src and "83 % of uninformative-title" not in src and "against 19 % of the rest" not in src
    assert "1. Every closure names an **escape hatch**" not in src


def test_r105_5_the_hatches_are_counted():
    gen = _load("scripts/views/generate.py", "gen_r105")
    kills = [{"id": "B1", "claim_killed": "a", "kill_form": "f", "fact_computed": True, "hatch": "run it"},
             {"id": "B2", "claim_killed": "b", "kill_form": "f", "fact_computed": True, "hatch": None}]
    arcs = [{"id": "B1", "n": 1, "dir": "B1_a", "findings_doc": "FINDINGS.md", "title": "a title that is long enough",
             "words": 1, "tests": [], "has_verdict_block": True, "verdict_record": {"verdict": "NEGATIVE", "claim_one_line": "a"}}]
    page = gen.view_reviewer(arcs, kills)
    assert "**1 of the 2 closures** name an **escape hatch**" in page


def test_r105_5_a_script_without_its_own_output_is_lone(tmp_path):
    """one output file beside one script stood for every script in the folder"""
    d = tmp_path / "verification"; d.mkdir()
    for n in ("a.py", "a_out.txt", "b.py"):
        (d / n).write_text("x\n")
    stem_out = lambda s: any(f.startswith(os.path.splitext(s)[0]) and not f.endswith((".py", ".pyc")) for f in os.listdir(d))
    assert stem_out("a.py") and not stem_out("b.py")
    src = (ROOT / "scripts" / "views" / "generate.py").read_text(encoding="utf-8")
    assert "f.startswith(stem) and not f.endswith((\".py\", \".pyc\"))" in src


def test_r105_5_the_landing_names_every_file_it_writes():
    land = _load("scripts/queue/land.py", "land_r105")
    doc = land.__doc__
    part5 = doc[doc.index("5. THE WRITES"):doc.index("6. THE COMMIT")]
    said = {"CHANGELOG.md": "CHANGELOG", "PROGRESS_LOG.md": "PROGRESS_LOG", "docs/HARVEST_LEDGER.md": "harvest row",
            "docs/CAMPAIGN_STATUS.md": "CAMPAIGN_STATUS.md's"}
    assert set(land.REWRITTEN) == set(said), "a file that every landing writes is not named here"
    for f, words in said.items():
        assert words in part5, f
