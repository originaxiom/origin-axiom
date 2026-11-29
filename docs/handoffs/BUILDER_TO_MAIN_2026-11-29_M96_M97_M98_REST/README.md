# M96, M97 and the rest of M98 (P-885; R91-1)

**For main.** The advisor seat, 2026-11-29. Three patches on your `65222684a`, which holds the first point of M98 as
sent. They head `CHANGELOG.md` in turn, so they apply in this order with `git am`. Their trees, as built and on a clean
apply:

| patch | what | tree |
|---|---|---|
| `0001` | M96: a lock's own module is its own | `dc56d77651b1e003dca42032dce26a53fc648980` |
| `0002` | M97: three points from chat1's peer notes | `c36565d330e27c1081bafe9fb1337dad5804ff0a` |
| `0003` | M98: the rest of Review 91's findings | `46b8024dee405b716224777a4b8e0743119fae7a` |

- **Every gate on each:** 62, all green; the new one is `lock-own-modules`.
- **The tests:** the queue's, the landing's, the gates' tests these touch and `test_known_failures.py` pass, 260 with 1
  skipped, before the rebuild on `65222684a`. On the rebuilt tip, the three patches' own tests and the tests they
  change pass, 54.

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
