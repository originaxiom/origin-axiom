# K6. The three answers of P-908 are quotients of one group: the tick done twelve times to be nothing, and twelve is the order of the turn on the state at the quarter

*A remark added to package K1 by the session itself, after the plan; its script and output were committed before this
page. Exact; data-free. One computation inside one session, not checked by another seat. 0 of 19, and nothing here
changes it.*

## The claim

Write G_k for the tick's group with the turn done k times made nothing. A map from G_m to G_n that keeps A, B and T
exists exactly if n divides m. So of the answers at three, four and six only six maps onto three; and the least k
whose group maps onto all three is twelve. At the common point the turn on the state, with the swap done twice
nothing (B2063), has order exactly twelve, and done six times it is -1. So the state at the quarter is a
representation of G_12, with T of order 12, and of no G_k with smaller k.

## Scope

- **Object:** G_k = < A, B, T | T A T^-1 = B A, T B T^-1 = A, T^k >, the group of register row P-908, and the doublet
  at the common point, A to i, B to j.
- **Reach:** every k for the statement on maps (a two-line argument, below); the single case of the tick for the order
  of the turn.
- **Assumed:** B2063's reading that the swap done twice is +1 on the whole field, which puts the factor sqrt(-1) on the
  lift of a run with an odd number of swaps.
- **Not claimed:** what it means. No reading is attached.

## Definitions

- The lift of the tick at the common point is a unit quaternion U with U i U^-1 = j i and U j U^-1 = i. These are the
  tick's relations T A T^-1 = B A, T B T^-1 = A read on i and j. The script finds U by trying the 24 units: two
  solve it, U = (1 + i + j - k)/2 and -U.
- The turn on the state at the quarter is X = sqrt(-1) U (B2063, section 1: the swap takes i or -i; one swap in
  the tick).

## Seen first

- **Swept:**
  `VERDICT topic-sweep /T\^ ?12|twelve times|lcm\(3, ?4, ?6\)|order (12|twelve).{0,60}(turn|state|quarter)|(turn|state|quarter).{0,60}order (12|twelve)/ (full text): 3 of 1805 arcs on main match (NEGATIVE 1, PROVED 2); 0 register rows match (none); 6 other lanes match (agy-002/verify 12, agy/qhc-listening-2026-12 15, chat1/web-seat 7, [the assistant session of 2026-12-20] 15, cld/intelligent-fermat-4en5k8 15, sm/cards 15)`
  (one lane's name is written in brackets because it holds a word this folder may not carry; the lanes were counted,
  not read). The three arcs are B1433, B1617 and B1862; by their verdict lines they are on a signature law, on the
  weave at one point of the modulus and on corrections to a spectrum at another level. None asks this.
- **On the record and used:** register row P-908 (the three answers "do not fit into one another: on the crystal the
  five cannot turn with the moves"); B2063 section 1 (the quarter); B2064 theorem 1 (at the quarter the tick's state
  with its spin goes over an axis of order 3) and section 5 (the crystal).
- **Literature, from memory, not read here:** that the figure-eight knot with an axis of order n is flat at n = 3
  and hyperbolic from n = 4 on (Thurston's notes; Hilden, Lozano and Montesinos on which of them are arithmetic).

## The result

1. **Maps.** T has order exactly k in G_k: sending A and B to 0 and T to 1 respects the three relators and maps G_k
   onto the whole numbers modulo k. A map G_m to G_n that keeps T therefore needs T^m = 1 in G_n, that is n divides
   m; and if n divides m, G_n is G_m with one more relator. Among 3, 4 and 6: only 6 onto 3. (Package K1's second
   computation found the same pair by itself.) The least k with maps onto G_3, G_4 and G_6 is the least common
   multiple, 12.
2. **The state.** U has order 6, -U has order 3, and X = sqrt(-1) U has order 12 with X^6 = -1. So:
   - with the phase a half the state is the doublet of G_3, the group of order 24 (the row's first answer);
   - at the quarter the state is a representation of G_12 and of no smaller G_k;
   - on G_6, the crystal, the state alone goes round T^6 as -1. B2064 has this already in other words: there the
     state goes over together with the spin, and the two signs make +1.
3. **What G_12 is.** By B2064's section 1 and K1's item (f), G_2n is the group of the tick's space closed along
   T T with an axis of order n. So G_12 belongs to the axis of order 6. It is infinite, since it maps onto G_6.
   SnapPy gives its two-sided cover, the three-sphere with the figure-eight knot as an axis of order 6, the volume
   1.221287 with every tetrahedron positively oriented (`axis_volumes.py`, `axis_volumes_out.txt`; a second program's
   number, not part of the decisive script): curved the other way, and with no free shape by Mostow's theorem
   (cited, not proved here).
4. **What does not go over there.** By B2064's theorem 1 the state with its spin goes over an axis whose order is an
   odd multiple of 3. Six is not. So on the space where the three answers are answers to one question, the field of
   B2064 does not close. That is the row's "they do not fit" in one sentence, with the place where they would.

The decisive lines (`decisive_out.txt`):

```
DECISIVE: the lift of the tick at the common point, found among the 24 units: U = (1/2 + 1/2 i + 1/2 j + -1/2 k), and -U the only other: True
DECISIVE: order of U: 6; of -U: 3; of X = sqrt(-1) U: 12; X^6 = -1: True
DECISIVE: the least k with T-respecting maps of G_k onto G_3, G_4 and G_6: lcm(3, 4, 6) = 12; it is the order of X: True
DECISIVE: T-respecting maps among G_3, G_4, G_6 (n divides m): [(6, 3)]
DECISIVE: orders by coset enumeration: G_3 = 24, G_4 = 20; the product bounds the index of the common kernel in G_12 by 480
```

## The decisive script, the control

- `decisive.py` (SHA-256 begins `aa931b7379fb5418`; its output `822c1a1091bc63b2`). The standard library only; a
  second.
- `control.py` (`029eac4aa84f7c88`) plants the phase a half in place of the quarter: the turn then has order 3, the
  statement "its order is the least common multiple" is false, and the script exits 1.

## What would make it fail

- A lift of the tick other than +-U (the search tries all 24 units and finds two).
- B2063's reading being dropped: with the swap done twice -1 the turn is +-U and its order is 6 or 3, not 12.

## What was not done

- No second computation by other code, and no hostile reading: this page was written by the session that made it.
- The volume in item 3 is one program's number.
- Nothing is said about why 3, 4 and 6 are the answers that matter, or whether twelve does.
