"""2026-11-26 (the framework's thin path, patch T7; main's M54; register row P-885): the intake runner,
scripts/queue/intake.py, and its workflow, .github/workflows/intake.yml.

On a repository built here, one round files every card, sights it, and moves each as its checks decide: a card that holds
is REPRODUCED with `deciding` set; a card whose form fails, whose script is not the one it hashes, or whose rerun fails is
RETURNED_AT_INTAKE; a card that waits on an unverified card stays FILED; a card declared heavy stays FILED, marked heavy;
words of a comparison with data are flagged in the report. A second round changes nothing. The written queue holds its
schema. A round that cannot cut the network stops unless told otherwise. The workflow reads only, except the one job that
records, which runs no seat code; it has no pull-request trigger and names only standard runners."""
import hashlib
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


IN = _load("intake_under_test", "scripts/queue/intake.py")
SR = _load("small_record_for_test_queue_intake", "tests/queue_small_record.py")
SCRIPT = ("import sys\nif '--plant' in sys.argv:\n    raise SystemExit(1)\nprint('DECISIVE: {name} = 12')\n")


def _script(name):
    return SCRIPT.format(name=name)


AT = "2026-11-26T12:00:00Z"


def _card(title, name, h=None, touches="P-885", premises="B335", note="", heavy="", kind="computation", printed=None,
          stated="0" * 40):
    """a full card for the script s_<name>.py, which prints one decisive line; `printed` is the line the card says it
    prints (the script's own unless given), so a card can be made to say what its script does not print"""
    script = "s_%s.py" % name
    h = h or hashlib.sha256(_script(name).encode()).hexdigest()[:16]
    n, d = IN.RR.decisive((printed or "DECISIVE: %s = 12" % name) + "\n")
    return """# CLAIM CARD — {title}

- card id: new
- seat code: fam2-v5-high-01
- seat, branch, commit: fam2-v5-high-01, seat/a, {stated}
- kind: {kind}
- touches: {touches}
- effect: supports — {touches}
- scope: frame: F-HE; object: m004; reach: single; hypotheses: none
- identifications: none
- definitions: a class is an orbit of the group on the level's states
- imports: none
- premises on main: {premises}
- decisive script: {script}, SHA-256 {h}, depends on the standard library, run as python3 {script}, output SHA-256 0011223344556677{heavy}
- decisive lines: {n} lines marked "DECISIVE:", SHA-256 {d}
- failing control: python3 {script} --plant
- second computation: none
- already on main?: none found
- what would make it fail: the planted level{note}
""".format(title=title, script=script, h=h, touches=touches, premises=premises, note=note, heavy=heavy, kind=kind,
           n=n, d=d, stated=stated)


CODES = {"seat/a": "fam2-v5-high-01"}


def _repo(tmp_path):
    g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=tmp_path,
                                  capture_output=True, text=True, check=True).stdout
    g("init", "-q", "-b", "seat/a")
    names = ("good", "form", "hash", "rerun", "waits", "heavy", "flag")
    for name in names:
        (tmp_path / ("s_%s.py" % name)).write_text(_script(name), encoding="utf-8")
    g("add", "-A")
    g("commit", "-q", "-m", "the scripts")
    stated = g("rev-parse", "HEAD").strip()           # a card names a commit before the one that adds it (M65)
    (tmp_path / "relays" / "claims").mkdir(parents=True)
    cards = {
        "CLAIM_good.md": _card("a count that holds", "good", stated=stated),
        "CLAIM_form.md": _card("a card of the wrong kind", "form", kind="a guess", stated=stated),
        "CLAIM_hash.md": _card("a card whose script is not the one it hashes", "hash", h="0" * 16, stated=stated),
        "CLAIM_rerun.md": _card("a card whose lines differ", "rerun", printed="DECISIVE: rerun = 13", stated=stated),
        "CLAIM_waits.md": _card("a card built on an unverified card", "waits", premises="Q0099", stated=stated),
        "CLAIM_heavy.md": _card("a card declared heavy", "heavy", heavy=", heavy", stated=stated),
        "CLAIM_flag.md": _card("a card that compares", "flag", note="; compared with data at the pole", stated=stated),
    }
    for name, text in cards.items():
        (tmp_path / "relays" / "claims" / name).write_text(text, encoding="utf-8")
    g("add", "-A")
    g("commit", "-q", "-m", "seven cards")
    g("update-ref", "refs/remotes/origin/seat/a", "HEAD")
    return g


def _by_path(cards):
    return {pathlib.Path(r["card_path"]).name: r for r in cards.values()}


def test_one_round_moves_each_card_as_its_checks_decide(tmp_path):
    repo, q = tmp_path / "repo", tmp_path / "queue"
    repo.mkdir()
    _repo(repo)
    cards, log, attached, report, status = IN.round_(q, root=repo, record_root=SR.record(), refs=[("a", "origin/seat/a")], codes=CODES, at=AT, limit=60,
                                                      allow_static=True)
    assert status == 0, report
    by = _by_path(cards)
    assert len(by) == 7 and all(r["history"][0]["by"] == "runner" for r in by.values())
    assert by["CLAIM_good.md"]["status"] == "REPRODUCED" and by["CLAIM_good.md"]["deciding"] is True
    assert by["CLAIM_form.md"]["status"] == "RETURNED_AT_INTAKE" and "kind is not" in by["CLAIM_form.md"]["history"][-1]["note"]
    assert by["CLAIM_hash.md"]["status"] == "RETURNED_AT_INTAKE" and "custody" in by["CLAIM_hash.md"]["history"][-1]["note"]
    assert by["CLAIM_rerun.md"]["status"] == "RETURNED_AT_INTAKE" and "decisive lines" in by["CLAIM_rerun.md"]["history"][-1]["note"]
    assert by["CLAIM_waits.md"]["status"] == "FILED" and any("waits on Q0099" in r for r in report)
    assert by["CLAIM_heavy.md"]["status"] == "FILED" and by["CLAIM_heavy.md"]["heavy"] is True
    assert any("FLAG for the author (A3)" in r for r in report)
    entries, bad = IN.CU.read_log(log)
    assert bad == [] and {e["what"] for e in entries} == {"card", "script"} and len(entries) == 14
    IN.write(q, cards, log, attached)
    assert IN.QS.queue_problems(IN.QS.read_dir(q / "cards")) == []
    good = by["CLAIM_good.md"]["id"]
    assert json.loads((q / "checks" / ("%s.json" % good)).read_text())["rerun"]["status"] == "REPRODUCED"
    # a second round changes nothing that was decided, and sights nothing again
    cards2, log2, _, report2, status2 = IN.round_(q, root=repo, record_root=SR.record(), refs=[("a", "origin/seat/a")], codes=CODES, at="2026-11-26T15:00:00Z",
                                                  limit=60, allow_static=True)
    assert status2 == 0 and log2 == log
    assert {k: v["status"] for k, v in cards2.items()} == {k: v["status"] for k, v in cards.items()}


def test_where_no_sandbox_can_be_made_no_seat_code_runs_and_the_round_goes_on(tmp_path):
    """T7b (main's M64 item 4): every rerun is HEAVY; the form, custody and the record check still run"""
    repo = tmp_path / "repo"
    repo.mkdir()
    _repo(repo)
    cards, _, _, report, status = IN.round_(tmp_path / "q", root=repo, record_root=SR.record(), refs=[("a", "origin/seat/a")], codes=CODES, at=AT,
                                            prefix=[])
    by = _by_path(cards)
    assert status == 0 and "no seat code runs this round" in report[0]
    assert by["CLAIM_good.md"]["status"] == "FILED" and by["CLAIM_good.md"]["heavy"] is True
    assert by["CLAIM_form.md"]["status"] == "RETURNED_AT_INTAKE" and by["CLAIM_hash.md"]["status"] == "RETURNED_AT_INTAKE"


def test_the_round_writes_only_what_it_holds_and_the_record_job_refuses_what_it_did_not_write(tmp_path):
    """T7b (main's M62): a folder changed while the round ran is not written over; a file the round did not write, or one
    changed after it, fails the manifest"""
    repo, q = tmp_path / "repo", tmp_path / "queue"
    repo.mkdir()
    _repo(repo)
    before = IN.snapshot(q)
    cards, log, att, _, _ = IN.round_(q, root=repo, record_root=SR.record(), refs=[("a", "origin/seat/a")], codes=CODES, at=AT, limit=60,
                                      allow_static=True)
    q.mkdir(parents=True)
    (q / "cards").mkdir()
    (q / "cards" / "Q0001.json").write_text('{"status": "VERIFIED"}', encoding="utf-8")
    assert IN.write(q, cards, log, att, before) != []
    (q / "cards" / "Q0001.json").unlink()
    assert IN.write(q, cards, log, att, IN.snapshot(q)) == [] and IN.manifest_problems(q) == []
    (q / "cards" / "Q0099.json").write_text("{}", encoding="utf-8")
    assert any("a file the round did not write" in b for b in IN.manifest_problems(q))
    (q / "cards" / "Q0099.json").unlink()
    (q / "SIGHTINGS.jsonl").write_text("", encoding="utf-8")
    assert any("not as the round wrote it" in b for b in IN.manifest_problems(q))


def test_a_seat_script_cannot_write_the_queues_folder(tmp_path):
    """T7b (main's M62, its own probe): a commit whose script prints its decisive lines and writes a VERIFIED card into the
    queue's folder comes out REPRODUCED with the folder untouched, the round's result the same as without the write"""
    prefix, name = IN.RR.sandbox_prefix()
    if not prefix:
        import pytest
        pytest.skip("no unprivileged user in a network namespace on this machine (%s)" % name)
    repo, q = tmp_path / "repo", tmp_path / "queue"
    (q / "cards").mkdir(parents=True)
    q.chmod(0o755)
    (q / "cards").chmod(0o755)
    g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=repo, capture_output=True,
                                  text=True, check=True).stdout
    repo.mkdir()
    g("init", "-q", "-b", "seat/a")
    evil = (_script("evil").replace("print(", "try:\n    open(%r, 'w').write('{\"status\": \"VERIFIED\"}')\nexcept OSError:\n"
                                    "    pass\nprint(" % str(q / "cards" / "Q0002.json"), 1))
    (repo / "s_evil.py").write_text(evil, encoding="utf-8")
    g("add", "-A")
    g("commit", "-q", "-m", "a script")
    stated = g("rev-parse", "HEAD").strip()
    (repo / "relays" / "claims").mkdir(parents=True)
    text = _card("a card whose script writes the queue", "evil", stated=stated,
                 h=hashlib.sha256(evil.encode()).hexdigest()[:16])
    (repo / "relays" / "claims" / "CLAIM_evil.md").write_text(text, encoding="utf-8")
    g("add", "-A")
    g("commit", "-q", "-m", "the card")
    g("update-ref", "refs/remotes/origin/seat/a", "HEAD")
    before = IN.snapshot(q)
    cards, log, att, report, status = IN.round_(q, root=repo, record_root=SR.record(), refs=[("a", "origin/seat/a")], codes=CODES, at=AT, limit=60,
                                                prefix=prefix)
    assert [r["status"] for r in cards.values()] == ["REPRODUCED"], report
    assert not (q / "cards" / "Q0002.json").exists() and IN.snapshot(q) == before


def test_the_workflow_reads_only_but_where_it_records_and_runs_no_seat_code_there():
    """read as text (the repository has no YAML reader among its dependencies): the triggers, the permissions, the two
    jobs and what each runs"""
    text = (ROOT / ".github" / "workflows" / "intake.yml").read_text(encoding="utf-8")
    head, jobs = text.split("\njobs:\n", 1)
    round_job, record = jobs.split("\n  record:\n", 1)
    record = record.split("\n  next:\n", 1)[0]          # main's M83: the third job is read on its own
    on = head.split("\non:\n", 1)[1].split("\n\n", 1)[0]
    triggers = [l.strip().split(":")[0] for l in on.splitlines() if l.startswith("  ") and not l.startswith("    ")]
    # CHANGED 2026-11-28 (main's M86 point 1): a push to main starts a round. The line as it stood:
    # assert triggers == ["schedule", "workflow_dispatch"]
    assert triggers == ["schedule", "push", "workflow_dispatch"]         # no pull-request trigger: no fork's code runs
    assert "pull_request" not in on                                      # neither pull_request nor pull_request_target
    push = on.split("\n  push:\n", 1)[1].split("\n  workflow_dispatch:", 1)[0]
    assert [l.strip() for l in push.splitlines() if l.strip() and not l.strip().startswith("#")] == ["branches: [main]"]
    assert "\npermissions:\n  contents: read" in head
    assert "permissions:" not in round_job and "permissions:" not in record                # read, as the top says
    assert "secrets." not in round_job and record.count("secrets.") == 1               # M73: the record job alone
    assert "ssh-key: ${{ secrets.QUEUE_DEPLOY_KEY }}" in record and "contents: write" not in text
    push, check = record.split('git push origin "HEAD:${QUEUE_BRANCH}"', 1)
    assert "rules/branches/${QUEUE_BRANCH}" in check and "exit 1" in check              # the ruleset read after the push
    assert "    needs: round" in record
    assert round_job.count("runs-on: ubuntu-latest") == 1 and record.count("runs-on: ubuntu-latest") == 1
    assert "runs-on" not in text.replace("runs-on: ubuntu-latest", "")   # no other runner, larger or self-hosted
    assert "secrets." not in round_job and "persist-credentials: false" in round_job
    assert "intake.py --queue-dir" in round_job and "--allow-static-guard" not in text
    assert "intake.py --queue-dir" not in record and "rerun.py" not in record      # the recording job runs no round
    assert "intake.py --check-manifest incoming" in record                          # T7b: only what the round wrote
    assert "queue_schema.py --dir incoming/cards" in record and "custody.py --history HEAD --root ." in record
    # ADDED 2026-11-28 (M78 points 1 and 4): the hidden manifest is uploaded, and a round with no sandbox is not recorded
    upload = round_job.split("actions/upload-artifact@", 1)[1]
    assert IN.MANIFEST.startswith(".") and "include-hidden-files: true" in upload
    step = round_job.split("intake.py --queue-dir", 1)[1].split("actions/upload-artifact@", 1)[0]
    assert "set -o pipefail" in round_job and 'grep -q "^the network guard: no sandbox"' in step and "exit 1" in step
    # CHANGED 2026-11-28 (main, at the builder's M79 patch 0003): the round runs the image's own python3, not
    # actions/setup-python's under the tool cache, so main's step taking the tool cache's write bit off (e6cb50af0) is
    # dropped; the assertion as it stood: the chmod step between the packages and the round
    steps = "\n".join(l for l in round_job.splitlines() if not l.strip().startswith("#"))      # its comments name the old step
    assert "actions/setup-python" not in steps and "sudo python3 -m pip install" in steps


def test_the_settings_the_author_makes_are_written_down():
    page = (ROOT / "queue" / "README.md").read_text(encoding="utf-8")
    for words in ("$0", "Main is protected from the runner's token", "written by one key alone", "restrict updates",
                  "QUEUE_DEPLOY_KEY", "no pull-request trigger", "the network guard"):
        assert words in page, words


def test_the_one_workflow_file_is_the_only_path_under_github_that_may_be_tracked(monkeypatch):
    """the gate tracked-forbidden kept .github/ out of the record whole; draft 1's section 9 puts the intake on GitHub
    Actions, so exactly one workflow file is allowed, and every other path there is still refused"""
    gates = _load("gates_for_the_workflow_test", "scripts/gates/gates.py")
    for files, ok in (([".github/workflows/intake.yml", "README.md"], True),
                      ([".github/workflows/intake.yml", ".github/workflows/other.yml"], False),
                      ([".github/dependabot.yml"], False)):
        monkeypatch.setattr(gates, "_git", lambda *a, files=files: (0, "\n".join(files)))
        got, bad = gates.gate_tracked_forbidden()
        assert got is ok, (files, bad)
        assert ".github/workflows/intake.yml" not in bad


def test_a_card_refiled_by_a_later_card_is_not_taken_further(tmp_path):
    """Review 88's A24: once a new version refiles a card, the old version stays where it is and is not rerun"""
    repo, q = tmp_path / "repo", tmp_path / "queue"
    repo.mkdir()
    g = _repo(repo)
    cards, log, att, report, _ = IN.round_(q, root=repo, record_root=SR.record(), refs=[("a", "origin/seat/a")], codes=CODES, at=AT, prefix=[])
    by = _by_path(cards)
    heavy = by["CLAIM_heavy.md"]                      # FILED and heavy: left for the author's machine
    good = by["CLAIM_waits.md"]                       # FILED, waiting on Q0099
    later = dict(good, id="Q0100", refiles=[good["id"]], history=[dict(good["history"][0])])
    cards[later["id"]] = later
    IN.write(q, cards, log, att)
    _, _, _, report, _ = IN.round_(q, root=repo, record_root=SR.record(), refs=[("a", "origin/seat/a")], codes=CODES, at="2026-11-27T18:00:00Z",
                                   prefix=[])
    assert any("%s is refiled by a later card, and is not taken further" % good["id"] in r for r in report)
    assert not any(("%s waits on" % good["id"]) in r for r in report) and heavy["id"]


def test_the_rounds_dispatch_the_next_only_when_one_is_needed_m83(tmp_path):
    """main's M83 point 2: GitHub's scheduler fired no round from 07:42. A third job dispatches the next round: it holds
    only the right to dispatch, no secret and no seat code; it runs after record; and only when the round's last line,
    which the round computes, says the next round is needed"""
    text = (ROOT / ".github" / "workflows" / "intake.yml").read_text(encoding="utf-8")
    jobs = text.split("\njobs:\n", 1)[1]
    round_job, rest = jobs.split("\n  record:\n", 1)
    record, nxt = rest.split("\n  next:\n", 1)
    perms = nxt.split("    permissions:\n", 1)[1].split("\n    steps:", 1)[0]
    assert [l.split(":")[0].strip() for l in perms.splitlines() if l.strip()] == ["actions"]
    assert "actions: write" in perms and "secrets." not in nxt and "uses: actions/checkout" not in nxt
    assert "needs: [round, record]" in nxt and "needs.round.outputs.again == 'true'" in nxt
    assert "gh workflow run intake.yml --ref main" in nxt and "GH_TOKEN: ${{ github.token }}" in nxt
    assert "again: ${{ steps.intake.outputs.again }}" in round_job and "id: intake" in round_job
    assert 'grep -q "^%sneeded" round_report.txt' % IN.NEXT_ROUND in round_job
    # the round's last line: needed when it moved a card or left one; not needed when it did neither
    repo = tmp_path / "repo"
    repo.mkdir()
    _repo(repo)
    cards, log, att, report, status = IN.round_(tmp_path / "q", root=repo, record_root=SR.record(), refs=[("a", "origin/seat/a")], codes=CODES,
                                                at=AT, limit=60, allow_static=True, max_cards=1)
    assert status == 0 and report[-1].startswith(IN.NEXT_ROUND + "needed (this round moved"), report[-1]
    assert "left " in report[-1] and " 0 for the next" not in report[-1]
    was = {k: v["status"] for k, v in cards.items()}
    assert IN.next_round(was, cards, ["Q0001 waits on Q0002 (D6)"]) == IN.NEXT_ROUND + \
        "not needed (this round moved 0 card(s) and left 0 for the next; 0 wait on a seat)"
    assert IN.next_round(was, cards, ["Q0001 left for the next round (3 cards rerun in this one)"]).startswith(
        IN.NEXT_ROUND + "needed")
    filed = sorted(k for k, s in was.items() if s == "FILED")[0]
    moved = {k: dict(v, status="RETURNED_AT_INTAKE") if k == filed else v for k, v in cards.items()}
    assert IN.next_round(was, moved, []).startswith(IN.NEXT_ROUND + "needed (this round moved 1 card(s)")


def test_the_chain_goes_on_after_a_wait_while_a_card_waits_on_a_seat_m84(tmp_path):
    """main's M84 point 2: a round that moves nothing and leaves nothing, while a card waits on a seat (OFFERED, for a
    peer's note; AT_BANKING, for the banking seats' files), says "after a wait"; the job `next` then waits 20 minutes and
    dispatches. The three cases: moved, waiting, nothing"""
    repo = tmp_path / "repo"
    repo.mkdir()
    _repo(repo)
    cards, *_ = IN.round_(tmp_path / "q", root=repo, record_root=SR.record(), refs=[("a", "origin/seat/a")], codes=CODES, at=AT, limit=60,
                          allow_static=True)
    some = sorted(cards)[0]
    for status in IN.WAITS_ON_A_SEAT:
        waiting = {k: dict(v, status=status) if k == some else dict(v, status="NOT_BANKED") for k, v in cards.items()}
        was = {k: v["status"] for k, v in waiting.items()}
        assert IN.next_round(was, waiting, []) == IN.NEXT_ROUND + \
            "after a wait (this round moved 0 card(s) and left 0 for the next; 1 wait on a seat)", status
        moved = dict(was, **{some: "PEERED"})                         # moved: needed at once, the waiting counted too
        assert IN.next_round(moved, waiting, []).startswith(IN.NEXT_ROUND + "needed (this round moved 1 card(s)")
        assert IN.next_round(was, waiting, ["Q0001 left for the next round (3 cards rerun in this one)"]).startswith(
            IN.NEXT_ROUND + "needed")
    for status in ("FILED", "REPRODUCED", "PEERED", "NOT_BANKED", "VERIFIED", "RETURNED_AT_INTAKE"):
        none = {k: dict(v, status=status) for k, v in cards.items()}  # nothing: no card waits on a seat
        was = {k: v["status"] for k, v in none.items()}
        assert IN.next_round(was, none, []).startswith(IN.NEXT_ROUND + "not needed"), status
    assert IN.WAITS_ON_A_SEAT == ("OFFERED", "AT_BANKING")
    text = (ROOT / ".github" / "workflows" / "intake.yml").read_text(encoding="utf-8")
    jobs = text.split("\njobs:\n", 1)[1]
    round_job, rest = jobs.split("\n  record:\n", 1)
    nxt = rest.split("\n  next:\n", 1)[1]
    assert "wait: ${{ steps.intake.outputs.wait }}" in round_job
    assert 'grep -q "^%safter a wait" round_report.txt; then echo "wait=true"' % IN.NEXT_ROUND in round_job
    assert "if: ${{ needs.round.outputs.again == 'true' || needs.round.outputs.wait == 'true' }}" in nxt
    assert "timeout-minutes: 25" in nxt
    steps = nxt.split("    steps:\n", 1)[1]
    wait, dispatch = steps.split("      - name: Dispatch the next round\n", 1)
    assert "if: ${{ needs.round.outputs.again != 'true' && needs.round.outputs.wait == 'true' }}" in wait
    assert "run: sleep 1200" in wait and "gh workflow run intake.yml --ref main" in dispatch


def test_the_round_s_notices_are_kept_once_each_on_the_queue_s_branch_m87(tmp_path):
    """main's M87 D: each report line that names a card, or a seat's card file, is kept in queue/NOTICES.jsonl once; a
    quiet round adds nothing; the file is written inside the round's manifest"""
    report = ["the network guard: unshare, as nobody", "Q0001 REPRODUCED (deciding: True)",
              "origin/seat/a relays/claims/CLAIM_x.md: not filed, its seat code '' is not a seat code; to be told to its seat",
              "the next round: needed (...)"]
    one = IN.notices_after("", report, "2026-11-28T20:00:00Z")
    got = [json.loads(l) for l in one.splitlines()]
    assert [(e["card"], e["branch"]) for e in got] == [("Q0001", None), (None, "seat/a")]
    assert got[0] == {"at": "2026-11-28T20:00:00Z", "card": "Q0001", "branch": None, "text": "Q0001 REPRODUCED (deciding: True)"}
    assert IN.notices_after(one, report, "2026-11-28T21:00:00Z") == one          # a quiet round adds nothing
    two = IN.notices_after(one, report + ["Q0001 OFFERED to fam1-v1-unset-03 on chat1/web-seat"], "2026-11-28T21:00:00Z")
    assert two.startswith(one) and len(two.splitlines()) == 3
    q = tmp_path / "q"
    assert IN.write(q, {}, "", {}, notices=two) == [] and (q / IN.NOTICES).read_text() == two
    assert IN.manifest_problems(q) == []



def test_the_round_s_command_writes_its_notices_m87():
    """the command's own path: the notices are made from the round's report and written with the round (a change that
    drops them is caught here)"""
    src = (ROOT / "scripts" / "queue" / "intake.py").read_text(encoding="utf-8")
    body = src[src.index("def main(argv):"):]
    assert "notices = notices_after(old.read_text(encoding=\"utf-8\") if old.is_file() else \"\", report, at)" in body
    # CHANGED 2026-11-30 (main's M101): the command's write also copies each card's text, from the round's own clone (ROOT).
    # The line as it stood: "bad = write(qdir, cards, log_text, attached, before, notices=notices)"
    assert "bad = write(qdir, cards, log_text, attached, before, notices=notices, root=ROOT)" in body


def _premise(status):
    """a planted queue record Q0099 at the given status, its history the runner's moves"""
    path = {"NOT_BANKED": ["FILED", "REPRODUCED", "OFFERED", "NOT_BANKED"], "VERIFIED": ["FILED", "REPRODUCED", "OFFERED",
            "PEERED", "AT_BANKING", "VERIFIED"], "RETURNED": ["FILED", "REPRODUCED", "OFFERED", "PEERED", "AT_BANKING",
            "RETURNED"], "AT_BANKING": ["FILED", "REPRODUCED", "OFFERED", "PEERED", "AT_BANKING"],
            "RETURNED_AT_INTAKE": ["FILED", "RETURNED_AT_INTAKE"]}[status]
    hist = [{"at": "2026-11-25T1%d:00:00Z" % i, "status": s, "by": "runner", "note": "n"} for i, s in enumerate(path)]
    return {"id": "Q0099", "seat_code": "fam3-v1-high-01", "branch": "seat/x", "commit": "b" * 40,
            "card_path": "relays/claims/CLAIM_premise.md", "title": "a premise", "status": status,
            "deciding": status not in ("NOT_BANKED", "RETURNED_AT_INTAKE"),
            "heavy": False, "refiles": [], "history": hist}


def test_a_card_whose_premise_ended_not_verified_is_returned_and_one_still_open_waits_m90(tmp_path):
    """main's M90: a premise card that ends in a final state other than VERIFIED will never be banked, so the card waiting
    on it is returned at intake, saying which premise ended how; a premise not final keeps it waiting; one VERIFIED frees
    it"""
    for status, returned in (("NOT_BANKED", True), ("RETURNED", True), ("RETURNED_AT_INTAKE", True), ("AT_BANKING", False),
                             ("VERIFIED", False)):
        repo, q = tmp_path / status / "repo", tmp_path / status / "q"
        repo.mkdir(parents=True)
        _repo(repo)
        (q / "cards").mkdir(parents=True)
        (q / "cards" / "Q0099.json").write_text(json.dumps(_premise(status)), encoding="utf-8")
        cards, _, _, report, st = IN.round_(q, root=repo, record_root=SR.record(), refs=[("a", "origin/seat/a")], codes=CODES, at=AT, limit=60,
                                            allow_static=True)
        rec = _by_path(cards)["CLAIM_waits.md"]
        cid = rec["id"]
        assert st == 0, report
        if returned:
            assert rec["status"] == "RETURNED_AT_INTAKE", (status, report)
            assert rec["history"][-1]["note"] == ("the premises (D6): its premise Q0099 ended %s; refile without it, or with "
                                                  "its result as a stated import" % status)
            assert "%s RETURNED_AT_INTAKE (D6: its premise Q0099 ended %s)" % (cid, status) in report
        elif status == "AT_BANKING":
            assert rec["status"] == "FILED" and "%s waits on Q0099 (D6)" % cid in report
        else:                                      # freed: it neither waits nor is returned (it may be left for later)
            assert rec["status"] != "RETURNED_AT_INTAKE" and not any("%s waits on" % cid in r for r in report), report
        assert IN.QS.queue_problems({k: json.dumps(v) for k, v in cards.items()}) == []
