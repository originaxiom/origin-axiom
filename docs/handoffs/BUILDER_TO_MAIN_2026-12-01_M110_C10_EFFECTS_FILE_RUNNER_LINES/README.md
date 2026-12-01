# M110: C10 the cusp depth, at one point only; queue/EFFECTS.json; the runner's decisive lines kept (P-885, P-887)

**For main.** The advisor seat, 2026-12-01. Three patches on your `d10e0bd11`. On a clean checkout they apply in order with
`git am`, and their trees are as built:

| patch | point | tree |
|---|---|---|
| `0001` | 3 | `5a52d6595961e15db2343a9aa49b9ee293e52972` |
| `0002` | 4 | `5790056cc7c2648f9e840ec1e8881fde1f18689b` |
| `0003` | 5 | `fea405b957df98b84a67d4f4f4925f2ceff04ea5` |

**Every gate:** 62, all green, on your head and at each patch.

**The tests:** the queue's, the scoreboard's, the listener's, the card form's, the landing's, the gates' and B618's: 570
pass, 4 skipped. The one failure is B1462's `test_genesis_v1_7_and_the_corrections`, which is on
`queue/KNOWN_FAILURES.json` and fails on your head too.

Points 1 and 2 (the reminder kept, frame B left out) need no code.

## 0001, point 3: C10, the cusp depth, of frame C at one point only

### What changes

- **The data:** in `docs/total_inputs_scoreboard.json`, frame C gains an `at_one_point` part: a name and its joints.
  - Its one joint is C10, "the cusp depth (B1945)", CHOSEN, register B1945.
  - It feeds the frame's seven claimed rows: a value read at one point is read at its depth.
  - Its basis says it is a joint at one point only, never of the frame on the whole.
  - Nothing else in the file changes; it keeps its own layout.
- **The check,** `scripts/checks/inputs_scoreboard.py`:
  - It refuses a joint at one point that is also a joint of the frame: "frame C: C10 is a joint at one point and also of
    the frame on the whole".
  - It refuses a joint at one point with an unknown type or a feed outside the rows.
  - It counts frame C at 12 borrowed joints on the whole and at 13 at one point.
  - The headline ends "; at one point 13 (C10 added)".
  - Its selftest plants C10 among the frame's joints.
- **The page:** `docs/TOTAL_INPUTS_SCOREBOARD.md` is regenerated with an "At one point: 13 borrowed joints" table, and
  the gate `inputs-scoreboard` holds.
- **The card form** reads a frame's joints at one point as codes, so C10 is a code of rule 4.
- **The pages that name the codes:**
  - `docs/CLAIM_CARD.md` names "C01 to C10".
  - The count draft's row for frame C at one point cites C10 and the scoreboard.

### The tests

`tests/test_scoreboard_depth_m110.py`, five, four of which failed on your head:

- **C10's entry:** its id, name, type and register.
- **The counts:** 12 on the whole and 13 at one point, with C10 not among the frame's own joints.
- **C10 counted on the whole fails:** copied there, the check refuses it. Moved there, the count on the whole becomes 13
  and the test fails.
- **The page** is the data's.
- **The form** reads C10.

Each of five changes fails one.

M103's test of a joint the scoreboard adds used C10 as its example. It now adds C11, with a dated note.

## 0002, point 4: `queue/EFFECTS.json`

- **Who writes it:** the round's `write`, beside the cards' copies on the queue's branch, read from those copies.
- **What it holds:** per seat, its cards by the first word of `effect`, the banked ones (VERIFIED) apart, how many bear on
  a joint or row, and the cards whose text could not be read; and the totals.
- **Same bytes for the same queue:** it is sorted and holds no time, so a round that changes nothing writes the same
  bytes.
- **The record job:** it accepts the file with no change to the workflow, because the file stands in the round's
  manifest, which is what the record job checks.
- **When it is written:** only by a `write` given the repository root, as the claims copies are. The round always gives
  it, and tests that do not are unaffected.
- **The command:** `effects.py --json` prints it.
- **The count draft** gains a short dated section, "The count by effect field", citing `queue/EFFECTS.json`. It is your
  ledger: reword or move it as you like.

### The tests

`tests/test_queue_effects_file_m110.py`, four:

- the file's content;
- the manifest naming it, with `manifest_problems` clean;
- no file from a write without the root;
- `--json` equal to the file, and the ledger citing it.

Each of four changes fails one.

## 0003, point 5: the runner's decisive lines kept

- **On a failed count or hash:** the rerun keeps `decisive_lines`, the lines the runner printed, as printed with their
  spaces squeezed.
  - This holds for every rerun: a card's at intake, a peer's, a banking seat's.
  - A run that holds keeps none.
- **In a residual-bound comparison:** the check keeps `sealed_lines`, the sealed script's lines on the runner, beside the
  new script's.
- **Where they go:** under the rerun in `queue/checks/<card>.json`.
- **The caps:** `rerun.capped` cuts a line at 400 characters and keeps at most 200 lines, saying each cut.

### The tests

`tests/test_queue_runner_lines_m110.py`, three, all failing on your head:

- **A refused verdict** keeps its lines. The test uses a script printing a count and a three-digit minimum, as sm's
  Q0045 does.
- **A residual-bound comparison** keeps both sets of lines.
- **The caps** hold.

Each of three changes fails one.
