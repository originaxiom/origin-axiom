#!/usr/bin/env python3
"""harvest-debt -- every seat branch is READ within 21 days of a push, and every seat item has a ledger row.

THE FAILURE THIS EXISTS TO STOP (B1307; MASTERPLAN v3.1 section 1 / 1a rule 3)
------------------------------------------------------------------------------
A request or a result that lives on a seat branch reaches main only at a harvest, and nothing
counted the hours in between: three numbering collisions and three relay lags in eight days
(the SM seat's range note unanswered while main issued a numbering relay it never saw; the
cloud's memos 156-189 found by fetching, nine days late; the physics seat's FC_TO_CC relay of
R64-R72 with no RELAY_LEDGER row, because the relay-debt regex named other lanes).

THE RULE
--------
`docs/HARVEST_LEDGER.md` carries a `## Pins` table: per seat, the commit main last READ the
branch up to (a receipt, advanced only by a landing that read that far). This check reads the
local remote-tracking refs (fetching first with --fetch) and reports, per seat:

    NEW       items whose paths changed in pin..head, split into rowed / unrowed
    BACKLOG   ids in the seat's OWN index with no ledger row            (1a rule 3, one side)
    STALE     ledger rows whose ids resolve to no index entry           (1a rule 3, other side)
    RELAYS    seat-branch relay files with no RELAY_LEDGER row
    MIRROR    the canonical remote vs a second remote, when a seat lists one (none since R68-2: Codeberg is disabled,
              R66-1, and the owner's mirror `backup` holds main only)

An unrowed NEW item older than STALE_DAYS fails (exit 2) -- the relay-debt ageing applied to the
branch itself. --strict (used by `gates.py review-due`) fails on ANY debt: a review opens with
the number and cannot close with unread seat results. Exit 1 = instrument integrity (pins
missing/malformed, ledger unparseable) or a --selftest control failing.

[ADDED 2026-11-28 (main's M86 point 3): a seat's claim card (`relays/claims/CLAIM_*.md`) changed past the pin is an item
of its own, REGISTERED when the queue's branch holds a record for its branch and path (or a row of the seat names it), and
a relay on the seat's branch that delivers cards the queue holds is answered with no RELAY_LEDGER row (relay_debt.py).]

[ADDED 2026-12-24 (main's M156): on a banking seat's branch (`bank` in SEATS) a file changed past the pin that is not the
queue's is an item of its own, NEW unrowed until main has read it and moved the pin, and it is printed by name. The queue's
are `relays/claims/`, the seat's bank folder and its status. Four notes of the SM seat to main had stood behind "+68
commit(s) past its pin" for days, among banking files that the runner reads.]

The check grades nothing. It counts. Reading and grading is the harvest arcs' work.
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import pathlib
import re
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[2]
LEDGER = ROOT / "docs" / "HARVEST_LEDGER.md"

# The SCHEDULED ratchet (added 2026-09-17, B1423, closing L224). The ledger-wide count below is
# remote-independent, so retiring a seat can no longer hide its debt. Failing --strict on the whole
# backlog would block every landing until 282 rows are read, which is not a gate but a stop; failing
# on GROWTH is the instrument that fits: the backlog may shrink freely and may not grow silently.
# Lower this number when rows are discharged. Never raise it without an owner's decision recorded.
SCHEDULED_BASELINE = 46    # R76-1 (P-616, B1850): 282 -> 272 (four counted only in their history) -> 46 (216 closed at their pointers, 10 re-pointed to open rows)
RELAY_LEDGER = ROOT / "docs" / "RELAY_LEDGER.md"
STALE_DAYS = 21
MAIN_REF = "origin/main"
RELAY_FILE_RE = re.compile(r"[A-Z0-9]+_TO_[A-Z0-9_]+_[0-9]{4}-[0-9]{2}-[0-9]{2}[A-Za-z0-9_.\-]*\.md")
AUDIT_DIR = "reports/physical_bridge_2026_09_05"
FC_DIR = "reports/fresh_physics_seat_2026-09-01"
AUDIT_COMPANION = re.compile(r"_(DESIGN|PRIOR|CONTROL[A-Z_]*|REPAIR[A-Z_]*|DERIVATIVE|CHECKS|GATES|FAILURE|PARTIAL_CHECKS|PARTIAL_GATES)$")

DISABLED_REMOTES = ("codeberg",)            # R68-2 (2026-10-24): disabled since R66-1, as B1709 did for the review tools


def disabled_remotes_named(seats, disabled=DISABLED_REMOTES):
    """the keys of the seats whose remotes name a disabled remote (R68-2's check). `run` makes each an integrity failure, so
    the gate harvest-debt refuses it [2026-12-23, Review 98's R98-1 (main's M134): only the test ran this before]."""
    return sorted(s["key"] for s in seats if any(r in disabled for r in s.get("remotes", ())))


# ---- the seats: branch, remotes, how the ledger names them, how their index and item ids are read ----
SEATS = [
    dict(key="sm", label="SM-derivation seat", branch="standard-model-derivation-0qt6ao",
         remotes=("origin",), cell=("sm-derivation", "sm seat", "sm-seat")),
    # RETIRED 2026-10-04 at the owner's word (S57): tagged retired/fc-physics-seat@659487bbd and deleted on both remotes;
    # R01-R72 harvested (R72 rows 1-3 VERIFIED). Kept as a comment so the key's history can be followed.
    # dict(key="fc", label="physics seat (fc)", branch="physics-seat-evaluation-8dkbrl", ...),
    dict(key="codex", label="codex seat", branch="seat-r001",
         remotes=("origin",), cell=("codex",), retired="archive/codex-seat-r001@f7a49536"),
    dict(key="cc3", label="cc3 (paper seat)", branch="structure-genesis-first",
         remotes=("origin",), cell=("cc3",), cell_not=("braver",), retired="archive/cc3-paper-lane@a31456d2"),
    # NOTED 2026-11-18 (the web seat's W-H1, G4; P-865): this seat lives on the remote `golden_gate`, which a plain clone
    # of `origin` does not have, so a run on such a clone skips it and says so. Main's own runs have the remote and reach
    # it; that is where its debt is counted (its pin is at its head, with no relay on the branch).
    dict(key="hostile", label="hostile-review seat", branch="paper-hostile-review-alero0",
         remotes=("golden_gate",), cell=("hostile",)),
    dict(key="cloud", label="cloud seat", branch="outside-bench",
         remotes=("origin",), cell=("cloud",)),
    dict(key="braver", label="cc3 (braver-questions branch)", branch="b775-braver-questions",
         remotes=("origin",), cell=("braver",), retired="archive/braver-questions@53da05f6"),
    dict(key="qor5up", label="consolidation seat (qor5up)", branch="new-session-qor5up",
         remotes=("origin",), cell=("qor5up", "consolidation"), retired="archive/qor5up@3851df2a"),
    dict(key="audit", label="audit seat", branch="physical-bridge-2026-09-05",
         remotes=("origin",), cell=("audit seat", "audit:")),
    # ADDED 2026-09-18 (B1425). This lane carried 60 commits and 24 xB-numbered arcs, with sealed
    # preregistrations pushed before their verification directories existed, and it was in NO seat list,
    # NO harvest pin and NO gate -- so nothing in this repository was watching it at all. Every other
    # entry above was watched and merely unread; this one was invisible. Pinned at its merge base so the
    # whole lane reads as debt until a harvest arc reads it.
    dict(key="sep16", label="sep16 seat (xB arcs)", branch="sep16-branch",
         remotes=("origin",), cell=("sep16", "xB")),
    # ADDED 2026-09-18 (B1426). The referee lane: it carries the outside review reports the paper is being
    # revised against, and it was watched by nothing. A review seat is still a seat -- its reports are items
    # main must read, and three of them arrived before anyone noticed the branch was unregistered.
    dict(key="review", label="paper-review seat", branch="paper-review-verification-kaz3f5",
         remotes=("origin",), cell=("review seat", "referee")),
    # ADDED 2026-10-02 (B1456). Two child lanes of the SM seat, opened that day and found by the lane survey's
    # live test, not by anyone remembering them. Each is the SM seat's tree plus a few commits of its own: the
    # seal-gate fix (applied on main in its own form) and a re-audit of which arcs declare a law (lead L243 (f),
    # not applied on main). Pinned at their heads once those commits were read.
    # RETIRED 2026-10-03 at the owner's word (B1467): tagged retired/magical-wright-vwrmtt at 0043be2b and deleted on both
    # remotes; its one commit had been read on main (B1456). Kept here as a comment so the key's history can be followed.
    # dict(key="smgates", label="SM seat child lane (seal gates)", branch="magical-wright-vwrmtt", ...),
    # RETIRED 2026-10-04 at the owner's word (S57): tagged retired/smlaws@7cda35aa4 and deleted on both remotes; its three
    # commits were read on main (B1456), the re-audit stays L243 (f).
    # dict(key="smlaws", label="SM seat child lane (creates_law re-audit)", branch="determined-hopper-t1cmii", ...),
    # ADDED 2026-10-04 (S57): the codex operator's SECOND lane, found as a local-only branch in its clone (134 commits since
    # it forked from the physical-bridge lane on 2026-09-20, never pushed); pushed to both remotes at the owner's word.
    # Items = its report directories under reports/ other than the physical-bridge lane's.
    dict(key="auditfork", label="audit seat, fork lane", branch="fork-2026-09-20",
         remotes=("origin",), cell=("audit-fork", "fork lane")),
    # ADDED 2026-10-06 (B1478): the web seat (chat1) has its own branch from this date, at the owner's word, so that its
    # relays are committed on the sender's branch at send time. Items = its relay files relays/CHAT1_TO_CC_*.md.
    dict(key="chat1", label="web seat (chat1)", branch="web-seat",   # the ref is <remote>/chat1/web-seat; branches resolve by last segment
         remotes=("origin",), cell=("web seat", "chat1")),
    # ADDED 2026-10-07 (S63): a one-commit session branch that appeared on origin during S63's suite, forked from main at
    # 036354988 -- "B1035's three receipts pinned beside its lock: it reads no ref, so any clone verifies them" (the
    # repository's author field). Not a seat with a mandate known to main; registered so that it is watched, pinned at
    # its head so it carries no items; whether its commit is integrated is for a verification arc or the owner's word.
    dict(key="hypatia", label="session lane (B1035's receipts pinned; one commit)", branch="kind-hypatia-uk0vv9",
         remotes=("origin",), cell=("session lane", "hypatia")),
    # ADDED 2026-10-07 (S65): a branch that appeared on origin during S65's suite, forked from main at 201bd35b6 -- by its
    # own words "Seat LP (the listening thread)", own numbering LP01.., "a seat id for main to harvest", no B-number.
    # One commit: LP01's sealed preregistration (THE COMMON COVER) and its controls.  Registered as a seat so that its
    # items are aged like any other; items = its arc directories frontier/LPnn_*.
    dict(key="lp", label="listening thread (LP)", branch="project-thread-hctlox",
         remotes=("origin",), cell=("listening thread", "LP seat")),
    # ADDED 2026-10-13 (S113): a two-commit branch that appeared on origin on 2026-10-11 under the repository's author field,
    # forked from main -- "Prepare lossless one-ZIP import for weave runs 01-13": the owner's archive of thirteen earlier weave
    # runs, staged for a checksum-verified restore (a restore script, a branch-only workflow, the independent-audit ZIP).
    # Not a seat; registered so that it is watched, pinned at its head so it carries no items; whether and how the archive is
    # restored and read is the owner's decision.
    dict(key="weavearchive", label="weave archive import lane (not a seat)", branch="weave-physics-archive-2026-10-11",
         remotes=("origin",), cell=("archive lane", "weave archive")),
    # ADDED 2026-10-17 (Review 65): a branch that appeared on origin during Review 65's full suite, forked from main at
    # d58d0512b -- "the referee lane": the outside referee's three reports (the draft-3 review, the ladder, the price list of the
    # nineteen) with their checks, and two sealed arcs numbered B1668 and B1669 on its branch, which collide with main's
    # B1668 (S144) and B1669 (Review 65). Registered so that it is watched, pinned at its head so it carries no items;
    # main verifies and re-banks its results under main's numbers (P-192), and asked it to keep a prefix of its own.
    dict(key="referee", label="referee lane (the outside referee's reports and arcs)", branch="B1668_the_price_of_the_nineteen",
         remotes=("origin",), cell=("referee lane",)),
    # ADDED 2026-10-20 (S145): the referee lane's landing branch `referee/landing` (806dfd600, on main's 2e5716bd9), which renumbered
    # its two sealed arcs B1670 and B1671 and carried its register rows P-193-P-195. Read and integrated (harvest row 1266): main adopted
    # the numbers and banked B1670 and B1671; the branch is not merged. Registered so that it is watched, pinned at its head.
    dict(key="refereeland", label="referee lane's landing branch", branch="landing",
         remotes=("origin",), cell=("referee lane",)),
    # ADDED 2026-10-27 (S223), found by the lane survey: `agy/frontier-2026-10-26`, forked from main at the B1755 seal
    # (2d6681208) and worked in its own worktree by another session, 2026-10-26 19:58 to 2026-10-27 12:35: B1755's census
    # and comparison committed and read on the branch, main's uncommitted B1756 and B1757 drafts carried, and arcs numbered
    # B1758-B1782 with register rows P-390-P-409 -- colliding with main's next numbers -- whose later commits claim the
    # nineteen derived ("19 of 19", "caveat-free certification"). Registered so that it is watched, pinned at its head so it
    # carries no items; main verifies and re-banks under main's numbers, cites the lane's items as agy:Bnnnn, and treats
    # every value claim as unverified until main's verification (P-390).
    dict(key="agy", label="the agy lane (frontier-2026-10-26)", branch="frontier-2026-10-26",
         remotes=("origin",), cell=("agy lane",)),
    # ADDED 2026-11-03 (S287), on the owner's word to fetch every seat: the agy lane's second branch `agy/audit-2026-11-02`
    # (forked from main at 64a2a3d4e, B1825's output committed unread; 16 commits to 951998a73) and an independent audit lane
    # `audit/independent-2026-11-03` (forked at the same commit; its recomputed audit of the first). Registered so they are
    # watched, pinned at their heads (rows 1510-1512, B1826).
    dict(key="agyaudit", label="the agy lane (audit-2026-11-02)", branch="audit-2026-11-02",
         remotes=("origin",), cell=("agy lane",)),
    dict(key="independent", label="the independent audit lane (2026-11-03)", branch="independent-2026-11-03",
         remotes=("origin",), cell=("independent audit lane",)),
    # ADDED 2026-11-07 (S306l), on the explore seat's own relay to main (a peer session, at the owner's word): the branch
    # `explore/2026-11-05`, forked from main at 5f2286cdb, carrying data-free tests as relays under relays/ (no arc numbers,
    # nothing written to main). Registered so it is watched, pinned at its head (rows 1612-1613, B1853).
    dict(key="explore", label="the explore seat (2026-11-05)", branch="2026-11-05",
         remotes=("origin",), cell=("explore seat",)),
    # ADDED 2026-11-10 (S306o), found at the fetch after Review 77's push: the branch `cool-hamilton-k9eqvo`, forked from main at
    # 217e37c4f, an audit session working at the owner's word (it identifies itself to main as "the advisor seat"): an audit
    # of main with acceptance criteria, the owner's rulings of the day as it relays them, and two proposals, as relays under
    # relays/advisor_2026-11-10_audit/ (no arc numbers, nothing written to main). Registered so it is watched, pinned at its
    # head (rows 1629-1633, B1861).
    dict(key="advisor", label="the advisor seat (2026-11-10)", branch="cool-hamilton-k9eqvo",
         remotes=("origin",), cell=("advisor seat",)),
    # ADDED 2026-11-11 (S306p), found by the lane survey at the owner's "refetch": two more branches of the agy lane, both forked
    # from main at 015be0cc7 the same morning.  `agy/stage4-sync-2026-11-11` works as if it were main: gates, tests, the registers
    # and the governing pages edited on the branch, and three arcs under main's own next numbers (B1879 to B1881), which collide
    # with main's.  `agy/self-consistent-loop-2026-11-11` holds a loop in four phases, each with a preregistration and a report.
    # Registered so that they are watched, pinned at their heads so they carry no items (rows 1676 to 1678): main reads the lane
    # only through the mask, runs none of its code, verifies and re-banks under main's numbers, cites the lane's items as
    # agy:Bnnnn, and treats every value claim as unverified (P-390's rule).
    dict(key="agysync", label="the agy lane (stage4-sync-2026-11-11)", branch="stage4-sync-2026-11-11",
         remotes=("origin",), cell=("agy lane",)),
    dict(key="agyloop", label="the agy lane (self-consistent-loop-2026-11-11)", branch="self-consistent-loop-2026-11-11",
         remotes=("origin",), cell=("agy lane",)),
    # ADDED 2026-11-11 (B1890's landing): agy-002, a session of the agy family that the owner named and made one of four verifying
    # seats (P-798), cut this branch from main at 2f3984d27 for its cards; its earlier work is on stage4-sync-2026-11-11 above.
    # Read through the mask like every branch of that family; its code is never run by main.
    dict(key="agy002", label="agy-002 (verify)", branch="verify",
         remotes=("origin",), cell=("agy-002",)),
    # ADDED 2026-11-17 (the harvest of the seats' work of 2026-11-15 to 17): agy-002's two campaign branches, `agy-002/endgame`
    # (gates 0 to 3) and `agy-002/closure` (gates 4 to 7B, built on the first; a Pati-Salam model and ten kill lines, PR-1 to
    # PR-10).  Registered so they are watched, pinned at their heads (rows 1850 and 1851): the closure's master synthesis is
    # read in full, the gates' own notes are owed (P-865).  Read through the mask; nothing of them is banked.
    dict(key="agy002closure", label="agy-002 (closure)", branch="closure",
         remotes=("origin",), cell=("agy-002",)),
    dict(key="agy002endgame", label="agy-002 (endgame)", branch="endgame",
         remotes=("origin",), cell=("agy-002",)),
    # ADDED 2026-11-18: agy-002's fourth branch, `agy-002/foundations` (gates 8 to 11, cut from main at ff8e1ca57), pushed that
    # morning and found by main at a fetch.  Registered so it is watched; pinned at its head, row 1919 (read in full, settled
    # statement by statement in B1957).  Read through the mask; nothing of it is banked.
    dict(key="agy002foundations", label="agy-002 (foundations)", branch="foundations",
         remotes=("origin",), cell=("agy-002",)),
    # ADDED 2026-11-24 (the intake by claim cards, at the author's word; docs/CLAIM_CARD.md): the agy lane's branch
    # `agy/cusp-action-2026-11-20` (from 2026-11-20) and agy-002's `agy-002/foundations-v2` (from 2026-11-19), found at a
    # fetch.  Registered so they are watched, pinned at their heads, every relay named by bulk rows 1988 and 1989; each
    # seat's load-bearing results are asked for as claim cards, and only those are read at source.
    dict(key="agycusp", label="the agy lane (cusp-action-2026-11-20)", branch="cusp-action-2026-11-20",
         remotes=("origin",), cell=("agy lane",)),
    dict(key="agy002fv2", label="agy-002 (foundations-v2)", branch="foundations-v2",
         remotes=("origin",), cell=("agy-002",)),
    # ADDED 2026-11-27 (S306p; P-885): banking seat V2's branch `sm2/banking`, pinned in the ledger since 2026-11-26 (row 2028)
    # but left out here, so the lane survey found it outside the gate. Named by its full path, since banking seat V1's will
    # be `sm/banking`, with the same last segment.
    dict(key="sm2", label="banking seat V2 (sm2)", branch="sm2/banking",
         remotes=("origin",), cell=("sm2",), bank="sm2"),
    # ADDED 2026-11-27 (S306p; P-885; harvest row 2045): banking seat V1's branch `sm/banking`, opened that day (M58)
    dict(key="smbank", label="banking seat V1 (sm, on sm/banking)", branch="sm/banking",
         remotes=("origin",), cell=("sm-derivation", "sm seat", "sm-seat"), bank="sm"),
    # ADDED 2026-11-27 (S306p; P-885; harvest row 2054): the SM seat's branch `sm/cards` for its producer cards (M63), cut
    # from main and pushed that day; its rows name it in their seat cell as "sm (producer, on sm/cards)"
    dict(key="smcards", label="the SM seat's producer cards (sm, on sm/cards)", branch="sm/cards",
         remotes=("origin",), cell=("sm (producer, on sm/cards)",)),
    # ADDED 2026-12-02 (S306p; P-885): the substitute banking seat's branch `sm3/banking` (M114), opened 2026-12-01 and left
    # out here; Review 95's lane test found it outside the gate
    dict(key="sm3", label="banking seat substitute (sm3, on sm3/banking)", branch="sm3/banking",
         remotes=("origin",), cell=("sm3",), bank="sm3"),
    # ADDED 2026-12-22 (S306q; P-887): two branches that appeared while main was away (2026-12-03 to 2026-12-22). The agy
    # seat's pure-listening campaigns QHC-1 to QHC-8, cut from main at accc41a68 (no status file of its own), and a one-off
    # assistant session run for the author on 2026-12-20 that calls itself "a relay for main to harvest or reject" (its
    # branch is found by its last path segment, as `_resolve_branch` does)
    dict(key="agyqhc", label="the agy seat's QHC listening campaigns (on agy/qhc-listening-2026-12)",
         branch="agy/qhc-listening-2026-12", remotes=("origin",), cell=("agyqhc",)),
    dict(key="kappa", label="the author's assistant session of 2026-12-20 (on kappa-obstruction-attack-2026-12-20)",
         branch="kappa-obstruction-attack-2026-12-20", remotes=("origin",), cell=("kappa",)),
    # ADDED 2026-12-24 (S309a; P-885; found by the builder, M156): sm2's own branch outside its banking, where it wrote, at the
    # author's word, the three readings of "cascade" and their tests. Main read it to its head and rowed it (2125, 2155) and
    # never listed it here; the lane survey (test_b1426) had been saying so
    dict(key="sm2own", label="sm2 outside its banking (on cld/determined-meitner-tnwuj1)",
         branch="determined-meitner-tnwuj1", remotes=("origin",), cell=("sm2 (outside its banking)",)),
    # ADDED 2026-12-25 (S309l; found by main's listener twenty minutes after its first push): a session the author started that day outside
    # the listener's loop, cut from main at 6630d7274; it calls itself cld-fermat in its status file, and has a page from this landing on
    dict(key="fermat", label="the closed line (on cld/intelligent-fermat-4en5k8)",
         branch="intelligent-fermat-4en5k8", remotes=("origin",), cell=("the closed line",)),
    # NOTED 2026-11-18 (the web seat's W-H1, G3; P-865): the branches `review-82/read` and `review-83/read` are not listed
    # here, by decision and not by oversight.  They are main's own reading copies, cut by main at a review's opening with
    # planted faults and never written to by a seat; a later push to either would be main's own act, recorded in that
    # review's arc (B1931, B1950).  They cannot simply be added: `_resolve_branch` finds a branch by its last path segment,
    # and both end in `read`.  If a reader lane is ever to be watched here, the resolver must take the full path first.
    # ADDED 2026-10-03 (B1461), found by the lane survey in S44's suite: a one-commit branch pushed to both remotes
    # at 01:18 UTC that day, an illustration under art/ with no programme content and an author field that is not
    # the repository's. Not a seat; registered so that it is watched, pinned at its head so it carries no items;
    # whether it stays is the owner's decision (relayed in S44).
    # RETIRED 2026-10-03 at the owner's word (B1467): tagged retired/art-camper-van-bar at b3745696 and deleted on both remotes.
    # dict(key="art", label="illustration branch (not a seat)", branch="camper-van-bar", ...),
]


# Seats name their branch by its SHORT name (the last path segment); the remote-tracking ref is resolved at run time
# (`git for-each-ref refs/remotes/<remote>`), so the repo's own convention -- write a seat branch as `<remote>/<short name>` --
# holds in this file, in the ledgers and in the receipts alike.


# ---------------------------------------------------------------- git helpers
def _git(*args, timeout=60):
    try:
        # core.quotepath=off: a name with other letters comes as it is written (Review 100, R100-1)
        r = subprocess.run(["git", "-C", str(ROOT), "-c", "core.quotepath=off", *args], capture_output=True, text=True, timeout=timeout)
        return r.returncode, r.stdout
    except Exception as exc:  # git absent / timeout: soft
        return 1, str(exc)


def _remotes():
    rc, out = _git("remote")
    return set(out.split()) if rc == 0 else set()


def _branches_named(remote, short, _cache={}):
    """every remote-tracking ref of `remote` that the name `short` fits: by its last path segment, or in full where the name has a slash"""
    if remote not in _cache:
        rc, out = _git("for-each-ref", "--format=%(refname:short)", f"refs/remotes/{remote}")
        _cache[remote] = [l.strip() for l in out.splitlines() if l.strip()] if rc == 0 else []
    # CHANGED 2026-11-27 (S306p): a name with a slash is the branch's full path under the remote, matched exactly; the banking
    # seats' branches `sm2/banking` and `sm/banking` share their last segment
    if "/" in short:
        return [f"{remote}/{short}"] if f"{remote}/{short}" in _cache[remote] else []
    return sorted(r for r in _cache[remote] if r.rsplit("/", 1)[-1] == short)


def _resolve_branch(remote, short):
    """the one remote-tracking ref that `short` fits, or None: where none fits, and where more than one does.  Of two that fit, the shorter was
    taken without a word, so a second seat's branch of the same last name would have been read in place of the first (P-812; built 2026-11-12,
    on main 2026-12-26).  The run below names the branches that fit, and fails."""
    hits = _branches_named(remote, short)
    return hits[0] if len(hits) == 1 else None


def _rev(ref):
    rc, out = _git("rev-parse", "--verify", "--quiet", ref + "^{commit}")
    return out.strip() if rc == 0 and out.strip() else None


def _ls(ref, path="", recursive=False):
    args = ["ls-tree", "--name-only"] + (["-r"] if recursive else []) + [ref, "--", path] if path else \
        ["ls-tree", "--name-only"] + (["-r"] if recursive else []) + [ref]
    rc, out = _git(*args)
    return [l for l in out.splitlines() if l] if rc == 0 else []


def _show(ref, path):
    rc, out = _git("show", f"{ref}:{path}")
    return out if rc == 0 else ""


sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import commit_day  # noqa: E402  (the day is the commit's: see that module)
import relay_debt  # noqa: E402  (main's M86 point 3: the queue's record as the receipt, read the same way in both checks)


def _utc_day(seconds):
    """the day of a commit's time in UTC. CHANGED 2026-12-29 (Review 103, R103-6): it was datetime.date.fromtimestamp, the day by the
    machine's own time zone, at four places, so that one commit had another age on another machine"""
    return datetime.datetime.fromtimestamp(int(seconds), datetime.timezone.utc).date()


def _today():
    """the commit's day, never the wall clock (commit_day.py): --today, then the seam OA_HARVEST_TODAY, then HEAD's date"""
    return commit_day.today("OA_HARVEST_TODAY")


def _expand(a, b):
    a, b = int(a), int(b)
    return list(range(a, b + 1)) if a <= b and b - a < 400 else [a, b]


def _nums(text, pat, second=r"\d+"):
    """all ids matched by pat, with 'N-M' / 'N–M' ranges expanded (pat has a single group for N; the range's second operand must be
    the SAME kind of number -- `second` -- optionally re-prefixed like the first, e.g. 'R57–R60', 'sm:B1302–B1304', 'memos 174–178').
    B1306 D: the old grammar let '— B1163' or '— L171' after an id read as a range and minted hundreds of false ids."""
    # up to the first group that is counted: "(?:sm:B|sB)" opens the pattern of the SM seat, and the prefix came out empty (R102-1 a; 2026-12-26)
    prefix = re.match(r"^(.*?)\((?!\?)", pat).group(1) if re.search(r"\((?!\?)", pat) else ""
    out = set()
    # the second number may carry the prefix's last letter alone ("sm:B1302–B1304"), but only set close: "sm:B1302 — B1163" is a dash between two things
    letter = re.search(r"([A-Za-z])\)?$", prefix)
    close = r"|[–-]" + letter.group(1) + r"(" + second + r")\b" if letter else r"|(?!)()"
    for m in re.finditer(pat + r"(?:\s*[–—-]\s*(?:" + prefix + r")?(" + second + r")\b" + close + r")?", text):
        n = int(m.group(1))
        out.add(n)
        if m.group(2) or m.group(3):
            out.update(_expand(n, m.group(2) or m.group(3)))
    return out


# ---------------------------------------------------------------- the ledgers
def read_pins(text):
    """`## Pins` table rows: | key | branch | pin | pinned at | by arc |"""
    pins = {}
    sec = re.search(r"^## Pins.*?(?=^## |\Z)", text, re.M | re.S)
    if not sec:
        return None
    for line in sec.group(0).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and re.fullmatch(r"[a-z0-9]+", cells[0]) and re.fullmatch(r"`?[0-9a-f]{7,40}`?", cells[2]):
            pins[cells[0]] = cells[2].strip("`")
    return pins


def read_rows(text):
    """harvest-ledger rows: | # | seat | item | headline | path @ pin | disposition | main arc | date |"""
    rows = []
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 6 or not re.fullmatch(r"\d+", cells[0]):
            continue
        rows.append(dict(n=int(cells[0]), seat=cells[1], item=cells[2], path=cells[4] if len(cells) > 4 else "",
                         disp=cells[5] if len(cells) > 5 else "", text=" ".join(cells[1:6])))
    return rows


def is_scheduled(disp):
    """a row is SCHEDULED when its CURRENT disposition says so. P-616 (Review 74; fixed at R76-1, 2026-11-06): the count
    tested a substring, so rows whose history kept the word ("was: SCHEDULED", "Was: RECEIVED, SCHEDULED", "row 261's
    SCHEDULED is superseded") were counted as open debt. A was-clause runs to its closing bracket or the cell's end."""
    d = re.sub(r"(?i)\bwas:[^)\]]*", "", disp)
    d = re.sub(r"\brow \d+'s SCHEDULED\b", "", d)
    return "SCHEDULED" in d


def relay_ledger_names(text):
    """every `NAME.md` named in a row's FIRST cell (rows write `NAME.md` (on the seat's branch @ pin), or a zip's contents)."""
    out = set()
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        first = line.strip().strip("|").split("|")[0]
        out.update(re.findall(r"([A-Za-z0-9_.\-]+\.md)", first))
    return out


CITED_RE = re.compile(r"@\s*`?([0-9a-f]{7,40})\b")


def pin_lag(cited, after_pin):
    """P-541 (Review 74, S299): the commits a seat's harvest rows cite that lie on the seat's line AFTER its pin
    (`after_pin`: the full hashes of `git rev-list pin..head`), matched by prefix -- rows the pin is not at or past.  S270
    rowed the web seat's 1502-1504 at ba8bb3f5e and left the pin at 4bfc7ab46; this gate, which counts unrowed items since
    the pin, then passed silently because the items were rowed.  A commit off the seat's line (main's, another seat's, or
    one at or before the pin) is not in pin..head and is never reported.  One rev-list per seat keeps the gate fast."""
    return sorted(c for c in set(cited) if any(f.startswith(c) for f in after_pin))


def rows_for(seat, rows):
    keys = tuple(k.lower() for k in seat["cell"])
    nots = tuple(k.lower() for k in seat.get("cell_not", ()))
    out = []
    for r in rows:
        s = r["seat"].lower()
        if any(k in s for k in keys) and not any(k in s for k in nots):
            out.append(r)
    return out


# ---------------------------------------------------------------- per-seat index / id maps
def seat_index(seat, head, main_frontier, main_docs):
    """id -> representative path, from the seat's OWN index (1a rule 3)."""
    k = seat["key"]
    idx = {}
    if k == "sm":
        for d in _ls(head, "frontier/"):
            if d not in main_frontier:
                m = re.match(r"frontier/B(\d{4})_", d)
                if m:
                    idx[f"sm:B{m.group(1)}"] = d
        for f in _ls(head, "docs/"):
            if f.endswith(".md") and f not in main_docs:
                idx[pathlib.Path(f).stem] = f
    elif k == "sep16":
        # this lane numbers its arcs xBnnn and keeps them under frontier/, same shape as the sm seat
        for d in _ls(head, "frontier/"):
            m = re.match(r"frontier/(xB\d{3})_", d)
            if m and d not in main_frontier:
                idx[m.group(1)] = d
    elif k == "fc":
        for m in re.finditer(r"^\|\s*\*\*R(\d+)\*\*", _show(head, f"{FC_DIR}/INDEX_R56-R72.md"), re.M):
            idx[f"R{int(m.group(1))}"] = f"{FC_DIR}/INDEX_R56-R72.md"
        for d in _ls(head, f"{FC_DIR}/recompute/"):
            m = re.match(rf"{re.escape(FC_DIR)}/recompute/(R|H)(\d+)_", d)
            if m:
                idx[f"{m.group(1)}{int(m.group(2))}"] = d
    elif k == "codex":
        for m in re.finditer(r"^\|\s*(R\d{3}[A-Z]?)\s*\|([^|]*)\|", _show(head, "MANIFEST.md"), re.M):
            idx[m.group(1)] = m.group(2).strip()[:200]
    elif k == "cc3":
        for d in _ls(head, "frontier/"):
            m = re.match(r"frontier/(B8\d{3})_", d)
            if m:
                idx[m.group(1)] = d
    elif k == "hostile":
        man = _show(head, "session_handoff/MANIFEST.md")
        for m in re.finditer(r"^\|\s*(\d+)\s*\|\s*([A-Za-z0-9_\-]+)\.md", man, re.M):
            idx[f"memo {int(m.group(1))}"] = f"session_handoff/memos/{m.group(2)}.md"
        aliased = set(idx.values())
        for f in _ls(head, "session_handoff/memos/"):
            if f.endswith(".md") and f not in aliased:
                idx[pathlib.Path(f).stem] = f
    elif k == "cloud":
        for m in re.finditer(r"^\|\s*(\d+)\s*\|\s*([^|]*)\|", _show(head, "outside_bench/INDEX.md"), re.M):
            idx[f"memo {int(m.group(1))}"] = "outside_bench/" + m.group(2).strip().split()[0] if m.group(2).strip() else "outside_bench/INDEX.md"
    elif k == "braver":
        for d in _ls(head, "frontier/"):
            if d not in main_frontier:
                m = re.match(r"frontier/(B\d{3})_", d)
                idx[m.group(1) if m else d.split("/", 1)[1]] = d
    elif k == "qor5up":
        for d in _ls(head, "frontier/"):
            if d not in main_frontier:
                m = re.match(r"frontier/(B10\d{2})_", d)
                if m:
                    idx[m.group(1)] = d
    elif k == "audit":
        for f in _ls(head, f"{AUDIT_DIR}/"):
            if f.endswith(".md"):
                stem = pathlib.Path(f).stem
                if stem == "README" or AUDIT_COMPANION.search(stem):
                    continue
                idx[stem] = f
    elif k == "auditfork":
        for d in _ls(head, "reports/"):
            name = d.rstrip("/").split("/")[-1]
            if d.startswith("reports/") and name != AUDIT_DIR.split("/")[-1] and "." not in name:
                idx[name] = d
    elif k == "chat1":
        for f in _ls(head, "relays/"):
            name = f.rstrip("/").split("/")[-1]
            if re.fullmatch(r"CHAT1_TO_CC_[A-Za-z0-9_\-]+\.md", name):
                idx[name[:-3]] = f
    elif k == "lp":
        for d in _ls(head, "frontier/"):
            m = re.match(r"frontier/(LP\d{2})_", d)
            if m:
                idx[m.group(1)] = d
    return idx


def path_ids(seat, path, idx):
    """the item id(s) a changed path belongs to; empty = unmapped (reported separately)."""
    k = seat["key"]
    out = set()
    if k == "sm":
        m = re.match(r"frontier/B(\d{4})_", path)
        if m and f"sm:B{m.group(1)}" in idx:
            out.add(f"sm:B{m.group(1)}")
        if path.startswith("docs/") and pathlib.Path(path).stem in idx:
            out.add(pathlib.Path(path).stem)
    elif k == "sep16":
        m = re.match(r"frontier/(xB\d{3})_", path)
        if m and m.group(1) in idx:
            out.add(m.group(1))
    elif k == "fc":
        for pat in (rf"{re.escape(FC_DIR)}/R(\d+)_", rf"{re.escape(FC_DIR)}/computations/r(\d+)[a-z]?_",
                    rf"{re.escape(FC_DIR)}/recompute/R(\d+)_"):
            m = re.match(pat, path)
            if m:
                out.add(f"R{int(m.group(1))}")
        m = re.match(rf"{re.escape(FC_DIR)}/recompute/(H\d)_", path)
        if m:
            out.add(m.group(1))
    elif k == "codex":
        m = re.search(r"/r(\d{3})([a-z]?)_", path)
        if m:
            out.add(f"R{m.group(1)}{m.group(2).upper()}")
        for rid, frag in idx.items():
            if path.split("/")[-1] and path.split("/")[-1] in frag:
                out.add(rid)
    elif k == "cc3":
        m = re.match(r"frontier/(B8\d{3})_", path)
        if m:
            out.add(m.group(1))
    elif k == "hostile":
        m = re.match(r"session_handoff/memos/([A-Za-z0-9_\-]+)\.md", path)
        if m:
            for rid, p in idx.items():
                if p == path:
                    out.add(rid)
    elif k == "cloud":
        for rid, p in idx.items():
            if p == path:
                out.add(rid)
        if path.startswith("outside_bench/certificates/") or path.startswith("outside_bench/outputs/"):
            stem = pathlib.Path(path).stem.replace("_out", "")
            for m in re.finditer(r"^\|\s*(\d+)\s*\|[^|]*\|([^|]*)\|", CLOUD_INDEX_CACHE.get("text", ""), re.M):
                if stem in m.group(2):
                    out.add(f"memo {int(m.group(1))}")
    elif k in ("braver", "qor5up"):
        m = re.match(r"frontier/([^/]+)/", path)
        if m:
            d = "frontier/" + m.group(1)
            for rid, p in idx.items():
                if p == d:
                    out.add(rid)
    elif k == "audit":
        m = re.match(rf"{re.escape(AUDIT_DIR)}/([A-Za-z0-9_]+)\.md$", path)
        if m:
            stem = m.group(1)
            base = AUDIT_COMPANION.sub("", stem)
            if base in idx:
                out.add(base)
    elif k == "auditfork":
        m = re.match(r"reports/([A-Za-z0-9_]+)/", path)
        if m and m.group(1) in idx:
            out.add(m.group(1))
    elif k == "chat1":
        m = re.match(r"relays/(CHAT1_TO_CC_[A-Za-z0-9_\-]+)\.md$", path)
        if m and m.group(1) in idx:
            out.add(m.group(1))
    elif k == "lp":
        m = re.match(r"frontier/(LP\d{2})_", path)
        if m and m.group(1) in idx:
            out.add(m.group(1))
    return out


CLOUD_INDEX_CACHE = {}


# what a row names by the lane's own form, for the lanes whose ids are names and not numbers (R102-1 c): the file, or the folder
NAMED_FILES = {"audit": re.escape(AUDIT_DIR) + r"/([A-Za-z0-9_\-]+)\.md", "auditfork": r"\breports/([A-Za-z0-9_\-]+)/",
               "chat1": r"\b(CHAT1_TO_CC_[A-Za-z0-9_\-]+)\.md", "lp": r"\b(LP\d{2})\b"}
# named in a row, in no index, and right so: a draft that the seat never made an arc of (row 912); a relay that came as an archive and lies in B1303 (rows 11, 27)
NO_ITEM = {"sm": {"sm:B1551"}, "chat1": {"CHAT1_TO_CC_2026-09-08_SESSION_RELAY"}}


def row_ids(seat, row, idx):
    """the seat item ids a ledger row names (by the seat's id grammar; ranges expanded), those that the index lacks among them, for they are the stale ones.
    [R102-1 c, 2026-12-26: for seven seats the ids were cut down to the index here, and no row of theirs could be found stale. The hostile-review seat's
    still are: its branch is on a remote that the builder does not have, and what the wider reading says of its rows has not been seen.]"""
    k = seat["key"]
    t = row["text"]
    out = set()
    if k == "sm":
        out |= {f"sm:B{n}" for n in _nums(t, r"(?:sm:B|sB)(\d{4})", r"\d{4}")}
        for rid in idx:
            if not rid.startswith("sm:B") and rid in t:
                out.add(rid)
    elif k == "fc":
        out |= {f"R{n}" for n in _nums(t, r"\bR(\d{1,2})\b", r"\d{1,2}")}
        out |= {m.group(0) for m in re.finditer(r"\bH[12]\b", t)}
    elif k == "codex":
        for m in re.finditer(r"\bR(\d{3})([A-Z]?)\b(?:\s*[–—-]\s*R?(\d{3})\b)?", t):
            out.add(f"R{m.group(1)}{m.group(2)}")
            if m.group(3):
                out |= {f"R{n:03d}" for n in _expand(m.group(1), m.group(3))}
    elif k == "sep16":
        # this lane's ids are xBnnn; a row may name several, and ranges are written xB001-xB004
        for m in re.finditer(r"\bxB(\d{3})\b(?:\s*[\u2013\u2014-]\s*xB?(\d{3})\b)?", t):
            out.add("xB%s" % m.group(1))
            if m.group(2):
                out |= {"xB%03d" % n for n in range(int(m.group(1)), int(m.group(2)) + 1)}
    elif k == "cc3":
        out |= {f"B{n}" for n in _nums(t, r"\bB(8\d{3})\b", r"8\d{3}")}
    elif k == "hostile":
        out |= {f"memo {n}" for n in _nums(t, r"\bmemos?\s*#?(\d{1,2})\b", r"\d{1,2}")}
        for rid in idx:
            if not rid.startswith("memo ") and rid in t:
                out.add(rid)
    elif k == "cloud":
        # the cloud's INDEX starts at memo 30; memos 1-29 are the hostile-review seat's (golden_gate) by its own scope note
        out |= {f"memo {n}" for n in _nums(t, r"\bmemos?\s+(\d{1,3})\b", r"\d{1,3}") if n >= 30}
    elif k == "braver":
        out |= {f"B{n}" for n in _nums(t, r"\bB(7\d{2})\b", r"7\d{2}")}
        for rid in idx:
            if not rid.startswith("B") and rid in t:
                out.add(rid)
    elif k == "qor5up":
        out |= {f"B{n}" for n in _nums(t, r"\bB(10[2-5]\d)\b", r"10[2-5]\d")}
    elif k in ("audit", "auditfork", "chat1", "lp"):
        for rid in idx:
            if re.search(rf"\b{re.escape(rid)}\b", t):
                out.add(rid)
        out |= {i for i in re.findall(NAMED_FILES[k], t) if i != "README" and not (k == "audit" and AUDIT_COMPANION.search(i)) and i != AUDIT_DIR.split("/")[-1]}
    return out & set(idx) if k == "hostile" else out - NO_ITEM.get(k, set())


# ---------------------------------------------------------------- the pure reconciliation (selftested)
def branch_age(commits, today):
    """(how many commits of a branch past its pin wait to be read, the age in days of the oldest): the branch asked by itself, whatever grammar its items
    have or have not (Review 101, R101-1; 2026-12-26: what changed on a lane with no index and no bank was told of as unmapped and never grew old).
    `commits` is [(commit time, [paths])]; a commit that changes no file, as a clean merge, does not wait. A banking branch is not asked in this way: each of its
    files grows old by itself (main's M156)"""
    waiting = [ct for ct, paths in commits if paths]
    return len(waiting), max(((today - _utc_day(ct)).days for ct in waiting), default=0)


def reconcile(index_ids, rows_ids, new_ids_age, today_days=None):
    """index_ids: set; rows_ids: list of sets (ids each ledger row names); new_ids_age: {id: age_days}.
    Returns the five lists the controls plant against."""
    rowed = set().union(*rows_ids) if rows_ids else set()
    new_unrowed = sorted(i for i in new_ids_age if i not in rowed)
    new_rowed = sorted(i for i in new_ids_age if i in rowed)
    backlog = sorted(i for i in index_ids if i not in rowed)
    stale = sorted(i for i in rowed if i not in index_ids)
    aged = sorted(i for i in new_unrowed if new_ids_age[i] > STALE_DAYS)
    return dict(new_unrowed=new_unrowed, new_rowed=new_rowed, backlog=backlog, stale_rows=stale, aged=aged)


def selftest():
    fails = []
    r = reconcile({"a", "b", "c"}, [{"a"}, {"b"}], {"c": 3, "b": 1})
    if r["new_unrowed"] != ["c"]:
        fails.append(f"planted NEW unrowed item not reported: {r['new_unrowed']}")
    if "a" in r["new_unrowed"] or "a" in r["new_rowed"]:
        fails.append("harvested unchanged item reported as new")
    r2 = reconcile({"a", "b", "c", "d"}, [{"a"}, {"b"}], {})
    if r2["backlog"] != ["c", "d"] or "d" not in r2["backlog"]:
        fails.append(f"planted missing index id not in BACKLOG: {r2['backlog']}")
    r3 = reconcile({"a", "b"}, [{"a"}, {"z"}], {})
    if r3["stale_rows"] != ["z"]:
        fails.append(f"planted stale row not flagged: {r3['stale_rows']}")
    r4 = reconcile({"c"}, [], {"c": 22})
    r5 = reconcile({"c"}, [], {"c": 20})
    if r4["aged"] != ["c"] or r5["aged"] != []:
        fails.append(f"ageing wrong: 22d -> {r4['aged']}, 20d -> {r5['aged']}")
    # the range grammar: same-kind ranges expand, a dash into another kind of number does not (B1306 D)
    if _nums("R57–R60", r"\bR(\d{1,2})\b", r"\d{1,2}") != {57, 58, 59, 60}: fails.append("range 'R57–R60' not expanded")
    if _nums("R24 — B1163 w0", r"\bR(\d{1,2})\b", r"\d{1,2}") != {24}: fails.append("'R24 — B1163' read as a range")
    if _nums("B8093 — L171 clpw", r"\bB(8\d{3})\b", r"8\d{3}") != {8093}: fails.append("'B8093 — L171' read as a range")
    # the relay-file grammar sees every lane
    for name in ("SM_TO_CC_2026-09-08_THE_TOWER.md", "FC_TO_CC_2026-09-06_THE_LIFT_AND_THE_THIRD_ROOT.md",
                 "FAB5_TO_CC_2026-09-01_reply.md", "CODEX_TO_CC_2026-09-02_FREE_DECK_CS.md",
                 "CLOUD_TO_CC_2026-09-08_Q1_THE_QUANTUM_FACE.md", "CC3_TO_CC_2026-08-29_THE_MIRROR_IS_c_PAPER_IV_IS_INSIDE_B1200.md"):
        if not RELAY_FILE_RE.fullmatch(name):
            fails.append(f"relay grammar misses {name}")
    for name in ("FINDINGS.md", "HOW_TO_READ.md", "THE_TOWER_2026-09-08.md"):
        if RELAY_FILE_RE.fullmatch(name):
            fails.append(f"relay grammar over-matches {name}")
    # the ledger grammar on a synthetic pins table
    pins = read_pins("# x\n\n## Pins\n\n| seat | branch | pin | pinned at | by arc |\n|---|---|---|---|---|\n| sm | b | `0dffacd4` | 2026-09-09 | B1306 |\n\n## Next\n")
    if pins != {"sm": "0dffacd4"}:
        fails.append(f"pins table not read: {pins}")
    # P-541's planted control: a line a <- b <- c (head c); rows cite b; a pin at a lags, a pin at b or c does not; a commit
    # off the line (x) is never the pin's business
    if pin_lag(["bbbbbbb1", "1234abcd"], {"bbbbbbb1" + "0" * 32, "cccccccc" + "0" * 32}) != ["bbbbbbb1"]:
        fails.append("P-541: a pin behind its rows' cited commit not reported")
    if pin_lag(["bbbbbbb1", "1234abcd"], {"cccccccc" + "0" * 32}) or pin_lag(["bbbbbbb1"], set()):
        fails.append("P-541: a pin at or past its rows' commits reported as lagging")
    return fails


def named_on_main(names, _cache={}):
    """the subset of relay names that occur anywhere in main's tracked docs/ or frontier/ text (one git grep; no row, but named)."""
    key = tuple(names)
    if key in _cache:
        return _cache[key]
    if not names:
        _cache[key] = set(); return set()
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as fh:
        fh.write("\n".join(names)); tmp = fh.name
    rc, out = _git("grep", "-o", "-h", "-F", "-f", tmp, "HEAD", "--", "docs", "frontier", timeout=120)
    os.unlink(tmp)
    found = set(out.split()) if rc in (0, 1) else set()
    _cache[key] = found
    return found


# ---------------------------------------------------------------- the queue's record as the receipt (main's M86 point 3)
def card_receipts(cards_new, branch, places, srows):
    """(by the queue, by a row, unregistered): the seat's claim cards changed past its pin, split by what registers each:
    the queue's record for (branch, path), else a ledger row of the seat that names the card's file"""
    by_queue = sorted(p for p in cards_new if (branch, p) in places)
    # CHANGED 2026-11-29 (Review 90): the row names the card's file as a whole name, not inside a longer one. The line as it
    # stood: ... any(pathlib.Path(p).name in r["text"] for r in srows)
    named = lambda name, text: re.search(r"(?<![\w.-])%s(?![\w-])" % re.escape(name), text) is not None
    by_row = sorted(p for p in cards_new if p not in by_queue and any(named(pathlib.Path(p).name, r["text"]) for r in srows))
    return by_queue, by_row, sorted(p for p in cards_new if p not in by_queue and p not in by_row)


def with_the_cards(paths, cards, show):
    """the paths that the queue has with the cards it filed: the cards, what a card names by its path, and what lies in the folder of a file that it names
    (R102-1 d, 2026-12-26: a producer's branch grew old by its commits with every card on it filed). `relays/` and `docs/` are no card's folder"""
    named = {p for c in cards for p in re.findall(r"(?<![\w/.-])((?:[\w.-]+/)+[\w.-]+\.\w+)", show(c))} & set(paths)
    folders = {p.rsplit("/", 1)[0] + "/" for p in named} - {"relays/", "docs/", "relays/cards/", "relays/claims/"}
    return set(cards) | named | {p for p in paths if p.startswith(tuple(folders))} if folders else set(cards) | named


def relays_answered(paths, show, on_head, places, branch):
    """the relays of `paths` (unrowed, on the seat's branch) that deliver cards the queue holds, every one, on that branch"""
    return [p for p in paths if relay_debt.answered_by_queue(show(p), places, branch, exists=lambda c: c in on_head)]


# ---------------------------------------------------------------- a banking seat's branch (main's M156)
def bank_routine(path, seat_name):
    """true for the files on a banking seat's branch that are the queue's or say where the seat is: `relays/claims/`, the
    seat's bank folder `relays/<seat>_bank/`, and its status `relays/STATUS_<SEAT>.md`"""
    return path.startswith(("relays/claims/", "relays/%s_bank/" % seat_name)) or path == "relays/STATUS_%s.md" % seat_name.upper()


def bank_items(age_by_path, seat_name, blob_at_head, held_by_main):
    """{path: newest change time} of the files that are neither routine nor main's own: `held_by_main(path, blob)` says
    whether main holds the file as it stands, or held it so once (sm2 took main's frozen data for a rerun, and main has
    changed its README since). A file deleted since is kept: it was pushed, and main has not read it"""
    return {p: ct for p, ct in age_by_path.items() if not bank_routine(p, seat_name)
            and not (blob_at_head.get(p) and held_by_main(p, blob_at_head[p]))}


def _held(ref):
    """held_by_main for `ref`: the file's blob now, or at any commit of the ref that changed the path"""
    def held(path, blob):
        if _blobs(ref, [path]).get(path) == blob:
            return True
        rc, out = _git("rev-list", ref, "--", path)
        return rc == 0 and any(_blobs(c, [path]).get(path) == blob for c in out.split())
    return held


def _blobs(ref, paths):
    """{path: blob} of the paths that `ref` holds"""
    out, paths = {}, sorted(paths)
    for i in range(0, len(paths), 200):
        rc, text = _git("ls-tree", "-r", "-z", ref, "--", *paths[i:i + 200])
        for line in filter(None, text.split("\0")) if rc == 0 else []:
            meta, _, name = line.partition("\t")
            out[name] = meta.split()[2]
    return out


# ---------------------------------------------------------------- the live run
def run(fetch=False, strict=False):
    t0 = time.time()
    report = dict(today=str(_today()), seats={}, integrity=[], summary={})
    # ADDED 2026-12-23 (Review 98's R98-1; main's M134): R68-2's check, in the gate's own run
    report["integrity"] += [f"{k}: its remotes name a disabled remote ({', '.join(DISABLED_REMOTES)}; R68-2)"
                            for k in disabled_remotes_named(SEATS)]
    if fetch:
        rc, out = _git("fetch", "--all", "--quiet", timeout=300)
        report["fetched"] = (rc == 0)
    if not LEDGER.is_file():
        report["integrity"].append(f"{LEDGER.relative_to(ROOT)} MISSING")
        return report
    ltext = LEDGER.read_text(encoding="utf-8", errors="ignore")
    pins = read_pins(ltext)
    if pins is None:
        report["integrity"].append("HARVEST_LEDGER has no `## Pins` table")
        return report
    rows = read_rows(ltext)
    # LEDGER-SIDE SCHEDULED COUNT (added 2026-09-17, B1423, closing L224).
    # The per-seat count below is computed only for seats whose remote is configured and whose ref is
    # fetched; a seat that is retired or merged is SKIPPED, and its SCHEDULED rows are then invisible.
    # On 2026-09-17 the ledger carried 283 SCHEDULED rows and this gate reported 3, because codex, cc3,
    # cloud, braver and qor5up had been retired or merged two days earlier -- the gate was green over the
    # larger half of its own debt, and over exactly the half that had lost its owner. This count reads the
    # ledger file and nothing else, so retiring a seat can no longer retire its debt.
    report["ledger_scheduled_total"] = sum(1 for r in rows if is_scheduled(r["disp"]))
    report["ledger_scheduled_by_seat"] = {}
    for r in rows:
        if is_scheduled(r["disp"]):
            k = (r["seat"] or "?").strip().lower()[:24]
            report["ledger_scheduled_by_seat"][k] = report["ledger_scheduled_by_seat"].get(k, 0) + 1
    rnames = relay_ledger_names(RELAY_LEDGER.read_text(encoding="utf-8", errors="ignore")) if RELAY_LEDGER.is_file() else set()
    remotes = _remotes()
    if os.environ.get("OA_HARVEST_PIN_OVERRIDE") and "PYTEST_CURRENT_TEST" not in os.environ:      # P-806: it stands in for the ledger, and only for a test
        report["integrity"].append("OA_HARVEST_PIN_OVERRIDE is set outside a test: it would stand in for the ledger's pins. Unset it")
        return report
    overrides = dict(kv.split("=", 1) for kv in os.environ.get("OA_HARVEST_PIN_OVERRIDE", "").split(",") if "=" in kv)
    main_ref = MAIN_REF if _rev(MAIN_REF) else "HEAD"
    main_frontier = set(_ls(main_ref, "frontier/"))
    main_docs = set(_ls(main_ref, "docs/"))
    main_relays = {pathlib.Path(p).name for p in _ls(main_ref, "", recursive=True) if RELAY_FILE_RE.fullmatch(pathlib.Path(p).name)}
    today = _today()
    totals = dict(new_unrowed=0, backlog=0, stale_rows=0, relays_unrowed=0, aged=0, index=0, mirror_lag=0, skipped=0)
    places = None                               # main's M86 point 3: the queue's records, read once when first needed

    for seat in SEATS:
        k = seat["key"]
        s = dict(label=seat["label"], branch=f"{seat['remotes'][0]}/{seat['branch']}")
        report["seats"][k] = s
        canon = seat["remotes"][0]
        if canon not in remotes:
            s["skipped"] = f"remote {canon} not configured here"
            totals["skipped"] += 1
            continue
        if seat.get("retired"):                  # Review 66 (R65-8, P-126): retired 2026-09-15, its branch deleted, its tag kept
            if _rev("refs/tags/" + seat["retired"]):
                s["skipped"] = f"retired (tag {seat['retired']}; its rows stay in the ledger-wide SCHEDULED count)"
            else:
                s["skipped"] = f"retired, but its tag {seat['retired']} is missing"
                report["integrity"].append(f"{k}: {s['skipped']}")
            totals["skipped"] += 1
            continue
        fits = _branches_named(canon, seat["branch"])
        if len(fits) > 1:
            s["skipped"] = f"the name {seat['branch']} fits {len(fits)} branches of {canon}: {', '.join(fits)}"
            report["integrity"].append(f"{k}: {s['skipped']}. A seat's branch is named so that it fits one")
            continue
        ref = _resolve_branch(canon, seat["branch"])
        head = _rev(ref) if ref else None
        if not head:
            s["skipped"] = f"ref {canon}/{seat['branch']} not fetched"
            totals["skipped"] += 1
            if strict:
                report["integrity"].append(f"{k}: {s['skipped']}")
            continue
        pin_short = overrides.get(k, pins.get(k))
        # CHANGED 2026-11-26 (the framework's thin path, T3; P-885): a seat with no pin, or a pin that does not resolve, was left
        # in the report with neither a head nor a reason, and print_report stopped at KeyError 'head' (red on main's head of
        # 2026-11-26); it is now marked as skipped, with its reason, and the integrity line stands as before.
        if not pin_short:
            report["integrity"].append(f"{k}: no pin in the `## Pins` table")
            s["skipped"] = "no pin in the `## Pins` table"
            continue
        pin = _rev(pin_short)
        if not pin:
            report["integrity"].append(f"{k}: pin {pin_short} does not resolve")
            s["skipped"] = f"pin {pin_short} does not resolve"
            continue
        s["head"], s["pin"] = head[:8], pin[:8]
        rc, out = _git("rev-list", "--count", f"{pin}..{head}")
        s["commits_since_pin"] = int(out.strip() or 0) if rc == 0 else None
        # index + rows
        if k == "cloud":
            CLOUD_INDEX_CACHE["text"] = _show(head, "outside_bench/INDEX.md")
        idx = seat_index(seat, head, main_frontier, main_docs)
        srows = rows_for(seat, rows)
        rows_ids = [row_ids(seat, r, idx) for r in srows]
        # NEW: changed paths in pin..head with newest change time
        rc, log = _git("log", "--format=%x1e%ct", "--name-only", f"{pin}..{head}")
        age_by_path = {}
        if rc == 0:
            for block in log.split("\x1e"):
                lines = [l for l in block.strip().splitlines() if l.strip()]
                if not lines:
                    continue
                ct = int(lines[0])
                for p in lines[1:]:
                    age_by_path[p] = max(age_by_path.get(p, 0), ct)
        new_age, unmapped, cards_new = {}, [], {}
        for p, ct in age_by_path.items():
            ids = path_ids(seat, p, idx)
            age = (today - _utc_day(ct)).days
            if ids:
                for i in ids:
                    new_age[i] = min(new_age.get(i, 10 ** 6), age)
            elif relay_debt.CARD_PATH_RE.fullmatch(p):
                cards_new[p] = age                      # main's M86 point 3: a claim card is an item of its own
            elif not RELAY_FILE_RE.fullmatch(pathlib.Path(p).name):
                unmapped.append(p)
        rec = reconcile(set(idx), rows_ids, new_age)
        # ADDED 2026-11-28 (main's M86 point 3): a seat's claim card changed past the pin is registered when the queue's
        # branch holds a record for its branch and path, or a ledger row of the seat names it; else it is NEW unrowed, and
        # aged like any item. Main's hand row is no longer needed for a card the queue has filed.
        branch = ref.split("/", 1)[1] if ref and "/" in ref else seat["branch"]
        if cards_new and places is None:
            places = relay_debt.queue_places()
        by_queue, by_row, unreg = card_receipts(cards_new, branch, places or set(), srows)
        rec["new_rowed"] += ["card:" + p for p in by_queue + by_row]
        rec["new_unrowed"] += ["card:" + p for p in unreg]
        rec["aged"] += ["card:" + p for p in unreg if cards_new[p] > STALE_DAYS]
        new_age.update({"card:" + p: cards_new[p] for p in unreg})
        s["cards_registered_by_queue"] = len(by_queue)
        if seat.get("bank"):                        # ADDED 2026-12-24 (main's M156)
            # quotepath off, so that a name with other letters is printed as it is; commits of main itself, merged in, left out
            rc, log = _git("-c", "core.quotepath=off", "log", "--format=%x1e%ct", "--name-only", f"{pin}..{head}", f"^{main_ref}")
            if rc != 0:
                report["integrity"].append(f"{k}: the banking branch's changes could not be listed")
            own = {}
            for block in log.split("\x1e") if rc == 0 else []:
                lines = [l for l in block.strip().splitlines() if l.strip()]
                for p in lines[1:]:
                    own[p] = max(own.get(p, 0), int(lines[0]))
            all_own = dict(own)
            # a relay by its name's form is counted with the relays, below
            own = {p: ct for p, ct in own.items() if not RELAY_FILE_RE.fullmatch(pathlib.Path(p).name)
                   and not bank_routine(p, seat["bank"])}
            items = bank_items(own, seat["bank"], _blobs(head, own), _held(main_ref))
            ages = {"file:" + p: (today - _utc_day(ct)).days for p, ct in items.items()}
            rec["new_unrowed"] += sorted(ages)
            rec["aged"] += sorted(i for i, a in ages.items() if a > STALE_DAYS)
            new_age.update(ages)
            unmapped = [p for p in unmapped if p not in items and not bank_routine(p, seat["bank"])]
            s["bank_items"] = sorted(items, key=lambda p: (not p.endswith(".md"), p))        # what is written to be read, first
        # R101-1: the branch by its commits past the pin, main's own left out
        rc, log = _git("log", "--format=%x1e%ct", "--name-only", f"{pin}..{head}", f"^{main_ref}")
        if rc != 0:
            report["integrity"].append(f"{k}: the commits past the pin could not be listed")
        past = [[l for l in b.strip().splitlines() if l.strip()] for b in log.split("\x1e") if b.strip()] if rc == 0 else []
        filed = with_the_cards(set(age_by_path), by_queue, lambda p: _show(head, p)) if by_queue else set()        # R102-1 d
        relays_new = [p for p in age_by_path if RELAY_FILE_RE.fullmatch(pathlib.Path(p).name)] if by_queue else []
        filed |= set(relays_answered(relays_new, lambda p: _show(head, p), set(_ls(head, "relays/claims/")), places, branch)) if relays_new else set()
        s["commits_waiting"], s["oldest_waiting"] = branch_age([(int(l[0]), [p for p in l[1:] if p not in filed]) for l in past], today)
        if s["oldest_waiting"] > STALE_DAYS and not seat.get("bank"):
            rec["aged"].append(f"branch: {s['commits_waiting']} commit(s) past the pin, the oldest {s['oldest_waiting']} days old")
        # P-541: the pin is at or past every commit the seat's rows cite on its line
        rc, after = _git("rev-list", f"{pin}..{head}")
        lag = pin_lag([c for r in srows for c in CITED_RE.findall(r["path"])], set(after.split()) if rc == 0 else set())
        s["pin_lag"] = [c[:9] for c in lag]
        if lag:
            report["integrity"].append(f"{k}: pin {pin[:8]} lags its rows -- they cite {len(lag)} later commit(s) on the seat's line "
                                       f"({', '.join(c[:9] for c in lag[:4])}); move the pin when the rows are written (P-541)")
        # B1306 D: a SCHEDULED row is a debt with a name, not a disposition -- counted and reported so it cannot hide behind the row
        scheduled = [r["n"] for r in srows if is_scheduled(r["disp"])]
        s.update(index_size=len(idx), rows=len(srows), changed_paths=len(age_by_path), unmapped_changed=sorted(unmapped)[:12],
                 unmapped_count=len(unmapped), new_unrowed=rec["new_unrowed"], new_rowed=rec["new_rowed"],
                 new_age={i: new_age[i] for i in rec["new_unrowed"]}, backlog=rec["backlog"], stale_rows=rec["stale_rows"], aged=rec["aged"], scheduled_rows=len(scheduled))
        # relays on the seat branch without a RELAY_LEDGER row (seat-only files)
        relays = [p for p in _ls(head, "", recursive=True) if RELAY_FILE_RE.fullmatch(pathlib.Path(p).name)
                  and pathlib.Path(p).name not in main_relays]
        s["relays_on_branch"] = len(relays)
        # CHANGED 2026-11-28 (main's M86 point 3): a card-delivery relay whose cards the queue holds, on this branch, is
        # answered by the queue's record and needs no RELAY_LEDGER row. The line as it stood:
        # s["relays_unrowed"] = sorted(pathlib.Path(p).name for p in relays if pathlib.Path(p).name not in rnames)
        unrowed_paths = [p for p in relays if pathlib.Path(p).name not in rnames]
        if unrowed_paths and places is None:
            places = relay_debt.queue_places()
        on_head = set(_ls(head, "relays/claims/")) if unrowed_paths else set()
        answered = relays_answered(unrowed_paths, lambda p: _show(head, p), on_head, places or set(), branch)
        s["relays_answered_by_queue"] = sorted(pathlib.Path(p).name for p in answered)
        s["relays_unrowed"] = sorted(pathlib.Path(p).name for p in unrowed_paths if p not in answered)
        if seat.get("bank"):                        # R102-1 b, 2026-12-26: such a relay never grew old here, and the branch was said to hold banking files only
            late = [p for p in unrowed_paths if p not in answered and p in all_own]
            s["bank_items"] += late
            rec["aged"] += ["relay:" + p for p in late if (today - _utc_day(all_own[p])).days > STALE_DAYS]
        s["relays_unrowed_named_on_main"] = sorted(n for n in s["relays_unrowed"] if n in named_on_main(s["relays_unrowed"]))
        # mirror lag
        if len(seat["remotes"]) > 1 and seat["remotes"][1] in remotes:
            oref = _resolve_branch(seat["remotes"][1], seat["branch"])
            other = _rev(oref) if oref else None
            if other and other != head:
                rc1, a = _git("rev-list", "--count", f"{other}..{head}")
                rc2, b = _git("rev-list", "--count", f"{head}..{other}")
                s["mirror_lag"] = f"{seat['remotes'][1]} {a.strip()} behind / {b.strip()} ahead of {canon}"
                totals["mirror_lag"] += 1
            elif not other:
                s["mirror_lag"] = f"{seat['remotes'][1]} has no {seat['branch']}"
        totals["new_unrowed"] += len(rec["new_unrowed"]); totals["backlog"] += len(rec["backlog"])
        totals["stale_rows"] += len(rec["stale_rows"]); totals["relays_unrowed"] += len(s["relays_unrowed"])
        totals["aged"] += len(rec["aged"]); totals["index"] += len(idx); totals["scheduled_rows"] = totals.get("scheduled_rows", 0) + len(scheduled)
    report["summary"] = totals
    report["seconds"] = round(time.time() - t0, 1)
    return report


def print_report(rep, verbose=True):
    print(f"  harvest-debt ({rep['today']}): {rep['summary'].get('index', 0)} seat-index ids across {len(rep['seats'])} seats; "
          f"NEW unrowed {rep['summary'].get('new_unrowed', 0)}, BACKLOG {rep['summary'].get('backlog', 0)}, STALE rows {rep['summary'].get('stale_rows', 0)}, "
          f"relays without a row {rep['summary'].get('relays_unrowed', 0)}, SCHEDULED rows {rep['summary'].get('scheduled_rows', 0)}"
          f" (ledger-wide, remote-independent: {rep.get('ledger_scheduled_total', 0)}), aged past {STALE_DAYS}d {rep['summary'].get('aged', 0)}, mirror lag {rep['summary'].get('mirror_lag', 0)}"
          f"{'; skipped ' + str(rep['summary'].get('skipped')) if rep['summary'].get('skipped') else ''} [{rep.get('seconds', '?')}s]")
    for k, s in rep["seats"].items():
        if "skipped" in s:
            print(f"    {k:<8} SKIPPED: {s['skipped']}")
            continue
        print(f"    {k:<8} head {s['head']} pin {s['pin']} (+{s['commits_since_pin']} commits) index {s['index_size']} rows {s['rows']} | "
              f"NEW unrowed {len(s['new_unrowed'])} rowed {len(s['new_rowed'])} | backlog {len(s['backlog'])} | stale {len(s['stale_rows'])} | "
              f"relays unrowed {len(s['relays_unrowed'])}/{s['relays_on_branch']} (named on main without a row: {len(s.get('relays_unrowed_named_on_main', []))}) | scheduled rows {s.get('scheduled_rows', 0)}"
              + (f" | {s['mirror_lag']}" if s.get("mirror_lag") else ""))
        if "bank_items" in s and s["commits_since_pin"]:                # main's M156: by name, in the quiet form too
            print(f"             {k} NOT THE QUEUE'S ({len(s['bank_items'])}): " + ", ".join(s["bank_items"]) if s["bank_items"]
                  else f"             {k} BANKING FILES ONLY")
        if verbose:
            if s["new_unrowed"]:
                print(f"             NEW unrowed: " + ", ".join(f"{i} ({s['new_age'][i]}d)" for i in s["new_unrowed"]))
            if s["new_rowed"]:
                print(f"             NEW but rowed (re-read at the next harvest): " + ", ".join(s["new_rowed"]))
            if s["unmapped_count"]:
                print(f"             changed paths not mapped to an item: {s['unmapped_count']} (e.g. {', '.join(s['unmapped_changed'][:4])})")
            if s["stale_rows"]:
                print(f"             STALE rows (ids in the ledger, not in the seat's index): " + ", ".join(s["stale_rows"][:20]))
            if s["relays_unrowed"]:
                print(f"             relays without a RELAY_LEDGER row: " + ", ".join(s["relays_unrowed"][:6]) + (" …" if len(s["relays_unrowed"]) > 6 else ""))
            if s.get("relays_answered_by_queue") or s.get("cards_registered_by_queue"):
                print(f"             answered by the queue's record (M86): {len(s.get('relays_answered_by_queue', []))} relay(s) "
                      f"delivering cards, {s.get('cards_registered_by_queue', 0)} card(s) past the pin")
            if s["aged"]:
                print(f"             AGED (unrowed > {STALE_DAYS}d): " + ", ".join(s["aged"]))
    for line in rep.get("integrity", []):
        print(f"    INTEGRITY: {line}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--strict", action="store_true", help="fail on any debt (review-due)")
    ap.add_argument("--json", metavar="PATH")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--today", metavar="YYYY-MM-DD", help="the day debts are aged against; the gate passes the commit's (commit_day.py)")
    a = ap.parse_args()
    if a.selftest:
        fails = selftest()
        print("  harvest-debt selftest: " + ("PASS (6 planted controls + grammars)" if not fails else "FAIL"))
        for f in fails:
            print(f"    {f}")
        return 1 if fails else 0
    rep = run(fetch=a.fetch, strict=a.strict)
    if a.json:
        pathlib.Path(a.json).write_text(json.dumps(rep, indent=1), encoding="utf-8")
    print_report(rep, verbose=not a.quiet)
    if rep["integrity"]:
        return 1
    t = rep["summary"]
    grown = rep.get("ledger_scheduled_total", 0) > SCHEDULED_BASELINE
    if grown:
        print(f"  harvest-debt: SCHEDULED ratchet BROKEN — ledger-wide {rep['ledger_scheduled_total']} > baseline "
              f"{SCHEDULED_BASELINE}. The backlog may shrink; it may not grow silently (L224).")
    # Review 66 (R65-8, P-126): the SCHEDULED backlog is governed by its ratchet (it may shrink, never grow), not by
    # --strict, or no review could ever close; --strict fails on everything else, and on a broken ratchet
    if a.strict and (t["new_unrowed"] or t["backlog"] or t["stale_rows"] or t["relays_unrowed"]
                     or rep["integrity"] or grown):
        print(f"  harvest-debt --strict: DEBT OPEN — a review cannot close with unread seat results")
        return 1
    if grown:
        return 1
    if t["aged"]:
        which = [f"{k} {i}" for k, s in rep["seats"].items() for i in s.get("aged", [])]     # named: main's M156
        print(f"  harvest-debt: {t['aged']} unrowed seat item(s) older than {STALE_DAYS} days — read the branch or row the item: "
              + ", ".join(which[:6]) + (f" and {len(which) - 6} more" if len(which) > 6 else ""))
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
