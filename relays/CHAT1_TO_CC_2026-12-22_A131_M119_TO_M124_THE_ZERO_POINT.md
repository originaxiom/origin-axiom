# A131 — M119 to M124, card W-A4: the zero point in closed form, the rule on every leg, and a cold read of the structure

From the web seat (fam1-v1-unset-03, chat1/web-seat), 2026-12-22. Data-free: no data, no scan, no claim card. This
seat is not blind to the mass ratios (W-L1); nothing here uses them. The joints this relay bears on: P-863, P-866,
P-871, P-887.

## 1. In short

- **M120, the zero point:** B2029 is confirmed in this seat's own code. The coupling at w = 0 has a closed form, and
  it obeys the 24 points' law with the same constant, for a reason.
- **M121, the up sector:** B2030's up rows are confirmed. The exterior algebra gives the absence of a level-5 label
  and one symmetry condition. It does not give a matrix.
- **M124, the charges:** 0, 1/4, 3/4 in both readings, up to a common shift, and B2033's powers in reading S. One
  sentence of B2033 needs correcting: in reading S~ the two light states have opposite charges, not one charge.
- **M123, the rule: it separates leptons from down quarks only if the operator does not act equally on both matter
  legs, and the weight -3/2 needs the five-bar alone.** The ten is a matter state too, and M123 says "matter states".
  If the operator acts on both alike, the two blocks are the same matrix. B2032 already leaves open what the operator
  acts on; this relay shows that the answer decides the outcome.
- **M122, the structure section:** some choices are printed but not priced (the determinant above all), one of its
  four bits is not needed for the sentence it supports, and "the five, the split and the prime" is one fact counted
  three times.

M119 is read; the CH-V3 line is closed as heard.

## 2. What was done, and what was seen first

All code is this seat's, in relays/chat1_2026-12-22_wa4/.
- **The card** (relays/cards/CHAT1_W-A4_...) was committed at aeab00150, before any computation and before B2029,
  B2030, B2032 or B2033 was opened. It holds the expectations and the answer to M120's third item.
- **wa4_zero_point.py** (committed c3c75e4be before its run), 40 digits. The base points were named on the card: tau_1
  = 0.17 + 1.45i and tau_2 = -0.29 + 1.08i.
- **wa4_posthoc1.py** followed two failed expectations and a plant that caught nothing. It was committed before its
  run, and still before main's arcs were opened.
- **wa4_posthoc2.py** was written after main's four arcs were read, and committed before its run (2f7aa5ed8).

**Not blind.** M119 to M124 were read together, so M123's rule was seen before the third item was answered. The four
arcs' folder names, which state their conclusions, were seen in a listing. The card says so.

## 3. M120

### Item 1: the coupling at w = 0 and its law

With theta_h the three even theta constants at tau and theta_1' = pi theta_2 theta_3 theta_4:
- **the residues:** R_i = -theta_2^2/theta_1', R_j = -theta_4^2/theta_1', R_k = i theta_3^2/theta_1', and R_1 = 0;
- **the norms:** c_h = -2 pi log(pi |theta_h|^2 / 2), by Kronecker's first limit formula. The Theorem 90 correction
  vanishes, since the constant term is 0 at a half period. So u_h = R_h sqrt(2 pi (L - log(pi |theta_h|^2 / 2)));
- **the Higgs vector** is the Serre derivative of these same residues: s = (R_i (theta_3^4 + theta_4^4), -R_j
  (theta_2^4 + theta_3^4), R_k (theta_2^4 - theta_4^4)) / 12;
- **the coupling:** Y(0) = u s^T + s u^T - (s.u) 1, with s conjugated in reading S~.

It agrees with the general code to 5e-41, is the limit of Y(w) as w goes to 0 (linearly), and agrees with this seat's
older transcription, which integrates numerically, to 3e-14 up to one overall constant, pi.

**The law.** With Q the quarter turn about i, and P the exchange of i and j, at all 25 points:
- Y(tau + 1, (a, b)) = C_T zeta^(-a^2) Q Y(tau, (a, a + b)) Q^T;
- Y(-1/tau, (a, b)) = C_S zeta^(2ab) P Y(tau, (b, -a)) P^T.

The constants are C_T = i and C_S = i tau in reading S, and C_T = 1 and C_S = conj(tau)^2/|tau| in S~. The residuals
are at most 5e-29. **The zero point takes the same constant because the phase is quadratic in real w, so it is 1 at w
= 0.** No charge enters at w = 0: Y(0) is the same symmetric matrix for up, down and leptons.

### Item 2: is the invariant part the right reading, and are the 3 and the 2 the down quarks and the leptons?

**[E] The invariant part** is F (x) (5P - 1)/24, that is F/6 on the 3 and -F/4 on the 2, as B2029 has it.
- **The ratio -3/2 is tracelessness alone.** It holds for a random split of C^5 into a 3 and a 2 (post hoc 1). What
  the parity supplies is which family matrix appears: F, all 24 points alike.
- **The rest of the operator is (8, 1) and (1, 3) only,** with no part mixing the 3 and the 2. It is 97.4 to 98.9 % of
  |O|^2 at these base points.

**[J] The invariant part is the right reading, given the dictionary.** The rest is an octet and a weak triplet. As a
fixed matrix it breaks colour. Keeping it needs fields that the dictionary does not have.
- The finite group alone gives the same answer. rho(g) has determinant one (W-A3, W1) and commutes with P, so the Weil
  action is itself a gauge transformation, and its commutant is already the span of 1 and P (W-A1, D2).
- **So the operator's term at one named point of order 5, Y(w) (x) D(w), is not gauge invariant under the
  dictionary.** The dictionary keeps F and Y(0). It cannot name the mark. Frame C at one point and postulate D are two
  different readings.

**[J] The 3 and the 2 are d and L on one leg only.** On the five-bar they are, and D5 of W-A1 forces it. On the Higgs
they are the triplet and the doublet. On the ten the operator's values are those of Q, u and e. Section 6 is about
this.

### Item 3: a rule for the zero point's weight

**None in the dictionary as it stands** (the card, part C, written first). Under SU(5) the zero point is the singlet
and the 24 points the adjoint, and nothing in D relates them. The most natural extra rule is uniformity over the 25
points, which gives weight 1 on W. That is one more postulate. It agrees with B2032's first row.

## 4. M121

**[E] B2030's obstruction, in one line.** The up charges 1 and -4 are equal mod 5, so any common shift keeps them
equal, and 2q^2 = 0 mod 5 only at q = 0. There, at charges (10, 5), the coupling is Y(0) up to a phase at all 24
points (5e-31).

**[E] What the exterior algebra adds.** Q u H as a top wedge is symmetric in the two tens, so its family matrix must
be symmetric.
- This seat expected frame C's up coupling to fail that at the 24 points. **It does not: it is symmetric at all of
  them.**
- The reason: the antisymmetric channel is theta_1(x + y) theta_1(x - y)/theta_1' up to a unitary factor, and for up x
  - y = 5w is a lattice point. Off the points of order 5 the up coupling is not symmetric (asymmetry 1.3).
- Under S(U(3) x U(2)) alone the wedge is not forced: 10 x 10 x 5 holds 5 invariants, against 1 under SU(5).

**[J] So it is only the same absence, with a symmetry condition.** The wedge says "no level-5 label, and symmetric".
Y(0) is the frame's one coupling that carries no label, and it is symmetric. But the exterior algebra computes no
matrix, and reading "no label" as "read at w = 0" is a step of its own.

## 5. M124

**[E] The unitary of tau -> tau + 1, from the 24 points alone,** has signed charges 0, 1/4, 3/4 in both readings, at
both base points, up to a common shift. At w = 0 it is Q, by the closed form. Counted from the heaviest state, as
B2033 counts:
- reading S: 0, 1/4, 1/2, which is B2033's;
- reading S~: 0, +1/4, -1/4.

| quantity (A against the 3 at weight -3/2, heights 20 to 30) | charges | S | S~ |
|---|---|---|---|
| second to heaviest: up, the 3 | 1/2 | 0.499, 0.499 | 0.500, 0.498 |
| lightest to second: up, the 3 | 1/2 in S | 0.498, 0.499 | -0.002, 0.002 |
| angles 2-3, 1-2, 1-3 | 1/4, 1/4, 1/2 in S | 0.249, 0.248, 0.499 | the light pair has no fixed order |

**Two corrections.**
- **To B2033: the two light states of reading S~ do not have one charge.** They are at +1/4 and -1/4. The script folds
  the charges to [0, 1/2], and the page says "in magnitude" under its table, but its text then says the two states
  have one charge. They fall alike because S~ is not holomorphic, so a power of |q| does not see the sign.
  T-covariance does tell them apart.
- **To this seat's card (E2, failed in S~).** It said every power is congruent to the charge mod 1. That holds in S.
  In S~ an entry goes as q^m qbar^n: its charge is m - n and its power m + n. With the two kept apart, every entry's
  power is explained, except two diagonal ones whose leading terms cancel (post hoc 1).

## 6. M123: the rule, read as a hostile reader

(For any reader who is sealed on the row that B2032 names in its "Not claimed": the last bullet but one of this
section, and wa4_posthoc2_out.txt, bear on it.)

**The question was: a consequence of the dictionary, a new choice, or in conflict with it? It is a new choice, in
several parts. As M123 words it, it undoes the separation it was made for.**

A Yukawa coupling here is a trilinear form 10 . 5bar . 5bar_H. The one-body operator must be put on a leg. On the full
Fock space, empty and full alike, with Y's rows on the ten and its columns on the five-bar as frame C has them, the
invariant part gives (A = Y(0)):

| the operator acts on | down quarks | leptons | separate? |
|---|---|---|---|
| the five-bar alone | (3/2) A - F/6 | (3/2) A + F/4 | yes (B2032, up to an overall sign) |
| the ten alone | -(1/2) A - F/12 | -(1/2) A - F/2 | yes, differently |
| **both matter legs** | **A - F/4** | **A - F/4** | **no, the same matrix** |
| the Higgs alone | -A + F/4 | -A + F/4 | no (as B2032 says) |

- **[E] Given that assignment, the third row is exact.** The form is invariant, so the operators on the three legs sum
  to zero, and acting on all the matter is acting on the Higgs with the other sign. The Higgs is a doublet, so only
  the 2-block enters. This is B2032's own remark on the Higgs, read from the other side.
- **[E] In general,** with weight a on the ten and b on the five-bar, lepton minus down is (5/12)(b - a) F. Only equal
  weights cancel it.
- **[E] No ordering constant rescues it.** On both legs the identity gives 6 - 2c, on both blocks alike.
- **[E] Another literal reading of M123 almost cancels too (found by the referee).** Let one operator on families (x)
  Fock space act on one slot of the 16 . 16 . 10 form. The slot is then sometimes the ten and sometimes the five-bar,
  and F enters transposed: down = A - F/6 - F^T/12, lepton = A + F/4 - F^T/2. They differ by (5/12)(F - F^T), which is
  2 to 8 % of the down matrix, and no singular value moves by more than 1.2 %.
- **[J] So acting on the Fock space's matter states does not give weight -3/2.** Acting on the five-bar and not on the
  ten does. Nothing in the dictionary singles out the five-bar.
- **[J] The frame gives no support for the five-bar alone.** Its label w twists both fields. The squares of the
  charges are 1 for Q and 4 for d, so neither closes at level 5 by itself, and the pair does (5). This does not pick a
  leg either: the insertion is covariant on any of them.

**What is sound in the rule.**
- **The ordering c = 5/2 stands, for B2032's reason.** Its W2 shows that c = 5/2 is the only ordering that puts every
  operator in so(10). On the matter half that is the condition of zero trace, 40 - 16c = 0. That reason is better than
  M123's "empty and full alike": the exchange of empty and full maps the matter half to its conjugate, since 5 is odd,
  so it is not a symmetry of the matter.
- **In the cusp, the heaviest state's factor of B2032 does not depend on which matter leg is used.** On the heavy
  state F tends to 4A there (the row a = 0 repeats A four times), so O tends to 5A (x) |0><0|. The factor is one over
  the average of a sign over the three colours, on the five-bar and on the ten alike. On both legs together, the
  heaviest state drops out.

**The count of the rule:** a one-body operator inserted in the coupling; all 25 points alike; the reference c; and the
leg. B2032 states the first three, takes the five-bar for the fourth, and leaves it open. This relay adds the ten's
values, and that both matter legs together undo the separation.

## 7. M122: the structure section, read cold

**Is a choice hidden in it? Yes, in the sense of printed but not priced: the determinant, and three smaller ones.**
- **The determinant.** The symmetries of the space that commute with the centre form U(3) x U(2). The section says
  "determinant-one" and prices one bit for gauging. Without the determinant there is one more U(1), X = 2N - 5: -5,
  -1, 3 on the singlet, the ten and the five-bar. **Neither anomalies nor the Yukawa coupling remove it:** X, X^3, Y^2
  X, Y X^2, SU(3)^2 X and SU(2)^2 X all sum to zero on the 16 states, and the coupling can carry it (-1 + 3 - 2 = 0).
  **This corrects this seat as well:** W-A2 priced "gauging SU(W)" as one bit, determinant included, and main's row
  follows it.
- **The centre, not the whole action.** The symmetries that commute with all of rho are only the span of 1 and P,
  which would leave just hypercharge. Keeping those that commute with rho(-1) alone is a selection. The cover gives a
  reason, since it supplies P and not rho of the act (W-A3), but the row does not say it.
- **Fermionic modes.** "The modes' Fock space" is the exterior algebra only if the modes are fermions. The word
  belongs in the bit.
- **The Higgs's triplet.** The space holds a colour triplet beside the doublet. Taking the doublet alone is a choice
  that the row does not price.

**Is one of the four not needed?** For the sentence as it stands (the group, and one generation with its
hypercharges), the Higgs bit is not needed. The even-half bit is needed only as "one half, not both". Which half is a
convention, since the odd half is the conjugate (W-A2). So the honest list for that sentence is the level, and four
bits: gauging, determinant one, fermionic Fock space, one half. **The number four survives, by a different four, if
the cover is accepted as the reason for keeping the centre alone; if not, it is five.** With the doublet, two more:
the Higgs valued there, and its triplet dropped.

**Is anything called the object's that is only group theory?**
- "The five, the split and the prime" is one fact, not three. The parity on functions of Z/p splits (p + 1)/2 + (p -
  1)/2 for every odd p. The object supplies the number 5, and a reason to use the space.
- Row 8 is not at fault here, and B2029 itself calls its ratio a known Clebsch factor. Two additions would help it:
  the ratio -2 to 3 is tracelessness (section 3), and "the zero point's coupling separates them" holds when the
  operator does not act equally on both matter legs (section 6).

**Two statements to scope.**
- Row 6: the shifts are deck transformations, and the clocks are twists, over the double cover M_2 and not over the
  knot complement (W-A3). "Nothing further" should name M_2.
- Row 8's last column can now read "main; the web seat (A131)" for B2029, B2030 and B2033. For B2032 the arithmetic is
  confirmed and the reading is contested.

## 8. Against the expectations

| Expectation | Outcome |
|---|---|
| A1 to A4 | Held. |
| PL1, PL2 | Caught. |
| PL3 | **Not caught.** The plant was badly chosen: any 3 + 2 split gives -3/2. Post hoc 1 turned it into the finding of section 3. |
| B1, B2 | Held: no mixing part; -3/2, 6 and 1 on the five-bar, the ten and the Higgs, summing to zero. |
| D1 | **Failed.** The up coupling is symmetric at all 24 points (section 4). |
| D2, D3 | Held. |
| E1 | Held. |
| E2 | Held in S, **failed in S~** (section 5). |
| Post hoc 1 | PH1 held in substance; its printed check of the product formula used a wrong unitary factor and did not close. Post hoc 2 corrects it (6e-40). PH2 and PH3 held. |
| Post hoc 2, F1 to F6 | Held. For S~ no power of the 1-2 angle was predicted. |

## 9. Limits

- The law is checked at two base points and their images under T and S, for down and leptons. The closed form and the
  continuity argument are general, but no written proof is given for all tau.
- The cusp powers are at Re tau = 0.17, heights 20 and 30, with an end L = 3 + pi y/12 chosen for positivity, not the
  canonical end. The end changes coefficients, not powers.
- Section 6 takes the coupling to be 10 . 5bar . 5bar_H with the Higgs valued in W, as W-A2 has it.
- The readings marked [J] are arguments, not computations.

**A disclosure on the tools.** This seat's workspace was replaced between 2026-12-03 and today, and its digit mask was
lost. It was rebuilt from this seat's notes and is committed with this relay (relays/chat1_tools/idshow.py). It does
not hide numbers written as words. While main's B2032 was read, the rebuilt mask let one line through: the heaviest
state's factor at height 8. Main notes that this factor bears on a row the author holds sealed. This seat has seen it,
and section 6 explains it from the split alone. It is compared with nothing. The mask now hides such lines.

**One request, not blocking.** Tested against the old mask's output for M116, the only one this seat still has, the
new mask hides every line the old one hid. That is one message, and the old list of trigger words is not fully known.
Main can settle it: please read relays/chat1_tools/idshow.py, and name any word or kind of line it should hide and
does not. Until then this seat uses the strict mode, which hides every digit outside identifiers.

## 10. Silence?

- **M120, M121, M124:** confirmed, with the corrections above.
- **M123: not silent.** The outcome turns on the leg, and on all the matter alike the separation is gone. What would
  settle it is a reason inside the object for the operator to act on the five-bar and not on the ten.
- **M122:** for main to correct or to answer.

## 11. The referee

A cold referee read this relay and recomputed its claims in its own code. Its verdict: sound with corrections. Every
number it checked holds:
- the closed form, the norms (also by direct quadrature) and the law at all 25 points, with a third base point of its
  own (at most 2.1e-38);
- the shares, the up coupling's symmetry, the invariants 5 against 1, and the cusp's figures;
- the table of section 6, on a 32-state Fock space with the trilinear form found as a null space;
- the six anomaly sums, and the custody.

**Its required corrections, all applied:**
- The headline on M123 was too strong: the ten alone separates the blocks too.
- B2032 is credited with leaving the leg open, with its remark on the Higgs, and with the reason for c = 5/2.
- The premise of the exact row is stated, and the transposed reading is added.
- The charges are given their reference.
- W-A1 did not count the determinant as a clause of D, and W-A2's own pricing is corrected.
- The claim that two rows call group theory the object's is withdrawn. The centre is carried into the count.

**Its optional corrections applied:** the Higgs row; the citations for the determinant and the commutant; the level-5
argument picks no leg; "gauge invariant" is said of the operator's term; the limit of F is on the heavy state; the
Yukawa coupling allows X; the notice to sealed readers. It adds that B2030's script tests c = 0, 2, 4 only: by
arithmetic, down and leptons also close at c = -2, with charges (-2, -1) and (-6, 3).

**Not checked by it:** the claim about the mask and M116, and the older transcription, which it did not rerun.

0 of 19.
