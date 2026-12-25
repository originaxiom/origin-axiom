"""2026-12-25 (main's M163; register row P-885): the whole suite can be loaded in one process, and what a test imports there is what it
means. Two checks: scripts/checks/suite_collects.py loads everything, as scripts/run_suite.sh does; `clashes` of
scripts/checks/bare_imports.py, in the gate `lock-own-modules`, reads the same from the code. The planted repositories have the shape
of the instance: two arcs with a `flow.py` each, a tool that imports its own bare, and two tests that meet in one process."""
import importlib.util
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


SC = _load("suite_collects_under_test", "scripts/checks/suite_collects.py")
BI = _load("bare_imports_for_m163", "scripts/checks/bare_imports.py")
INSERT = "import pathlib, sys\nsys.path.insert(0, str(pathlib.Path(__file__).resolve().parent%s))\n"
TOOL = ("import importlib.util, pathlib\nTOOL = pathlib.Path(__file__).resolve().parents[1] / \"scripts\" / \"waves\" / \"tool.py\"\n"
        "spec = importlib.util.spec_from_file_location(\"tool\", TOOL)\nT = importlib.util.module_from_spec(spec)\nspec.loader.exec_module(T)\n"
        "def test_tool():\n    assert T.F\n")


def _suite(root, mine="KIND = 'the waves'\n", asks="import flow as F\nKIND = F.KIND\n", **more):
    files = {"pyproject.toml": "[tool.pytest.ini_options]\ntestpaths = [\"tests\"]\n",
             "frontier/B540_x/flow.py": "SYSTEMS = 1\n", "scripts/waves/flow.py": mine, "scripts/waves/tool.py": INSERT % "" + asks,
             "tests/test_a540.py": INSERT % '.parent / "frontier" / "B540_x"' + "from flow import SYSTEMS\ndef test_it():\n    assert SYSTEMS\n",
             "tests/test_b_tool.py": TOOL, **{k.replace("__", "/") + ".py": v for k, v in more.items()}}
    for rel, text in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text)
    return root


def _said(root):
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "checks" / "suite_collects.py"), "--root", str(root)], capture_output=True, text=True)
    return r.returncode, r.stdout


def test_the_instance_cannot_be_loaded_and_both_checks_name_it(tmp_path):
    root = _suite(tmp_path)                                # the tool reads F.KIND, which B540's flow has not
    code, out = _said(root)
    assert code == 1 and "CANNOT BE LOADED  tests/test_b_tool.py: AttributeError" in out, out
    (name, by), = BI.clashes(root)
    assert name == "flow" and set(by) == {"frontier/B540_x/flow.py", "scripts/waves/flow.py"} and by["scripts/waves/flow.py"] == ["scripts/waves/tool.py"]


def test_the_wrong_file_given_in_silence_is_named(tmp_path):
    root = _suite(tmp_path, asks="import flow as F\n")     # nothing of it is used as the tool is loaded: the suite loads, with the wrong file
    code, out = _said(root)
    assert code == 1 and "2 tests collected" in out and "0 file(s) that cannot be loaded" in out, out
    assert "GIVEN ANOTHER FILE  tests/test_b_tool.py: `import flow` in scripts/waves/tool.py means scripts/waves/flow.py, and in the whole run it is given frontier/B540_x/flow.py" in out, out
    assert [n for n, _ in BI.clashes(root)] == ["flow"]


@pytest.mark.parametrize("how", [
    {"mine": "SYSTEMS = 1\n", "asks": "import flow as F\n"},                                       # two copies of one file
    {"asks": "import importlib.util\ns = importlib.util.spec_from_file_location('waves_flow', pathlib.Path(__file__).resolve().parent / 'flow.py')\n"
             "F = importlib.util.module_from_spec(s)\ns.loader.exec_module(F)\nKIND = F.KIND\n"},   # by its path, as main mended it
])
def test_what_cannot_go_wrong_passes(tmp_path, how):
    root = _suite(tmp_path, **how)
    code, out = _said(root)
    assert code == 0 and "2 tests collected; 0 file(s) that cannot be loaded" in out, out
    assert BI.clashes(root) == []


def test_a_program_of_its_own_process_meets_nobody(tmp_path):
    root = _suite(tmp_path)
    (root / "tests" / "test_b_tool.py").write_text("import pathlib, subprocess, sys\nTOOL = pathlib.Path(__file__).resolve().parents[1] / 'scripts' / 'waves' / 'tool.py'\n"
                                                   "def test_tool():\n    assert subprocess.run([sys.executable, str(TOOL)]).returncode == 0\n")
    assert _said(root)[0] == 0 and BI.clashes(root) == []


def test_an_import_inside_a_test_is_read_from_the_code(tmp_path):
    """loading the suite does not run a test, so only the reading of the code can meet this one"""
    root = _suite(tmp_path)
    (root / "tests" / "test_b_tool.py").write_text("def test_tool():\n" + "".join("    " + l + "\n" for l in TOOL.split("def test_tool")[0].splitlines()) + "    assert T.F\n")
    assert _said(root)[0] == 0 and [n for n, _ in BI.clashes(root)] == ["flow"]


def test_no_two_files_of_the_suite_mean_different_modules_by_one_name():
    assert BI.clashes(ROOT) == []


@pytest.mark.slow
def test_the_whole_suite_can_be_loaded():
    code, out = _said(ROOT)
    assert code == 0, out
