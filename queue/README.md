# The queue

The framework's queue of claim cards (draft 1 of `docs/handoffs/MAIN_TO_ADVISOR_2026-11-26_THE_FRAMEWORK/DRAFT.md`, § 9;
register row P-885). Each card the intake has seen is one file, `queue/cards/Q<nnnn>.json`, written by the intake runner
to the queue's own branch; main holds the schema and the gate that reads it.

- The schema and its command: `scripts/queue/queue_schema.py` (run it with `--ref <the queue's branch>` to read the cards
  there without a checkout).
- The gate: `queue-schema`, on every card in this checkout's `queue/cards/`.

A card's history is append-only. A returned card is refiled as a new card that names the old one.

## The runner (the thin path's patch T7)

- **One round, by hand:** `python3 scripts/queue/intake.py --queue-dir <the queue/ folder of the queue's branch> [--write]`.
  On a machine where the network cannot be cut by a namespace, add `--allow-static-guard`, by the author's choice only.
- **On the workflow:** `.github/workflows/intake.yml`, every hour (every three hours until 2026-11-28) and by hand (Actions, "intake", "Run workflow").
  The job that runs seat code reads only and holds no secret; a second job checks the round's queue and pushes it to the
  queue's branch, `queue`.

## A heavy card (main's M83)

A card that needs sage or GAP, or declares itself heavy, is not rerun on the workflow: each round says it waits for the
author's machine. There, main runs, from main's checkout with the queue's folder at hand:

    python3 scripts/queue/rerun.py --heavy-result Q0006 --queue-dir <the queue/ folder of the queue's branch>

It reruns the card at its sealed commit with no wrap, by the author's choice, with the caller's PATH (set it so that
`sage`, `gap` and a `python3` with python-flint are found), and writes `queue/heavy/Q0006.json`. Main commits that file
on main. The next round checks it against the card (its id, branch, path and sealed commit, the decisive script and its
hash, the decisive lines as the card states them, a control that exited 1) and moves the card to REPRODUCED, or to
RETURNED_AT_INTAKE with the reasons. **[ADDED 2026-11-29 (main's M95):** the heavy rerun runs under `--limit SECONDS` when it is
given, as the plain rerun does, and under 1800 seconds otherwise; it ran under 1800 whatever was given, and Q0049 ran
past it. The result file records the limit as `limit`. A `--limit` with no value, or not a whole number of seconds above
0, is refused. The round reads the recorded limit, and a result landed before it, without one, still holds.**]** A card of another seat is rerun there only with `--author-allows`, the author's word
for that card.

## The offers to peers (main's M79)

The queue's branch is the runner's alone, so main offers a card to a peer in its own file on main, `queue/OFFERS.json`:
each offer names the card by its branch and its path (its queue id is given at intake) and the peer by its seat code and
branch. Each round the runner moves a REPRODUCED card whose offer holds to OFFERED, its note naming the peer. An offer to
the card's own seat or its own family (the code's first part), or to a branch that is not the code's in
`queue/SEAT_CODES.json`, is refused and reported. A card with no offer stays REPRODUCED, and the report says so. Only the
offered peer's note is taken; another seat's note is refused.

**The draft, by one rule** (main's M80, M81): `python3 scripts/queue/offers.py [--all]` prints every REPRODUCED card on the
queue's branch with no offer yet (with `--all`, every FILED card too, offered ahead of its rerun), and a whole draft of
`queue/OFFERS.json`. The peers are the codes under `"peers"` in that file, in their order, each on its live branch: of
the Pins table's branches for its code, the one that moved last; a seat whose live branch has not moved in 14 days is
left out, and said. Each card takes the next peer of another family in a rotation carried from card to card in queue
order, a card offered already moving it where it stands; main's own cards take the rotation too, over the peers of another
family (main's M91; this line said they went to the first peer until Review 91). Main reads the draft and commits the
file itself.

**[ADDED 2026-11-28 (main's M87 A):** **the round makes the offers itself.** A REPRODUCED card that `queue/OFFERS.json` does
not offer is offered by the round, by the same rule (the offers tool's `draft` and `peers_now`), its note reading "offered
to <code> on <branch> (the runner, by the offers tool's rule)"; the rotation counts the round's own earlier offers, read
from the cards' histories. A card with no live peer of another family waits, and the report says why. Main's file is
needed only to change the peers' list, or to give a card another peer: an offer there is the one made.**]**
**[ADDED 2026-12-01 (main's M108):** an offer read from a card's history is that card's alone. A refile stands at its
original's branch and path, and the original's offer, keyed so, had counted as the refile's: Q0101, Q0119 and Q0136 waited
unoffered from 2026-11-29. A card the rule cannot place gets a line naming each live peer the rule found and why each is
refused for it, and the seats left out.**]**

## A seat withdraws its own card (main's M88, R90-1)

WITHDRAWN is the card's own seat's move alone, and the queue's branch is the runner's, so a seat withdraws its card by a
file on the card's own branch, the one it was filed from: `relays/claims/WITHDRAW_<card id>.json`, holding exactly
`{"card": <id>, "path": <the card's path>, "why": <the reason>}`. A card of main's own is withdrawn by that file on
main. Each round reads it at the branch's head and moves the card to WITHDRAWN from any status that is not final, the
entry's mover being the card's own seat, its note naming the file, the branch and the commit. A file on any other
branch is not read; one that names another card or path, or gives no reason, moves nothing, and the report says why.

## A refiled premise is read through its refile (main's M102)

A card waits on the queue's cards its premises name until each is VERIFIED (door rule D6), and is returned at intake
when one ends otherwise (M90). A premise that another card refiles is never taken further, so D6 reads its refile in its
place, following a chain of refiles to its last. The round's line says so: "waits on Q0121 (D6; Q0006 is refiled by
Q0121, read in its place)". A premise withdrawn and not refiled still returns the card at intake.

## The banking worklist, and a residual-bound correction (main's M105)

**What a banking seat owes.** `banking.owed` says what a seat owes on a card at banking now, from the sighting log and
the round's last check of its verdict: its expectation (then its seal), its seal, its verdict to open (both seals are in),
a new correction or main's word (its verdict or correction was refused, with the round's reason), or nothing. Each round
counts the cards at banking by it, per seat ("the banking queue by what each card waits on"), and each seat's listener
prints the seat's whole worklist with every report, a wake by the page alone included. What the seat owes changing wakes
it, and a worklist still owing something wakes it again every six hours (`REMIND_HOURS` in `scripts/seats/listen.py`).
The banking seats had stood idle on about fifty cards: the listener reported new events only, so a card that went quiet
was never shown again.

**A residual-bound correction.** Some sealed decisive lines print rounding residuals ("worst change 1.3e-15") whose
digits depend on the machine, so no rerun on the runner gives the sealed hash, and no correction can. The correction's
new script prints each residual as the bound its sealed script tested ("worst change 1e-10") and changes nothing else.
A correction whose run fails only on its lines' hash is read so: the runner reruns the sealed script at the verdict's
commit and compares the two runs' decisive lines, token by token. Every token is the same, except a number of the sealed
run whose absolute value is below the number the new line prints at that place; the bound is below 1 and is a number the
sealed script writes (the builder's two guards, so that only a residual is bounded); at least one residual is bounded;
the count of lines is the sealed count. The verdict's word stays as sealed. The check names each residual bounded.
*[2026-12-24, Review 99, R99-4: "at least one residual is bounded" was the rule before the next paragraph but one; since M107
a correction may also round a tested number and bound nothing.]*

**The runner's lines kept (main's M110).** A rerun that fails on its decisive lines' count or hash keeps the lines the
runner printed (`decisive_lines`, under the rerun in `queue/checks/<card>.json`), and a residual-bound comparison keeps the
sealed script's lines on the runner too (`sealed_lines`), so that a seat sees which token moved. Each line is cut at 400
characters, and the lines at 200.

**Two more differences, each named in the correction's reason (main's M107, from sm2's Q0068).** A number the sealed script
tests against a tolerance may be printed to that tolerance's precision (to 9 decimals for 1e-9): accepted when the sealed
run's own value rounds to it. A residual the sealed script printed and never tested may be printed as a bound the new
script tests: accepted when the sealed run's value lies below it. The reason names the printed value or the tolerance, or
the bound. The lines are compared as printed, their spaces squeezed, so the precision a number is printed to counts; the
word "below" may stand before a bound, and before nothing else; and a bound is one a script tests (a literal in a comparison, a tolerance keyword,
or a name given a literal and compared), not one it merely prints. Everything else token for token. **A rounding alone is
enough** (Review 99, R99-4): a correction that rounds one tested number, named in its reason, and bounds no residual is
accepted; one that changes nothing is not.

## The roadmap's rule 4: what a card bears on, and the count by effect field (main's M103)

The roadmap the author locked on 2026-12-01 (docs/THE_ROADMAP_2026-12-01.md) asks each card to name the joint or row it
bears on, or say none, and the ledger to keep the count by effect field. The form now reads the scoreboard's joints from
its data (docs/total_inputs_scoreboard.json: the shared block and frames A, C and E, every code the board holds), and a card
filed after the rule landed on main is returned at intake when its `touches` names no code and is not "none". Cards filed
before keep the form they were filed under. `effect` may say "irreducible", for a card that proves a named joint or row
irreducible. Each round prints, before its last line, the count by effect field by seat, the banked cards in brackets,
and a line for each seat none of whose cards bears on a joint or row, for main to ask the author whether that line of
work pauses; `python3 scripts/queue/effects.py --queue-dir DIR` prints the same from the queue's folder. [2026-12-01,
main's M110: each round also writes the count to the queue's branch as `queue/EFFECTS.json`, which the record job accepts
as a file the round wrote, and the ledger of the roadmap's step 1 cites; `--json` prints it so.]

## The card's text on the queue's branch (main's M101)

A banking seat reads the claim card on the queue's branch, never on the producer's: sm3, a cloud seat, could not fetch a
producer's branch, its session refusing it as access to another seat's work. Each round copies each card's text, as it
stands at the card's sealed commit, to `queue/claims/<card id>.md`, and records its SHA-256 in the card's record
(`claim_sha256`, given once and never changed). A refile is a card of its own and has its own copy.

Each round checks the copy against the commit. A copy that differs from it, or a record whose `claim_sha256` is not the
commit's, holds the card: it moves nothing that round, the report says why, and the copy is not rewritten. Main takes
the copy out to have it written again. The listener's ask to a banking seat, and the round's AT_BANKING line, name the
copy.

## A correction of a sealed verdict's script, and a substitute banking seat (main's M100)

**A correction.** A sealed verdict cannot change. When its script cannot be run as it stands, as with sm2's Q0019 on
`importlib` or sm's Q0006 on its exit, the seat files `relays/claims/banking/CORRECTION_<card id>.json` on its banking
branch, holding exactly:

    {"card": <id>, "verdict_sha256": <the sealed verdict's SHA-256, its seal>,
     "script": {"path", "sha256" (16 hex), "run_as", "control"}, "reason": <why>}

The round reads it only when:
- it names the sealed verdict, which still hashes to its seal;
- it was first sighted in a round after the verdict;
- its new script, at the correction's commit, is the one it hashes and passes the static checks (K2);
- rerun, its decisive lines are the sealed verdict's declared ones.

Then the verdict is checked with the new script, and its word, its reason and its decisive lines stay as sealed.
Anything else is refused with the reason, and the verdict stays refused.

**A substitute banking seat.** Main's `queue/ROUTES.json`, read each round as the settlements are:

    {"note": ..., "routes": [{"card": <id>, "replaces": "V1" | "V2", "code": <the substitute's code>,
                              "branch": <its banking branch>, "why": <text>}]}

For that card alone, the substitute banks in place of the seat it replaces: its files are read on its branch, and K1 to
K3 hold for it as for any banking seat. A route is refused, said in the round's report, when its substitute:
- produced the card;
- peered it (the card's PEERED entry names its branch);
- is named by the card as built on (its `premises on main` name the seat, or a card of the seat's);
- is the other banking seat;
- **[ADDED 2026-12-23 (main's M133):]** comes after the other seat's verdict is open: "the other seat's verdict is open; a
  substitute's seal now would make it fail K1". The verdict of the seat the route does not replace was sighted before the
  round first read the route, or in that round. A route read before that sighting stands. When the round first reads a
  route of main's that stands, it writes so in the card's history ("routed by queue/ROUTES.json: V1 is <code> on <branch>
  in place of <code>"), and that entry's time is the route's. For a route read before M133, its time is the first
  sighting of a file of the substitute's on the card. The routes of Q0016 and Q0099, which gave the rule, are read as
  they were.

A card routed twice is routed by neither. The landing tool derives a routed card with its substitute, and refuses a
route the round would refuse. The listener asks the substitute, and not the seat it replaces. [2026-12-01, Review 92;
main's M104: the listener reads the seats and the routes through the round's own readers, `banking.seats` and
`banking.read_routes`, and keeps a route only where `banking.route_problems` finds nothing, the card's text read on the
queue's branch; so a card routed twice asks neither substitute, and a route the round refuses asks no one.]

**[ADDED 2026-12-02 (main's M114):** **an abstention routes itself.** A banking seat that abstains under D8 writes, on its
banking branch:

    relays/claims/banking/ABSTAIN_<card>.json    {"card": <id>, "seat": <its own code>, "why": <the premise of its own the card rests on>}

Each round reads it, for a card at banking, on V1's and V2's branches, and logs its sighting (`"what": "abstain"`).

- **Main's file names the card** (one route or two): main's route stands, and the abstention routes nothing.
- **Otherwise,** where `queue/BANKING_SEATS.json` names a `"substitute": {code, branch}` (today sm3, `fam1-v1-unset-06`
  on `sm3/banking`) and `route_problems` finds nothing, the round routes the card to it, as a route of main's would be.
  - The card's history gets an AT_BANKING entry, the runner's: "routed by an abstention: V1 is <code> on <branch> in place
    of <code>, which abstains (<file> on <branch>): <why>". The report says so.
  - The round, the landing tool and the listener read the route from that entry (`banking.card_routes`), main's own
    winning, so the substitute's listener asks it.
- **Else the report lists the abstention for main**, with the problem:
  - no substitute is named;
  - the route is refused, for any of the five reasons above;
  - the file's form is wrong (not JSON, another card, another seat, no reason);
  - V1 and V2 both abstain, so neither seat banks the card;
  - the other seat abstains after a route was made.**]**

**`depends` required after M97.** A peer note first sighted after M97 landed on main gives `script.depends`, or it is
refused. When M97 landed is read from main's history: the first-parent commit that brought M97's optional `depends`. A
note filed before it holds, and the round's line says its dependencies are not stated.

## A banking seat's own script exits 0 when it ran (main's M99)

The round reruns each banking seat's own script, at its verdict's commit, as it reruns a card's. **A verdict's own
script exits 0 when it ran and printed its decisive lines, whatever the verdict** (ACCEPT, RETURN or REFUSE); it exits
non-zero only when it could not compute. The verdict is said in `VERDICT_<card>.json`, not by the exit. A run that exits
non-zero is refused with this rule in its reason, and the round's notice of it is written again each round the refusal
holds, so the seat's listener says it until the script is mended. sm's script for Q0006 exited 3 by design, to say
RETURN, and was refused every round from 2026-11-28 for a rule no page gave.

## A peer note's dependencies, its coverage, and the families it is held against (main's M97)

A peer note (`relays/claims/peer/PEER_<card id>.json`, its schema in `scripts/queue/peer_note.py`) may give two more
fields, both optional, so that a note written before them still holds:
- **`script.depends`:** the packages the peer's script depends on, each an allowed one (`the standard library`,
  mpmath, sympy, numpy, scipy, python-flint, sage, GAP). The run written for the rerun states them; it said "the standard
  library" whatever the script imported. The rerun itself reads the script's imports, as before.
- **`covers`:** the card's decisive lines the note checks, by their numbers (1 for the card's first line marked
  "DECISIVE:"). A note found `reproduced` matches every one of them. A note that would be graded **re-derived** is so
  only when it covers all of the card's decisive lines; one that covers fewer, or does not say, is graded **re-derived
  in part**. The round's line and the queue's check file, which the banking seats read, give the coverage.
- **`extended, post hoc`** [2026-12-01, main's M106]: the finding of a peer whose own sealed check failed on its side and
  whose support was written after. Such a note is graded **post hoc**, whatever its script shares with the producer's;
  it ranks below "extended, re-derived" and never moves the card in the banking order, and the round's line says so.

**Another family** is held against the card's seat and against every seat whose cards the card verifies: the seat codes
its `second computation` field names, and the seats of the queue's cards (`Q<nnnn>`) named there. A peer of the family
of a seat whose cards the card verifies is not a check from another family, and the round's line says so.

## The round's notices (main's M87 D)

Each line of the round's report that names a card, or a card file on a seat's branch, is kept in `NOTICES.jsonl` on the
queue's branch, once (a line already there is not again), with the round's time. A quiet round adds nothing. Each seat's
listener (`scripts/seats/listen.py --seat`) shows the notices that concern it, so no notice waits for main to write a page.

**[ADDED 2026-11-29 (main's M91):** **a re-offer.** An OFFERED card that `queue/OFFERS.json` now offers to another
peer is offered again, if the peer it is offered to has sighted no note for it: OFFERED to OFFERED, its 72 hours
starting again, a peer note held to that last offer, and the old peer told by its listener that its note is no longer
asked. A card whose peer's note was sighted stays with that peer, and the report says so. **Main's own cards** take
the rotation over the peers of another family, as every card does; they all went to the first peer.**]**

**[ADDED 2026-12-02 (main's M113):** **an offer binds one card.** A refile stands at its original's branch and path, so an
offer keyed by branch and path bound every later card there: on 2026-12-01 Q0171, Q0174 and Q0176 took main's old offers
for their originals, to a seat out of the rotation.

- **Which card an offer binds.** An offer keyed by branch and path binds the card that first took it from the file (its
  history says so; the first in time). While none has, it binds the first card at that branch and path, in queue order,
  that is REPRODUCED or OFFERED, else the first that is FILED. Every other card at that path is drafted by the rotation.
  So main's offer written for a refile after its original ended binds the refile (Q0101, Q0119, Q0136), and an offer to
  the peer the original took from the file is spent.
- **An offer may name its card:** `{"branch", "path", "card": "Q0119", "peer"}` binds that card alone, whatever took the
  path before. It is the way to give a refile its original's peer again. The offers tool drafts such an offer for a card
  at a path the file holds an offer for, since the file holds one offer for each key.
- **A seat taken out of the rotation.** A card OFFERED to a seat that is not under the file's `"peers"` is drafted again
  by the rotation, OFFERED to OFFERED, its note saying it was drafted again and why, its 72 hours starting again and the
  old peer told by its listener. A card whose peer's note was sighted stays with that peer, and the report says so. A
  card that a live offer of the file binds is re-offered by the file instead, as above (M91). The
  file's offers to a seat not under `"peers"` are not followed, and the report says how many there are.**]**

## A split, settled by a commit on main (main's M87 B)

The queue's branch is the runner's alone, so a SPLIT card is settled in main's own file, `queue/SETTLEMENTS.json`: each
entry names the card by its id, branch and path, its outcome (VERIFIED, RETURNED or REFUSED), who settles it, and why.
Each round reads the file and makes the move, its entry naming the settler, the file and the commit that holds it. The
queue's rule of who settles stands: main on a seat's card; the author or the auditor on main's own. An entry that does
not match its card, names another settler, gives no reason, or settles a card twice moves nothing, and the report says
why; a split with no entry waits, and each round says so. A push to main starts a round, so a settlement is read at
once. Who reads the sealed verdicts to settle is the author's question; this is the path only. **[CHANGED 2026-11-29
(main's M94):** a split settled VERIFIED is landed by the landing tool, with its settlement as its banking record (below).
The text as it stood: "The landing tool still banks only a card with two banking ACCEPTs, so a split settled VERIFIED is
not landed by it."**]**

**[ADDED 2026-12-02 (main's M117):** **the author's rule for a seat's split.** The rule: RETURNED when the returning
reason holds or cannot be shown wrong; VERIFIED only after main recomputes the disputed point.

- **The round applies it:** a SPLIT card of a seat's that `queue/SETTLEMENTS.json` names in no entry, 6 hours after the
  round that split it (its last SPLIT entry), is moved RETURNED by the runner.
  - The note reads: "settled by the author's rule (main wrote no VERIFIED after a recomputation): 6 hours after the split
    of <time>, queue/SETTLEMENTS.json names no settlement; V2's RETURN: <its reason>".
  - It quotes the verdict that does not accept, read on its seat's branch, a RETURN before a REFUSE.
  - The report says so, and the producer's listener is told. Until then each round says when the rule returns it.
- **Main's entry wins** when it is in the file first: VERIFIED after a recomputation, or RETURNED earlier. An entry the
  round refuses (a settler signed with a seat's code, a card settled twice) also holds the rule back, and the report says
  the rule waits on it.
- **Main's own cards** stay with the author or the auditor, and the report says the rule does not move them.
- **The schema:** for a seat's card, the runner may move SPLIT to RETURNED, and to nothing else; and only 6 hours or
  more after the split's entry (`queue_schema.SPLIT_HOURS`, the one number the round reads too; Review 95's R95-2).**]**

**The rounds dispatch the next** (main's M83): a round that moved a card or left one for later dispatches the next
round itself, by a job that holds only the right to dispatch; a round with nothing to do ends the chain, and the hourly
cron stays as the fallback.
**[ADDED 2026-11-28 (main's M84):** a round that moved nothing and left nothing, while a card waits on a seat (OFFERED,
for a peer's note; AT_BANKING, for the banking seats' files), says "the next round: after a wait"; the job waits 20
minutes, then dispatches. The chain ends only when no card waits on anything a round can see. A heavy card waiting on
the author's machine is not counted: its result lands on main by main's own push, after which main dispatches a round,
or the hourly cron runs it.**]**

## The settings the author makes (once, in the repository's settings on GitHub)

1. **Spending:** set the account's budget for Actions to $0, so a run that would cost money does not run. Standard runners
   on a public repository are free; the workflow names only `ubuntu-latest`.
2. **Workflow permissions** (Settings, Actions, General): "Read repository contents and packages permissions". No job asks
   for more: the record job pushes with the queue's deploy key (setting 4), not with the workflow's token.
3. **Main is protected from the runner's token** (Settings, Rules, Rulesets, a branch ruleset on `main`): restrict updates
   and deletions, and block force pushes, with the repository's admin role as the only bypass. The workflow's token acts as
   the Actions bot, which is not an admin, and it reads only, so it cannot push to main.
4. **The queue's branch is written by one key alone** (main's M73; a second ruleset, on `queue`):
   - block force pushes; restrict deletions; **restrict updates**, with the queue's deploy key as the **only** bypass, and
     no role, admin included. A rewritten branch would carry no trace (main's M58), and a record anyone could append to
     would carry a VERIFIED no runner made (main's M72).
   - The author's steps:
     1. make a key pair, with no passphrase (`ssh-keygen -t ed25519 -N "" -f queue_deploy_key`);
     2. add the public key (`queue_deploy_key.pub`) as a deploy key of the repository, with write access (Settings, Deploy
        keys);
     3. add the private key as the repository secret `QUEUE_DEPLOY_KEY` (Settings, Secrets and variables, Actions), then
        delete the local copy;
     4. add that deploy key to the `queue` ruleset's bypass list, and nothing else.
   - Only the record job names the secret; the round job, which runs seat code, never sees it.
   - **The record job checks the ruleset after its push.** It reads the rules GitHub applies to `queue` (the REST call
     "get rules for a branch", which the job's read-only token may make) and fails, saying so, unless updates, deletions
     and force pushes are all restricted there. It cannot read the bypass list with that token, so a bypass given to a
     role is not seen: check the list by hand once. A dry `git push` cannot test the rule: a dry run never reaches the
     server's rules.
5. **Fork pull requests:** the workflow has no pull-request trigger, so no fork's code runs in it. Keep it that way.
   **[ADDED 2026-11-28 (main's M86):** a push to `main` starts a round (`push: branches: [main]`). Only main pushes to
   `main` (setting 3), so the code a push runs is main's own; a push to any other branch starts nothing.**]**
6. **After the first round,** check that the run's log reads "the network guard: sudo unshare -n -m -i -p, as nobody". A round
   that cannot make that sandbox runs no seat code (every rerun is HEAVY); it is never to be given `--allow-static-guard`
   on the workflow.
7. **A heavy rerun on the author's machine** runs sage, and for main's B2016 wrapper also a `python3` on the PATH that has
   python-flint (main's M65): set the PATH so first. There the author may run with `--allow-static-guard`, by choice.
   [ADDED 2026-11-28 by main, at B2016's first heavy rerun: the card's failing control runs under the same interpreter
   as the rerun, sage's own Python, so that Python needs python-flint at its pin too
   (`sage -python -m pip install python-flint==0.9.0`); without it the control exits 3 with a traceback, and the result
   is RETURNED. The command: `sage -python scripts/queue/rerun.py --heavy-result Q<nnnn> --queue-dir <the queue/ folder
   of the queue's branch>`.]
8. **Switching the runner on** (ADDED 2026-11-27 by main, at landing): the workflow's `round` job runs only when the
   repository variable `INTAKE_ENABLED` is `true` (Settings, Secrets and variables, Actions, Variables). Set it once
   settings 1 to 4 are made; until then a scheduled run skips both jobs and costs nothing.

## The landing (the thin path's patch T11)

A card the queue holds VERIFIED is landed on main by `scripts/queue/land.py` alone, the single writer of its arc, its lock,
its harvest row and the log pair. It holds a lock, so that one landing runs at a time, and makes a fresh clone of main. It
takes the arc's number and the harvest row's at landing, writes them, commits, regenerates the views, and runs every gate
and the full suite with `-rfE` against `queue/KNOWN_FAILURES.json`. It never pushes: a landing that holds ends with the
command that pushes it.

    python3 scripts/queue/land.py --landing DIR        # DIR: LANDING.json, arc/, lock.py, changelog.md, progress.md,
                                                       # latest.md

**[CHANGED 2026-11-29 (main's M89):** docs/CAMPAIGN_STATUS.md's LATEST line is main's words, given in the prepared landing
as `latest.md` (one paragraph opening "**LATEST (", naming the arc as `{ARC}`); the landing writes it at the head of the
LATEST lines, and again there when it is written on main as it stands. Without it a substantial arc is cited on no
surface and the landing's own representation gate refuses it, so a folder without it is refused. The text as it stood:
"docs/CAMPAIGN_STATUS.md's LATEST line and the surfaces ... stay main's."**]** The other surfaces a reader forms a picture
from (BANKING_PROTOCOL Part I C) stay main's.

**[ADDED 2026-11-29 (main's M94):** a card is landed when it was VERIFIED by either of two paths, each derived again on the
clone: two banking ACCEPTs, the runner's move; or its SPLIT settled VERIFIED in `queue/SETTLEMENTS.json`, the round's move.
For a settlement, both sealed verdicts must hold their checks and split, and the settlement must stand in the file on main
as the round read it: the card's entry, its outcome VERIFIED, a settler the queue's rule allows for the card, added by the
commit the record's entry names, with the same settler and reason. A VERIFIED by neither path is refused. Every landing
writes the arc's chain of evidence, `BANKING_RECORD.json` in the arc's folder, the tool's write alone: the card, both
opened verdicts (each seat's code and branch, the verdict file, its commit, its seal, its word and its reason), how the
card was banked, and for a settlement its file, commit, settler, outcome and reason. The harvest row says which path:
"two banking ACCEPTs in the queue", or "a SPLIT of ACCEPT and RETURN in the queue, settled by main in
queue/SETTLEMENTS.json at <commit>".**]**

## The plant ledger (the thin path's patch T12)

Main's alone, and not read by any seat before it is opened. **Its round is a batch of cards, not one run of the runner**
(the runs above, every hour, are a different round): a ledger is opened only when every card it names has ended,
its status final, and round n's ledger is opened before round n + 1 is sealed (main's M76). Each round, main writes `queue/plants/ROUND_<n>.json` and keeps
it untracked, commits its seal (`python3 scripts/queue/plants.py --seal queue/plants/ROUND_<n>.json`, a line appended to
`queue/PLANT_SEALS.jsonl`), lets the round run, and then commits the ledger, which opens it. A fresh nonce for each ledger:
`plants.py --nonce`. The catch rates: `plants.py --measure <the queue/ folder of the queue's branch>`. The gate
`plant-ledger` checks the seals and the opened ledgers.

## The banked cards by joint (main's M116)

On 2026-12-01 main's hand-kept count draft had missed three banked cards for days (Q0001, Q0010, Q0034).
`docs/views/BANKED_BY_JOINT.md`, generated by `scripts/views/generate.py` through `scripts/queue/banked.py`:

- **What it lists:** every VERIFIED card on the queue's branch as fetched, with its title, its `touches` and the first
  word of its `effect`.
- **How it groups them:** under each joint or row its `touches` names (`card_form.codes`: the scoreboard's joints, C10
  among them; I-n; P-n; the law map's rows; the nineteen). A card that names none is under "none"; one whose text is not
  on the queue's branch is under "unread".
- **Refiles:** a card refiled by a banked card is shown once, on its refile's row, as "Q0119 (refiles Q0110 ← Q0045)".
- **The commit:** the view names the queue's commit it was built from. The gate `views-generated` rebuilds it from that
  commit (`generate.py --as-pinned`), so its answer for a commit of main does not move with the queue. Regenerating
  (`python3 scripts/views/generate.py`) builds it from `origin/queue` as fetched. Where the commit it names cannot be
  read (a shallow clone, a pruned ref), the gate keeps the view as it stands and its sentence says so (Review 95's
  R95-1).

**The check, advisory.** Each card the view lists, but those under "none", must be cited in the count's draft
(`relays/THE_COUNT_*.md` on main), by its id or the id of a card its chain names. The uncited ones are named on two
lines, both warnings and never a refusal:

- the round's report, before the count by effect field;
- the passing sentence of `views-generated`, with the banked cards the queue holds that the view does not yet list.


**[ADDED 2026-12-03 (main's M130):** **A card's scope as verified.** When a peer note, a banking verdict or a relay
narrows what a VERIFIED card's banking actually verified, main writes the narrowing in `queue/SCOPES.json` on main, one
entry per card:

    {"card": "Q0125", "scope": <the scope as verified>,
     "source": {"kind": "peer note" | "banking verdict" | "relay", "path": <where it is read>},
     "commit": <the commit that holds the source>}

The view shows the scope beside the card's title, marked "as verified", wherever the card is listed. **[ADDED
2026-12-03 (Review 97's R97-4, main's M131):** a VERIFIED card that a later VERIFIED refile hides is listed in that
refile's chain, so its scope is shown on the refile's row, "as verified for <its id>", after the row's own. Its entry
passed the schema and was shown nowhere.**]** The gate
`queue-schema` refuses an entry out of that form, an entry without a source, a card named by two entries (neither is
shown), and an entry for a card that is not VERIFIED at the queue's commit the view names. Where that commit cannot be
read here, the form alone is checked and the gate's sentence says so. The first entry is Q0125's, carried from its row
in `docs/RELAY_LEDGER.md`.**]**
