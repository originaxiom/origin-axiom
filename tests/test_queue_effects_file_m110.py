"""2026-12-01 (main's M110 point 4; the roadmap's rule 4, P-887): the count by effect field as a file. The round writes
it to the queue's branch as queue/EFFECTS.json: per seat, its cards by the first word of `effect`, the banked ones marked,
and how many bear on a joint or row. The record job accepts it, the round's manifest naming it; the ledger of step 1
(relays/THE_COUNT_2026-11-30_DRAFT.md) cites it."""
import importlib.util
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


IN = _load("intake_for_m110", "scripts/queue/intake.py")
R4 = _load("rule4_tests_for_m110", "tests/test_queue_rule4_effects.py")
EF = IN.EF


def _queue(tmp_path):
    q = tmp_path / "q"
    (q / "claims").mkdir(parents=True)
    cards = {"Q0001": dict(R4._rec("Q0001", "fam1-a", "VERIFIED"), claim_sha256=None),
             "Q0002": R4._rec("Q0002", "fam1-a", "OFFERED"),
             "Q0003": R4._rec("Q0003", "fam2-b", "REPRODUCED")}
    for cid, text in (("Q0001", R4._card("C10", "removes — C10")), ("Q0002", R4._card("P-887")),
                      ("Q0003", R4._card("none", "none"))):
        (q / "claims" / ("%s.md" % cid)).write_text(text, encoding="utf-8")
    return q, cards


def test_the_round_writes_the_count_and_the_record_job_accepts_it(tmp_path):
    q, cards = _queue(tmp_path)
    assert IN.write(q, cards, "", {}, root=tmp_path) == []
    got = json.loads((q / "EFFECTS.json").read_text(encoding="utf-8"))
    assert got["seats"]["fam1-a"] == {"cards": 2, "effects": {"removes": 1, "supports": 1}, "banked": {"removes": 1},
                                      "bear_on_a_joint_or_row": 2, "unread": []}
    assert got["seats"]["fam2-b"]["effects"] == {"none": 1} and got["seats"]["fam2-b"]["bear_on_a_joint_or_row"] == 0
    assert got["total"] == {"cards": 3, "seats": 2, "effects": {"removes": 1, "supports": 1, "none": 1},
                            "banked": {"removes": 1}}
    assert IN.manifest_problems(q) == []                       # the record job's check: a file the round wrote
    assert "EFFECTS.json" in json.loads((q / IN.MANIFEST).read_text(encoding="utf-8"))


def test_a_write_without_the_record_root_writes_no_count(tmp_path):
    q, cards = _queue(tmp_path)
    assert IN.write(q, cards, "", {}) == [] and not (q / "EFFECTS.json").exists()


def test_the_command_prints_the_file_as_the_round_writes_it(tmp_path):
    q, cards = _queue(tmp_path)
    IN.write(q, cards, "", {}, root=tmp_path)
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "queue" / "effects.py"), "--queue-dir", str(q), "--json"],
                       capture_output=True, text=True)
    assert r.returncode == 0 and json.loads(r.stdout) == json.loads((q / "EFFECTS.json").read_text(encoding="utf-8"))


def test_the_ledger_of_step_1_cites_the_file():
    text = (ROOT / "relays" / "THE_COUNT_2026-11-30_DRAFT.md").read_text(encoding="utf-8")
    assert "`queue/EFFECTS.json`" in text
