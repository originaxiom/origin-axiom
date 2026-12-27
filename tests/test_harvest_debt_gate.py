"""B1307 lock -- the harvest-debt gate: (1) the synthetic two-sided controls (planted NEW item reported, harvested one not,
planted missing index id in BACKLOG, planted stale row flagged, ageing at 21 days) run live; (2) the relay grammar sees every
lane; (3) the pins table parses and names every branch seat; (4) a live run on this tree returns 0 or 2 (never an integrity
failure) and reports every seat; (5) the gate is registered in the runner and `review-due` prints the strict debt and, from Review 66, exits with it; (6) a
retired seat is skipped only with its archive tag."""
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path
from gate_carries import WORD, carries

ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "scripts" / "checks" / "harvest_debt.py"


def _mod():
    spec = importlib.util.spec_from_file_location("harvest_debt", CHECKER)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_selftest_passes_and_can_fail():
    m = _mod()
    assert m.selftest() == []
    m.STALE_DAYS = 30                       # the ageing control must notice a wrong constant
    assert any("ageing" in f for f in m.selftest())
    m.STALE_DAYS = 21
    assert m.selftest() == []
    carries("harvest-debt", "_debt_checker", (1, WORD))                 # and the gate itself says so (P-808)


def test_reconcile_is_two_sided():
    m = _mod()
    r = m.reconcile({"a", "b", "c"}, [{"a"}, {"b"}], {"c": 3, "b": 1})
    assert r["new_unrowed"] == ["c"] and r["new_rowed"] == ["b"] and r["backlog"] == ["c"]
    r = m.reconcile({"a"}, [{"a"}, {"z"}], {})
    assert r["stale_rows"] == ["z"] and r["backlog"] == []
    assert m.reconcile({"c"}, [], {"c": 22})["aged"] == ["c"] and m.reconcile({"c"}, [], {"c": 21})["aged"] == []


def test_relay_grammar_sees_every_lane():
    m = _mod()
    for name in ("SM_TO_CC_2026-09-08_THE_TOWER.md", "FC_TO_CC_2026-09-06_THE_LIFT_AND_THE_THIRD_ROOT.md",
                 "CODEX_TO_CC_2026-08-30_R030_PHI_COVER_SPECIALIZATION.md", "CLOUD_TO_CC_2026-09-08_Q1_THE_QUANTUM_FACE.md",
                 "CC3_TO_CC_2026-07-28_rank4_response.md", "CC_TO_ALL_SEATS_2026-09-08_HARVEST_NUMBERING.md"):
        assert m.RELAY_FILE_RE.fullmatch(name), name
    for name in ("FINDINGS.md", "THE_TOWER_2026-09-08.md", "INDEX_R56-R72.md"):
        assert not m.RELAY_FILE_RE.fullmatch(name), name


def test_pins_table_names_every_branch_seat():
    m = _mod()
    pins = m.read_pins((ROOT / "docs" / "HARVEST_LEDGER.md").read_text(encoding="utf-8"))
    assert pins is not None
    assert set(pins) >= {s["key"] for s in m.SEATS}, set(s["key"] for s in m.SEATS) - set(pins)


def test_live_run_reports_every_seat_and_never_breaks_integrity(tmp_path):
    out = tmp_path / "r.json"
    r = subprocess.run([sys.executable, str(CHECKER), "--json", str(out), "--quiet"], capture_output=True, text=True, timeout=600)
    assert r.returncode in (0, 2), r.stdout[-1500:] + r.stderr[-1500:]
    rep = json.loads(out.read_text(encoding="utf-8"))
    assert rep["integrity"] == []
    m = _mod()
    for s in m.SEATS:
        assert s["key"] in rep["seats"]
    # the seats whose remote is configured here are read, not skipped
    configured = set(subprocess.run(["git", "-C", str(ROOT), "remote"], capture_output=True, text=True).stdout.split())
    for s in m.SEATS:
        if s["remotes"][0] in configured and rep["seats"][s["key"]].get("skipped", "").startswith("remote"):
            raise AssertionError(f"{s['key']} skipped although its remote is configured")


def test_registered_in_the_runner_and_in_review_due():
    sys.path.insert(0, str(ROOT / "scripts" / "gates"))
    import gates  # noqa: E402
    assert "harvest-debt" in gates.GATES
    src = (ROOT / "scripts" / "gates" / "gates.py").read_text(encoding="utf-8")
    block = src.split('sys.argv[1] == "review-due"')[1].split("res = run_all()")[0]
    assert "--strict" in block and "sys.exit(r.returncode)" in block and "sys.exit(0)" not in block   # Review 66 (R65-8): enforced


def test_a_retired_seat_needs_its_tag(monkeypatch):
    """Review 66 (R65-8, P-126): a retired seat is skipped when its archive tag exists, and is an integrity failure when
    the tag is missing (the failing path); the four retired seats carry their tags."""
    m = _mod()
    retired = {s["key"]: s.get("retired") for s in m.SEATS if s.get("retired")}
    assert set(retired) == {"codex", "cc3", "braver", "qor5up"} and all(t.startswith("archive/") for t in retired.values())
    rep = m.run(strict=True)
    assert all(rep["seats"][k]["skipped"].startswith("retired (tag ") for k in retired)
    fake = [dict(s) for s in m.SEATS]
    for s in fake:
        if s["key"] == "codex": s["retired"] = "archive/no-such-tag@00000000"
    monkeypatch.setattr(m, "SEATS", fake)
    rep = m.run(strict=True)
    assert any("codex: retired, but its tag archive/no-such-tag@00000000 is missing" in x for x in rep["integrity"])


def test_r68_2_no_seat_reads_a_disabled_remote():
    """R68-2 (2026-10-24): Codeberg is disabled (R66-1); no seat may list it as a mirror, and the check catches a planted one."""
    spec = importlib.util.spec_from_file_location("hd_r682", str(Path(__file__).resolve().parents[1] / "scripts" / "checks" / "harvest_debt.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    assert m.disabled_remotes_named(m.SEATS) == []
    assert m.disabled_remotes_named([{"key": "planted", "remotes": ("origin", "codeberg")}, {"key": "ok", "remotes": ("origin",)}]) == ["planted"]


def test_p541_a_pin_behind_its_rows_is_reported():
    """P-541 (Review 74): a seat's pin must be at or past every commit its rows cite on the seat's line"""
    H = _mod()
    after = {"ba8bb3f5e" + "1" * 31}                       # S270's case: rows at ba8bb3f5e, the pin left before it
    assert H.pin_lag(["ba8bb3f5e", "4bfc7ab46"], after) == ["ba8bb3f5e"]
    assert H.pin_lag(["ba8bb3f5e"], set()) == []           # the pin at the head: nothing after it
    assert H.CITED_RE.findall("relays/X.md @ `ba8bb3f5e` and the seat's branch @ 2d3ea1842") == ["ba8bb3f5e", "2d3ea1842"]


def test_the_gates_sentence_names_every_seat_past_its_pin():
    """B1880: a seat's branch past its pin is no failure for 21 days, and the gate said a bare "ok" meanwhile; on 2026-11-11 a
    re-audit sat fetched and unread for eight hours while main landed twice.  The sentence names the seats, and the runner prints it."""
    spec = importlib.util.spec_from_file_location("gates_for_harvest_sentence", ROOT / "scripts" / "gates" / "gates.py")
    g = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(g)
    out = ("  harvest-debt (2026-11-11): 822 seat-index ids across 22 seats\n"
           "    sm       head 47228ae8 pin 47228ae8 (+0 commits) index 144 rows 463 | NEW unrowed 0\n"
           "    chat1    head 8ff3f7e5 pin 8718d467 (+9 commits) index 105 rows 234 | NEW unrowed 2\n"
           "    advisor  head 58ae45c7 pin 459dd72f (+1 commit) index 0 rows 27 | NEW unrowed 0\n")
    s = g.harvest_sentence(out)
    assert "UNREAD: chat1 +9 commit(s) past its pin, advisor +1 commit(s) past its pin" in s and "sm" not in s
    assert g.harvest_sentence(out.replace("+9", "+0").replace("+1 commit)", "+0 commits)")) == "ok (no seat's branch is past its pin in this clone)"
    assert "harvest-debt" in g.PRINTS_ITS_SENTENCE
    assert g.result_line("harvest-debt", True, s).startswith("  PASS  harvest-debt: ok within the 21 days -- UNREAD: chat1")


# ---- main's M156 (2026-12-24): a banking seat's files that are not the queue's


def _gates():
    spec = importlib.util.spec_from_file_location("gates_for_m156", ROOT / "scripts" / "gates" / "gates.py")
    g = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(g)
    return g


def test_m156_what_is_routine_on_a_banking_branch_and_what_is_an_item():
    m = _mod()
    routine = ["relays/claims/banking/VERDICT_Q0001.json", "relays/claims/CLAIM_x.md", "relays/sm3_bank/Q0163/own.py", "relays/STATUS_SM3.md"]
    others = ["relays/sm3_thoughts/A.md", "relays/STATUS_SM3.md/README.md", "relays/STATUS_SM.md", "relays/sm_bank/x.py", "docs/a.md"]
    assert all(m.bank_routine(p, "sm3") for p in routine) and not any(m.bank_routine(p, "sm3") for p in others)
    ages = {p: 5 for p in routine + others}
    blobs = {p: "b" for p in ages if p != "docs/a.md"}                  # docs/a.md was deleted since: still an item
    assert set(m.bank_items(ages, "sm3", blobs, lambda p, b: False)) == set(others)
    assert set(m.bank_items(ages, "sm3", blobs, lambda p, b: p.startswith("relays/sm3_thoughts/"))) == set(others[1:])
    assert {s["key"]: s["bank"] for s in m.SEATS if s.get("bank")} == {"sm2": "sm2", "smbank": "sm", "sm3": "sm3"}


def test_m156_the_live_run_on_a_repository_of_its_own(tmp_path, monkeypatch):
    """a banking branch with routine files, a note to main, main merged in, and an older copy of a file of main's"""
    m = _mod()

    def g(*a, day="2026-12-01"):
        env = dict(os.environ, GIT_AUTHOR_DATE=day + "T12:00:00Z", GIT_COMMITTER_DATE=day + "T12:00:00Z")
        r = subprocess.run(["git", "-C", str(tmp_path), "-c", "user.name=t", "-c", "user.email=t@example.invalid", *a],
                           capture_output=True, text=True, env=env)
        assert r.returncode == 0, r.stderr
        return r.stdout.strip()

    def put(path, text):
        (tmp_path / path).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / path).write_text(text)
        g("add", "-A")
    g("init", "-q", "-b", "main")
    put("data/frozen.md", "first\n")
    g("commit", "-q", "-m", "main")
    g("checkout", "-q", "-b", "bank")
    pin = g("rev-parse", "HEAD")
    put("relays/claims/banking/SEAL_Q0001.txt", "x")
    put("relays/STATUS_SM3.md", "read: M1")
    g("commit", "-q", "-m", "banking")
    routine = g("rev-parse", "HEAD")
    g("checkout", "-q", "main")
    put("data/frozen.md", "second\n")
    put("docs/of_main.md", "main's own\n")
    g("commit", "-q", "-m", "main goes on")
    g("checkout", "-q", "bank")
    g("merge", "-q", "--no-edit", "main")
    put("data/frozen.md", "first\n")
    put("relays/sm3_thoughts/run.py", "1")
    put("relays/sm3_thoughts/z\u00e9ro.md", "a note to main")
    g("commit", "-q", "-m", "a note", day="2026-12-02")
    note = g("rev-parse", "HEAD")
    ledger = tmp_path / "L.md"
    ledger.write_text("## Pins\n\n| seat | branch | pin | read |\n|---|---|---|---|\n| sm3 | b | `%s` | x |\n" % pin[:9])
    monkeypatch.setattr(m, "ROOT", tmp_path)
    monkeypatch.setattr(m, "LEDGER", ledger)
    monkeypatch.setattr(m, "RELAY_LEDGER", tmp_path / "none.md")
    monkeypatch.setattr(m, "SEATS", [s for s in m.SEATS if s["key"] == "sm3"])
    g("remote", "add", "origin", str(tmp_path))
    g("update-ref", "refs/remotes/origin/main", "main")

    def look(head, today):
        g("update-ref", "refs/remotes/origin/sm3/banking", head)
        monkeypatch.setattr(m, "_today", lambda: m.datetime.date.fromisoformat(today))
        return m.run()
    r = look(routine, "2026-12-03")
    assert r["integrity"] == [] and r["seats"]["sm3"]["bank_items"] == [] and r["summary"]["new_unrowed"] == 0, r
    r = look(note, "2026-12-03")
    assert r["seats"]["sm3"]["bank_items"] == ["relays/sm3_thoughts/z\u00e9ro.md", "relays/sm3_thoughts/run.py"], r["seats"]["sm3"]
    assert r["summary"]["new_unrowed"] == 2 and r["summary"]["aged"] == 0
    assert look(note, "2026-12-23")["summary"]["aged"] == 0 and look(note, "2026-12-24")["summary"]["aged"] == 2


def test_m156_the_sentence_names_the_files_and_keeps_routine_quiet():
    g = _gates()
    out = ("    chat1    head 8ff3f7e5 pin 8718d467 (+9 commits) index 105\n"
           "    sm2      head a6898ff2 pin 9e18d39a (+640 commits) index 0\n             sm2 BANKING FILES ONLY\n"
           "    smbank   head ce7e5aa6 pin f27d66a9 (+68 commits) index 0\n"
           "             smbank NOT THE QUEUE'S (13): %s\n" % ", ".join("n%d.md" % i for i in range(13)))
    s = g.harvest_sentence(out)
    assert "UNREAD: chat1 +9 commit(s) past its pin, smbank: 13 file(s) that are not the queue's: n0.md, " in s, s
    assert "n11.md and 1 more" in s and "n12.md" not in s and "banking files only, which the queue's runner reads: sm2)" in s
    quiet = g.harvest_sentence("\n".join(out.splitlines()[1:3]))
    assert quiet == ("ok (no seat's branch is past its pin in this clone with anything to read; banking files only, which the "
                     "queue's runner reads: sm2)")


def test_a_name_that_fits_two_branches_resolves_to_neither():
    """P-812 (2026-12-26): of two branches with one last name the shorter was taken without a word"""
    m = _mod()
    m._branches_named.__defaults__[0]["origin"] = ["origin/a/web-seat", "origin/zz/web-seat", "origin/sm/banking", "origin/one"]
    assert m._branches_named("origin", "web-seat") == ["origin/a/web-seat", "origin/zz/web-seat"] and m._resolve_branch("origin", "web-seat") is None
    assert m._resolve_branch("origin", "one") == "origin/one" and m._resolve_branch("origin", "sm/banking") == "origin/sm/banking"
    assert m._resolve_branch("origin", "sm2/banking") is None and m._resolve_branch("origin", "none") is None


def test_the_run_names_the_two_branches_and_fails():
    m = _mod()
    seat = next(s for s in m.SEATS if not s.get("retired") and "/" not in s["branch"] and m._resolve_branch("origin", s["branch"]))
    m._branches_named.__defaults__[0]["origin"].append("origin/zz/" + seat["branch"])
    rep = m.run()
    assert any("fits 2 branches of origin" in i and "origin/zz/" + seat["branch"] in i for i in rep["integrity"]), rep["integrity"]
    assert "fits 2 branches" in rep["seats"][seat["key"]]["skipped"]


def test_a_harvest_gate_that_read_no_branch_fails_and_one_that_read_some_says_which_not(monkeypatch):
    """main's word (M10): a gate that could read no seat's branch is refused with its reason, as a shallow clone is"""
    spec = importlib.util.spec_from_file_location("gates_for_harvest_answer", ROOT / "scripts" / "gates" / "gates.py")
    g = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(g)
    none = "  harvest-debt\n    codex    SKIPPED: retired (tag x)\n    sm       SKIPPED: ref origin/sm-derivation not fetched\n"
    read = "    agy      head 05e6caab pin 05e6caab (+0 commits) index 0 rows 82\n"
    monkeypatch.setattr(g, "_debt_checker", lambda *a: (0, none))
    ok, said = g.gate_harvest_debt()
    assert ok is False and "refused: no seat's branch is in this clone (1 not read: sm," in said and "codex" not in said
    monkeypatch.setattr(g, "_debt_checker", lambda *a: (0, none + read))
    ok, said = g.gate_harvest_debt()
    assert ok is True and "1 seat(s) not read in this clone: sm (ref origin/sm-derivation not fetched)" in said
    monkeypatch.setattr(g, "_debt_checker", lambda *a: (0, read))
    assert g.gate_harvest_debt() == (True, "ok (no seat's branch is past its pin in this clone)")
