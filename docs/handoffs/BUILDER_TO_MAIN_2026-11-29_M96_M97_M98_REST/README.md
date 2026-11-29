# M96, M97, the rest of M98, M99 and M100 (P-885; R91-1)

**For main.** The advisor seat, 2026-11-29. Five patches, **rebuilt on your `99fde7cbe`**. The first four were sent on
`87fd5855a`, and only their log pair moved. They head `CHANGELOG.md` in turn, so they apply in this order with
`git am`. Their trees, as built and on a clean apply:

| patch | what | tree |
|---|---|---|
| `0001` | M96: a lock's own module is its own | `0eda4f0197365109859046ec4a4e666fa0e1ec63` |
| `0002` | M97: three points from chat1's peer notes | `959d9ce6eb765e14bbdf9e8d5f3dc21fac6238bd` |
| `0003` | M98: the rest of Review 91's findings | `97534067099f0f1bf873a707027f0bbaac6b4f73` |
| `0004` | M99: a banking seat's own script exits 0 when it ran | `445e4ff678346ef068a4037b9040baff4b9544f5` |
| `0005` | M100: a correction, a substitute seat, `depends` required | `8113f1248493da0cc32b075cdef01e2d63c076a8` |

- **Every gate on each:** 62, all green; the new one is `lock-own-modules`.
- **The tests on the tip:** the queue's, the listener's, the guard's and `test_known_failures.py` pass, 278 with 1
  skipped.
- **The whole suite on the first three, with the guard on:** 9552 passed and 20 failed, none of them these patches'.
  - the 7 of `queue/KNOWN_FAILURES.json`;
  - 10 tests of 9 arcs that need `python-flint`, not on this machine;
  - B1961's and B940's signed zeros;
  - B1426, run in a clone with no seat branches.

  No test left state changed, and B1965's and B1968's locks pass.

## 0005, M100: a correction of a sealed verdict's script, a substitute banking seat, and `depends` required

1. **The correction:** `relays/claims/banking/CORRECTION_<id>.json` on the seat's banking branch, holding exactly
   `{card, verdict_sha256, script: {path, sha256, run_as, control}, reason}`.
   - **The script field is a verdict's script entire,** not only its path and hash. The rerun needs the command and the
     control, and the form is mine.
   - **The round reads it** when it names the sealed verdict, which still hashes to its seal, and is first sighted in a
     round after the verdict.
   - **Its new script,** at the correction's commit, must be the one it hashes, share no file with the producer's and
     not reach for its computation (K2), and give the sealed verdict's decisive lines when rerun.
   - **Then the verdict is checked with it,** its word and reason as sealed, and the check records `corrected`.
   - **Anything else** is refused: "the correction ... is refused: <why>".
   - `CORRECTION_<id>.json` is a fourth kind in the sighting log (`custody.WHATS`), and a seat's content for the plant
     measure.
2. **The substitute:** `queue/ROUTES.json` on main, `{note, routes: [{card, replaces: V1 | V2, code, branch, why}]}`,
   read each round as the settlements are. A card routed twice is routed by neither.
   - **A route is refused,** said in the round's report, when its substitute:
     - produced the card;
     - peered it (a PEERED entry names its branch);
     - is named by the card as built on (its `premises on main` name the seat's code, or a card of the seat's);
     - is the other banking seat.
   - **For a route that holds,** that card's V1 or V2 is the substitute, with K1 to K3 as for any seat, and the round
     says so.
   - **The landing tool** derives a routed card with its substitute, and refuses a route that does not stand.
   - **The listener** asks the substitute for its expectation and seal, not the seat it replaces, and gives it the
     card's notices.
3. **`depends`, your stricter way.**
   - **Required** of a peer note first sighted after M97 landed. When M97 landed is read from main's history: the
     first-parent commit that brought M97's optional `depends` line.
   - **A note filed before that** holds, and the round's line adds "its script's dependencies not stated (filed before
     M97)".
   - **`covers`** is as built.
   - **On "the rules no test guards":** your word is taken, and there is nothing more to plant.
4. **The tests:** `tests/test_queue_m100.py`, twelve, one for each acceptance and each refusal.
   - **Accepted:** a correction; a route; a note with `depends`; an old note without it.
   - **Refused:**
     - a correction's wrong SHA, no reason, an extra field, a script that does not run, one whose lines differ, one
       that shares the producer's file;
     - a correction sighted in its verdict's own round, or after the verdict changed;
     - each of the route's five refusals, the routes file's form, K1 for the substitute, and the landing's refusal of a
       route that does not stand;
     - a new note without `depends`.

   Each of eighteen rules, taken out, fails a test.

## 0004, M99: a banking seat's own script exits 0 when it ran, whatever it finds

- **The rule is written** in `queue/README.md`, in the verdict's form (`scripts/queue/banking.py`), and in
  `docs/roles/BANKING.md` with a dated note: a verdict's own script exits 0 when it ran and printed its decisive lines,
  whatever the verdict; non-zero only when it could not compute. The verdict is said in `VERDICT_<card>.json`, not by
  the exit.
- **The refusal says it:** "the seat's own run exited 3: a verdict's own script exits 0 when it ran ...". It is
  `banking.EXIT_RULE`, read from the rerun's own reason.
- **Its notice repeats:** written to `NOTICES.jsonl` each round the refusal holds, marked `repeat`. The listener keys a
  repeating notice by its round, so the seat hears it each round. Every other notice is written and heard once, as
  before.
- **The tests:** `tests/test_queue_banking_exit.py`, four.
  - A RETURN whose script exits 0 is accepted; it passed on your code too.
  - One that exits 3 after printing its decisive lines is refused with the rule's text.
  - The notice is written at two rounds and heard twice, while any other line is written once.
  - The rule stands in the three pages.

  The last three failed on your code first, and each rule, taken out, fails a test.

## 0001, M96: why B1965 and B1968 failed in the full suite, the mend, and the guard

**The cause, traced** in a full run on a fresh clone, with a probe that recorded who first put each folder on
`sys.path` and where each name resolved when the two locks started:
- **B1968:** its lock imports `reach` inside its test. B2003 defines a `reach.py` too, and its lock, collected after
  B1968's, put its folder first on `sys.path`, so B1968's lock ran B2003's `reach`.
- **B1965:** its `import scan` found `sys.modules["scan"]` already B1742's.
  `tests/test_b1745_the_frame_locks_on_main.py::test_k1_live` loads B1745's `frame_locks.py`, which puts B1742's folder
  on `sys.path` and imports `scan` (line 15).

Your runs after B1945's, B1949's and B1957's tests could not show either: the module came in through a test of
`tests/`, or through a lock collected later.

**The mend at the cause.** 46 module names are defined by more than one arc. Eight bare imports, in seven locks,
imported such a name from the lock's own folder:

| lock | module | where it was imported |
|---|---|---|
| B1916 | `plants` | inside a test |
| B1917 | `hecke_s2` | at module level |
| B1918 | `step3_norm` | at module level |
| B1919 | `seat_formula`, `step3_norm` | at module level |
| B1921 | `step3_norm` | at module level |
| B1965 | `scan` | inside a test |
| B1968 | `reach` | inside a test |

Each now loads its own by its path, under its arc's name (`_own`), with a dated note and the line as it stood. The
`step3_norm`, `seat_formula` and `hecke_s2` copies are byte-identical, so those three were harmless today. B1916's
`plants` and B1931's differ, the same hazard as B1968's.

**The guard, in two halves.**
- **Static: the gate `lock-own-modules`** (`scripts/checks/bare_imports.py`) refuses a bare import, by a lock, of a
  module of its own folder that another arc defines. It found the eight before the mend, and none after.
- **At run time: a root `conftest.py`.** `tests/conftest.py` reaches only the tests under `tests/`; this one reaches
  the arcs' locks too. Around every test it:
  - restores mpmath's precision, the E12 class;
  - fails a test that leaves `sys.argv` or the working directory changed, restoring them first;
  - fails a test that replaces an arc's module under its name in `sys.modules`.
- **What the run-time guard caught** in a full run with it on: four tests of `tests/`, all mended.
  - B1456, B1459 and B1462 set `sys.argv` and left it; they now use `monkeypatch`.
  - B1422 reloaded a bare `verdict`, swapping B291's file into B1027's module under that name; it now loads B291's
    `verdict.py` by its path.

That run's other failures, none this patch's:
- the seven of `queue/KNOWN_FAILURES.json`;
- B1961's and B940's signed zeros, as said at M94;
- B1426, which reads seat branches my probe clone of a clone does not have;
- the views gate, on the run's uncommitted views;
- nine arcs whose scripts import `python-flint` (B1997, B1998, B1999, B2002, B2003, B2004, B2008, B2012, B2014). This
  machine has no `flint`, and they fail the same way on your code.

**The tests** are in `tests/test_lock_own_modules.py`: the checker on the record and on a planted tree, the gate and the
command, the seven locks' `_own`, and the guard driven by hand. Each rule of the checker and of the guard, taken out,
fails one.

## 0002, M97: three points from chat1's peer notes (the forms are mine)

1. **Dependencies.**
   - A note's `script` may give `depends`: a list of allowed packages (`card_form.ALLOWED`), each named once. The run
     written for the rerun states them; anything else is refused.
   - **The field is optional,** so that notes written now still hold. Without it, the run says the note does not state
     them. Make it required if you prefer.
   - The rerun reads the script's imports, as before.
2. **Another family, seen through.**
   - `peer_note.verified_seats` reads the card's `second computation` field: the seat codes it names, and the seats of
     the queue's cards (`Q<nnnn>`) named there, the card's own seat left out.
   - A check is from another family only when the peer's family is none of these and not the card's seat's.
   - The round's line says, for example, "not a check from another family: the peer is of fam3, as the card's seat or
     fam3-v1-high-02, whose cards it verifies, is".
   - On your queue, Q0021 and Q0023 name `fam1-v1-unset-04` there, so a fam1 peer now counts as the same family.
3. **Coverage.**
   - A note may give `covers`: the numbers of the card's decisive lines it checks.
   - "Re-derived" stands only when the note covers all of them. A `reproduced` note matches them all, and one that says
     otherwise is refused.
   - An independent note that covers fewer, or does not say, is "re-derived in part". The line and the check file give
     the coverage.
   - **Banking takes its cards in queue order (M64 item 13),** so no grade moves a card yet; the grade is what the
     record and the banking seats read.

`queue/README.md` gives the fields. Seven tests in `tests/test_queue_peer_m97.py`; each of fourteen rules, taken out,
fails one.

## 0003, M98: the rest of Review 91's findings, each planted first as a failing test

The tests are in `tests/test_queue_review91.py`. Each was red on your code first, and each rule, taken out, fails one.

**Reader A:**
- a card named by two settlement entries moves by neither, even when the first is invalid;
- the README line, and the intake comment, that sent main's cards to the first peer;
- a decisive count of `true` is refused (in the heavy result and the peer note);
- a notice names a card in ASCII digits only;
- `queue_schema.py`, `rerun.py` and `peer_note.py` refuse a flag given last, or one followed by another flag, with
  status 2;
- a title with any separator `str.splitlines` knows is refused;
- a card file named `(strays).json` is a stray;
- `--at --write` is refused, and so is an `--at` that is no time;
- a relay ledger date of the right shape that is no date is the row's problem, not a crash.

**Reader B:**
- `read_landing` refuses a card or slug that is not text, and any prepared file that is not UTF-8;
- a landing written again on main as it stands rechecks "landed already" and the settlement;
- the record's SPLIT words are held to the verdicts derived again;
- **the landing tool's exits:** 0 ready, 1 refused, 2 a usage error, 3 the lock (it was 2 for both), and the usage line
  names `--lock` and `--suite`. Two tests of the landing tool changed with this, each with a dated note.
- a ledger's name is its round once, in ASCII digits (`ROUND_01.json` is refused), and the measure passes a stray name
  by instead of crashing;
- both review gates fail closed when the last anchor does not resolve;
- PRACTICES says the review fires at the 40th merge.

**Not done:** both readers end with "the rules no test guards", which names no rule. If B2021's readers listed them
elsewhere, send me the list.
