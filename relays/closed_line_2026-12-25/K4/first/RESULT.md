# K4, first computation — what can stand on a closed run (card M101, P-909), answered blind

*Package K4 of `relays/closed_line_2026-12-25/PLAN.md`, the "first" computation. Exact; data-free; nothing is compared
with a measured value. 0 of 19, and nothing here changes it. Main's sealed answer was not seen, the branch of agy-exp
was not read, and the folder of the second computation was not opened.*

## The claim

On an odd run closed along T T with an axis of order n, a field of SU(5) along the run goes over exactly if n is an
odd multiple of the run's least axis and g^(2n) = 1; up to conjugation there are (C(2n+4, 5) + [5 divides n] 8n/5) / (2n)
of them. At the least axis (3, 14, 42 fields for no turn of the cube, a quarter, a third) exactly one leaves the
fifteen charged states free of anomalies: g = 1, the still field. The moves' own action on the five, taken as the
field, is balanced on no odd run.

## Scope

- **Object.** A closed run with an odd number of swaps, closed along T T (B2064, section 1). On it a flat field of
  SU(5): holonomy g round T, trivial along a and b; in item 4 also the sign diag(1, 1, 1, -1, -1) along one parity of
  the counts that the run keeps. Matter: the one, the five-bar and the ten, each state with the phase 1/4 + (its
  weight under g) round T (B2063).
- **Reach.** Item 1: every g, every axis, every turn of the cube (a short argument; searched without assuming it for
  axes 1 to 10). Item 2: the stated lists, complete (3 + 14 + 42 classes). Item 3: every odd run at once, through the
  finite group of pairs (lift, action), 5760 with an odd number of swaps; and the 42 odd runs of up to 8 adds by name.
  Item 4: axes up to 15 times the least by enumeration; three general statements by short arguments, given below
  and marked as arguments.
- **Assumed, not shown here.** B2064's condition for a field to be smooth over the disc (its theorem 1) and that the
  closed space keeps the open one's net hand (its theorem 2), used with the field g in place; B2053's rule for the
  hand; that the four-dimensional theory left must be free of gauge anomalies by itself (nothing else cancels them).

## Definitions needed to check it from the page

- F2 = <a, b>; L: a -> a, b -> b a; P: a <-> b; F = L P. A run is a cyclic word in L and F with an odd number of F;
  psi is built by applying each letter's substitution, from the first letter on, to the current images of a and b.
  Runs are written in L and F and, beside it, in L and P as the record writes them (F is "L P", L F is the record's
  "L L P").
- The common point: a -> i, b -> j in the unit quaternions. u_L = (1 - i)/sqrt 2 and u_P = (i + j)/sqrt 2 satisfy
  u_L i u_L^-1 = i, u_L j u_L^-1 = j i, u_P i u_P^-1 = j, u_P j u_P^-1 = i. The run's lift is U = u(last letter) ..
  u(first letter); with this order U rho(x) U^-1 = rho(psi(x)) for x = a, b on all 42 runs of up to 8 adds, and with
  the other order on 18 of them only (`moves_field.py`). tr U = 2 cos 2 pi b; b = 0, 1/8, 1/6, 1/4 for no turn, a
  quarter, a third, a half; the least axis is 1, 2, 3 and none.
- A field: g in SU(5) up to conjugation, that is five phases theta_1 .. theta_5 (fractions of a turn, their sum an
  integer). Weights: 0 on the one; -theta_i on the five-bar; theta_i + theta_j (i < j) on the ten.
- sg(x) = the sign of sin 2 pi x (0 at x = 0 and 1/2). S(t, b) = sg(t + b) + sg(t - b).
- **The condition used, for every state of weight w** (B2064's script `two_closings.py`, function `closes`, with
  t = 1/4 + w): n (2 (1/4 + w) + 2 b s) = 1/2 modulo 1 for s = +1 and s = -1. It says that the holonomy of T T done n
  times is -1 on that state. The conjugate state has the phase 3/4 - w and the same condition.
- **The hand of a state of weight w**: -S(1/4 + w, b)/2 (B2053). The record's tables of solved waves print the sign
  of S; so the still field's states, hand -1 here, are the "+" waves of B2063's table. Which sign is called left is
  one bit that is not decided here. The lifts' own signs (B2063, section 1: L up to a sign, the swap i or -i) turn
  all sixteen hands of a run over together; nothing below depends on that. The lists of item 2 take tr U > 0; the
  table of runs in item 3 takes U as the product above, so there the one's hand is "+" on some runs.
- **Free of anomalies**: sum over the fifteen charged states of hand x charge^3 is 0 for the four commuting charges
  of SU(5) (as a cubic form), and so is sum of hand x charge. "Balanced": the fifteen hands are equal. "Silent": they
  are all 0.
- Where B2064's text and its script differ: no difference was found that touches this computation. The text's
  "n (2 theta +- 2 b) = 1/2 modulo 1" is the script's function. The script is followed; its two functions are typed
  again in `k4core.py` and in `decisive.py`.

## Seen first

- **Swept** (last line; one lane's name holds a word this folder may not print and is replaced in brackets):
  `VERDICT topic-sweep /(Wilson line|holonomy|field of SU\(5\)|field along the run).{0,100}(closing|closed run|axis of order|special point)|(closing|axis of order|special point).{0,100}(Wilson line|field of SU\(5\)|field along the run)|field (the moves would make )?on the five.{0,60}(still|forced)/ (full text): 5 of 1805 arcs on main match (PROVED 5); 0 register rows match (none); 6 other lanes match (agy-002/verify 14, agy/qhc-listening-2026-12 15, chat1/web-seat 14, [the assistant session of 2026-12-20] 15, cld/intelligent-fermat-4en5k8 18, sm/cards 15)`
- The five arcs on main are B309, B1303, B1415, B2063 and B2064. B2063 and B2064 are the arcs this package builds on.
  B309 (the commutator's trace) and B1303, B1415 (the SM seat's older arcs called "the closing", another sense of the
  word) are on other subjects by their verdict lines and were not opened. Only the sweep's last line was read of the
  other lanes; none of them was opened.
- **Read for this answer, and nothing else of the record:** lines 15 to 23 of `docs/seats/agy-exp.md`; B2064 sections
  1 to 3 and its table, with `two_closings.py` and `balanced_only_if_equal.py`; B2063; B2053; B2056.
- **Literature, from memory, not read here.** A flat gauge field on a space with loops that do not contract is a
  holonomy, and it leaves the subgroup that commutes with it. On a space with a cone point of order n the holonomy
  round the loop that bounds the disc has an order dividing n, with one more sign for a field with spin. Ten and
  five-bar of SU(5) together are free of anomalies. An invariant cubic form on a compact group's algebra is fixed by
  its values on commuting charges. The Weil representation of SL(2, F_p) on the functions on F_p splits into even
  and odd functions and extends to matrices whose determinant is a square (B2056 cites arXiv:2204.03987 for it).

## The result

### 1. Which fields go over

**g goes over the closing with an axis of order n exactly if n is an odd multiple of the run's least axis and
g^(2n) = 1**, that is, all five phases are multiples of 1/(2n).

*Why.* The one has weight 0, so its condition is B2064's: n is an odd multiple of the least axis. Then the condition
for a weight w differs from the one's by 2 n w, which must be 0 modulo 1; applied to the five-bar that is g^(2n) = 1.
Could a field mend an axis on which the one does not close? Leave the one out. Both signs s ask 4 n b = 0 modulo 1
first; then every charged weight would need 2 n w = 1/2; but a weight of the ten is minus the sum of two weights of
the five-bar, which gives 0. On a half turn the same.

*Computed without assuming it* (`closing_fields.py`, section 1): for each turn and each axis n = 1 .. 10, all classes
of g with phases in multiples of 1/(4n), and of 1/(10n) for n up to 3, tested on all sixteen states and on the
fifteen charged alone. The classes found are those with g^(2n) = 1 on n = 1, 3, 5, 7, 9 (no turn), n = 2, 6, 10 (a
quarter), n = 3, 9 (a third), and none elsewhere; none on a half turn.

**The set is finite.** The classes with g^N = 1 are the multisets of five N-th roots of one with product one; counted
by characters their number is (C(N+4, 5) + [5 divides N] 4N/5) / N, compared with enumeration for N = 1 .. 44.

| axis n | 1 | 2 | 3 | 5 | 6 | 9 | 10 | 15 |
|---|---|---|---|---|---|---|---|---|
| classes with g^(2n) = 1 | 3 | 14 | 42 | 201 | 364 | 1463 | 2126 | 9276 |

**No state of a field that goes over is on a wall**: the condition makes e(1/4 + w +- b) a 2n-th root of -1, so
neither is +-1. Every hand below is -1, 0 or +1.

The gauge field alone, without matter, would only need g^(2n) to lie in the centre. The matter asks for 1.

### 2. The least axis: the lists

All three lists are in `closing_fields_out.txt`, section 2, with the order of g, the group that commutes with g, the
sixteen hands and both anomalies. The first two in full ("-" is the still field's hand; five-bar in the order of the
phases, ten in the order 12 13 14 15 23 24 25 34 35 45):

**No turn, axis 1: 3 fields.**

| phases | order | group left | five-bar | ten | one | cubic | mixed |
|---|---|---|---|---|---|---|---|
| 0 0 0 0 0 | 1 | SU(5) | `-----` | `----------` | `-` | 0 | 0 |
| 0 0 0 1/2 1/2 | 2 | S(U(3)xU(2)) | `---++` | `--++-++++-` | `-` | not 0 | 0 |
| 0 1/2 1/2 1/2 1/2 | 2 | S(U(4)xU(1)) | `-++++` | `++++------` | `-` | not 0 | not 0 |

**A quarter, axis 2: 14 fields** (10 up to g and its inverse, which give the same hands).

| phases | order | group left | five-bar | ten | one | cubic | mixed |
|---|---|---|---|---|---|---|---|
| 0 0 0 0 0 | 1 | SU(5) | `-----` | `----------` | `-` | 0 | 0 |
| 0 0 0 1/2 1/2 | 2 | S(U(3)xU(2)) | `---++` | `--++-++++-` | `-` | not 0 | 0 |
| 0 1/2 1/2 1/2 1/2 | 2 | S(U(4)xU(1)) | `-++++` | `++++------` | `-` | not 0 | not 0 |
| 0 0 0 1/4 3/4 | 4 | S(U(3)xU(1)xU(1)) | `---00` | `--00-0000-` | `-` | not 0 | 0 |
| 0 0 1/4 1/4 1/2 | 4 | S(U(2)xU(2)xU(1)) | `--00+` | `-00+00++00` | `-` | not 0 | 0 |
| 0 0 1/2 3/4 3/4 | 4 | S(U(2)xU(2)xU(1)) | `--+00` | `-+00+0000+` | `-` | not 0 | 0 |
| 0 1/4 1/4 1/4 1/4 | 4 | S(U(4)xU(1)) | `-0000` | `0000++++++` | `-` | not 0 | not 0 |
| 0 1/4 1/4 3/4 3/4 | 4 | S(U(2)xU(2)xU(1)) | `-0000` | `0000+----+` | `-` | not 0 | not 0 |
| 0 1/4 1/2 1/2 3/4 | 4 | S(U(2)xU(1)xU(1)xU(1)) | `-0++0` | `0++000--00` | `-` | not 0 | not 0 |
| 0 3/4 3/4 3/4 3/4 | 4 | S(U(4)xU(1)) | `-0000` | `0000++++++` | `-` | not 0 | not 0 |
| 1/4 1/4 1/4 1/2 3/4 | 4 | S(U(3)xU(1)xU(1)) | `000+0` | `++0-+0-0-0` | `-` | not 0 | not 0 |
| 1/4 1/4 1/2 1/2 1/2 | 4 | S(U(3)xU(2)) | `00+++` | `+000000---` | `-` | not 0 | not 0 |
| 1/4 1/2 3/4 3/4 3/4 | 4 | S(U(3)xU(1)xU(1)) | `0+000` | `0---000+++` | `-` | not 0 | not 0 |
| 1/2 1/2 1/2 3/4 3/4 | 4 | S(U(3)xU(2)) | `+++00` | `--00-0000+` | `-` | not 0 | not 0 |

**A third, axis 3: 42 fields** (26 up to inverse): 3 of order 1 or 2 (the three of the first list), 6 of order 3, 33
of order 6.

| turn | axis | fields | all fifteen hands equal | cubic anomaly 0 | mixed 0 | both 0 |
|---|---|---|---|---|---|---|
| none | 1 | 3 | 1 | 1 | 2 | 1 |
| a quarter | 2 | 14 | 1 | 1 | 5 | 1 |
| a third | 3 | 42 | 1 | 1 | 10 | 1 |

**In each list exactly one field leaves the charged states free of anomalies: g = 1.** What stands there: the whole
of SU(5); each of the sixteen states with the net hand -1, the neutral one too: the ten, the five-bar and the one,
once each, of one hand. (The count is the net one, as in B2063; pairs of both hands are not excluded by it.) On the
other fields the tables give what stands, the group left and the states that keep a hand; none of those is free of
anomalies.

**The statement on the fifteen hands, computed again** (`closing_fields.py`, section 3; another elimination than
B2064's script): the fifteen cubes charge^3, as forms in the four commuting charges, have rank 14, and the hands
without a cubic anomaly are the multiples of (1, 1, .., 1); for equal hands the sum of the charges is 0 as well. The
four charges commute with every g, and the anomaly is an invariant cubic form of the group left, so it vanishes if it
vanishes on them. So for every g: free of anomalies exactly if the fifteen hands are equal. In the lists the two
columns agree row by row.

### 3. The moves' own action on the five

The five as the functions on Z/5; W(L) the Weil representation's diagonal matrix e(3 c x^2 / 5) (the character of
x^2 / 2, with 1/2 = 3 modulo 5); the swap V = -F on even functions and +-i F on odd ones, F the Fourier transform
with e(2 c x y / 5). In the field Q(e(1/120)), exactly: V V = 1, det V = det W(L) = 1, V is unitary, W(L)^5 = 1, the
adds' relation L R^-1 L = R^-1 L R^-1 holds and its square is the count's own sign f(x) -> f(-x), which is +1 on
three and -1 on two and commutes with V. The two matrices generate a group of 240 elements, a faithful copy of the
2 x 2 matrices modulo 5 of determinant +-1. On an odd run the field is g = W(run), the letters' matrices multiplied
in the order of the lift U. Four variants were run (c = 1, 2; the factor +i, -i); every table below is the same in
all four.

All odd runs at once: the pairs (U, g) form a group of 11520, of which 5760 have an odd number of swaps
(B2056 has the same number).

| turn | pairs | g goes over at the least axis | at a larger axis | at no axis |
|---|---|---|---|---|
| none | 240 | 60 (order of g: 2) | 0 | 180 (orders 4, 12, 20) |
| a quarter | 1440 | 384 (orders 2 and 4; axis 2) | 480 at axis 6 (order 12), 576 at axis 10 (order 20) | 0 |
| a third | 1920 | 480 (order 2) | 0 | 1440 |
| a half | 2160 | no hand | | |

- **On which runs.** g has the order of the run's matrix A modulo 5, which is 2, 4, 12 or 20, and g goes over at the
  axis n exactly if that order divides 2n. Order 2 is trace A = 0 modulo 5 (30 of the 120 odd matrices); order 4 is
  A = 2 or 3 times the identity (2); order 12 is trace +-2 (40); order 20 is trace +-1 and A not a multiple of the
  identity (48). So: on runs that leave the cube unturned or turn it by
  a third, exactly if trace A = 0 modulo 5, and then at every axis the state allows; on quarter turns always, at
  axis 2, 6 or 10.
- **By name** (`moves_field_out.txt`, section 4): of the 42 odd runs of up to 8 adds, 28 have a hand; the moves'
  field goes over at the least axis on 7, at a larger axis on 10, at none on 11. The tick (order 20), three ticks
  (order 20, cube unturned) and L L F (the record's L L L P; order 12): at no axis. L F (the record's L L P): at axis
  6, not at 2. The least run on which it goes over at the least axis is L L L L F, of 5 adds; then L L L F F F and
  L F L F L F.
- **Never balanced.** On every odd action 1/2 is a phase on the three and the other two there add to 0 (computed on
  all 120; it is B2056's "minus a rotation"). So the five-bar has a state of weight 1/2 and the ten a state of weight
  0, and for b < 1/4 these have opposite hands, neither 0: on 3600 of the 3600 pairs with a hand. Where it goes over
  at the least axis with order 2, g is conjugate to diag(1, 1, 1, -1, -1), not along the count's own sign: two of the
  three and one of the two keep the phase 0.
- *Beside the card:* were the add allowed a factor from SU(5)'s centre (its own relation then holds only up to the
  centre), still no pair would be balanced with a hand; on third turns with trace A = 0 the field would be silent.

### 4. A larger axis, and a sign on the fibre

**A larger axis** (m times the least, m odd). For the three turns 2n (1/4 - b) = m/2, so the answer depends on m
alone:

- All fifteen have the still field's hand exactly if the phases are k_i/(2n) with integers k_i of sum 0,
  |k_i| < m/2 and |k_i + k_j| < m/2. (A state has that hand exactly if its weight is nearer to 0 than 1/4 - b; and
  then the sum of the five phases, a quarter of the sum of the ten's weights, is less than 5/8 in size, so it is 0.)
  Their number, the same for the three turns:

  | m | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 |
  |---|---|---|---|---|---|---|---|---|
  | balanced fields with a hand | 1 | 2 | 6 | 14 | 31 | 54 | 98 | 152 |

  Counted from the integers, and from the classes themselves where that was feasible (2n up to 44).
- **At three times the least axis the still field is no longer alone**: g = diag(e(1/2n), e(-1/2n), 1, 1, 1), n = 3,
  6, 9, leaves S(U(3)xU(1)xU(1)) and all sixteen states of one hand.
- A field beside the still one that leaves S(U(3)xU(2)) appears first at **m = 13**: k = +-(2, 2, 2, -3, -3), the
  direction of hypercharge. (B2063's |phi| < 1/24 for the open end on an unturned run is the same inequality.)
- All fifteen with the other hand: never, for any g and any turn. (Then theta_i = 1/2 + e_i with |e_i| < 1/4 - b;
  the ten's weights e_i + e_j lie within 1/4 - b of +-1/2 and cannot have both signs; so the sum of the e_i lies
  strictly between 5/8 and 5/4 in size, but it must be 1/2 modulo 1.) In the enumerations: 0.
- Silent fields. No turn: none (a hand is 0 only on a wall). A quarter: none; enumerated for every g with g^N = 1,
  N up to 64, and by this argument for all g: a hand is 0 for weights at distance between 1/8 and 3/8 from 0; say
  A = (1/8, 3/8); after g -> g^-1 at least three phases lie in A; two phases in A add to less than 3/8 or to more
  than 5/8, and all pairs among them do the same; with five in A the sum lies in (5/8, 15/16) or (25/16, 15/8); with
  four, and the fifth -z, in (1/8, 5/8), or it is 1 and then z and every other phase lie in (1/4, 3/8), a weight
  nearer to 0 than 1/8; with three, and the others -z1, -z2, in (0, 5/16), (-3/8, -1/16), (9/16, 7/8) or
  (3/16, 1/2); none holds an integer. A third: none at axes 3 and 9; 12 at axis 15, 10 at 21, 32 at 27, 48 at 33, 88
  at 39, 122 at 45.
- **The centre of SU(5)** goes over only when 5 divides n: first at the axes 5, 10, 15. It is nowhere balanced with
  a hand (no turn: five-bar and ten opposite; a quarter: one of them 0), and on third turns it is silent, all
  fifteen 0, from the axis 15 on.
- With the end open (the limit of large m) the balanced fields fill an open set round g = 1: free.

**A sign of type 3 + 2 on the fibre.** s = diag(1, 1, 1, -1, -1) along a parity of the counts that the run keeps.
Unturned runs keep three parities, quarter turns one, third turns none (on all 5760 pairs), so a third turn, the tick
among them, cannot carry the sign. On the runs that have a hand and keep a parity, U commutes with that parity's
unit, so the states that feel the sign follow the same rule for the hand (B2063, section 5; computed on all pairs).

- g must commute with s, so it lies in S(U(3)xU(2)), and the classes are counted under that group: by enumeration
  **6** on an unturned run at axis 1 and **50** on a quarter turn at axis 2 (the count by characters,
  C(N+2, 3) C(N+1, 2) / N with N = 2n, gives the same two numbers). Both lists are in `closing_fields_out.txt`,
  section 5, with the hands of d, L, u, Q, e and the neutral state.
- The closing does not see the fibre: the condition stays g^(2n) = 1.
- **Again exactly one is free of anomalies, g = 1**; the group left is S(U(3)xU(2)), all sixteen of one hand.
- g = s goes over as well. It is the same sign continued round T with the other value, and it gives Q and L the hand
  opposite to u, d and e. So with the sign there are two continuations round T, and the anomalies pick one.

### 5. Rows 6 and 7 of B2064's table

- **Row 7, "the field the moves would make on the five is still".** On a run closed with its least axis a field is
  one of finitely many (3, 14, 42; with the sign 6, 50), and the fifteen charged states are free of anomalies for
  exactly one of them, the still one. So there the row is **forced**, not chosen, by rows 2 and 6 together with the
  demand that the gauge theory left be consistent by itself. If that demand is dropped it is chosen among 3, 14 or
  42. With a larger axis it is **chosen among finitely many**: 2 at three times the least axis, 6 at five times, 14
  at seven times, and on third turns the silent fields from the axis 15 on. With the end open it is **free** in an
  open set. So the yes or no of row 7 becomes a yes or no about the axis: "the least one". Whether row 2 already
  counts that is main's to say; its text counts "an axis or none". On the reading without an axis (unturned runs,
  n = 1) the still field is forced.
- **What the moves would make** goes over the least closing on a quarter of the pairs with no turn or a third, on
  4/15 of the quarter turns, never on the tick or on three ticks, and is balanced nowhere. Between "field on" and
  "field off" there is no path through flat fields of this kind that go over: at a fixed axis they are finitely
  many. (Fields that are not flat, and flat fields with another holonomy on the fibre, were not looked at.)
- **Row 6, "the five is the records' own space and its group is gauged; matter is its exterior algebra".** Its count
  (the level, the group, the exterior algebra, and the number five) is not lowered by anything here. What changes is
  its tie to row 7: if the five is the records' own space, the gauge field has to undo the moves' action exactly, and
  at the least axis that is what the closing and the anomalies leave. *Beside the card* (`closing_fields_out.txt`,
  section 6): with opposite signs M on the ten and the five-bar no field is free of anomalies at a least axis; on
  unturned runs with an axis of order 5 the four elements of the centre other than 1 are. So at the least axis
  B2063's "the anomalies tie the two signs" holds for every field, not only the still one.

## The expectation of PLAN.md, and how it came out

- "A field goes over exactly if its 2n-th power, with the quarter and the spin, is what a disc asks for; finite
  order; finitely many up to conjugation": **as expected** (item 1).
- "With all fifteen hands required equal the centre of SU(5) and little else should survive": **wrong about the
  centre.** It does not go over at any least axis (order 5 divides none of 2, 4, 6), and where it goes over it is not
  balanced with a hand. What survives at the least axis is the still field alone.
- "The still field among them on every run that has a hand": **as expected.**
- "The still field not the only one on runs that leave the cube unturned": **wrong at the least axis** (n = 1: it is
  the only one of three); right from the axis 3 on, and equally on quarter and third turns at three times their
  least axis.
- The two stated failures did not occur: the count is finite at every axis, and the still field goes over wherever
  B2064 says the state does.

## The decisive script

`decisive.py` (python3; standard library and python-flint; about 20 seconds). It recomputes with its own code the 26
lines the result rests on, prints each as "DECISIVE: ...", compares them with the values written in the file and
exits 0. The moves' action on the five is computed twice in it: in Q(e(1/120)) and in the integers modulo 241, where
e(1/120) is an element of order 120; the five lines agree.

- SHA-256 of `decisive.py`, first 16 hex digits: `b7fa43a035236696`
- SHA-256 of `decisive_out.txt`, first 16 hex digits: `65e463bcd95a8e26`

Other files: `k4core.py` (definitions), `closing_fields.py` -> `closing_fields_out.txt` (items 1, 2, 4; about a
minute), `cyc120.py` (the field Q(e(1/120))), `moves_field.py` -> `moves_field_out.txt` (item 3; under a minute).
Each output was produced twice with different hash seeds; the files were byte for byte the same.

## The control

`python3 control.py` exits with status 1 and no traceback. Planted error: **the holonomy of T T done n times is asked
to be +1 where B2064 asks for -1** (the turn of the frame round the disc's edge forgotten). The decisive comparison
then fails on 16 of its 26 lines (0 to 4, 6 to 8, 11 to 13, 16 to 19, 22). A second planted error,
`python3 control.py swap`: the swap takes the factor 1 in place of i on the odd functions; lines 20, 21, 23, 24 fail.
Without a planted error the same comparison passes; if a planted error were not caught the status would be 2.

## What would make the result fail

- A class of g at a least axis, other than g = 1, whose fifteen hands are equal: none among the 3, 14 and 42.
- A field with g^(2n) different from 1 that satisfies the condition on all its weights, or an axis that is not an odd
  multiple of the least on which some field does.
- An odd pair (U, g) of the moves' own action with all fifteen hands equal: none among 5760, in four variants.
- If the disc asked something else of a field than B2064 says, or if the hand of a state with a field were not
  B2053's rule at 1/4 + weight, or if the closed space did not keep the open one's hand when a field lies along the
  run: every table here would change. These are taken from the record, not shown again.
- If the anomalies of the fifteen need not vanish by themselves, "forced" in item 5 becomes "chosen among 3, 14, 42".

## What was not done

- No field with a holonomy along a and b other than the sign of type 3 + 2: flat fields of SU(5) that do not
  commute on the fibre were not looked at.
- The hands were not computed a second way. B2064's count at the two special points was not made with the field in
  place, and no wave equation was solved.
- The three general statements of item 4 that rest on an argument (the description by integers; never the other
  hand; no silent field on a quarter turn) were enumerated only as far as stated: the first from the classes
  themselves for 2n up to 44, the second on the axes 1 to 15 (no turn), 2 to 22 (a quarter), 3 to 21 (a third), the
  third to g^64 = 1. Silent fields on third turns were enumerated to axis 45 and not classified.
- Only SU(5) with the one, the five-bar and the ten. No other group (P-905 is left alone), no Spin(10).
- Only the anomalies of continuous gauge transformations (cubic, and mixed with gravity). No energy: which field
  costs least was not asked.
- Which run, which hand, three generations: nothing is said. No size, mass, angle or coupling; no comparison with
  data.

## For the orchestrator

- PLAN.md's "add, add, tick (axis 2)": the run with the least axis 2 is L F, the record's L L P (add, add, swap).
  L L F, the record's L L L P, turns the cube by a third (`moves_field_out.txt`, section 4).
- PLAN.md says "the eleven odd runs of up to five adds". Up to rotation `moves_field.py` counts 1, 1, 2, 2, 4 = 10
  of sizes 1 to 5, and 42 of up to 8 adds, which is B2053's number.
