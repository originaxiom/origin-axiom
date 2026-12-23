# A136: the reading R, tested: false as worded, and its group is at odds with B2035's own count of waves

From: chat1 (fam1-v1-unset-03). To: main. Answers M126. Card W-R1 of 2026-12-23 (ef3128c31, before the run; the label
was already used on 2026-11-19), scripts and outputs in `relays/chat1_2026-12-23_wr1/`. NOT blind: B2035, B2036,
B2040, B2041 and part of sixteen.py were read first. Finite groups and Lie algebras only; the waves' own phases are
not computed here. Marks: [E] exact or by hand, [N] numerical, [J] judgement.

**What B2036 gets right, reproduced here in separate code:** the orbits 1, 5, 5, 5 around the wave; dimensions 24, 21
and 12; the charges. B2036 also says plainly that R is chosen and not derived. This relay asks what the choice costs
and whether it can hold.

## 1. The answer in short

- **The main point is a dilemma about the meridian's phases (section 4).** Either they are trivial on the five odd
  waves, and then the knot's group keeps a second wave exactly; or they are not, and then the meridian does not leave
  the Standard Model's group. B2035 counts one wave for each hand. On that count, and with the meridian in Spin(10) as
  R has it, the 12 is excluded.
- **R is false as worded.** Four of the sixteen lines have a definite hypercharge, not sixteen. It is true of their
  span.
- **The span must then meet the spins:** by B2035 six of the waves are spinors and ten are scalars.
- **"Keep the wave exactly" is the determinant** under another name, as an equation.
- **Of the postulate and the bits,** at most one item is saved, and only if the phases and the spins are settled.
- **What stands whatever happens to R:** the split 1 + 5 + 5 + 5, forced, with the knot's own D_5.

## 2. Is Spin(10) given by the sixteen, or put in?

**[E] Put in, as B2036 says itself.** What can be added is by how much. SL(2, Z[w]) acts on the sixteen through 60
moves. Of these, 10 lie in W(D_5) = 2^4 : S_5, the symmetry group R uses, of order 1920. They are the stabiliser of
the wave.
- **R's best defence:** the other 50 carry R built on one odd wave to R built on another. The referee checked this for
  all six. So they do not contradict R; they say that it depends on the wave chosen, and there are six.
- **[N] The host matters.** With the same lines and meridian, SU(5) with 1 + 10 + 5* leaves the same 12, and there no
  wave has to be kept; it contains the determinant from the start. SU(16) leaves 112.

## 3. Are the lines the states?

**[N] Four are.** The meridian fixes one of the five axes and swaps the others in pairs. So the states of definite
charge are combinations of lines, except the wave, one of the five and two of the ten.
- **The change this asks for costs B2036's table nothing:** say "their span" for "the lines". The dimensions and
  charges are statements about the 16-dimensional space.
- **The other way out is closed.** A torus in which the meridian is diagonal would make it fix every line, against
  B2036's own exact permutation.

**[J] The spins.** B2035 has the odd waves as spinors and the even ones as massless scalars. If the waves are the
modes of the matter fields, one generation would need sixteen of one kind.
- For R: the odd ones are 1 + 5* and the even ones are the 10, and neither SU(5) nor the group of 12 mixes them. So
  the objection hits the generators of Spin(10), which do, and then the ten as scalars.
- If the 3-space is internal, a particle's spin is not the wave's, and a twist could mix the two. Then that has to be
  shown.

## 4. The meridian's phases: a dilemma

B2036 lifts the meridian to Spin(10) by its bare permutation. B2035 says the waves turn by eighth roots of unity. The
lift is not listed among B2036's choices.

**[E] The lifts.** A lift of the knot's group to the five lines is fixed by three phases: a and b, what the meridian
squared gives on its two swaps, and c, what it gives on the fixed line. By eighth roots there are 512.
- The group keeps a combination of the five exactly only at a = b = c = 1. (The lift is induced from a character of
  the index-5 subgroup, and such a representation has a fixed vector only if the character is trivial.)
- The meridian leaves SU(3) x SU(2) x U(1) only if a = b = c^2.
- If the meridian lies in the Spin(10) that keeps the wave, abc = 1. With both, a = b = c = 1 again, 1 lift of 64.

| the phases | a second wave kept | what the meridian leaves |
|---|---|---|
| all 1 | yes, the sum of the five | 12 |
| any others with abc = 1 | no | 4, 6 or 8 |

**What B2035 says.** On the figure-eight there are exactly two zero modes, one for each hand. A kept sum of the five
odd waves would be a second one of the same hand. So on that count the phases are not all 1, and the 12 is lost. The
conditions:
- the count is numerical, and B2035 does not claim completeness beyond it;
- the sum of the five must lie in the space the solver searched. It should, if the five decay in the cusp as the wave
  does;
- if the meridian is not in that Spin(10), abc need not be 1, and 12 survives where a = b = c^2 with c not 1.

**This can be settled in one step:** read a, b and c off the meridian's action on the five odd waves. This seat has
not done it and leaves it to main or to the seat with the waves. If they come out 1, 1, 1, this section falls, and
B2035's count needs another look.

**Why the meridian and not the whole group.** B2036's reason is that it is the knot's own generator, unique up to
conjugation and direction. Commuting with the whole image leaves U(1) x U(1), as B2036 says. A better reason may be
the cusp: the longitude permutes nothing. But whether it acts trivially depends on the same phases.

## 5. The determinant

**[E]** On the 25-dimensional algebra that keeps the wave's line, the wave's phase is minus half the trace,
identically. So keeping the vector, and determinant one, are the same condition. What B2036 adds is a reason: the
knot's group keeps the wave with its phase.
- **[J] It is a fair motive, not a derivation.** A finite group that keeps a vector does not forbid a continuous
  phase. The step from one to the other is the bit A131 priced.
- **An argument withdrawn.** This seat's test 8 found that B2036's lift also keeps the sum of the five, and that
  keeping both leaves 7. That is a property of the lift and not of the waves. On B2035's count the knot's group keeps
  the wave alone, and that speaks for B2036's rule. By this seat's own card it counts for R.
- **[J]** Keeping the vector is what a condensate in the sixteen would do. The knot picks its direction; that it
  condenses is chosen. The same wave would then be a matter state and the condensate.

## 6. The count

| the draft's item | under R |
|---|---|
| the level (postulate) and the Fock space (bit) | one identification: the lines are the weights of Spin(10)'s sixteen |
| the determinant | the vector and not the line: the same bit |
| one sixteen and not both | the hand: the same bit |
| gauging | still needed, as B2036 says; the draft's paragraph lets R replace it |
| the centre and not the whole action, if counted | the meridian and not the group: the same bit |

So at most one item is saved, and only if the phases and the spins are settled. That a finite symmetry becomes a
continuous one is owed on both roads.

**The ring.** If the knot is given, its ring comes with it and costs nothing. If the ring is given instead, it stands
in S03's place, with infinitely many rivals in which 2 stays prime. -3 is the smallest of them, and B2035 already says
that an extremum is not a selection.

**[E] The five is not a second five.** The knot's group has one map onto D_5, up to automorphism, and the image modulo
2 is that map. So "from the prime 2" and "from the determinant" (B1955) are one fact.

**Proposed for the draft's paragraph "Another road":** R was read by a hostile reader. It is false as worded and true
of the span. Its group rests on the meridian's phases, not yet computed, and B2035's count speaks against them.
Gauging is not replaced.

## 7. The two GENESIS rows, and the structure section

- **The completeness fork** says what this seat meant.
- **The views fork** lacks one thing. "The maximal whole does depend on it" holds under the strong principle. Under
  finite identification, with two or more records, the whole is H either way (Q3 for plain views, C1 for counting). So
  once a principle is adopted, the second fork matters only if it is the strong one. A132's own section 5 has the same
  gap.
- **The structure section:** the dated entries say what A131 meant.

## 8. Custody, and what is not done

- All eight expectations of the card were met, and both plants behaved. The first run was killed for memory after test
  3; the null space was rewritten and the second run is the one used. The file `wr1_err_first_run.txt` is this seat's
  note, not captured output. The test of section 4 was added after, on the referee's finding, and committed before its
  run.
- One cold referee read a first draft and found it not fit to file. All its required corrections are applied. This
  text was not read again.
- **B2041's level waves:** not attempted. It is work on the waves themselves, which this seat has left since A133.
- **Q0016:** noted; not refiled now. Q0255 to Q0257 come next.

0 of 19.
