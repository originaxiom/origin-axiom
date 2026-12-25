# The closed line: a plan, with expectations written before the runs

*The session of the branch `cld/intelligent-fermat-4en5k8`, 2026-12-25. Cut from main at `6630d727` (S309D). This page is
committed before any of the runs it describes. It is a relay for main to harvest or reject; nothing here changes main.
Data-free: nothing is compared with a measured value and no held-out target is computed. 0 of 19.*

## Where this session stands

- It was started by the author, outside the listener's loop, and told to read the record, to work on its own branch and
  never on main. It has no page under `docs/seats/` and no seat code, so nothing here is filed as a claim card. Each
  result is written with a card's fields (the claim, its scope, definitions, the decisive script and its hash, a control
  that fails, what would make it fail), so that main can lift it into a card or refuse it.
- No seat verifies its own work (`docs/seats/README.md`, section 9). What this session can supply for each result is a
  second computation by code that shares nothing with the first, and a hostile reading, both made inside this session.
  That is labelled as what it is: computed twice inside one session, not independently checked by another seat.
- The record was read first: a reading of main at `6630d727` in 26 parts (the foundations, the rules, the plan, the
  target, the working record of the last ten days, the register's open leads, the arcs B2035 to B2064, the walls, the
  seats' pages, the gates and locks as they run on a fresh clone). The seats' branches were not read, except, by name
  and for sweeps only: `agy/qhc-listening-2026-12`, `chat1/web-seat`, `agy-002/verify`, `sm/cards`, `queue` and the
  assistant session of 2026-12-20. The branch of agy-exp was not fetched, because P-909 is asked blind of it and
  package K4 below answers the same question blind.

## Why these packages

The direction of 2026-12-24 (P-893) is: no knot is chosen; start from the two records and the moves; each new line says
how many choices it puts in and lowers the number. Its newest result, B2064, closes an odd run along the turn done
twice and keeps the hand. Path item 5 asks for what fixes a size, "or a number that needs none", or a proof for a stated
class. On a closed run there is no modulus left to place. So the questions this session can decide exactly are about
the closed spaces themselves: which they are, what in them is still free, and what can stand on them.

## Explored before this page (unsealed; it shaped the expectations)

- The tick's group with T^k = 1, by this session's own coset enumeration and then by GAP: orders 1, 2, 24, 20, 55 at
  k = 1 to 5, and **203 at k = 7** (C29 : C7; 29 cosets of the group T generates). The register's row P-908 says "from
  seven on no end". The cosets of the group T generates and the conjugates of T differ at k = 3 (8 against 4).
- The closings of the eleven odd runs of up to five adds, with SnapPy on the two-sided cover: zero volume for the tick
  (axis of order 3), for add, add, tick (axis 2) and for three ticks (no axis); positive volume for the others that
  have a hand. Regina names the closing of three ticks as the Seifert space over the projective plane with two cone
  points of order 2 (the flat manifold of Hantzsche and Wendt, as B2064 says) and the closing of L L L L F F F as the
  Seifert space over the projective plane with two cone points of order 6.
- GAP on four closed-run groups: each has finite first homology, and each has subgroups of small index with infinite
  first homology.

## The packages

Each is one question, one exact answer, a second computation, a hostile reading. Notation as in B2053 and B2064: the
free group on a, b; L is a to a, b to b a; P exchanges a and b; F = L P is the tick; a run is a word in L and F with an
odd number of F; its group is < a, b, T | T a T^-1 = psi(a), T b T^-1 = psi(b) >, psi the run's automorphism; closed
along T T with an axis of order n it gets the relation T^(2n) = 1. The least axis is 1, 2, 3 for a run that turns the
cube by nothing, a quarter, a third (B2064, theorem 1).

### K1. How often must the tick be done to be nothing (P-908)

- **Question.** For each k, what is the tick's group with T^k = 1, how many things are left, and which statement of
  the row stands?
- **Expected.** The group is the Fibonacci group F(2, k) extended by the cyclic group of order k. It is finite exactly
  for k = 1, 2, 3, 4, 5 and 7, with orders 1, 2, 24, 20, 55, 203 and 1, 1, 8, 5, 11, 29 cosets of the group T
  generates. At k = 6 it is the crystal of B2064. For k = 8, 9, 10 a subgroup of finite index with infinite first
  homology can be exhibited; for larger k infinity is known mathematics, to be named as a hypothesis and not claimed
  as computed. So the row is wrong at seven and right elsewhere.
- **Fails if** an exact enumeration gives another order at any k up to 7, or no certificate of infinity is found at
  k = 8.
- **Not expected to settle:** what the three answers at 3, 4 and 6 mean.

### K2. Which spaces the closed runs are, and what in their shape is free

- **Question.** For every odd run of up to eight adds that has a hand, closed along T T with its least axis: is the
  closed space hyperbolic, and if not, what is it? How many continuous numbers does its shape leave free?
- **Expected.** All but a short list are hyperbolic, and a closed hyperbolic space has no free number but its unit
  (Mostow's theorem, cited, not proved here). The exceptions lie among the runs whose curve T T is short (its length
  times the axis's order at most 6). Of those found so far: the tick's crystal has one free length and no free shape;
  the closing of three ticks is flat with three free lengths, two shapes and a unit, unless the tick is asked to be a
  symmetry, which leaves the unit; the closing of L L L L F F F has a Seifert structure over a hyperbolic base and
  some free shape, to be counted. The closing of add, add, tick with an axis of order 2 is not yet named.
- **Fails if** a closing with a hand outside the short list has zero volume, or if the two programs (SnapPy's
  geometric solution, Regina's combinatorial recognition) disagree on a member of the list.
- **A figure is owed** (the rule of 2026-12-02): the closings' volumes against the length of T T. This session gives
  the data file only.

### K3. Whether the fields on a closed run have anything free

- **Question.** For each closed run of K2 and each flat bundle the line uses (the trivial one; the sign of each parity
  the run keeps; the three directions V with T acting as minus the run's turn of the cube; the state's own algebra,
  which is V's second exterior power), what is the dimension of the first cohomology of the run's group with those
  coefficients? That dimension counts the continuous ways the field can be moved while staying flat.
- **Expected.** Zero for the trivial bundle on every closed run (finite first homology). For the others the session
  does not know: the small-index subgroups with infinite first homology found above show that some finite bundle has
  room on each run, and whether it is one the line uses is what the run decides. Whatever comes out is kept.
- **Fails as a statement of "nothing free"** on any run where one of the line's own bundles has a nonzero dimension;
  that run is then listed with the dimension.
- **Read with care:** a nonzero dimension is an infinitesimal statement. Whether the deformation exists to all orders
  is not decided here.

### K4. What can stand on a closed run (P-909), answered blind

- **Question.** Main's card M101 to agy-exp, items 1 to 5, as printed on `docs/seats/agy-exp.md`: which fields of
  SU(5) along a run go over the closing with an axis of order n; for no turn, a quarter and a third, which leave the
  charged states free of anomalies; whether the moves' own action on the five goes over and is ever balanced; what a
  larger axis and a sign on the fibre change; what it does to rows 6 and 7 of B2064's table.
- **Expected.** A field goes over exactly if its 2n-th power, together with the matter's own quarter and the spin,
  is what a disc asks for, so the fields that go over are of finite order and there are finitely many up to
  conjugation. With all fifteen charged hands required equal (the SM seat's statement, row 2192) the centre of SU(5)
  and little else should survive, the still field among them on every run that has a hand. This session expects the
  still field not to be the only one on runs that leave the cube unturned.
- **Blindness.** Main's sealed answer is known to this session only by its hash. The branch of agy-exp was not
  fetched. The answer is written from B2053, B2063 and B2064 as they stand on main.
- **Fails if** the count of fields that go over is infinite at a fixed axis, or if the still field does not go over
  on a run where B2064 says the state does.

### K5. The three (P-904): what a closed space with six special points would be

- **Question.** On B2064's road the number of generations is half the number of special points of the closed space.
  Which spaces that cover a closed run, and keep a turn of orientation, have exactly six, and is any of them singled
  out by a rule that names no number?
- **Expected.** Covers that triple the count exist over the closing of three ticks (its special points have groups
  of order 2) and not over the tick's crystal by a cover of order 3 (there the groups of order 6 become groups of
  order 2 and the count stays two). No rule without a number is expected to single one out. This package is thought
  with exact counts, not a claim; it is written under section 10 of the seats' page.
- **Fails as a negative** if one cover with six special points is invariant under everything the run's own symmetry
  group does and no other is.

## What is written at the end

- One relay to main with each result in a card's fields, the scripts and their outputs beside it, and a page of
  thought kept apart from the results.
- A page that says what the closed line leaves free, row by row against B2064's table of premises, as a contribution
  to milestone 1's count, for main's draft and not in its place.
- What this session found on the way that is main's to mend: recorded in the relay, not mended here.

## Not done here, and why

- P-905 (the forces and the same state) is asked blind of the builder and asks for every compact simple group; it is
  left alone.
- No size, mass, angle or coupling is computed. No comparison with data is made or prepared.
- No arc number is taken, no register row is written, no generated view is regenerated: those are main's.
