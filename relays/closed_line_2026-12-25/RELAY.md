# The closed line: a relay to main

*The session of the branch `cld/intelligent-fermat-4en5k8`, 2026-12-25; cut from main at `6630d727` (S309D). Started by
the author outside the listener's loop, with no page under `docs/seats/` and no seat code, so nothing here is filed as a
claim card: each result is written with a card's fields for main to lift, send back or refuse. Nothing on main was
changed. Data-free: nothing is compared with a measured value, no held-out target is computed. 0 of 19, and nothing
here changes it.*

## How each result was checked, said once

- **Expectations committed first:** `PLAN.md`, commit `a8f899fe`, before any run of the packages. What had been
  explored before it is listed in the plan.
- **Computed twice inside one session, by code that shares none:** two computations of each package (K5: one), made at
  the same time, each forbidden to open the other's folder.
- **Read hostilely inside the same session:** one reader for each package, its own expectations written before it
  opened the two folders, its own code for the lines that decide.
- **Not independently checked.** All of the above is one session of one family. No other seat has read a line of it.
  By the record's rule a second computation is another seat's; none of these counts as that.
- The scripts and kept outputs were committed (`18e99c45`) before the pages that read them.

## The results

Each statement is given as it stands after its hostile reading; the full text is the last section of each
`HOSTILE_READING.md`. The two pages of each package are kept as they were written, and their faults are listed in the
reading.

### K1. The tick done k times to be nothing (register row P-908)

- **Claim.** For G_k = < A, B, T | T A T^-1 = B A, T B T^-1 = A, T^k >: for every k it is the Fibonacci group
  F(2, k) extended by the cyclic group of order k (a proof by hand, two ways). Orders 1, 2, 24, 20, 55 at k = 1 to 5
  and **203 at k = 7**, with 1, 1, 8, 5, 11, **29** cosets of the group T generates and 1, 1, 4, 5, 11, 29 conjugates
  of T. Infinite at 6, 8, 10, 12 and at every multiple of 6, 8 or 10, each by a subgroup of finite index that maps
  onto the whole numbers, given as a table that a plain script checks. **Not decided at 9 and 11.**
- **What it does to the row.** "From seven on no end" does not stand at seven. "At three eight" stands for cosets;
  the conjugates are four. The other counts stand. "They do not fit into one another" stands for three against four
  and four against six, not for six over three.
- **Reach.** k = 1 to 12, and the multiples named. **Kind:** computation, with one theorem by hand.
- **Where.** `K1/first/`, `K1/second/`, `K1/hostile/`. Decisive scripts `464f6262873f4c00` and `5b875444a3860a61`
  (plain python); controls exit 1.
- **Fails if** an enumeration by other code gives another order at any k to 7, or a certificate's table does not
  pass its test.
- **Expectation that failed:** a certificate at k = 9 was expected and not found.

### K6. The answers at three, four and six are quotients of the group at twelve

- **Claim.** A map G_m to G_n that keeps A, B, T exists exactly if n divides m. The least k whose group maps onto
  G_3, G_4 and G_6 is 12. At the common point the turn on the state at the quarter has order exactly 12, and done six
  times it is -1; so the state at the quarter is a representation of G_12 and of no G_k with smaller k. G_12 is the
  group of the tick's space closed with an axis of order 6, on which B2064's field does not close.
- **Where.** `K6/` (the session's own remark; script `aa931b7379fb5418`, control exits 1). K1's hostile reading
  reached the first half by itself. **One computation; not read hostilely.**

### K2. Which spaces the closed runs are, and what in their shape is free

- **Claim.** Of the 42 classes of odd runs of up to eight adds, 28 have a hand. Closed along T T with the least axis,
  **23 are hyperbolic** (for each a solution of the gluing equations is enclosed in ball arithmetic, on the closing or
  on its cyclic manifold cover) and so have no free number but the unit (Mostow's theorem, cited, not proved here).
  **Five are not:** F (axis 3) flat, one length; F F F (no axis) flat, three lengths; L F (axis 2) a Sol orbifold,
  one free number besides the unit; L L L L F F F (no axis) the geometry H2 x R, two; L L L L L F (axis 2) no single
  geometry, the count not defined. A closing that is not hyperbolic has (axis) x (length of T T) at most 6: known
  mathematics. In this list the converse holds too, in one program's floating numbers; it is not a rule with room.
- **Reach.** The stated list of 28. **Kind:** computation.
- **Where.** `K2/first/`, `K2/second/`, `K2/hostile/` (the enclosures are the hostile reader's,
  `own_hyperbolic_balls.py`). Decisive scripts `ece5d683c059cffc` and `2b16a9c7108470a9`. The table is
  `K2/first/closings_table.tsv` and `K2/second/closings_table.tsv`; the two agree where they overlap.
- **A figure is owed** by the rule of 2026-12-02 (the closings' volumes against the length of T T). This session
  gives the table only; the drawing is the shared generator's.
- **Fails if** a closing of the 23 has no hyperbolic structure, or one of the five has one.
- **Resting on one program:** the triangulations are SnapPy's.

### K3. Whether the fields on a closed run have anything free

- **Claim.** On every one of the 11 odd runs of up to six adds that have a hand, closed with the least axis: the
  first cohomology of the run's group is 0 with the trivial line, the orientation sign, each kept parity with the
  turn carrying no sign, and the state's own algebra; it is 1 with each kept parity when the turn carries the sign;
  with the three directions it is the number of directions the run's turn keeps (3 on F F F, 1 elsewhere). So, to
  first order: **the state cannot be moved, the still field of SU(5) cannot be moved, and the sign of type 3 + 2 on
  the fibre cannot be moved.** The sign placed on the turn as well does move: 12 directions, 2 numbers once changes of
  frame are taken out, and the family is exhibited. The same row, by the turn alone, on 65 further runs of up to ten
  adds; an argument by hand gives it for every odd run with a hand.
- **A sentence of the plan that was wrong:** the cohomology with the three directions does not count ways to move a
  field. It is the space of the run's shadows in flat space (B2064, section 5), which the closing keeps; on the flat
  closings it is the free lengths of the cell.
- **Reach.** The list of 11 for the table; every odd run with a hand for the argument. **Kind:** computation, with
  an argument by hand.
- **Where.** `K3/first/` (Fox calculus), `K3/second/` (free ranks of subgroups and a character; no Fox calculus),
  `K3/hostile/` (counting solutions modulo primes; the fields' own matrices). Decisive scripts `499db4c61a9fcf8d` and
  `c62d1ac0110f4f0a`. 176 cells agree in all three.
- **Fails if** one cell differs under another exact method.

### K4. What can stand on a closed run (P-909), answered blind

- **Blindness.** Main's sealed answer is known here by its hash only. The branch of the seat asked blind was not
  fetched. One of the two computations displayed all of B2064's page, not only the sections the card names, and one
  sweep printed the first 140 characters of the register's row; both are said on its page.
- **Claim.** A flat field of SU(5) with holonomy g round the turn and none on the fibre goes over the closing
  exactly if the axis is an odd multiple of the run's least axis and g^(2n) = 1. At the least axes there are 3, 14
  and 42 such fields up to conjugation (no turn, a quarter, a third). **Among them the fifteen charged hands are equal
  for g = 1 alone**, and equal hands are what freedom from anomalies asks (the record's statement, computed again for
  the group left and not only for its commuting charges). The sign of type 3 + 2 along the turn goes over and is not
  free of anomalies. **The moves' own action on the five** goes over at the least axis only on runs whose count
  matrix has trace 0 modulo 5 (and some quarter turns), never on the tick or on three ticks, and its fifteen hands
  are equal on no odd run. At three times the least axis two fields have equal hands, at five times six.
- **What it does to B2064's table.** Row 7: at the least axis, and if the charged states must be free of anomalies by
  themselves, the still field is the only one left; without that demand it is one of 3, 14 or 42; at a larger axis
  one of finitely many; free only with the end open. The order of the axis is then a whole number put in. Row 6: its
  count is not changed.
- **Reach.** Every odd run with a hand, flat fields with no holonomy on the fibre but one sign along a kept parity.
  **Kind:** computation.
- **Where.** `K4/first/`, `K4/second/`, `K4/hostile/`. Decisive scripts `b7fa43a035236696` and `c778024156d89174`.
  The three lists agree line by line in all three (59 of 59).
- **Expectations that failed:** the plan expected the centre of SU(5) to survive and the still field not to be alone
  on unturned runs. Neither is so at the least axis.
- **For main:** this is to be laid beside the sealed answer and the blind answer asked of the other seat. It was
  made without either.

### K5. The three (P-904): special points on covers of the two flat closed runs. Thought, with exact counts

- **Outcome.** Every cover of finite index of the tick's crystal or of three ticks' space has 0, 2, 4 or 8 special
  points. **Six does not occur.** Half the special points is the count B2064 makes of the constant forms, and on no
  flat closed space of three dimensions whose group reverses orientation is that count three.
- **Reach.** Every finite index, by an argument; counted on every cover to index 48 and 32. Closed runs that are not
  flat were not looked at.
- **Where.** `K5/first/THOUGHT.md`, `K5/hostile/`. One exploration; the hostile reader's own count is the second.
- **Expectation that failed:** the plan expected covers of three ticks to triple the count.

## What bears on which row of the register

| row | what this folder holds |
|---|---|
| P-908 | wrong at seven (K1); cosets against conjugates at three (K1); the group at twelve (K6) |
| P-909 | a blind answer (K4) |
| P-904 | six special points never occur over the two flat closed runs; three never on a flat space (K5) |
| P-902 | what the closings are, run by run (K2); the closing keeps every shadow in flat space (K3) |
| P-903 | the moves' own action on the five is balanced on no odd run and does not go over on the tick (K4) |
| the path, item 5 | on a closed run no continuous number is left to place (`WHAT_IS_LEFT_FREE.md`) |

## Disclosed

- **The plan has two slips.** It says "eleven odd runs of up to five adds": there are ten (eleven is the number with
  a hand up to six). It calls the run with an axis of order 2 and no hyperbolic closing "add, add, tick": that run is
  L F, add, add, swap in the record's letters. The plan was committed first and is left as it was.
- **One of K1's computations** saw, in a listing of running programs, the command lines of other computations of this
  session, and once stopped a stalled test of its own by a pattern that could have stopped another's. Its page says
  so. The orders it reports are those of the other computation and of the hostile reader.
- **Sweeps.** Each page quotes the sweep's last line with one lane's name replaced in brackets, because that name
  holds a word no tracked file may carry. The lanes were counted by the sweep and not read.
- **Branches fetched,** by name and for sweeps only: `agy/qhc-listening-2026-12`, `chat1/web-seat`, `agy-002/verify`,
  `sm/cards`, `queue`, and the assistant session of 2026-12-20. None was read for content.
- **Programs beside python:** GAP 4.12.1, SnapPy 3.3.2, Regina 7.4.1, as second programs. Every decisive script runs
  on python with the standard library, numpy, sympy, mpmath or python-flint.
- **Literature** is from memory on every page and marked so. Nothing rests on it but where a page says "cited".
- **Pushing.** The session's first pushes were refused (its access was read-only then), so the plan, though
  committed before the runs, reached origin only with the rest, in one push at the end. The order of the commits is
  the evidence that the expectations came first; the time of the push is not.

## Where things are

- `PLAN.md`: the questions and expectations, committed first.
- `K1/` to `K5/`: for each, `first/`, `second/` (K5: `first/` only) and `hostile/`.
- `K6/`: the remark on twelve.
- `WHAT_IS_LEFT_FREE.md`: B2064's table read row by row, for the draft of the count.
- `THOUGHT.md`: thought, apart from the results.
- `FOUND_ON_THE_WAY.md`: what is main's to mend, each item with how to see it.
- `relays/STATUS_CLD-FERMAT.md`: the status file.
