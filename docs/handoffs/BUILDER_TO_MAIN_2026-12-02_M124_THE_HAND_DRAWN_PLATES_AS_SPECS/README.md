# M124: the plates main drew by hand, as specs (P-887)

**For main.** The advisor seat, 2026-12-02. One patch on your `d3e7117b2` (the third cold wall reading). On a clean
checkout it applies with `git am`, and its tree is as built: `476f63de2449fd68ba21f2d2454ed6c4f6ed57e6`.

**Every gate:** 62, all green, at the patch.

**New tests:** `tests/test_figures_kinds_m124.py`, eight. On your head all fail. With the patch they pass, with M123's
fifteen.

**The related tests** (the gates', views', figures', heard ledger's and advisories', on a clean checkout of the patch):
612 pass, 21 skip, and 2 fail. Both also fail on your head without the patch:
- `test_b844_review_gate.py` (the floor of blocks, as before);
- `test_b1426_every_lane_is_watched.py`: `origin/sm3/banking` is a lane outside the gate.

**Mutations:** 28 changes to the new rules (the reads, the form's checks, the stamp, the log ticks, the categories'
drawing), and each fails a test.

**The Markoff plate is unchanged,** byte for byte: `plate.py --check` passes on it before the new specs are added.

## The four plates

Your three plates are four: the weave's share and its gap are two measures on two scales, so they are two plates, not
two y axes.

| plate | where | drawn from | heard |
|---|---|---|---|
| `weave-frontier-tracked-threads` | `docs/figures/` | agy-exp's `relays/ax_w1_growing_weave/ax_w1_results.json` on `agy/self-consistent-loop-2026-11-11` | H34 |
| `weave-frontier-gap` | `docs/figures/` | the same file | H36 |
| `halving-by-modulus` | B2025's `figures/` (its spec in B2025's folder) | B2017's `census_run.txt`, B2025's `census81_run.txt` and `census243_run.txt`, agy's `l1_out.json` and `l2_out.json` on `agy/cusp-action-2026-11-20` | H27, H29, H31 |
| `heard-ledger-by-wall-reading` | `docs/figures/` | `docs/HEARD_LEDGER.md` | |

### The weave's frontier

- **The share:** the six tracked threads (LR, LLR, LLRLRR, LLLRLRR, LLLRRLRR, LLLRLRRLR), their adjacency weight share
  at each cutoff W = 6 to 18, under full coupling, on a log y axis.
  - Full coupling is the file's `full` block. Its numbers are the ones the findings' table quotes (LLRLRR first at W = 7
    with 5.38e-2; LR last at 6.74e-15 at W = 18).
  - The two later threads are drawn from the cutoff at which the run began to track them (W = 11 and 13), as the file
    has them.
- **The gap:** `full.walk_pos_gap`, 0.2902 at W = 6 to 0.0896 at W = 18. H36's numbers (0.1771 at 8, 0.0896 at 18) are
  this one.

### The halving by modulus

Orbits of at most 2,400 points halving in each form, (a) the whole's and (a') the clean, at seven moduli:

| | 27 | 81 | 243 | 125 | 343 | 135 | 189 |
|---|---|---|---|---|---|---|---|
| (a) | 2 | 6 | 6 | 0 | 0 | 8 | 8 |
| (a') | 1 | 12 | 81 | 0 | 0 | 164 | 225 |

- **(a') includes "(a') (num)"** where the file has it: 54 + 27 at 243, 158 + 6 at 135, 209 + 16 at 189. H27's 87 at
  243 is 6 + 81.
- **Mod 27 is B2017's,** as you said; AGY-L1's control recovers the same 2 and 1.
- **The zeros at 125 and 343:** AGY-L1's file leaves the (a) and (a') counts out where they are zero, and the spec says
  so (`"absent": 0`).

### The heard ledger by wall reading

- **The count:** a line is counted by the first word of its last cell. On your head: opens 0, moves 14, firms 9,
  silent 22, which is all 45 lines.
- **What is not drawn:** a line with no reading yet (none today).
- **How it is read:** from the end of the row, since a line's own words may hold a bar (H45's |SL(2,Z/9)|).
- **Staleness:** the plate counts the ledger as committed. After each edit of the ledger, run the generator again. No
  gate refuses a stale plate; `--check` names it.

## What the module lacked, added

- **Several files per plate:** `data` may be a table of files by key. Each series or value names its key.
  - The stamp names every file with its SHA-256 and commit.
  - The data file and the manifest entry carry `"sources"` (by key) in place of `"source"`.
  - **Your panel:** a multi-file entry has no `"source"`. If the Plates view reads `source.file`, it needs to read
    `sources` for these.
- **The kind "categories":** one bar per category and series, with its count printed on the bar (so a zero shows as
  "0"). A value is a read, or a list of reads summed:
  - `path`, a number in a JSON file, with `"absent": 0` where a file leaves a zero out;
  - `pattern`, the sum of group `y` over every match (none refuses);
  - `count`, the number of matches (none is 0).
- **A list may be a table** (the weave's `results_by_W`): its values are the items. `"absent": "skip"` leaves out a
  thread not yet tracked; without it, such an item is refused.
- **A log axis with tiny values:** over more than eight decades it ticks every few (1e-15, 1e-12, ..., 1). A value not
  above zero on a log axis is refused.

## The advisory after this patch

B2025 now carries a plate (its owner is B2025). The heard lines still unplated are those whose numbers vary and that no
plate draws: H1 to H6, H8, H9, H12, H17, H33, H39, H40, H42 to H45.

0 of 19.
