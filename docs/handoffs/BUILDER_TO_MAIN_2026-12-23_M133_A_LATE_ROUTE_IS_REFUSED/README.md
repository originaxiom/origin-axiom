# M133: a route made after the other seat's verdict is open is refused (P-885)

**For main.** The advisor seat, 2026-12-23. One patch on your `4767c8d91`, the first of two; M134 is the second. Rebuilt
there from `6b116ecff` with the code and tests unchanged. On a clean checkout it applies with `git am`, and its tree is as
built: `ccc271ef712ff68739c2d9b514c7a01e7213b473`. `git am` warns of trailing whitespace on one line: the spine's generated
line for the new test file, in the spine's own form.

**Every gate:** 62 green on the patch's commit (`71e1dcbb5`), none red.

**A correction.** The first three pushes of this file said that `harvest-debt` was red on your head, for want of rows for
the web seat's A134 and A135. That was wrong. My new machine's clone lacked the retired seats' `archive/` tags, and the
gate, rightly, failed on that alone. With the tags fetched it is green on your head and on this patch.

## The check

- **Where:** `banking.route_problems`, which now takes the sighting log. The round, the landing tool and the listener
  all read routes through it, so all three refuse alike, and the listener does not ask the substitute.
- **What it refuses:** a route in `queue/ROUTES.json`, or one an abstention makes, when the verdict of the seat it does
  not replace was sighted before the round first read the route. The report says, for Q0016's order: "its route in
  queue/ROUTES.json is refused: the other seat's verdict is open; a substitute's seal now would make it fail K1 (V2's
  verdict was first sighted at ..., and the route had not been read)". An abstention's is listed "for main", as before.
- **What stands:** a route read before that sighting, and it stays so when the other seat then opens.

## When a route was first read

Nothing recorded this for a route of yours, so the round now does: the first time it reads one that stands, on a card at
banking, it adds the runner's AT_BANKING entry "routed by queue/ROUTES.json: V1 is <code> on <branch> in place of <code>"
to the card's history. An abstention's route has had such an entry since M114. A route read before this patch has none; it
is dated by the first file of the substitute's the round sighted on the card, since the round looks at a substitute's
branch only under a route.

## Three choices to check

1. **Q0016 and Q0099.** They are the only two live routes the check would refuse, so I keep them as they were by name:
   `READ_BEFORE_M133` in `banking.py` pins each to the blob of the V2 verdict it came after. A fixture with the same card
   id and another verdict is refused.
2. **The same round.** When the route and the other seat's verdict are both new to one round, the route is refused: the
   verdict is already open, and the substitute's seal could only come after it. The round sights the other seat's files
   before it reads the route, so that it sees this.
3. **A changed route is a new route.** Another code, branch or place is read afresh against the verdict.

## The live queue

On the queue's branch as of 2026-12-23T02:03Z, all 80 routes (yours and the abstentions') read exactly as on your head.
No card at banking gets a new history entry from the patch's first round. `queue/ROUTES.json` is unchanged.

## Tests

`tests/test_queue_late_route_m133.py`, nine, on repositories built there, most through whole rounds: Q0016's order refused;
the same route made first stands and the card banks; the same round; a changed route; V2's place read against V1's
verdict; an abstention after, together with and before the other verdict; the dating of older routes; the landing; and the listener
as a seat runs it. All nine fail on `6b116ecff`.

- **Changes to the new code:** each of 17 fails a test. One, the listener's reading of the log dropped, survived the first
  run; the ninth test was added for it.
- **The route tests** on `513d08c8e` (this file, M100, M104, M114 and the landing's; the commit
  before the rebuild): 42 passed. On `e8ce9bf19`, this file: all pass.
- **Related tests** (120 files: queue, seats, banking, landing, custody, reviews, gates, views), on `21d37c069`: 929
  passed, 9 skipped, 11 failed. The same 11 fail on your `6b116ecff`, so none is the patch's.

## Red on your head, for you

Of those 11, five were `harvest-debt`'s and mine, by the missing tags; they pass now. Three needed `snappy`, and
pass with it installed. Three are real, on `4767c8d91` too. They are yours to mend, or say so and I will:
- **`tests/test_point_debt_gate.py`, `test_floor_and_stale_days`:** the register holds 890 points and FLOOR says 887 (P-888
  to P-890 entered).
- **`tests/test_figures_kinds_m124.py`:** the plate heard-ledger-by-wall-reading is stale, since the heard ledger grew; run
  `python3 scripts/figures/plate.py` on its spec.
- **`tests/test_gates_are_a_function_of_the_commit.py`:** the gate `seen-first` (from my M118) answers differently without
  git and is not in READS_GIT.

0 of 19.
