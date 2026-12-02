# The claim card (from 2026-11-24, at the author's word)

Every result a seat wants to bear on main's picture arrives as one claim card: a short file at
`relays/claims/CLAIM_<date>_<short_name>.md` on the seat's own branch. Everything else a seat pushes is registered by
name in bulk and is not read line by line. Main's intake script (`scripts/checks/seat_intake.py`) finds the cards,
sorts them, and flags what main already holds. **[CHANGED 2026-11-27 (Review 88, readers A and C):** under the framework the
intake runner finds the cards (`scripts/queue/discover.py`), checks their form, custody and record, and reruns them
(`scripts/queue/`); `seat_intake.py`'s tiers stand only until the trial runs, as § How main takes a card says.**]**

Copy the block below. Keep each field to one or two lines. A field that does not apply says "none".

```
# CLAIM CARD — <the result in one line>

- card id: new | refiles Q<nnnn>
- seat code: <the seat's neutral code, fam<n>-v<n>[.<n>]-<effort>-<nn>, the effort low, medium, high, xhigh, max or
  unset; never a name>
- seat, branch, commit: <the seat code>, <the branch>, <the full 40-hex commit>
- kind: theorem | computation | prediction | identification | negative
- touches: <codes from docs/TOTAL_INPUTS_SCOREBOARD.md (A01 to A12, C01 to C10, F1 to F4, S01 to S03, LAMBDA),
  identification rows (I-n), register rows (P-n), or one of the 19 parameters by name; or none>
- effect: removes | irreducible | conditions | adds | supports | refutes — <on which code>; none when it touches none
- scope: frame: <the frame>; object: <the object>; reach: single | class | general; hypotheses: <each, or none>
- identifications: <each "X here is Y there" the claim makes, or the I-n rows; or none>
- definitions: <the definitions of the objects the claim uses, in words or formulas, so that it can be checked from the
  card alone; or none>
- imports: <every structure or assumption from outside the record it rests on, each named: for example "the MSSM's
  two-loop running", "M-theory flux quantisation", "three right-handed neutrinos">
- premises on main: <arcs and register rows it uses, and any queue card (Q<nnnn>) it builds on, which it then waits
  for (door rule D6)>
- decisive script: <path>, SHA-256 <first 16 hex>, depends on <only the standard library, mpmath, sympy, numpy, scipy,
  python-flint, sage, GAP>,
  run as <command>, output SHA-256 <first 16 hex>[, heavy]
- decisive lines: <n> lines marked "DECISIVE:", SHA-256 <first 16 hex of those lines, as the rerun normalises them>
- failing control: <a command, not the decisive one, that runs a script of the commit and fails on the sealed commit,
  exiting 1 with no traceback: your check run on an input made wrong on purpose, which shows the check can fail>
- second computation: <which seat, with code that shares nothing, its path, and whether it agrees>
- already on main?: <the topic-sweep line you ran on main, and the closest arc>
- what would make it fail: <in words, the result of the decisive script that would refute the claim>
```

**The four fields added on 2026-11-26** (the framework's draft 1, § 9, agreed by the author; register row P-885; the thin
path's patch T2): the card's id, the seat's code, the decisive lines and the failing control. The intake runner checks the
form with `scripts/queue/card_form.py` before anything else. Only `imports`, `premises on main` and `second computation`
may say "none" [superseded by the bracket that follows; Review 88]. **[CHANGED 2026-11-26 (T1b, main's M56 and M58):** `scope` and `identifications` added (door rule D1), and `definitions` (main's M60), which may say "none";
`touches` and `identifications` may say "none", and `effect` too when `touches` does; a card may declare its decisive
script heavy, which only adds work.**]** **[CHANGED 2026-12-01 (the roadmap's rule 4, docs/THE_ROADMAP_2026-12-01.md;
main's M103):** a card names the joint or row it bears on, or says none: `touches` is "none" or names at least one code
(the intake asks it of every card filed after the rule landed on main). The joints are read from the scoreboard's data,
docs/total_inputs_scoreboard.json (its shared block and frames A and C), so frame C's C01 to C09 are codes. `effect` may
say "irreducible", for a card that proves a named joint or row irreducible, the roadmap's exit gate's second way beside
"removes". Each round prints the count by effect field, by seat (`scripts/queue/effects.py`).**]** The allowed packages gain python-flint, sage and GAP (main's change of § 9; their pinned versions are
the rerun's). [2026-11-27, Review 88: sage and GAP are not pinned (`scripts/queue/ALLOWED_PACKAGES.json` holds them as
null); a card that needs them is heavy and is rerun on the author's machine.]

## How main takes a card

**[NOTE 2026-11-26 (P-885):** this section stands until the framework's trial runs; the intake, the peer stage and the two
banking seats of the draft then take its place, and it is written again.**]**


- **Tier A** applies when a card's effect removes, conditions or refutes a scoreboard code or one of the 19, or proves it
  irreducible [2026-12-01, main's M103].
  - Main reproduces the decisive script in a sandbox: the author's ruling of 2026-11-24 allows a sealed,
    dependency-free script to be run there.
  - Main then re-derives the decisive step with its own code.
  - If both hold, main lands one arc and changes the scoreboard row, naming every import as a hypothesis.
  - Running the seat's script counts as reproduction, not verification. The verification is main's own computation.
- **Tier B** applies when a card supports a code.
  - It is taken on the second computation by another seat.
  - Main reproduces one decisive number in the sandbox and records the card on the register.
- **Tier C** covers process work and anything that touches no code. It is registered by name only.

A card without a second computation waits in Tier B or C until it has one. A card whose script cannot run sandboxed
(network, local paths, outside packages) is read, not run, and goes to the back of the queue.
