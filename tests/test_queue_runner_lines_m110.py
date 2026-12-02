"""2026-12-01 (main's M110 point 5; asked by sm for Q0045; the framework's thin path; register row P-885): the check keeps
the runner's decisive lines. When a banking rerun fails only on its decisive lines' count or hash, the check keeps the
lines the runner printed, and in a residual-bound comparison the sealed script's lines too, in queue/checks/<card>.json
under the rerun, so that a seat can see which token moved. Each line is capped, and so is their number."""
import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


M105 = _load("m105_tests_for_m110", "tests/test_queue_banking_m105.py")
M100, BT, BK = M105.M100, M105.BT, M105.BK
RR = BK.RR
# a seat's own script whose counts and minimum differ from its sealed lines, with no residual among them (sm's Q0045)
COUNTS = ("import sys\nif '--plant' in sys.argv:\n    raise SystemExit(1)\n"
          "print('DECISIVE: good = 12, classes 45, minimum 0.731')\n")


def test_a_refused_verdict_keeps_the_lines_the_runner_printed(tmp_path):
    rec, att, report = BT._bank(tmp_path, {"V1": "ACCEPT", "V2": "ACCEPT"}, scripts={"V1": COUNTS})
    v1 = att["banking"]["V1"]
    assert v1["ok"] is False and "the decisive lines are 1 with hash" in v1["reasons"][0], v1["reasons"]
    assert v1["rerun"]["decisive_lines"] == ["DECISIVE: good = 12, classes 45, minimum 0.731"]
    assert "decisive_lines" not in att["banking"]["V2"]["rerun"]                 # a run that holds keeps none


def test_a_residual_bound_comparison_keeps_the_sealed_scripts_lines_too(tmp_path):
    M105._sealed_with_residual(tmp_path)
    rec, att, report = M100._correct(tmp_path, script=M105._bounded())
    run = att["banking"]["V1"]["rerun"]
    assert att["banking"]["V1"]["ok"] is True
    assert run["sealed_lines"] == ["DECISIVE: good = 12 worst 2.2e-16"]
    assert run["decisive_lines"] == ["DECISIVE: good = 12 worst 1e-10"]


def test_the_lines_kept_are_capped():
    long = "DECISIVE: " + "x" * 1000
    got = RR.capped([long] + ["DECISIVE: %d" % i for i in range(RR.LINES_CAP + 5)])
    assert len(got) == RR.LINES_CAP + 1 and got[-1] == "... (cut: %d lines in all)" % (RR.LINES_CAP + 6)
    assert got[0] == long[:RR.LINE_CAP] + " ... (cut: 1010 characters)"
    assert RR.capped(["DECISIVE: short"]) == ["DECISIVE: short"]
