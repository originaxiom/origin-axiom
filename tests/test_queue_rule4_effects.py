"""2026-12-01 (main's M103 point 1; the roadmap's rule 4, docs/THE_ROADMAP_2026-12-01.md, locked by the author; register
rows P-885 and P-887): a card names the joint or row it bears on, or says none, and the round keeps the count by effect
field.

The form reads the scoreboard's joints from its data (the shared block and frames A and C), so frame C's C01 to C09 are
codes: a card touching C04 alone decided nothing before, and its effect named no code. `touches` is none or names a code,
asked of cards filed after the rule landed on main, of no card filed before. `effect` may say "irreducible". Each round
prints the count by effect field, by seat, before its last line, and says a seat none of whose cards bears on a joint or
row, for main to ask the author whether that line of work pauses."""
import importlib.util
import json
import os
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


T = _load("intake_tests_for_m103", "tests/test_queue_intake.py")
SR = _load("small_record_for_test_queue_rule4_effects", "tests/queue_small_record.py")
IN = T.IN
CF = IN.CF
EF = _load("effects_under_test", "scripts/queue/effects.py")


def _card(touches, effect=None):
    """the intake tests' card, its touches and effect as given"""
    text = T._card("a count", "good", touches=touches, stated="a" * 40)
    return text.replace("- effect: supports — %s" % touches, "- effect: %s" % (effect or "supports — %s" % touches))


def test_the_scoreboards_joints_are_read_from_its_data_frames_a_and_c_and_the_shared_block():
    joints = CF.scoreboard_joints()
    assert {"C0%d" % i for i in range(1, 10)} <= set(joints)
    assert {"S01", "S02", "S03", "A08"} <= set(joints)
    assert not any(j.startswith(("B", "F")) for j in joints)          # frame B's codes are spelled as arcs are
    assert {"C04", "C09"} <= CF.codes("removes C04, and c09 by the measure")
    assert "B12" not in CF.codes("the arc B12 and frame B's B12")


def test_a_joint_the_scoreboard_adds_is_read_with_no_edit_of_the_form(tmp_path):
    d = json.loads((ROOT / "docs" / "total_inputs_scoreboard.json").read_text(encoding="utf-8"))
    # CHANGED 2026-12-01 (main's M110): the scoreboard now has C10, the cusp depth, so the joint added here is C11
    d["frames"]["C"]["joints"].append({"id": "C11", "name": "a joint the scoreboard adds"})
    f = tmp_path / "scoreboard.json"
    f.write_text(json.dumps(d), encoding="utf-8")
    assert "C11" in CF.scoreboard_joints(f) and "C11" not in CF.scoreboard_joints()
    assert CF.scoreboard_joints(tmp_path / "missing.json") == ()          # unreadable: the hand list stands alone


def test_an_effect_on_a_frame_c_joint_is_held_to_what_the_card_touches():
    assert CF.form_problems(_card("C04", "removes — C04")) == []
    bad = CF.form_problems(_card("S02", "removes — C04"))
    assert bad == ["the effect names what the card does not touch: C04"]


def test_irreducible_is_an_effect():
    assert CF.form_problems(_card("C01", "irreducible — C01")) == []
    assert any("effect does not open" in b for b in CF.form_problems(_card("C01", "irreducibly — C01")))


def test_touches_names_a_joint_or_row_or_says_none():
    for touches in ("C04", "P-887", "I-37", "S01 and the Higgs", "none"):
        assert CF.touches_problems({"touches": touches}) == [], touches
    for touches in ("THE_CHAIN_STATUS row 1", "the cusp depth"):
        assert CF.touches_problems({"touches": touches}), touches
        text = _card(touches)
        assert [b for b in CF.form_problems(text) if "rule 4" in b], touches
        assert CF.form_problems(text, rule4=False) == [], touches       # a card filed before the rule


def test_the_rule_applies_to_cards_filed_after_it_landed():
    rec = {"history": [{"at": "2026-12-02T10:00:00Z"}]}
    assert CF.rule4_applies(rec, "2026-12-01T10:00:00Z")
    assert not CF.rule4_applies(rec, "2026-12-02T10:00:00Z")
    assert not CF.rule4_applies(rec, None)


def test_when_the_rule_landed_is_read_from_mains_first_parent_line(tmp_path):
    env = dict(os.environ, GIT_AUTHOR_DATE="2026-12-01T09:00:00Z", GIT_COMMITTER_DATE="2026-12-01T09:00:00Z")
    g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=tmp_path, env=env,
                                  capture_output=True, text=True, check=True).stdout
    g("init", "-q")
    (tmp_path / "scripts" / "queue").mkdir(parents=True)
    (tmp_path / "scripts" / "queue" / "card_form.py").write_text("x = 1\n", encoding="utf-8")
    g("add", "-A")
    g("commit", "-q", "-m", "before")
    assert CF.rule4_required_from(tmp_path) is None
    env.update(GIT_AUTHOR_DATE="2026-12-01T10:00:00Z", GIT_COMMITTER_DATE="2026-12-01T10:00:00Z")
    (tmp_path / "scripts" / "queue" / "card_form.py").write_text("x = 1\n%s\n    pass\n" % CF.RULE4_LINE, encoding="utf-8")
    g("add", "-A")
    g("commit", "-q", "-m", "the rule")
    assert CF.rule4_required_from(tmp_path) == "2026-12-01T10:00:00Z"


def _repo_with(tmp_path, touches):
    repo, q = tmp_path / "repo", tmp_path / "q"
    repo.mkdir(parents=True)
    g = T._repo(repo)
    (repo / "s_nocode.py").write_text(T._script("nocode"), encoding="utf-8")
    g("add", "-A")
    g("commit", "-q", "-m", "a script")
    stated = g("rev-parse", "HEAD").strip()
    text = T._card("a card whose touches names no code", "nocode", touches=touches, stated=stated)
    (repo / "relays" / "claims" / "CLAIM_nocode.md").write_text(text, encoding="utf-8")
    g("add", "-A")
    g("commit", "-q", "-m", "the card")
    g("update-ref", "refs/remotes/origin/seat/a", "HEAD")
    return repo, q


def test_the_intake_returns_a_card_filed_after_the_rule_and_takes_one_filed_before(tmp_path, monkeypatch):
    for since, returned in (("2026-11-26T11:00:00Z", True), ("2026-11-26T13:00:00Z", False), (None, False)):
        repo, q = _repo_with(tmp_path / str(since), "the cusp depth")
        monkeypatch.setattr(IN.CF, "rule4_required_from", lambda root, since=since: since)
        cards, _, _, report, st = IN.round_(q, root=repo, record_root=SR.record(), refs=[("a", "origin/seat/a")], codes=T.CODES, at=T.AT, limit=60,
                                            allow_static=True)
        assert st == 0, report
        rec = T._by_path(cards)["CLAIM_nocode.md"]
        if returned:
            assert rec["status"] == "RETURNED_AT_INTAKE" and "rule 4" in rec["history"][-1]["note"], (since, rec)
        else:
            assert rec["status"] != "RETURNED_AT_INTAKE", (since, rec["history"][-1])


def _rec(cid, seat, status, refiles=()):
    return {"id": cid, "seat_code": seat, "status": status, "refiles": list(refiles)}


def test_the_count_by_effect_field_by_seat():
    cards = {
        "Q0001": _rec("Q0001", "fam1-a", "VERIFIED"),
        "Q0002": _rec("Q0002", "fam1-a", "OFFERED"),
        "Q0003": _rec("Q0003", "fam2-b", "REPRODUCED"),
        "Q0004": _rec("Q0004", "fam2-b", "WITHDRAWN"),                  # left out
        "Q0005": _rec("Q0005", "fam2-b", "RETURNED_AT_INTAKE"),         # left out
        "Q0006": _rec("Q0006", "fam3-c", "VERIFIED"),                   # refiled by Q0007, which is counted in its place
        "Q0007": _rec("Q0007", "fam3-c", "FILED", refiles=["Q0006"]),
        "Q0008": _rec("Q0008", "fam3-c", "VERIFIED"),                   # its refile Q0009 was withdrawn: counted
        "Q0009": _rec("Q0009", "fam3-c", "WITHDRAWN", refiles=["Q0008"]),
        "Q0010": _rec("Q0010", "fam1-a", "AT_BANKING"),                 # its text not read
        "Q0011": _rec("Q0011", "fam2-b", "NOT_BANKED"),                 # filed before rule 4, its touches naming no code
    }
    texts = {"Q0001": _card("C04", "removes — C04"), "Q0002": _card("P-887"), "Q0003": _card("none", "none"),
             "Q0004": _card("C01", "removes — C01"), "Q0005": _card("C01", "removes — C01"),
             "Q0006": _card("S01"), "Q0007": _card("C02", "irreducible — C02"), "Q0008": _card("A08", "refutes — A08"),
             "Q0009": _card("A08"), "Q0010": None,
             "Q0011": _card("THE_CHAIN_STATUS row 1", "conditions — the chain's first row")}
    table = EF.count(cards, texts)
    assert table["fam1-a"]["effects"] == {"removes": 1, "supports": 1} and table["fam1-a"]["banked"]["removes"] == 1
    assert table["fam1-a"]["bear"] == 2 and table["fam1-a"]["unread"] == ["Q0010"]
    assert table["fam2-b"]["cards"] == 2 and table["fam2-b"]["effects"] == {"none": 1, "conditions": 1}
    assert table["fam2-b"]["bear"] == 0                                 # a card's words name no joint or row
    assert table["fam3-c"]["effects"] == {"irreducible": 1, "refutes": 1} and table["fam3-c"]["banked"]["refutes"] == 1
    out = EF.lines(table)
    assert out[0].startswith(EF.HEAD + ": 6 card(s) of 3 seat(s)")
    assert "  fam1-a: removes 1 (1 banked), supports 1; bear on a joint or row: 2 of 2 (1 not read: Q0010)" in out
    paused = [l for l in out if "pauses" in l]
    assert paused == ["  fam2-b: none of its 2 card(s) bears on a joint or row: main asks the author whether this line "
                      "of work pauses (the roadmap's rule 4)"]
    assert not any("left for the next round" in l or IN.NOTICE_CARD.match(l) for l in out)


def test_the_round_prints_the_count_before_its_last_line(tmp_path, monkeypatch):
    repo, q = _repo_with(tmp_path, "P-887")
    monkeypatch.setattr(IN.CF, "rule4_required_from", lambda root: None)
    cards, _, _, report, st = IN.round_(q, root=repo, record_root=SR.record(), refs=[("a", "origin/seat/a")], codes=T.CODES, at=T.AT, limit=60,
                                        allow_static=True)
    assert st == 0 and report[-1].startswith(IN.NEXT_ROUND)
    heads = [i for i, l in enumerate(report) if l.startswith(EF.HEAD)]
    assert len(heads) == 1 and report[heads[0] + 1].startswith("  fam2-v5-high-01: ")


def test_the_command_prints_the_count_from_the_queues_folder(tmp_path):
    (tmp_path / "cards").mkdir()
    (tmp_path / "claims").mkdir()
    (tmp_path / "cards" / "Q0001.json").write_text(json.dumps(_rec("Q0001", "fam1-a", "VERIFIED")), encoding="utf-8")
    (tmp_path / "claims" / "Q0001.md").write_text(_card("C04", "removes — C04"), encoding="utf-8")
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "queue" / "effects.py"), "--queue-dir", str(tmp_path)],
                       capture_output=True, text=True)
    assert r.returncode == 0 and "  fam1-a: removes 1 (1 banked); bear on a joint or row: 1 of 1" in r.stdout
