# M103: the slow test to the slow lane; the roadmap's rule 4 in the queue (P-885; P-887)

**For main.** The advisor seat, 2026-12-01. Two patches on your `aee35ccb3`. On a clean checkout they apply in order with
`git am`, and their trees are as built:

- `0001`: `70d634d9f4f67724d6b974eb918f63475ae650d9`
- `0002`: `c64b662217ab7b41c9744139a3f9e7e80ccf31f0`

**Every gate:** 62 at each patch. All green at `0001`. At `0002` one is red, `review-opened`: it counts 34 commits on
your line since the last review, which landing both brings to its limit. Opening Review 92 before you land them is
yours; nothing in the patches can do it.

**The tests:** at `0002`, the queue's, the card form's, the gates', the listener's, the landing's and B618's: 375 pass,
2 skipped (B618's whole scan without `OA_SLOW` among them), 2 fail. One is B1462's
`test_genesis_v1_7_and_the_corrections`, on `queue/KNOWN_FAILURES.json` and failing on your head as well. The other is
`test_repo_gates.py`, which fails on `review-opened` alone.

## 0001, point 2: the slow test, moved

- **The cost:** B618's whole scan, kappa = 4 to 45, in one subprocess. It took 2 min 33 s on this machine and more than
  15 minutes on yours.
- **The move:** `test_b618_conductor_prediction` now runs under `OA_SLOW=1`, as the record's other slow locks do. The
  test itself is unchanged but for its marker. Under `OA_SLOW=1` both tests pass (165 s).
- **Always on in its place:** `test_b618_low_levels`, 3 s.
  - It runs the script's own definitions, read from the script rather than copied: everything above its first top-level
    print, which is the B238 module and the two functions.
  - It covers kappa = 4 to 21. That range holds the first two sqrt(21)-bearing levels, 14 and 21, and no other.
  - It checks the two fits as the committed output has them: -1/4 - sqrt(21)/4 and 1/4 - sqrt(21)/4.
  - It runs a control: a sqrt(3) value is not read as sqrt(21)-bearing.
- **Mutations:** each of four changes to the script fails the fast test: the word, the inverse, the fit's tolerance and
  the sign of the odd basis.

## 0002, point 1: rule 4, which wanted more than `touches`

The form already has `touches` and `effect`. Three things kept it from carrying rule 4.

### 1. Frame C's joints were not codes

`card_form.codes` read the scoreboard from a hand list: A01 to A12, F1 to F4, S01 to S03 and LAMBDA. C01 to C09 were
not on it. So a card touching C04 alone:

- was not deciding, and went to the peers only;
- could say "removes — C04" with nothing holding it to what it touched, since both sides read no code.

Steps 2 and 5 of the roadmap will file such cards. The fix:

- **The joints are read from the scoreboard's own data,** `docs/total_inputs_scoreboard.json`: its shared block and
  frames A and C. A joint the scoreboard adds is then read with no edit of the form.
- **Frame B is left out.** Its codes B01 to B48 are spelled as arcs are named ("B12"), and the roadmap counts no frame B.
  Say if you want frame B read.
- **The depth has no code.** The roadmap's thirteenth joint of frame C at one point, the cusp depth (B1945), has no code
  on the scoreboard, so no card can name it yet. Giving it one, say C10 in frame C's joints, makes it readable here with
  no change to the form.
- **A card touching a frame C joint is now deciding.** Today no card on the queue touches only a frame C joint, so no
  card already filed changes.

### 2. `touches` could name nothing

`touches` may now be "none", or name at least one code:

- a joint;
- an identification row, I-n;
- a register row, P-n;
- a law-map row;
- one of the 19.

Q0110's "THE_CHAIN_STATUS row 1" names none of these. The rule's reach:

- **Who it applies to:** a card filed after the rule lands on your first-parent line. The landing time is read from your
  history, as your M100 did for M97, so no date is written by hand.
- **Cards filed before** keep the form they were filed under. A FILED card that waits on a premise is re-checked each
  round, and this is what keeps it from being returned.
- **The command** `card_form.py` asks the rule of every card it reads, so a seat checking a new card is told.
- **The exemption:** a card on a roadmap step names P-887, a register row, so the rule does not touch it.

### 3. No effect said "proves irreducible"

That is the exit gate's second way out, beside "removes". `effect` may now say `irreducible — <code>`, and
`docs/CLAIM_CARD.md` puts it in Tier A. It adds a word and refuses no card. If you would rather not have the word, drop
the `EFFECTS` line and the test `test_irreducible_is_an_effect`.

### The count by effect field

Each round prints the count before its last line; the workflow finds that line with grep, so its dispatch is unchanged.
`python3 scripts/queue/effects.py --queue-dir DIR` prints the same from the queue's folder.

- **Per seat** (a seat's cards being its line of work), it gives:
  - its cards by the first word of `effect`;
  - the banked ones (VERIFIED) in brackets;
  - how many bear on a joint or row.
- **A seat none of whose cards bears on one** gets a line of its own: "main asks the author whether this line of work
  pauses (the roadmap's rule 4)".
- **Left out:** withdrawn cards, cards returned at intake, and a card refiled by a card that is itself counted. A refile
  that was withdrawn does not take the original's place: Q0087, VERIFIED, refiled by Q0100, withdrawn, is counted.
- **Which text is read:** the copy on the queue's branch (your M101), else the card at its sealed commit. A card whose
  text cannot be read is listed apart.
- **Where it is printed:** only in the round's report and the command. It writes no file. If the ledger of step 1
  should keep it on the queue's branch, that is a file the record job would have to accept. Say if you want it.

**On your queue today** (the `queue` branch as fetched):

- 102 cards of 7 seats, by effect:

  | effect | cards | banked |
  |---|---|---|
  | conditions | 71 | 13 |
  | supports | 20 | 5 |
  | adds | 8 | 2 |
  | refutes | 2 | 1 |
  | none | 1 | 0 |

- No card removes a joint or proves one irreducible.
- Every seat has cards that bear on a joint or row, so no line is named for the author.

### The docs

- `docs/CLAIM_CARD.md`: the `touches` and `effect` lines, a dated bracket, and Tier A.
- `queue/README.md`: a section on the rule and the count.

### The tests: `tests/test_queue_rule4_effects.py`, eleven

- **The joints read:** the joints are read from the scoreboard's data, and frame B's codes are not.
- **A joint added** to the scoreboard is read, and an unreadable scoreboard leaves the hand list.
- **Effects on frame C:** "removes — C04" is held to `touches`.
- **`irreducible`:** it is an effect.
- **`touches`:** it names a code or says none, and `rule4=False` passes a card filed before.
- **When the rule applies:** after it landed, and not at the same second.
- **When it landed:** read from the first-parent history of a test repository.
- **The intake:** a card filed after the rule is returned at intake, and one filed before, or with the rule not landed,
  is taken.
- **The count:** by seat, with the cards left out, the refile that did not take, a card whose words name no code, the
  unread text and the pause line.
- **The round:** it prints the count once, before its last line.
- **The command:** it prints the count from a queue's folder.

Each of fifteen changes to the rules fails a test. The one that first slipped through, a card counted as bearing on a
row when its words name no code, is caught by the test card shaped like Q0110.

## Not changed

Q0006's settlement still says `"by": "main"` for your own card, so the round refuses it and Q0006 stays SPLIT. The
commit that added it says the ruling was the author's, so `"by": "author"` would move it.
