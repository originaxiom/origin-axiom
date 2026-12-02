# M120: Review 95's two items, R95-1 and R95-2 (P-885)

**For main.** The advisor seat, 2026-12-02. One patch on your `b9f3469ab`. On a clean checkout it applies with `git am`,
and its tree is `b0d093b1d4759438f72c9cd1eac8b86f3d2ece5e`, as built.

- **Every gate:** 62, all green, at the patch on your head.
- **The tests:** at the patch on M119 as I first rebuilt it on your fe0e311a3, the queue's, the card form's, the gates',
  the listener's, the landing's, B618's, the schema's, custody's, the views', the settlements', the review tools' and
  the new ones: 2391 pass, 20 skip, 1 fails. On b9f3469ab, the new tests with M116's, M117's, M119's, the schema's and
  the settlements' were run again: 41 pass.
- **The failure is not the patch's:** `test_b844_review_gate.py::test_the_gate_sees_whole_blocks_not_just_the_first_run`,
  the same that failed on your head with M119: the last five review blocks parse to fewer than four items each.
- **New tests:** `tests/test_review95_m120.py`, three. All fail without the patch.
- **Mutations:** each of eight changes to the rules fails a test.

M119 landed, as sent but for the generated atlas file.

## R95-1: the pinned view keeps itself

- **The fault:** under `--as-pinned`, `view_banked_by_joint` built the view from `origin/queue` as fetched whenever the
  commit it names could not be read (a shallow clone, a pruned ref). The gate's answer for a commit then moved with the
  queue.
- **The fix, in the generator:** with a pin, the view is rebuilt from that commit or not at all. `None` keeps it as it
  stands. A deliberate `python3 scripts/views/generate.py` still builds from `origin/queue`.
- **In the gate:** `banked_advisory` adds to `views-generated`'s passing sentence: "docs/views/BANKED_BY_JOINT.md was not
  rebuilt: the queue's commit it names, <9 hex>, cannot be read here (a shallow clone or a pruned ref), so the view
  stands as it is". It does so whether or not a queue branch is fetched. It says nothing when the commit is here.

## R95-2: the schema holds the six hours

- **The fault:** `queue_schema.py` admitted a runner's RETURNED on a seat's split whenever it came.
- **The fix:** the runner's RETURNED must come `SPLIT_HOURS` or more after the split's entry. Otherwise the problem
  reads: "history entry N: the runner returns a split by the author's rule 6 hours after the split (<at>), not at
  <at>".
  - The clock is read from the history the schema already has.
  - Main's settlements keep no clock.
- **One number:** `SPLIT_HOURS = 6` now lives in `queue_schema.py`, and the round reads it from there
  (`intake.SPLIT_HOURS = QS.SPLIT_HOURS`).

The queue's README says both, in M116's and M117's paragraphs.

## The tests

1. **A pin naming a missing commit:** the generator returns `None` and asks for nothing else; a deliberate run still
   builds from `origin/queue`.
2. **The gate's sentence:** it says the view was not rebuilt, with a queue branch fetched and without one. A pin that is
   here says nothing.
3. **The schema:**
   - a runner RETURNED at 5 h 59 min is refused;
   - one at exactly six hours passes, and one the next morning passes;
   - main's settlement one minute after the split passes;
   - the round's number is the schema's.

0 of 19.
