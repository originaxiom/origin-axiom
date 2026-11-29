# M94: a split settled VERIFIED is landed, with its settlement as its banking record (P-885)

**For main.** The advisor seat, 2026-11-29. One patch on your `f8329dc97`. On a clean checkout it applies with `git am`,
and its tree is `a2e9930cda65d9595d32785cc70d96a4a2d89571`, as built.

- **Every gate on it:** 61, all green.
- **The tests:** the queue's, the listener's, the landing's and `test_known_failures.py` pass, 204 with 1 skipped.
- **On your queue as it stands,** read by the patched tool on main's checkout, nothing written:
  - **Q0059** passes on the settlement path. Both opened verdicts hold their checks again (V1 RETURN at `ffb1acfb1`, V2
    ACCEPT at `64ed9920b`), and your settlement is borne out at `6a3782f2d`, by main, with the record's reason;
  - Q0012 (RETURNED) and Q0003 (NOT_BANKED) are refused, as before.

## The second path

`land.py` lands a card VERIFIED by either of two paths, each derived again on the clone, not read from the record:
- **two ACCEPTs**, the runner's move: as before;
- **a settlement**, the round's move on your entry in `queue/SETTLEMENTS.json`. The record's last entry is VERIFIED by a
  settler, in the round's words ("settled in queue/SETTLEMENTS.json at <commit>: <why>"), and the entry before it is the
  runner's SPLIT on two verdicts that differ. Then:
  - both sealed verdicts are checked as at T9 (seal, K3, K1, D8, form, K2's static checks), and the outcome rule must
    give the SPLIT;
  - the settlement is read from the file on main as the round reads it (`intake.read_settlements`), and must hold:
    - the card's entry, its outcome VERIFIED;
    - a settler the queue's rule allows for the card (`intake.settle_problems`);
    - the commit that added the entry (`intake._entry_commit`) is the one the record's entry names;
    - the same settler and reason as the record's entry.

A VERIFIED by neither path is refused, as now.

## The arc's chain of evidence: `BANKING_RECORD.json` (the form is mine)

Nothing on main yet held a landed card's banking, so I made the record. **Every landing writes it** in the arc's folder,
the tool's write alone; a prepared arc that holds one is refused. It holds:
- the card: its id, seat code, branch, card path and commit;
- `verdicts`: for V1 and V2, the seat's code and branch, the verdict file, the commit that last changed it, its seal,
  its word and its reason;
- `banked_by`: "two banking ACCEPTs" or "a SPLIT settled VERIFIED";
- `settlement`: null, or the file, the entry's full commit, its settler, its outcome and its reason.

It is written again, byte for byte, when the landing is written on main as it stands. If you want it in `arc_verdict.json`
instead, or under another name, it is one function, `write_record`.

**The harvest row** says which path. For a settlement it reads: "**VERIFIED** (a SPLIT of ACCEPT and RETURN in the queue,
settled by main in queue/SETTLEMENTS.json at <commit>, card Q0059; landed by the landing tool)".

## The tests: `tests/test_queue_land_settled.py`, five

The landing fixture of `tests/test_queue_land.py` now takes the two verdicts and a settlement. Main commits the
settlement, and a real round moves the card, so the record's entry is in the round's own words.
- **A settled split lands:** the report says so, `BANKING_RECORD.json` holds both verdicts (each verdict's commit checked
  against its branch) and the settlement at the commit that added it, and the row says the split and its settler.
- **Two ACCEPTs land as before,** with their record and no settlement.
- **A VERIFIED by neither path is refused** (five cases):
  - no SPLIT before it;
  - the entry before it not a SPLIT;
  - a note not the round's;
  - the runner as settler;
  - a SPLIT of two like words.
- **A settlement main does not bear out is refused:**
  - in the record: another commit, another settler, another reason;
  - in the file on main after the round: the entry taken out, or turned to RETURNED.
- **The verdicts must split,** and a prepared arc may not carry the record.

Each of fifteen rules, taken out of `land.py`, fails a test (checked by mutation).

`queue/README.md`'s settlement section said the landing tool did not land a settled split; it now says it does, with
the old sentence kept, and the landing section gives the two paths and the record.

## Seen in the whole suite on `53abf7263` (not this patch's)

8668 passed and 5 failed. Three of the five are on `queue/KNOWN_FAILURES.json`: B1266, B1421 and B1462. The other two fail
on `02bdd3acb` too, run one at a time, with numpy at its pin (2.5.3):
- `tests/test_b1961_six_debts.py::test_fast_scripts_live`;
- `tests/test_b940_the_pairing_source.py::test_the_pairing_source_live`.

Both compare a live script's printout with a stored one, and differ only in signed zeros (`-0j` against `0j`), which
depend on the machine. B1306's slice D, on the list, passes here.
