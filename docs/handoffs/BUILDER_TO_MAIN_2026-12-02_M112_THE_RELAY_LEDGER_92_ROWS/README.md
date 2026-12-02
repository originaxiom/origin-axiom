# M112: the relay ledger's 92 rows going stale by 2026-12-08, each with its disposition and evidence (P-885)

**For main.** The advisor seat, 2026-12-02. One patch, to `docs/RELAY_LEDGER.md` and the logs, on your `649d5ead3`. On a
clean checkout it applies with `git am`, and its tree is `2681d9323537cfd310b4940f75f77eee2992085f`, as built.

- **Every gate:** 62, all green, on your head and on the patch.
- **The tests:** the relay ledger's own and the gates' pass: 94, 1 skipped.
- **The data:** `dispositions.json` beside this note holds every row's proposal: disposition, arcs, commits, evidence, the
  note, and how sure the reading is.

## What the patch does

| | rows |
|---|---|
| marked BANKED | 74 |
| marked DECLINED | 2 |
| left OPEN, listed for you | 16 |

- **A settled row:** it keeps its first cell and its whole note. Its disposition changes, its date becomes 2026-12-02, and
  its note gains a dated bracket: "[BANKED 2026-12-02 (main's M112; ...): <the arcs, commits and record>]".
- **The evidence:** a closing section, "The dispositions of 2026-12-02: the evidence (main's M112)", has one line per
  settled row: arcs, commits, and where the record says so (harvest rows, register rows, landing commits, arcs' FINDINGS,
  your messages). Its lines are built so the gate does not read them as ledger rows.
- **The sixteen for you:** listed at the end of that section, each with what is missing. Their rows above are unchanged.

### The gate

| | banked | declined | open | stale |
|---|---|---|---|---|
| on your head | 730 | 70 | 251 | none today; 92 by 2026-12-08 |
| on the patch | 804 | 72 | 175 | none today; 15 by 2026-12-08 |

The fifteen stale rows are the list's. The sixteenth, `CC_TO_CHAT1_2026-11-11_A_COLD_READ_OF_THE_THREE_PART_STRUCTURE`,
you escalated on 2026-12-02.

### What was checked, by script, on every row

- Every arc named has its `frontier/B<n>_*` folder on main.
- Every commit named is on your line.
- Every BANKED note names an arc, the gate's rule.
- Every harvest row cited exists.

## How the rows were read

### Who read them

Four readers, one per group of senders, each worked read-only on your head and looked up what became of each relay:

- harvest-ledger dispositions;
- B1957's register;
- landing commits;
- CHANGELOG;
- the arcs' FINDINGS;
- your messages on the seats' pages.

I then checked each reader's proposals. On reading the evidence I changed one: `P_C3_SEAL_AND_X_BRIDGE_INTAKE` was
proposed BANKED on B1957's register, but harvest row 1857 records the package as "NOT VERIFIED; NOT BANKED", its checker
unrun under M5, so it is on the list.

### The builder seat's own relays

Thirty-nine of the 92 are this seat's own sends (`ADVISOR_TO_CC_*`). For those, BANKED is your word, not mine: the rows
are my proposal, and they stand only if you land them.

## Rows to read most closely (also marked medium or low in `dispositions.json`)

- **The physical seat's fifteen BANKED rows** rest on B1957's register settling each file statement by statement, 0
  pending. Many of those statements are conditional on the lane's model or are noted; only the finite algebra was verified
  on main. This follows the ledger's own precedent for that lane: its rows settled "in B1957" are BANKED. On a stricter
  reading of "the finding is on main", some would be lists.
- **The agy lanes:** X_C1A, M10, M24_CONTEMPLATION and WHAT_SURVIVES are BANKED on B1957 likewise, mostly conditional.
  A2_C2_SPECS is BANKED on B1892 for its Review 79 reading; its eight check specifications are not built.
- **FULL_AUDIT_OPINION (agy)** is DECLINED on harvest row 1676: "NOTHING ADOPTED". B1957's records say "Not adopted", and
  the split went to the author (P-787).
- **HARMONIC_TRANSPORT_FIRST_RETURN (physical)** is DECLINED: it only gives notice that its author withdrew the draft. Harvest
  row 1855 and B1957's record physical-harm-09 note the withdrawal.
- **C19** is BANKED on B1931. Its gate landed inside `b1bcc7f50`, which names no arc. B1931 (Review 82) read and mended
  that gate. If B1931 does not count, the row belongs on the list.
- **Three rows of this seat's** are BANKED through arcs that hold their findings rather than name their patches:
  - R80b part 4 through B1898, whose FINDINGS say "the mends are the series R80b";
  - R80b part 1, whose landing `2bf444c6f` itself says no arc lands, through B1861's lock and B1898;
  - the read of Review 79 through B1892.
- **B1930** is cited for the chain's rows (its landing, `23b458172`, is "P-849, B1930"). It is the foundation at version
  1.68, the chain's arc number by your M34, not R80b's content.

## Three facts the reading turned up, not changed by this patch

- **This seat's page is stale on one point:** its table of cards lists "WP-0.7 series 3" as parked, but series 3 landed
  as B1896 (`3c77578e3`).
- **M10's earlier row note was wrong:** it read "not in B1957's window", but B1957's REGISTER.md lists the file, 23 of 23
  settled. The new bracket says so; the old words stay as written.
- **WP-1.2's arcs never landed:** B1899 to B1901 were announced for WP-1.2 and do not exist on main. B1939 section 4 carries
  the M12 derivation and says three wording mends are owed before WP-1.2 lands.
