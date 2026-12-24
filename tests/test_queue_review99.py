"""Review 99's eight items on the queue's code (main's M154, B2060): R99-1 to R99-8, each red on the code before it."""
import importlib.util
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


TB, TP = _load("t_banking_r99", "tests/test_queue_banking.py"), _load("t_plants_r99", "tests/test_queue_plants.py")
LQ = _load("t_listener_r99", "tests/test_seat_listener_queue.py")
BK, P, L = TB.BK, TP.P, _load("listen_r99", "scripts/seats/listen.py")


def _one_filed(tmp_path):
    """a card at banking with both seals in and V1's verdict filed"""
    repo, q, cid, g, seats = TB._at_banking(tmp_path)
    commit, p = TB.IN.read_queue_dir(q)[0][cid]["commit"], BK.paths(cid)
    for v, s in TB.SEATS.items():
        data = TB._verdict(cid, commit, s["code"])
        TB._put(repo, g, s["branch"], {p["seal"]: TB.hashlib.sha256(data).hexdigest() + "\n", p["expect"]: "twelve\n",
                                       "bank/own.py": TB.OWN})
    TB._round(repo, q, seats, "2026-11-26T15:00:00Z")
    TB._put(repo, g, "seat/v1", {p["verdict"]: TB._verdict(cid, commit, TB.SEATS["V1"]["code"])})
    return repo, q, cid, seats


def test_r99_1_a_run_that_could_not_happen_is_not_kept(tmp_path, monkeypatch):
    repo, q, cid, seats = _one_filed(tmp_path)
    real, runs = BK.RR.rerun, []

    def heavy_once(*a, **k):
        runs.append(1)
        return {"status": "HEAVY", "reasons": ["no sandbox can be made here"]} if len(runs) == 1 else real(*a, **k)
    monkeypatch.setattr(BK.RR, "rerun", heavy_once)
    got = [TB._round(repo, q, seats, at)[2][cid]["banking"]["V1"] for at in
           ("2026-11-26T18:00:00Z", "2026-11-26T21:00:00Z", "2026-11-27T00:00:00Z")]
    assert not got[0]["ok"] and "key" not in got[0] and "no sandbox" in got[0]["reasons"][0]
    assert got[1]["ok"] and got[2]["ok"] and len(runs) == 2        # made again once, and the check that held is kept


def test_r99_2_a_peer_stage_plant_answered_extended_post_hoc_counts_as_not_caught(tmp_path):
    note = "the peer note on seat/p at 0123abc: %s, graded %s"
    assert [P.PEERED.match(note % x).group(2) for x in (("fault", "re-derived"), ("extended", "reran"),
                                                         ("extended, post hoc", "post hoc"))] == [
        "fault", "extended", "extended, post hoc"]
    assert P.PEERED.match(note % ("extended, later", "reran")) is None
    # and in the measure: the peer has one plant and no catch
    g = TP._repo(tmp_path / "r")
    led = TP._ledger()
    for plant in led["plants"]:
        plant["stage"] = "peer"
    raw = TP._seal(tmp_path / "r", g, led, at="2026-11-28T12:00:00+00:00")
    TP._open(tmp_path / "r", g, led, raw, at="2026-11-28T18:00:00+00:00")
    (tmp_path / "r" / "queue" / "SEAT_CODES.json").write_text(json.dumps({"codes": {"seat/p": "fam3-v1-high-01"}}))
    q = TP._queue(tmp_path)
    f = q / "cards" / "Q0001.json"
    f.write_text(f.read_text().replace("fault, graded re-derived", "extended, post hoc, graded post hoc"))
    assert P.measure(q, root=tmp_path / "r")["seats"] == {"fam3-v1-high-01": [0, 1]}


def test_r99_3_below_stands_before_a_bound_and_nothing_else():
    a = ["DECISIVE: worst change 1.3e-15, n = 3"]
    f = lambda line: BK.bound_problems(a, [line], 1, {1e-12})[0]
    assert f("DECISIVE: worst change below 1e-12, n = 3") == []
    assert f("DECISIVE: worst change below 1e-12, n = below 3") == [
        "line 1: \"below\" stands before 3, which is not printed as a bound"]
    assert any("which is not printed as a bound" in w for w in f("DECISIVE: worst change below 1.3e-15, n = 3"))


def test_r99_4_a_rounding_alone_is_accepted_when_disclosed_and_the_readme_says_so():
    a, b = ["DECISIVE: top 32.172564245815, n = 4"], ["DECISIVE: top 32.172564246, n = 4"]
    bad, done = BK.bound_problems(a, b, 1, {1e-9}, set(), "top printed to 9 decimals, the tolerance 1e-9")
    assert bad == [] and len(done) == 1 and "rounds to" in done[0]
    assert BK.bound_problems(a, b, 1, {1e-9}, set(), "tidied")[0] != []
    assert BK.bound_problems(a, a, 1, {1e-9}, set(), "tidied")[0] != []
    readme = re.sub(r"\s+", " ", (ROOT / "queue" / "README.md").read_text(encoding="utf-8"))
    assert "**A rounding alone is enough** (Review 99, R99-4)" in readme


def test_r99_5_the_settlements_note_is_tested_whatever_the_list_holds():
    text = (ROOT / "tests" / "test_queue_settlements.py").read_text(encoding="utf-8")
    assert not re.search(r'assert isinstance\(d\["note"\], str\) and .* or ', text)


def test_r99_6_the_reminder_comes_its_hours_after_the_worklist_was_last_shown(tmp_path, monkeypatch, capsys):
    origin, clone = LQ._setup(tmp_path)
    LQ._write_queue(origin, {"Q0003": LQ._card("Q0003", "AT_BANKING", LQ.OTHER, [
        ("FILED", ""), ("PEERED", ""), ("AT_BANKING", "to banking")])})
    h, clock = L.REMIND_HOURS * 3600, [0.0]
    monkeypatch.setattr(L.time, "time", lambda: clock[0])

    def look(t):
        clock[0] = t
        rc = L.main(["--seat", "x", "--once", "--repo", str(clone)])
        return rc, capsys.readouterr().out
    assert look(100 * h - 60)[0] == 0                              # the page and the worklist, just before a fixed mark
    assert look(100 * h + 60)[0] == 3                              # across the mark: silent; it was shown again before
    (origin / "docs" / "seats" / "x.md").write_text("# x\n\n## Messages from main\n\n### M2 — a day — again\n\nmore\n",
                                                    encoding="utf-8")
    LQ._git(origin, "commit", "-q", "-am", "M2")
    rc, out = look(100 * h + 3600)                                 # the page alone wakes it, and shows the worklist too
    assert rc == 0 and "YOUR BANKING WORKLIST" in out
    assert look(101 * h + 60)[0] == 3                              # so the hours run from that showing
    rc, out = look(101 * h + 3600)
    assert rc == 0 and "you owe 1 thing(s) at banking" in out
    assert look(101 * h + 3700)[0] == 3


def test_r99_7_a_flag_that_follows_a_flag_is_not_its_value(capsys):
    for rel, argv in (("land", ["--landing", "--at"]), ("offers", ["--queue-dir", "--all"]), ("plants", ["--seal", "--check"]),
                      ("baseline", ["--compare", "--check"])):
        assert _load("cmd_r99_" + rel, "scripts/queue/%s.py" % rel).main(argv) == 2, (rel, argv)
        assert "%s needs a value" % argv[0] in capsys.readouterr().err, rel


def test_r99_8_the_plant_ledger_says_how_often_the_runner_runs():
    cron = re.search(r'cron: "(\S+) (\S+) ', (ROOT / ".github" / "workflows" / "intake.yml").read_text(encoding="utf-8"))
    assert cron.group(2) == "*" and "which comes every hour" in re.sub(r"\s+", " ", P.__doc__)
