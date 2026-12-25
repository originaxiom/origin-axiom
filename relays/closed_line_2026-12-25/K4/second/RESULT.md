# K4, second computation: what can stand on a closed run (P-909), answered blind

*A relay for main, written with a card's fields. It is not a claim card: this session has no seat. Data-free: nothing
is compared with a measured value. The count is 0 of 19 and nothing here changes it.*

## The claim

A field g of SU(5) along an odd run goes over the closing along T T with an axis of order n exactly if n is an odd
multiple of the run's least axis and g^(2n) = 1. On the least axis (1, 2, 3 for no turn of the cube, a quarter, a
third) that leaves 3, 14 and 42 fields up to conjugation, and among them the still field, g = 1, is the only one that
leaves the fifteen charged states free of anomalies. The moves' own action on the five goes over the least axis only
on the runs whose count matrix has trace 0 modulo 5 (and on quarter turns where it is 2 or 3 times the identity
modulo 5), never on the tick, and it never leaves the charged hands equal.

## Scope

- **The object.** The group of a run, Gamma(run) = < a, b, T | T a T^-1 = psi(a), T b T^-1 = psi(b) >, closed with
  T^(2n) = 1; on it the common point's doublet carrying the moves exactly (the quarter), and a flat field of SU(5)
  with holonomy g round T and none round a and b (item 4 puts one sign round a parity of the counts).
- **The reach.** Items 1, 2, 4 and 5 hold for every odd run, because they depend on the run only through the turn b
  it gives the cube. For item 1 the search covers the axes 1 to 12 on a fine grid, and the reason it gives holds for
  every axis. For item 2 the lists are complete on the three least axes. For item 4 the counts are complete for the
  axes 1, 3, ..., 13 times the least one. Item 3 holds for every odd run: it is computed on the finite group of all
  pairs (doublet, five), 11520 elements, and tabulated besides on the 390 odd runs of up to 12 adds.
- **Assumed, and not shown here.** B2053's rule for the net hand, and B2064's theorem 2 that the closing keeps it.
  That the charged states must be free of anomalies of the group the field leaves. Premises 1 to 6 of B2064's table.
- **Computed twice inside one session.** Another computation of the same package was made beside this one, in a
  folder this one did not open. Neither is a check by another seat.

## Definitions needed to read the page

- e(x) = exp(2 pi i x). Phases are fractions of a turn.
- L: a -> a, b -> b a. P: a <-> b. The tick F = L P. A run is a cyclic word in L and F with an odd number of F.
  The record writes add, add, swap as L L P; in the letters L and F that run is L F.
- The common point: a -> i, b -> j. L lifts to (1 - i)/sqrt2 and P to (i + j)/sqrt2. The lift of a run is the
  product of its letters' lifts with the last letter leftmost: U rho(x) U^-1 = rho(psi(x)) holds in that order on
  390 of 390 runs, and in the other order on 174.
- Carried exactly, the swap acts on the doublet by i times its lift. Round an odd run the doublet is X = e(t) U with
  t = 1/4 or 3/4 and tr U = 2 cos 2 pi b, b = 0, 1/8, 1/6, 1/4 for no turn, a quarter, a third, a half. The page is
  written for t = 1/4; at 3/4 every hand below is turned over and nothing else changes.
- The field: g = diag(e(phi_1), ..., e(phi_5)), the sum of the phi_i a whole number. The weight phases: 0 for the one,
  -phi_i for the five-bar, phi_i + phi_j for the ten. A state of weight phase phi_w has theta = 1/4 + phi_w.
- **The closing condition, for each weight of each piece:** n (2 theta + 2 b) = 1/2 and n (2 theta - 2 b) = 1/2
  modulo 1. With a piece of sign M = -1 (B2063, section 3) theta = -1/4 + phi_w, and the condition is the same.
- **The hand:** -S(theta)/2 with S(theta) = sgn sin 2 pi (theta + b) + sgn sin 2 pi (theta - b). In the tables "-" is
  the hand of the still field, "+" the other, "0" no net hand.
- **Balanced:** the fifteen charged hands are all equal. By the rank computation below that is the same as: the cubic
  and the mixed anomaly of the group that g leaves both vanish.
- The least axis of a run: 1, 2, 3 for b = 0, 1/8, 1/6.

## Seen first

- **Swept** (both with `--refs --full`). The last line of the sweep for this question:
  `VERDICT topic-sweep /closing along T T|goes over the closing|field of SU\(5\) (lies )?along the run|fields? .{0,40}(go|goes) over/ (full text): 1 of 1805 arcs on main match (PROVED 1); 1 register rows match (QUEUED 1); 1 other lanes match (cld/intelligent-fermat-4en5k8 6)`.
  The arc is B2064 and the register row is P-909 itself. A wider sweep,
  `/holonomy.*closing|closing.*holonomy|axis of order|goes? over the closing|Wilson line|flat SU\(5\)/`, ended
  `39 of 1805 arcs on main match (NEGATIVE 6, OPEN 2, PROVED 31); 21 register rows match (DONE 17, QUEUED 4); 6 other lanes match`
  (the list of lanes is left out here: one lane's name holds a word this folder may not carry).
- **What the sweeps showed and was not opened.** The wider sweep names B1939 (flat SU(5) lines that are not central),
  B2057 (the fields' energy moves a turn of hypercharge to SU(5)'s fifth root) and B2058 (on unturned runs the fibre
  can carry the split). Only the lines the sweep prints were read: the package is blind and its reading list is short.
  The narrower sweep printed the first 140 characters of register row P-909, which begin the question.
- **Read:** the card M101 (lines 15 to 23 of the seat page), B2053, B2063 and B2056 (pages only), B2064 (the page,
  `two_closings.py`, `balanced_only_if_equal.py` and their outputs). No other seat page, no other answer.
  *Said plainly:* B2064's page was read whole, which is more than the list named (it named sections 1 to 3 and the
  table of section 6). Section 4's sentence that on the least axis the state is the space's own spin had been seen
  before `hands_two_ways.py` was written, and the matrices there agree with it. Nothing else of sections 4, 5 and 7
  is used.
- **Literature, from memory, not read here.** That a flat gauge field round a loop breaks a group to the commutant of
  its holonomy and keeps the rank. That the five-bar and the ten together are free of anomalies and neither alone.
  That matter of one hand can sit at the fixed points of a folded space. The fixed-point formula for an index. The
  count of multisets with a given sum in a cyclic group. A lemma on matrices of finite order modulo a prime (used
  only in the decisive script; the long script does not need it).

## The condition, derived before the record's was opened

`condition_before_reading.txt` was written when only B2053 and B2063 had been read (B2053's page carries one
sentence of B2064's condition, and that had been seen). The end of the two-sided cover is a torus with the curves l
and T T. The spin lift that T keeps has T T of trace +2, so the flat frame of the end comes back with +1. A frame
that extends over the disc bounded by T T done n times turns once against the flat frame, which is -1 on a spinor.
So a section that is smooth over the disc picks up -1 in the flat frame, and the bundle's own holonomy round that
edge must be -1 on every line on which something is to stand.

It is the condition of B2064's theorem 1 and of the function `closes` in `two_closings.py`. **No difference of convention
was found between B2064's text and its script on the closing.** One thing is used differently here and is said: the
script's block on hypercharge takes the phase of a piece alone, with no quarter (the older road); here every state
has the quarter and the field beside it, as the card asks. Nothing of that block is used.

Applied to the still field it gives the axes 1, 3, 5, ... for no turn, 2, 6, 10, ... for a quarter, 3, 9, 15, ... for
a third and none for a half, the lists of `two_closings_out.txt`.

## The result

### 1. Which fields go over

**For an axis n that is an odd multiple of the least one: exactly the g with g^(2n) = 1.** For any other axis, and on
a half turn, no field goes over.

- *Why.* The neutral state has phase 0 whatever g is, so it goes over exactly where the still state does. There the
  five-bar asks 2n phi_i = 0 modulo 1 for each i, and the ten then follows. On another axis the five-bar alone allows
  phases when 4 n b is whole, but then the ten and the one fail.
- *The search* (`closing_and_fields.py`). On a grid of 240 n points for each n from 1 to 12 the phases the five-bar
  allows are exactly the 2n-th roots of one on the admissible axes. Every multiset of five allowed phases with whole
  sum was then tested on all sixteen states. A second search with no pruning tried all 1876251 multisets of five
  phases in (1/120) Z for nine axes on each turn. The two give the same classes.
- **The set is finite for each n.** The number of classes is (C(2n + 4, 5) + 8n/5 if 5 divides n) / 2n:

| turn | least axis | classes there | at 3, 5, 7 times the least axis |
|---|---|---|---|
| none | 1 | **3** | 42, 201, 612 |
| a quarter | 2 | **14** | 364, 2126, 7192 |
| a third | 3 | **42** | 1463, 9276, 32637 |

- Over all axes: g goes over some closing exactly if it has finite order and the order is not divisible by 4 (no
  turn, a third) or by 8 (a quarter). (Read off g^(2n) = 1 with n an odd multiple of 1, 2, 3; not a separate run.)
- No state that goes over is on a wall: if theta + b or theta - b were a multiple of 1/2, n times its double would
  be whole and not 1/2.
- A remark, not a computation: the gauge field's own bundle would ask only that g^(2n) lie in the centre. The
  five-bar makes it 1.
- SU(5)'s centre does not go over a least axis. e(k/5) goes over from the axes 5, 10, 15 on.

### 2. The three least axes

On a least axis a weight of phase 0 has the still field's hand, a weight of phase 1/2 the other hand, every other
weight none. (Two ways: the rule at the open end, and a count at the two special points, `hands_two_ways.py`.)

**No turn, n = 1, g^2 = 1: 3 classes.** Five-bar in the order of the phases; ten for the pairs 12 13 14 15 23 24 25 34 35 45.

| phases of g | order | group left | five-bar | ten | one | cubic | mixed |
|---|---|---|---|---|---|---|---|
| 0 0 0 0 0 | 1 | SU(5) | `-----` | `----------` | `-` | 0 | 0 |
| 0 0 0 1/2 1/2 | 2 | S(U(3) x U(2)) | `---++` | `--++-++++-` | `-` | not 0 | 0 |
| 0 1/2 1/2 1/2 1/2 | 2 | S(U(4) x U(1)) | `-++++` | `++++------` | `-` | not 0 | not 0 |

**A quarter, n = 2, g^4 = 1: 14 classes** (1 of order 1, 2 of order 2, 11 of order 4; 10 up to g -> g^-1).

| phases of g | order | group left | five-bar | ten | cubic | mixed |
|---|---|---|---|---|---|---|
| 0 0 0 0 0 | 1 | SU(5) | `-----` | `----------` | 0 | 0 |
| 0 0 0 1/2 1/2 | 2 | S(U(3) x U(2)) | `---++` | `--++-++++-` | not 0 | 0 |
| 0 1/2 1/2 1/2 1/2 | 2 | S(U(4) x U(1)) | `-++++` | `++++------` | not 0 | not 0 |
| 0 0 0 1/4 3/4 | 4 | S(U(3) x U(1) x U(1)) | `---00` | `--00-0000-` | not 0 | 0 |
| 0 0 1/4 1/4 1/2 | 4 | S(U(2) x U(2) x U(1)) | `--00+` | `-00+00++00` | not 0 | 0 |
| 0 0 1/2 3/4 3/4 | 4 | S(U(2) x U(2) x U(1)) | `--+00` | `-+00+0000+` | not 0 | 0 |
| 0 1/4 1/4 1/4 1/4 | 4 | S(U(4) x U(1)) | `-0000` | `0000++++++` | not 0 | not 0 |
| 0 1/4 1/4 3/4 3/4 | 4 | S(U(2) x U(2) x U(1)) | `-0000` | `0000+----+` | not 0 | not 0 |
| 0 1/4 1/2 1/2 3/4 | 4 | S(U(2) x U(1) x U(1) x U(1)) | `-0++0` | `0++000--00` | not 0 | not 0 |
| 0 3/4 3/4 3/4 3/4 | 4 | S(U(4) x U(1)) | `-0000` | `0000++++++` | not 0 | not 0 |
| 1/4 1/4 1/4 1/2 3/4 | 4 | S(U(3) x U(1) x U(1)) | `000+0` | `++0-+0-0-0` | not 0 | not 0 |
| 1/4 1/4 1/2 1/2 1/2 | 4 | S(U(3) x U(2)) | `00+++` | `+000000---` | not 0 | not 0 |
| 1/4 1/2 3/4 3/4 3/4 | 4 | S(U(3) x U(1) x U(1)) | `0+000` | `0---000+++` | not 0 | not 0 |
| 1/2 1/2 1/2 3/4 3/4 | 4 | S(U(3) x U(2)) | `+++00` | `--00-0000+` | not 0 | not 0 |

The neutral state has the still field's hand in every line.

**A third, n = 3, g^6 = 1: 42 classes** (1 of order 1, 2 of order 2, 6 of order 3, 33 of order 6; 26 up to
g -> g^-1). All 42 are listed with their sixteen hands in `closing_and_fields_out.txt`, section 4. The groups left:
SU(5) once, S(U(4) x U(1)) 5 times, S(U(3) x U(2)) 5, S(U(3) x U(1) x U(1)) 10, S(U(2) x U(2) x U(1)) 10,
S(U(2) x U(1)^3) 10, U(1)^4 once.

**Which leave the charged states free of anomalies: on each of the three least axes, the still field and no other**
(1 of 3, 1 of 14, 1 of 42). Computed for every class: the cubic anomaly sum_w h_w w(q)^3 and the mixed one
sum_w h_w w(q) on the four commuting charges, by coefficients and by values on 256 integer points.

- *The statement B2064 quotes, made again* (`anomaly_rank.py`): as a map of the fifteen hands the cubic anomaly has
  rank 14 and its kernel is the vector of fifteen ones; on it the mixed anomaly vanishes. The mixed anomaly alone
  has rank 4. So "free of anomalies" and "all fifteen equal" are the same, and the test is the cubic one. Two more
  programs give the same rank.
- No class on a least axis has fifteen equal hands with the ten's sign turned against the five-bar's, and none has
  all fifteen without a hand. No state is on a wall on any closing.

**What stands there.** The still field; SU(5) whole; all sixteen states, the neutral one too, with one hand. Every
other field that goes over leaves some of the fifteen with the other hand or with none, and an anomaly of the group
it leaves. In particular **the sign of type 3 + 2 put along the run**, g = diag(1, 1, 1, -1, -1), goes over every
least axis and leaves the Standard Model's group, but gives the two weak doublets (L and Q, eight states) the other
hand: its mixed anomaly is 0 and its cubic one is not.

### 3. The moves' own action on the five

Built here from the definitions: functions on Z/5, L by D = diag(e(c x^2/5)), the swap by V = eta F on the even
functions and beta F on the odd ones, F the finite Fourier transform, eta fixed by det V = 1, beta = +i or -i. Four
variants (c = 1, 2; the two signs of beta). In each: V V = 1, det V = 1 with the eigenvalues 1, 1, -1 on the 3 and
1, -1 on the 2 as B2056 says; the adds' own relation holds; the count's own sign is +1 on three and -1 on two and
commutes with all moves. **The record's own numbers come out of these matrices: 5760 odd pairs, a net hand for L on
524, for Q on 2124, for the four singlets on none** (B2056, section 3, counted its way, without the quarter).

The field is g = W(run), the product of the letters' matrices. The matrices W are in one-to-one correspondence with
the count matrices modulo 5 (240 of them, determinant +-1).

- **W is never 1 on an odd run.** Its order is 2 if the count matrix has trace 0 modulo 5 (30 of the 120 odd
  elements), 4 if the count matrix is 2 or 3 times the identity (2), 12 if the trace is +-2 (40), 20 otherwise (48).
  GAP gives the same orders on the count matrices (`gl25_orders.g`, a second program).
- **Where it goes over.** W^(2n) = 1 with n an odd multiple of the least axis:

| order of W | no turn | a quarter | a third |
|---|---|---|---|
| 2 | from the least axis 1 | from the least axis 2 | from the least axis 3 |
| 4 | never | from the least axis 2 | never |
| 12 | never | from the axis 6 | never |
| 20 | never | from the axis 10 | never |

- Of the odd pairs with a hand, W goes over the least axis on 60 of 240 (no turn), 384 of 1440 (a quarter) and
  480 of 1920 (a third).
- **On the runs.** Of the 390 odd runs of up to 12 adds 233 have a hand. On 59 of them the moves' field goes over
  the least axis, on 94 only over a larger one (all quarter turns), on 80 over none. **The tick: order 20, a third
  turn, no axis at all.** Three ticks: order 20, no turn, none. Add, add, swap (L F): order 12, a quarter, from the
  axis 6. The shortest runs on which it goes over the least axis: F L L L L (five adds, a third turn),
  F F F L L L (six adds, a quarter), F F F F F L F F L (nine adds, no turn).
- **It is never balanced.** Of the 27 classes (turn, W) none has fifteen equal hands, with either sign of the ten,
  on any axis and at the open end as well. Where W has order 2 it is conjugate to the sign of type 3 + 2, and the
  hands are those of that sign: `---++` and `--++-++++-`.

So on B2063's road the moves' own action on the five, taken as the field, does not stand on any closed run that has
a hand, if the charged states must be free of anomalies: where it goes over it leaves one. On 174 of the 233 runs
with a hand (up to 12 adds), the tick among them, it does not go over the least axis.

### 4. A larger axis, and a sign on the fibre

**A larger axis** (n = m times the least one, m odd). The fields are the g with g^(2n) = 1, more of them (the table
of item 1). The hands spread: m of the 2n weight phases have the still field's hand, m the other, the rest none.
The balanced fields are g = e(k / 2n) with whole k_1, ..., k_5 of sum 0, |k_i| <= (m - 1)/2 and |k_i + k_j| <= (m - 1)/2.
Their number depends on m only, not on the turn:

| m | 1 | 3 | 5 | 7 | 9 | 11 | 13 |
|---|---|---|---|---|---|---|---|
| balanced fields, all sixteen of one hand | 1 | 2 | 6 | 14 | 31 | 54 | 98 |

- At m = 3 the second one is g = diag(e(1/2n), e(-1/2n), 1, 1, 1), and it leaves S(U(3) x U(1) x U(1)).
- **The Standard Model's group is first left by a balanced field at m = 13**, on the axes 13, 26, 39: the field in
  the direction of hypercharge, k = (2, 2, 2, -3, -3), and its inverse. On an unturned run this is B2063's bound
  |phi| < 1/24 read on the grid: 1/26 is inside it and 1/22 is not. On the other turns the bound shrinks with the
  window, to 1/48 and 1/72, and the grid with it.
- On a third turn, from m = 5 on, there are fields with no charged hand at all (12, 10, 32, 48, 88 at m = 5 to 13):
  only the neutral state stands. SU(5)'s centre at the axis 15 is among them.
- With the ten's sign turned against the five-bar's, fields with fifteen equal hands appear on unturned runs only
  (4, 2, 6, 8, 14 at m = 5 to 13), the centre e(1/5) at the axis 5 among them.
- The open end is the limit of large m: the finitely many become a continuum.

**A sign of type 3 + 2 on the fibre** (`fibre_sign.py`).

- It needs a parity of the counts that the run keeps. On the 390 runs: three parities on every unturned run, one on
  every quarter turn (the parity of the turn's own axis), none on a third turn. So no such sign on the tick.
- The unit of a kept parity commutes with the lift U on 165 of 165 cases with a hand. So a state that feels the
  sign has the same T, and its hand is told by the same rule with the phase of g on its weight.
- The condition for going over does not change: the sign is +1 round l and round T T. The relations of the group
  ask that g commute with the sign. The fields are then pairs of three phases on the 3 and two on the 2: 6 classes
  on the least axis of an unturned run, 50 on that of a quarter turn.
- **Again the still field is the only balanced one on the least axis.** The group left is S(U(3) x U(2)), of
  dimension 12, and d, L, u, Q, e and the neutral state have one hand. The sign put along T as well gives L and Q
  the other hand.
- On larger axes the balanced fields that commute with the sign number 5, 24, 68, 167, 331, 620 at m = 3 to 13.

### 5. Rows 6 and 7 of B2064's table

**Row 7, "the field the moves would make on the five is still".**

- **With the least axis it is forced.** It is the one field among the 3, 14 or 42 that go over which leaves the
  charged states free of anomalies. What forces it is row 2 (the closing, with its least axis), row 6 and the demand
  that a gauged group have no anomaly. The row then puts in no choice of its own.
- **With a larger axis it is chosen among finitely many:** 2, 6, 14, 31, 54, 98 balanced fields at 3 to 13 times the
  least axis. The order of the axis is then a whole number that is put in, beyond row 2's yes or no.
- **It is free only at the open end.**
- The other reading of the row, the moves' own field left on, does not stand on any closed run with a hand, if
  freedom from anomalies is demanded (item 3).
- On a closed run a field cannot be turned down step by step: at a fixed axis the classes that go over are finitely
  many, so between two different classes there is no path of fields that go over.

**Row 6, "the five is the records' own space and its group is gauged; matter is its exterior algebra".**

- Its three choices and its whole number stay. The closing gives no condition on the level or on the exterior
  algebra: the ten's condition follows from the five-bar's, and the one's from the still state's.
- If the five is the records' own space, the field the moves make on it is W(run), which is never 1 on an odd run.
  On a closed run with its least axis that field has to be off (item 3 and row 7). What then stands is the same as
  with the five as a mere index: on the least axis the two readings of the row cannot be told apart by anything
  that stands.
- **The group stays whole.** On the least axis no field along the run breaks SU(5) and stays balanced. The Standard
  Model's group has to come from row 8, the sign on the fibre, which exists on unturned runs and quarter turns and
  not on the tick; or from an axis 13 times the least one or more.
- An element of SU(5)'s centre, which B2064 lists as no longer needed, does not go over a least axis at all.

## The expectation of PLAN.md, and how it came out

- *"The fields that go over are of finite order and there are finitely many up to conjugation."* **Holds:**
  g^(2n) = 1; 3, 14, 42 on the least axes.
- *"With all fifteen charged hands required equal the centre of SU(5) and little else should survive."* **Fails in
  its first half.** The centre does not go over a least axis. Where it does go over (the axes 5, 10, 15) its hands
  are not equal on unturned runs and quarter turns, and on a third turn it leaves no charged hand. What survives on
  a least axis is the still field alone.
- *"The still field among them on every run that has a hand."* **Holds.**
- *"This session expects the still field not to be the only one on runs that leave the cube unturned."* **Fails on
  the least axis:** there it is the only balanced field on every turn. Other fields do go over (2 more on an
  unturned run), and at 3 times the least axis there is one more balanced field, but on all three turns alike.
- *The conditions of failure written in the plan* (an infinite count at a fixed axis; the still field not going over
  where B2064 says the state does): **neither occurred.**

## The decisive script

`decisive.py`, standard library only, about 5 seconds, exit 0. It prints 30 lines "DECISIVE: ..." and a count, and
compares each line with the value written in the script. SHA-256, first 16 hex digits: script `c778024156d89174`, output
`decisive_out.txt` `a2c9f494e0600cee`.

It makes the moves' matrices again in another way than the long script: modulo the prime 241, against integer
vectors in Z[x]/Phi_60. The two agree on every number both print.

## The control

`python3 control.py` plants one error: the frame's turn is forgotten, so the edge of the disc is asked +1 in place of
-1 (the closing condition with 0 in place of 1/2). 18 of the 30 decisive lines change and the script exits with
status 1, without a traceback. `python3 control.py --clean` plants nothing, finds no change and exits 0.
(SHA-256 of `control.py`, first 16: `012aa20a49f8dca4`.)

## What would make the result fail

- A closing condition other than B2064's theorem 1. Everything in items 1 to 5 moves with it, as the control shows.
- A hand on the closed space that is not B2053's rule at phase 1/4 + weight. It was computed a second way at the
  two special points, with one sign set by one state; 588 of 588 values agree. A derivation of that sign would
  remove the one freedom left.
- A field on a least axis, other than the still one, with fifteen equal hands; or a class missing from the lists.
- An anomaly-free set of hands that are not all equal: the rank would not be 14.
- For item 3: other matrices for the moves on the five. The four variants here give B2056's own counts. A swap that
  is not of determinant one, or not its own inverse, on the five is another question and was not asked.
- For item 5: if freedom from anomalies is not demanded of the charged states, row 7 is a choice among 3, 14 or 42.

## Not done

- Fields with a holonomy round a or b other than the one sign of item 4: other signs (type 4 + 1), two signs at
  once on an unturned run, or a pair that does not commute.
- Anomalies that no polynomial sees (of a group with two components, or modulo 2 for an SU(2) that is left).
- The number of waves of each state. Only the net hand is used, as in B2053.
- Axes beyond 13 times the least one for the counts of item 4, and beyond 12 for the search of item 1. The reason
  given in item 1 holds for every axis; the counts beyond were not enumerated.
- Whether a closing with an axis larger than the least one is allowed at all, and what the energy says: not asked.
- Spin(10) in place of SU(5). The neutral state's sign M. Any size, mass, angle or coupling.
- The sign of the spin's lift at a special point in the second way of counting hands was set, not derived.
- Main's sealed answer and the answer of the seat that was asked were not read. Nothing here is compared with them.

## Files

| file | what it is |
|---|---|
| `condition_before_reading.txt` | the closing condition, written before B2064's section 2 and script were opened |
| `closing_and_fields.py`, `_out.txt` | items 1, 2 and the first half of 4: both searches, the three lists, the larger axes, the centre |
| `anomaly_rank.py`, `_out.txt` | the fifteen hands and the anomalies: rank 14, three programs |
| `hands_two_ways.py`, `_out.txt` | every hand a second way, at the two special points |
| `moves_on_the_five.py`, `_out.txt` | item 3, exact in Z[x]/Phi_60: the matrices, the 11520 pairs, the 390 runs |
| `gl25_orders.g`, `_out.txt` | GAP, a second program for the orders of the count matrices modulo 5 |
| `fibre_sign.py`, `_out.txt` | the second half of item 4 |
| `decisive.py`, `decisive_out.txt` | the decisive lines |
| `control.py` | the control |
