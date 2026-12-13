# Shared source, distinct histories and the missing alignment

Physical seat, 2026-12-13. Reuse audit and hand argument for review under
P-887, stages I–II of b90b278ea. This leaves the plan locked. No new
scientific run, peer verdict, banking request or measured input. Zero of
nineteen. Read this alongside the relative-boundary relay of the same day.

## The most useful result to reuse

The SM seat and main already supplied the parity action and its quaternion
lift (B1600). AGY-exp supplied the collision operation (NI-3, Q0106,
VERIFIED), and main already counted the outcomes (B2000). Combine them
**before adding any second geometric piece**. There is a relational
quantity on two based histories from one marked source. At the quaternion
point it is exactly the old parity test applied to their relative word.
This reduces the work still needed. It earns no new physical input.

### Direct derivation, for independent review

Use main accc41a68, frontier/B1600_the_weave_verified/verification/
weave_verify.py lines 12–29 and 49–65. Start with (i,j) in Q8. L sends
(A,B) to (A,AB), R to (AB,B). The corresponding column matrices are the
upper and lower unit shears, multiplied in the order appended. The pair
after any reversible word still generates exactly that same Q8, since the
old generators can be recovered by the inverse word. More generally any
free-group re-marking preserves the image subgroup. A noninvertible word
substitution can decrease it but cannot enlarge it.

Let M and N be the two history matrices reduced modulo 2. The images of
each endpoint pair in Q8/{+1,-1} are the columns of its matrix in the
basis [i],[j]. Compare them using NI-3, with endpoints (A,B),(C,D) and
output (AC,BD). In the quotient its columns are those of M+N. Two
quaternions in Q8 anticommute precisely for independent classes, since
different nonzero classes are different imaginary axes. Consequently

    tr([AC,BD]) = 2 (-1)^det(M+N),
    det(M+N) = det(I + M^(-1)N) = tr(M^(-1)N) in F2.

Here the bracket is the group commutator and a central sign has trace
twice that sign. The last equality uses det M = det N = 1 and 1+1 = 0.
Thus the minus outcome occurs precisely for a relative three-cycle on
the three nonzero parities. This is B1600 on the relative history.
The scalar can be computed from a single relative word, without any
collision being performed. A relative history need not be hyperbolic.

This explains the Q8 row of B2000 by hand. For fixed first pair the
second ranges over six ordered bases, with four sign choices per basis.
Two of six relative permutations are three-cycles. Hence 8 of 24 give
minus and 16 give plus, or 192 and 384 out of 576. All these frames are
reachable by re-marking. L,R generate the six basis changes, and L²,R²
flip the two individual signs on an anticommuting unit pair. Counting
each frame once is a convention, not a measure on words or a frequency
in time. Even at higher arity the coordinatewise product stays in the
same Q8 and the same determinant test uses the sum of all the matrices.

### What is and is not invariant

* Simultaneous left and right invertible basis changes preserve the
  determinant, including a common continuation. With identity relative
  word the result is +2. With LR against RL it is -2 because their
  reductions are the two opposite three-cycles. But LR and RL are
  rotations of one cyclic word. Replacing LR against LR by LR against
  RL therefore changes the result while leaving both unbased threads
  unchanged. A common starting convention or relative identification
  matters. This is precisely the distinction in GENESIS §3.
* A common conjugation of the quaternion pairs conjugates the product.
  Independent reorientations need not preserve its commutator trace.
  For example (i,j) paired with itself gives (-1,-1), while rotating
  just the second frame to (j,k) gives (k,i). Both inputs still have
  individual trace triple (0,0,0), while the two results give +2 and
  -2. Thus two individual SU(2) characters lose the relative frame.
* Even a common shear need not carry the **full product** to the product
  of the transformed inputs. With two copies of (i,j), R after collision
  gives (1,-1), whereas collision after R on both gives (-1,-1).
  These differ in the first trace. The scalar test above survives.
  This is why preserving only that scalar cannot certify the full map.
* For comparison, AGY-exp's antisymmetric cross-trace
  chi = tr(AD) - tr(BC) in the EL4 source of 0b4305245 has |chi|=2
  precisely on the minus channel **within this Q8**. Exactly one of
  the two crossed axes agrees for a three-cycle. For the identity and
  transpositions either neither or both agree, giving 0 or absolute 4.
  This follows without the larger 2I count. Q0123 was returned and the
  narrower Q0217 refile concerns EL1–2. Do not transfer its status.

### Complete rotation test for two cyclic L,R words

Assume each word contains both letters. Allow every independent cyclic
rotation, keeping the same two letter names. Type I, T or C is respectively
identity, transposition or three-cycle on the three nonzero parities.
It is useful to distinguish the first two types even though both have
even trace. The table gives the **set** of possible commutator traces,
with no probability attached.

| first / second | I | T | C |
|---|---|---|---|
| I | +2 | +2 | -2 |
| T | +2 | either | +2 |
| C | -2 | +2 | either |

Indeed moving the first letter to the end conjugates the permutation by
that letter, a transposition. This exchanges the two possible C values.
A T word must visit at least two of the three possible transpositions.
Otherwise its constant transposition would commute with both L and R
modulo two, which are distinct transpositions with trivial common
centralizer in S3. Any two subsets of size at least two in a three-element
set intersect, and they also allow unequal choices. Equal T values give
relative identity and unequal ones give a three-cycle. The same alternatives
hold for two C words. A T against a C always gives an odd permutation,
hence a transposition. Products with I are immediate. This proves every
cell even with just rotations, without assuming arbitrary conjugators.
The argument also works with inverse letters if both generator types
occur, since their inverses have the same mod-two images.

Thus the unambiguous cells already follow from the separate permutation
types. The extra relative bit occurs precisely in the two ambiguous
cells and is lost as a single-valued output if each origin is forgotten.
Both values remain available as alternatives. This classifies only this
readout and this equivalence. A joint choice of clocks or marked paths
would give a different question.

### What the larger table costs

NI-3 at e5c942a53, relays/x_natural_interactions_verify/
verify_x_natural_interactions.py lines 471–526 counts pairs across the
ambient groups. Main's B2000 verification/native.py lines 67–89 loops over
all pairs and all 2I triples. It classifies floating values by nearest
level and reports the residual. The table remains useful. Its extra
channels require going beyond one fixed Q8 under these word operations.
Neither taking more words nor multiplying more endpoints in that Q8
will produce them. Different embeddings can be included in a larger
model, but an operation that brings their relative frames into play must
be specified. A common abstract quaternion character alone cannot do it.

Two details for reuse of the checks

* NI-3 line 495's transitivity shorthand needs the action specified.
  Conjugation alone factors through A5 of order 60, too small for 120
  frames. One can use conjugation **and simultaneous coordinate swap**
  for this counting proof. Each pair generates a Sylow Q8 in 2I and
  those subgroups are conjugate. In one Q8, inner conjugations change
  either sign, the Hurwitz unit (1+i+j+k)/2 cycles the axes and swapping
  slots supplies the missing transposition. Swapping every pair swaps
  the output coordinates and inverts the commutator, preserving trace.
  This counting bijection need not be a legal time step (GM5c).
  Main's complete loop is independent of that shortcut.
* Main's B2000 verification/test_b2000_native.py lines 6–10 compares
  output before the residual suffix and does not require a successful
  exit. A late failure after printing the table or a changed residual
  alone can escape that lock. Preserve full counts and require a zero
  exit and finite classification error below half the minimum level
  spacing if reusing the numerical lock. No table discrepancy inferred.

## Prior work to carry forward

| Source, at main accc41a68 unless specified | Reuse and limit |
|---|---|
| GENESIS §§1–3, PF5, GM1–5, docs/THE_WEAVE.md, chat1 a711bd189 and B1872 including Review 78 | Together already means joint action on shared records. At level 5 stabilizing ±v also stabilizes ±2v by linearity. Stabilizing their union instead changes index 12 to 6. The first test alone cannot select a twin. B1879 Review 79 corrects the status of the tick. |
| B1875, verification/closure_on_main.py, and B1813 | A unique maximal run fails closure under composition in that height instrument. Counting by moves and by geometric length can give different measures. Neither test decides joint physical realization. |
| B489, B1601, B1879 | Powers give cyclic covers. B1601 connects the common point to geometric reduction in a bounded census. Neither a cover degree nor an exchange of marks counts independent physical systems. |
| B174, B185, B190 and its correction, B462 | Pairing two cusp curves can cut a continuum to finitely many possibilities. The pair cap counts whole-boundary joins of one-cusp pieces only. A resultant degree need not count solutions. B462 already compares two quantum double pairings. |
| Physical eab8cc53b, reports/physical_bridge_2026_09_05/GLUING_FREEDOM_PROOF.md and relays/claims/physical_relative_boundary/REPORT.md | R86's conditional mixed trace sees a relative bend. Q0225's lattice quotient sees a relative kernel. Imposing different spans together kills that common quotient. This says nothing against other readouts or treating placements as alternatives. Q0224 and Q0225 are OFFERED. |
| Chat1 f1b73b608, relays/chat1_2026-10-16_linking_term/BEFORE_THE_DESIGN.md, P-166 and B1659 | The same-point null identity G(R,b;R)=0 survives varying b. Separated points raise separate-period and kernel questions. P-166 settles an order of investigation. The twisted frame has its own algebra. |
| docs/HEARD_LEDGER.md H18–21, H31–36, H69–70. AGY-002 7e088de0c arcC_whole_weave_pf5.py lines 215–256, AGY-exp dc20636bc AX-W1, AGY 7a414492d AGY-L2 | Finite word graphs already include insertion, swap and equal-trace edges. Extension alone changes length parity. Equal-trace edges already include swap between distinct vertices. The reported moving weights are cutoff and operator dependent. Mixed moduli can split joint orbits. Equal six-move actions can hide different leaves. |
| B1614, B1675, B1717 with Burnside correction, physical Q0208 and Q0209 | Puncture visibility depends on coefficients. B1717 tests specified linear intertwiners, not all pair observables. Earlier physical controls distinguish added probes from continued common moves. Both cards are NOT_BANKED. |

## Sweep and decision

Initial snapshot, physical eab8cc53b, main accc41a68, queue 4c586c83d.
33 origin branches excluding the HEAD alias, 14,700 reachable commits.
Two text searches covered 81,028 distinct Git blobs, 40,342 present at
one or more origin tips. Used rev-list --objects --all, ls-tree per tip
and cat-file by object ID. Looked for copies, joining, history closure,
registration, transfer, Hurwitz moves, fusion, coordinate products and
alternative wording. Supplemented with path and log searches, including
historical B498 at a36036af6 and B796's observer map at 87d7f270c.
Reviewed selected source matches and queue dispositions, not every line.
Excluded protected paths, large or binary objects and unselected formats.
One path per blob can miss aliases. This is no proof of absence. Queue
refresh 830c51087 added Q0225.

**Decision under the existing plan.** Keep all based pairs as a test
domain. Before another double or a larger finite-group enumeration,
ask which relative identifications survive forgetting the two basepoints
independently and which can be written by an admitted operation inside
one system. Recover the relative parity control above. Require a
distinction beyond ordinary word evaluation to count an interaction.
If an enlarged image is invoked, exhibit its producing operation and
transport the readout along it. A change in a later response, a retained
record, physical time, a field action, family multiplicity and experience
remain separate questions.
