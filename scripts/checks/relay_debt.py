#!/usr/bin/env python3
"""relay-debt — every seat-to-seat relay carries a disposition, or it is invisible work.

THE FAILURE THIS EXISTS TO STOP (B999; the design is cc3's, re-implemented here)
-------------------------------------------------------------------------------
Branch protection preserves FILES. Nothing preserved FINDINGS.

`CC3_TO_CC_2026-07-28_rank4_response.md` answered the iota-status question in July.
It never reached main. **L114 was then promoted asking a question that relay had
already answered**, and it cost a full campaign to rediscover.

The mechanism was not neglect: a relay's content lives on main only if somebody banks
it, and NOTHING CHECKED whether that happened. The loss audit found this class once and
it was actioned three ways (B909, B920, B921, branch protection) — and it recurred
anyway, because **every one of those fixes preserved files.**

THE RULE
--------
Every relay carries exactly one disposition in `docs/RELAY_LEDGER.md`:

    BANKED   — the finding is on main; the row NAMES the arc
    DECLINED — considered and rejected; the row says WHY
    OPEN     — a debt, carrying an age

**A relay with no row is the failure state: invisible work.** That fails the gate.
[ADDED 2026-11-28 (main's M86 point 3): a relay that delivers claim cards is ANSWERED BY THE QUEUE, with no row, when the
queue's branch holds a record for every card it names (`queue_places`, `answered_by_queue` below). A relay that delivers
no card (a status, a question to main, a review) still needs its row.]
**A debt is not an exemption** (B982): debts are listed with their age and **escalation
is ENFORCED** (B1172): an OPEN row older than STALE_DAYS **fails the gate** unless its
note carries an explicit `ESCALATED(YYYY-MM-DD` marker — escalation-by-name means
somebody actually wrote the escalation down, with a date and a named next action.
A DATELESS open row is treated as stale (the dateless exemption was how the oldest
artifact in the ledger stayed structurally invisible for 10 weeks).

B1172'S FOUR REPAIRS (the sweep found this gate silently dead)
--------------------------------------------------------------
1. `_today()` read the ledger's own stamp — frozen at 2026-08-09 — so the gate believed
   no time ever passed and the 21-day rule NEVER FIRED. Now: the day of the commit (commit_day.py), with the
   `OA_RELAY_TODAY` env override for deterministic tests.
2. Stale debts were PRINTED but never failed the gate. Now they fail (minus ESCALATED).
3. `RELAY_RE` matched only the cc3 lane; `CC_TO_CODEX_*` / `CC_TO_CLOUD_*` /
   `CC_TO_ALL_SEATS_*` were invisible (the MC1 assignment went unrowed exactly there).
   Now: any `<SEAT>_TO_<SEATS>_<date>_*.md` plus the proposal/handoff shapes.
   (B1307: the sender list was still a closed set -- SM/FC/FAB5/CHAT1 were invisible; now
   any upper-case sender token. The seat BRANCHES are aged by `harvest_debt.py`.)
4. Dateless OPEN rows skipped the age check entirely. Now stale-by-definition.

DISCIPLINE ON WHO MAY MARK WHAT
-------------------------------
A seat may seed its own relays as OPEN. **A seat may not mark its own relay BANKED** —
that is marking your own homework. BANKED is the receiving seat's judgement and its row
must name the arc that carries the finding, so the claim is checkable by grep.
[CHANGED 2026-11-29 (Review 90, reader A): who marked a row is not checked by this gate, since a
row records no marker; the rule stands as practice, and what the gate checks is that a BANKED row
names an arc. The paragraph as it stood read as if the gate held the rule.]
"""
from __future__ import annotations

import datetime
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
LEDGER = ROOT / "docs" / "RELAY_LEDGER.md"
STALE_DAYS = 21
ESCALATED_RE = re.compile(r"ESCALATED\(\s*[0-9]{4}-[0-9]{2}-[0-9]{2}")

# Relays live outside the tree by the standing rule, so the gate reads the LEDGER as the
# register of what exists, and cross-checks any relay file that IS tracked.
# B1004: widened after cc3 found the ONE artifact that went unadopted today was INVISIBLE to
# this gate. B1172: widened again to every seat lane (CC/CC3/CODEX/CLOUD/ALL_SEATS, any
# direction) after the sweep found the codex/cloud lanes structurally invisible.
# B1307: widened a third time -- `SM_TO_CC`, `FC_TO_CC`, `FAB5_TO_CC`, `CHAT1_TO_CC` were invisible (the lanes that opened after
# B1172); the physics seat's relay of R64-R72 had no row for three days and nothing said so. Any `<SEAT>_TO_<SEATS>_<date>` now.
RELAY_RE = re.compile(
    r"([A-Z0-9]+_TO_[A-Z0-9_]+_[0-9]{4}-[0-9]{2}-[0-9]{2}[A-Za-z0-9_.\-]*\.md"
    r"|[A-Za-z0-9_.\-]*_PROPOSAL\.md|PROPOSAL_[A-Za-z0-9_.\-]*\.md"
    r"|[A-Za-z0-9_.\-]*_HANDOFF\.md|HANDOFF_[A-Za-z0-9_.\-]*\.md)")
# B1307: the first cell may carry text after the name -- "(on the seat's branch @ pin)", a zip's contents -- and three
# BANKED rows (SM x2, cloud) plus the chat1 row were silently unparsed, so the chat1 relay archived on main read as INVISIBLE.
ROW_RE = re.compile(
    r"^\|\s*`?(?P<name>[A-Za-z0-9_.\-]+\.md)`?[^|]*\|\s*(?P<disp>BANKED|DECLINED|OPEN)\s*\|"
    r"\s*(?P<date>[0-9]{4}-[0-9]{2}-[0-9]{2}|—|-)\s*\|\s*(?P<note>[^|]*)\|", re.M)


sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import commit_day  # noqa: E402  (the day is the commit's: see that module)


def _today() -> datetime.date:
    # B1172: the old clock read the ledger's own stamp, froze at 2026-08-09, and the gate never fired; it was replaced by the
    # wall clock.  WP-0.7 (2026-11-11): the day is the commit's own -- --today DAY, which the gate passes; then the seam
    # OA_RELAY_TODAY for a test or a look ahead; then the date of HEAD's commit.  It moves with every commit, so it cannot
    # freeze as the stamp did, and it does not move between commits, as the wall clock did (commit_day.py).
    return commit_day.today("OA_RELAY_TODAY")


def _read(p: pathlib.Path) -> str:
    try:
        return p.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def tracked_relays() -> set[str]:
    """relay files TRACKED by git (the name says tracked; the old filesystem walk red-lit a gitignored archive under audit/ -- Review 56)"""
    import subprocess
    out = set()
    try:
        r = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--", "*.md"], capture_output=True, text=True, timeout=60)
        files = r.stdout.split("\n") if r.returncode == 0 else None
    except Exception:
        files = None
    if files is None:                                   # git unavailable: the walk, minus anything git would ignore by the standing rule (audit/)
        files = [str(p.relative_to(ROOT)) for p in ROOT.rglob("*.md") if ".git" not in p.parts and not str(p.relative_to(ROOT)).startswith("audit/")]
    for rel in files:
        if not rel:
            continue
        name = rel.rsplit("/", 1)[-1]
        if RELAY_RE.fullmatch(name):
            out.add(name)
    return out


# ADDED 2026-11-28 (main's M86 point 3, the author's order that no chore waits on main): THE QUEUE'S RECORD IS THE
# RECEIPT. A relay that delivers claim cards (it names one or more `relays/claims/CLAIM_*.md`) is answered when the queue's
# branch holds a record for every card it delivers: the runner found and filed each, and its record says so. Main's hand
# row stays for what the queue does not see (a seat's status, a question to main, a review). harvest_debt.py uses the same
# reading for the relays on the seats' branches, and counts a card registered when the queue holds its record.
QUEUE_REF = "origin/queue"
CARD_PATH_RE = re.compile(r"relays/claims/CLAIM_[A-Za-z0-9_.\-]+\.md")


def queue_places(ref: str = QUEUE_REF, root: pathlib.Path = ROOT) -> set:
    """{(branch, card_path)}: every card the queue's branch holds a record of; empty when there is no queue's branch"""
    import json
    import subprocess
    run = lambda *a: subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True, timeout=120)
    r = run("ls-tree", "--name-only", "%s:queue/cards" % ref)
    out = set()
    for name in (r.stdout.split() if r.returncode == 0 else []):
        s = run("show", "%s:queue/cards/%s" % (ref, name))
        try:
            rec = json.loads(s.stdout) if s.returncode == 0 else None
        except ValueError:
            rec = None
        if isinstance(rec, dict) and rec.get("branch") and rec.get("card_path"):
            out.add((rec["branch"], rec["card_path"]))
    return out


def delivered_cards(text: str, exists=None) -> set:
    """the claim cards a relay delivers: the `relays/claims/CLAIM_*.md` paths it names (those that `exists` accepts, when
    given: the cards on the relay's own branch)"""
    named = set(CARD_PATH_RE.findall(text or ""))
    return {p for p in named if exists is None or exists(p)}


def answered_by_queue(text: str, places: set, branch: str = None, exists=None) -> bool:
    """a card-delivery relay is answered when the queue holds a record for every card it delivers (on `branch`, when
    given; on any branch otherwise); a relay that delivers no card is not answered by the queue"""
    cards = delivered_cards(text, exists)
    held = {p for b, p in places if branch is None or b == branch}
    return bool(cards) and cards <= held


def check() -> tuple[list[str], list[str], dict]:
    if not LEDGER.is_file():
        return ([f"{LEDGER.relative_to(ROOT)} is MISSING — the register is constitutive"], [], {})
    text = _read(LEDGER)
    rows = {m.group("name"): m for m in ROW_RE.finditer(text)}
    fails, stale = [], []
    counts = {"BANKED": 0, "DECLINED": 0, "OPEN": 0}
    today = _today()

    for name, m in rows.items():
        d = m.group("disp")
        counts[d] += 1
        note = m.group("note").strip()
        if d == "BANKED" and not re.search(r"\bB\d{1,4}\b", note):
            fails.append(f"{name}: BANKED but the note names no arc — unverifiable")
        if d == "DECLINED" and len(note) < 12:
            fails.append(f"{name}: DECLINED with no reason given")
        if d == "OPEN":
            escalated = bool(ESCALATED_RE.search(note))
            if m.group("date") in ("—", "-"):
                # B1172: dateless OPEN = stale by definition (repair 4)
                if not escalated:
                    stale.append(f"{name}: OPEN with NO DATE and no ESCALATED marker")
            else:
                # CHANGED 2026-11-29 (Review 91, reader A): a date of the right shape that is no date (2026-13-45) is the
                # row's problem, said; it crashed the checker
                try:
                    age = (today - datetime.date.fromisoformat(m.group("date"))).days
                except ValueError:
                    fails.append(f"{name}: its date {m.group('date')} is not a date")
                    continue
                if age > STALE_DAYS and not escalated:
                    stale.append(f"{name}: OPEN for {age} days (> {STALE_DAYS}), no ESCALATED marker")

    # invisible work: a relay file present in the tree with no ledger row
    # CHANGED 2026-11-28 (main's M86 point 3): a card-delivery relay whose cards the queue holds is answered by the queue's
    # record, with no row. The loop as it stood: every relay with no row failed.
    unrowed = sorted(tracked_relays() - set(rows))
    places = queue_places() if unrowed else set()
    counts["QUEUE"] = 0
    for name in unrowed:
        # CHANGED 2026-11-29 (Review 90, M88): the relay's cards are held on the relay's own branch (a seat branch whose
        # relays/ holds the relay); a record on any other branch answers nothing. The line as it stood:
        #     if places and answered_by_queue(_read_tracked(name), places):
        if places and any(answered_by_queue(_read_tracked(name), places, b) for b in sorted(relay_branches(name))):
            counts["QUEUE"] += 1
            continue
        fails.append(f"{name}: INVISIBLE WORK — relay present with no ledger row")
    return fails, stale, counts


def relay_branches(name: str, root: pathlib.Path = ROOT) -> set:
    """the seat branches (queue/SEAT_CODES.json's, as origin/ refs) whose relays/ folder holds a file of this name: where
    the relay was written, so where the cards it delivers are filed"""
    import json
    import subprocess
    try:
        codes = json.loads((root / "queue" / "SEAT_CODES.json").read_text(encoding="utf-8")).get("codes", {})
    except (OSError, ValueError):
        return set()
    out = set()
    for b in codes:
        if b.startswith("<v>/"):
            continue
        r = subprocess.run(["git", "-C", str(root), "ls-tree", "-r", "--name-only", "origin/%s" % b, "--", "relays/"],
                           capture_output=True, text=True, timeout=60)
        if r.returncode == 0 and any(p.rsplit("/", 1)[-1] == name for p in r.stdout.split()):
            out.add(b)
    return out


def _read_tracked(name: str) -> str:
    """the text of the tracked relay file of that name (the first one git lists)"""
    import subprocess
    r = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--", "*/" + name, name], capture_output=True, text=True, timeout=60)
    for rel in r.stdout.split():
        return _read(ROOT / rel)
    return ""


def main() -> int:
    fails, stale, counts = check()
    if counts:
        print(f"  relay-debt: {counts['BANKED']} banked, {counts['DECLINED']} declined, "
              f"{counts['OPEN']} open" + (f", {counts['QUEUE']} answered by the queue's record" if counts.get("QUEUE") else ""))
    if stale:
        print(f"  relay-debt: {len(stale)} UNESCALATED STALE DEBT(S) — escalate by name or close --")
        for s in stale:
            print(f"    {s}")
    if fails:
        print("  relay-debt: FAILURES --")
        for f in fails:
            print(f"    {f}")
    # B1172 repair 2: stale debts FAIL the gate (they used to be printed and swallowed)
    return 1 if (fails or stale) else 0


if __name__ == "__main__":
    sys.exit(main())
