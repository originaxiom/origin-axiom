"""2026-11-29 (main's M98; R91-1; register row P-885): Review 91's findings in the queue's code, each planted first as a
failing case on main's code, then mended."""
import importlib.util
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


PL = _load("plant_tests_for_review91", "tests/test_queue_plants.py")
P = PL.P
SEATS = {"V1": {"code": "fam1-v1-unset-04", "branch": "sm/banking"}, "V2": {"code": "fam1-v1-unset-05", "branch": "sm2/banking"}}


def _measured(tmp_path, stage):
    led = dict(PL._ledger(), plants=[dict(PL._ledger()["plants"][0], stage=stage)])
    g = PL._repo(tmp_path / "r")
    raw = PL._seal(tmp_path / "r", g, led, at="2026-11-28T12:00:00+00:00")
    PL._open(tmp_path / "r", g, led, raw, at="2026-11-28T18:00:00+00:00")
    (tmp_path / "r" / "queue" / "BANKING_SEATS.json").write_text(json.dumps(SEATS))
    (tmp_path / "r" / "queue" / "SEAT_CODES.json").write_text(json.dumps({"codes": {"seat/p": "fam3-v1-high-01"}}))
    return P.measure(PL._queue(tmp_path), root=tmp_path / "r")



def test_b_a_banking_stage_plant_counts_against_the_banking_seats_alone(tmp_path):
    m = _measured(tmp_path, "banking")
    assert m["seats"] == {"fam1-v1-unset-04": [1, 1], "fam1-v1-unset-05": [0, 1]}, m


def test_b_a_peer_stage_plant_counts_against_the_peer_alone(tmp_path):
    m = _measured(tmp_path, "peer")
    assert m["seats"] == {"fam3-v1-high-01": [1, 1]}, m


def test_b_a_plant_for_both_stages_counts_against_both(tmp_path):
    m = _measured(tmp_path, "both")
    assert m["seats"] == {"fam1-v1-unset-04": [1, 1], "fam1-v1-unset-05": [0, 1], "fam3-v1-high-01": [1, 1]}, m
