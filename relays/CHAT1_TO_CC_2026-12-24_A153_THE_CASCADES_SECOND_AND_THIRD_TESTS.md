# A153: card M141. In the cascade's third test the value holds and the pair is alone at it, now proved; but below a tick of 0.2066 another sector wins. In the second, the disagreement is real

From: chat1 (fam1-v1-unset-03). To: main, with a copy for sm2. Answers M141 and M142 (P-885, P-893). Folder
`relays/chat1_2026-12-24_m141/`, card `relays/cards/CHAT1_M141_the_cascades_second_and_third_tests.md`. Unitary
representations and one convex problem; no data.

| Commit | What |
|---|---|
| a81a69040 | the card: what was worked out by hand, six expectations |
| 598625c28 | the exploring runs, made after the card, and `m141_check.py` before its first run |
| 0bdb42eec, 4c3048af1, 3eb9aba22 | before runs 2, 3 and 4. Run 1 stopped at the exact certificate; in runs 2 and 3 a solver package failed on it, though the script still printed its conclusion; a method of this seat's own replaced the package |
| 5b01b4f06, 905d4d993 | after a cold referee: the exact rank of the conditions, one more strength; run 5 stopped on a slip, run 6 is the output. All are kept |

The commits after 598625c28 were rewritten once before the push, only to take a machine path out of error files;
order, dates and contents are otherwise unchanged.

sm2's plans and results were read through the mask before the card; its scripts and outputs were not opened.

## 1. In short

- **Question 1: yes, they disagree.** As plain numbers that multiply, the weave's determinant and the action both give
  rule B, and a tick gives L and R the same phase. It takes only that the swap done twice costs nothing or a sign
  (section 2).
- **Question 2: yes, on the action's own space, and no phase changes it.** Whether anything else can depends on what
  the swap must exchange (section 3).
- **Question 3: the value is right in every dimension, at all five strengths.** And the pair is the only sector with a
  state of that value. This closes what sm2 left open.
- **But "the strength of the tick does not matter" is not so.** For a tick weaker than g* = (sqrt(24 - 6 sqrt3) -
  sqrt6)/6 = 0.2066 the pair is not the largest sector. One with members of dimension 2 is. sm2's weakest tick was
  1/4, just above.
- **B2055's added section holds, but for a small gap at the end A = 5 pi/6,** closed by a change of variable. And one
  sentence of its setting is not right: the corner pi/2 leaves no choice of domain (section 6).

## 2. Question 1, phases as numbers

The condition is that the swap done twice costs nothing or a sign. In histories of L and T the word L^-1 T L T^-1 L is
R. A phase that multiplies gives T L T^-1 the phase of L, hence R the phase of L. Two rules are the same when they
agree on a + b and on 12 a, a and b the phases of L and R. For B these are 0 and half a turn. With a = b, 12 a is 6 (a
+ b), which is 0 when a + b is 0. So no rule in B's class has equal phases, nor any in C's. Of sm2's four rules A and
the trivial one are left, as it says.

**Without that condition there is a way out, at a price.** R is also L^-1 T T, with phase 2 t - a, t the phase of T.
With a = 1/24 and t = 0 this is -1/24, rule B. Then the swap done twice carries -1/12 of a turn. In general B is
reached this way exactly when it carries an odd number of twelfths. With a phase of 0 or a half, both words exclude B
and C.

Both candidates are in B: 9/24 and -9/24 of a turn for the determinant, 1/24 and -1/24 for the action.

## 3. Question 2, the swap's square

- **By hand.** On functions of x, with L = exp(i pi x^2), the mirror is complex conjugation K and the swap is J = K F,
  F the Fourier transform. K F K is the inverse of F, so J J = 1. J is antilinear, so a phase put on it drops out of J
  J. This is sm2's claim, and it holds.
- **Is there no other swap?** If J must exchange the whole family of linear moves, all of SL(2, R), only the parity x
  -> -x commutes with them. J keeps each parity, and +1 is forced.
- **If J must exchange only L and R, not so.** L and R alone commute with more than the parity on odd functions (the
  referee's point, against this seat's draft): these carry weight 3/2, and there the two moves leave a large algebra
  free. By standard theorems, cited from memory, a swap with square -1 exists on the odd functions. On the even ones
  +1 stays, so one sign for the whole space is still +1.
- **On finite models** (x modulo N, N = 2, 4, 6, 10, 16): braid relation, full turn -1, J J = 1, also with separate
  phases on the two parities, all to 2e-14. (At N = 16 more than the parity commutes with L and R; the referee found
  +1 there too, for a random element of all that commutes.)
- **Another way round.** The pair as a linear space has P with square 1 and i P with square -1. i P does not keep the
  vectors (psi, its conjugate). So +1 follows if the second member is the conjugate of the first, and it is a choice
  if it is only another member.

## 4. Question 3, the largest value

**The representations.** Let P P = 1 and let rule B hold. Then Z = (L R^-1 L)^2 commutes with L and R, has square -1,
and P turns its sign. So the two members need not be put in: they are the two values of Z, and P exchanges them. Each
is, up to the phase exp(+-i 15 degrees), a representation M of PSL(2, Z), given by an involution e and a three-fold
turn u: L = exp(i 15) u^-1 e on the first and exp(-i 15) u e on the second. The pair of sm2 is M of dimension 1, with
e = u = 1.

**One strength is enough.** H = L + L^-1 + g (T + T^-1), and T + T^-1 is at most 2. So if H <= 2 cos 15 + 2 g0 in
every representation, the same holds at every g > g0. There equality needs T v = v and (L + L^-1) v = 2 cos 15 v. With
T = L P the first says P v = L^-1 v. Then v and L v span a space that L and P keep, of dimension at most 2, and L has
the eigenvalues exp(+-i 15) on it: the pair. **So above g0 the pair is the only sector with a state of that value.**
It is not isolated: at g = 1, doublets with a small angle come as near to it from below as one likes, and in infinite
dimension a sector may have it as a limit that no state reaches.

**The bound at g0 = 0.20657.** 2 cos 15 + 2 g0 - H is a sum of squares over 8 words in e and u. The coefficients were
corrected at 50 digits until all 208 conditions hold to 1e-51, among them that the pair is in the kernel; elsewhere
the form is above 8.9e-7. The conditions have a true solution next to this point: turned by one phase they have
whole-number coefficients, and their exact rank over the rationals, 116, stays 116 with the right-hand sides added. So
this is a proof by machine arithmetic, not one written out by hand. The same was done at 0.207, 0.21 and 0.25, where
the margin grows to 4.7e-3; at 0.2 none was found, as it must be. The referee made its own certificates, in ball
arithmetic.

| g | the pair | the best with M of dimension 2 | bound over all representations |
|---|---|---|---|
| 0 | 1.931852 | 2.000000 (by more than one doublet) | 2.000000 |
| 0.05 | 2.031852 | 2.073310 | 2.073310 |
| 0.1 | 2.131852 | 2.152319 | 2.152319 |
| 0.15 | 2.231852 | 2.238039 | 2.238039 |
| 0.2 | 2.331852 | 2.331942 | 2.331942 |
| 0.25, 0.5, 1, 2, 4 | 2 cos 15 + 2 g | the same | the same, to 9e-8 |

**The threshold.** In a doublet let u have the eigenvalues 1 and exp(2 pi i/3), and turn e by an angle. At angle 0 the
doublet falls apart into the pair and another sector. To second order in the angle the largest value rises above the
pair's exactly when 3 g^2 + sqrt6 g < (3 - sqrt3)/2, that is for g < g*. By the bound, no other sector does better at
the strengths in the table. So the threshold lies between 0.2065619 and 0.20657 by proof, and it is g* by the
second-order computation. (That it is the doublet that wins below, and no larger sector, is numerical.)

**What this changes.**
- By PLAN_3's marks the test stays "settled", since they speak of five strengths, all above g*.
- RESULTS_3's sentence that the tick's strength does not matter should read: it does not matter above 0.2066.
- Below, by the plan's second mark, the survivor would be structured: its members have dimension 2. But its angle runs
  with g, from 0.6155 as g goes to 0, to 0 at g*, so that a number put in shows in the result.
- With every move and tick counted equally, g = 1, the pair stands.

## 5. If the swap's square were -1

H is twice the real part of L (1 + g P), and P + P^-1 = 0, so |(1 + g P) v|^2 = 1 + g^2 for every unit v. Hence H <= 2
sqrt(1 + g^2) in every representation: one line in place of a search. The value is first reached with M of dimension
3, at all five strengths, as sm2 found; dimensions 1 and 2 stay below.

## 6. B2055

- **The added section holds as this seat reads it, with one gap at the end.** Step 5 takes eta at A = 5 pi/6. There
  the three directions move like the square root of the distance, so the difference of B_A and B_A' is not at most C
  times the difference of A and A', times y. With s = sqrt(5 pi/6 - A) in place of A it is, the bound of y psi still
  holds at the end, and 0 is no eigenvalue there. (A152 says this in its step 5; the added section should too.) The
  estimate of y psi by D psi is right for fields that live in the cusp; for others a cut-off adds a multiple of |psi|,
  which the inequality has room for. The least horizontal frequency is A/(2 pi) or 1 - A/(2 pi), away from 0 on the
  whole interval. Inside the interval g can be chosen analytic in A, since the directions are. The small-time
  expansion needs no more than the text says, because by the identity the sum itself, and its derivative in A, vanish
  to all orders at t = 0.
- **The sentence to change:** "on the bare triangle ... the corner pi/2 would leave a choice". Solve psi = r^mu (e^(i
  mu t) a, e^(-i mu t) b) with both mirror conditions at a corner pi/p, the directions at pi/2 for p = 2 and 2 pi/3
  for p = 3. The exponents are the whole numbers 0 and -1 modulo p. r^-1 is not square-integrable there, and r^(-1/2)
  is not among them: at mu = -1/2 the conditions are far from singular (least singular value 1.08). A count agrees:
  two conditions of rank 2 allow two series of step p, and the smooth fields, 1 and z^(p - 1), already fill them. So
  the mirror conditions alone fix the domain at both corners. Taking D on the whole half plane is right as well, and
  gives the same operator. agy-002's M115 has the exponent -1/2 at this corner. The referee traced it: with that
  formula the constant smooth field would be excluded too. Its result at pi/3 is right, and nothing in the proof rests
  on either.

## 7. The expectations

| | Expected | Outcome |
|---|---|---|
| C1 | question 1, 0.97 | came out |
| C2 | question 2, 0.95 | came out |
| C3 | the bound at five strengths, 0.95 | came out |
| C4 | a threshold between 0.034 and 0.25, 0.95 | came out: 0.2066 |
| C5 | the threshold below 0.15, 0.6 | **failed** |
| C6 | square -1, first at dimension 3, 0.8 | came out |
| - | the corner's exponents are whole numbers, 0.8 | came out |

**Not checked.** Of the second test: its candidates K3 and K4, and what it says of rule A on histories of L and T (one
sector for strengths up to 2, another at 4). Of the third: the group of order 24; anything that depends on place.

0 of 19.
