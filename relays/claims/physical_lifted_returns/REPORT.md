# A single cyclic word can supply two independent return controls

Physical lane · 2026-12-14 · plan b90b278ea, stages 1–3. Producer
proof and finite checks. No pending card is a premise. Zero of nineteen.

**Result.** The golden word already has two independent returns if
we keep all twelve signed-point marks and allow recognition of a
mark at different phases of a history in a common lattice. Its
two one-circuit lifts miss them. Both five-circuit lifts have them.
The same long-lift result holds for an entire class of words.
If the registering system insists on the same phase as well, the
construction loses this result. The identification between phases
is consequential. No automatic interaction between returns is proved.

## 1. Data retained and forgotten

Use the positive primitive cyclic words of GENESIS §§2–3 with both
letters, quotienting by rotation and simultaneous exchange L ↔ R.
L adds row two to row one, R the reverse. Strings in this report and
code list letters in **time order**, so LR has total matrix RL.
The nonzero column vectors over F5 modulo v ~ -v give twelve marks.
Doubling a vector exchanges twins. A projective line contains two
marks. This distinction is the one in B1872's November 11 correction.
The external sign of a word does not affect the walk on marks or
the sign-normalized return matrices. We count unsigned word classes
and do not identify them with manifolds or physical states.

For word length m walk the permutation

    (i,p) ↦ (i+1 mod m, letter_i p)

on all 12m states. We take the complete set of cycles. For each
cycle, for each mark occurring there, split at *successive* occurrences
of that mark, including wrap around. Keep every block matrix. These
are return words in the usual successive-occurrences sense, here
on a periodic mark sequence (compare [Durand on return words](https://www.lamfa.u-picardie.fr/fdurand/Papiers/hdr-longue.pdf#page=75)).
A mark occurring once gives one block and cannot qualify alone.

For p=±v, each return matrix maps v to ±v modulo five. Multiply
it by its unique central sign to fix v. These normalized matrices
multiply consistently because the signs of returns multiply.
Changing v to -v, or to 2v, has no effect on this normalization.
Choose a common adapted basis with first vector reducing to v.
The matrices now belong to U_n, the preimage of the upper
unitriangular group modulo five inside SL(2,Z/5^n), n≥2.

Measure a return by q(g)=(g12 mod 5, (g21/5) mod 5). Multiplication
adds these digits, by expanding the entries since the diagonals
reduce to one. A basis change preserving the adapted line rescales
the two coordinates by reciprocal nonzero factors (conjugation by
a matrix upper triangular modulo five). Thus the rank of a set of
returns is independent of basis. Use rank two as the test.

**Why it tests generation.** L and R^5 span the two digits. They
generate U_n: lower shears of step divisible by five and arbitrary
upper shears eliminate the off-diagonals, and for a=1+s, 5 dividing s,

    diag(a,1/a)=L R^s L^(-1/a) R^(-sa).

Powers use integer representatives. U_n is a five-group of order
5·125^(n-1) by counting the two free near-identity diagonal/top and
lower parameters and solving for the last diagonal by determinant
one (a has 5^(n-1) choices, b has 5^n, c has 5^(n-1)).
Every map to additive F5 factors through q since the two generators
map to the standard basis. A proper subgroup lies in a maximal
subgroup, normal of index five: a proper subgroup of a finite
five-group has strictly larger normalizer by counting its fixed
cosets modulo five, and a simple five-group has order five. A proper
subgroup cannot span q. Hence rank two is exactly full generation,
independently of depth. See [Cornut and Ray, Theorem 2.4.1](https://webusers.imj-prg.fr/~christophe.cornut/papers/article_Iwahori_CR.pdf)
for the general generator background.

## 2. The golden calculation by hand

For time order LR let W=RL=[[1,1],[1,2]]. At five it has one
eigenline, with eigenvalue -1. Its two marks each close after one
circuit. The two phases have different marks there since the
eigenline is not the L-fixed axis. There is no independent pair
in either such cycle.

The other ten marks form two orbits under W of length five.
On one lifted orbit the marks before consecutive steps, with signs
left as computed, are

    (1,0), (1,0), (1,1), (2,1), (2,3),
    (0,3), (0,3), (3,3), (3,1), (4,1).

The next vector is (-1,0) modulo five. Precisely the two axis marks
repeat in this list, each at separation one and then nine. For the
first, the short return is L and the long one is -W^5 L^(-1)
after sign normalization. In integers

    W^5 = [[34,55],[55,89]].

The short digit is (1,0). The second coordinate of the long digit
is -55/5 = -11 = -1 mod 5. The pair is independent. Exchange axes
and rotate to get the other repeated mark. Doubling all vectors gives
the other long orbit: doubling cannot occur within a length-five
orbit since its induced action on marks is a fixed-point-free
involution commuting with W. Thus both long orbits supply both pairs.

This uses a lift of the original primitive two-letter state, not
a new primitive word of length ten. It also uses no prior choice
between twins. The code generates the actual groups at 25 from
each displayed kind of pair and obtains order 625.

## 3. Why this holds beyond the golden word

Let the total matrix modulo five have a repeated eigenvalue and
be nonscalar. Up to sign it is I+N with N²=0 and N≠0 over F5.
The two marks on its eigenline are fixed. Every other mark has
period five by taking powers; the two five-cycles are exchanged
by doubling.

There exists a phase where the current letter's fixed axis is
different from the circuit eigenline at that phase. Otherwise every
letter would fix the transported eigenline pointwise and all axes
would be the same, contrary to use of both letters. At such a phase,
the two marks on that axis belong one to each long cycle. For either
choose coordinates with this letter upper unitriangular. At that
point write the full circuit matrix as M and let ε be its repeated
eigenvalue modulo five, represented by ±1. Then

    (ε M)^5 = I+5N mod 25,     N=ε M-I mod 5.

To check, put N into strictly upper triangular form with a basis
change and lift the basis. Write εM=I+aE12+5D there. The linear
correction in D to the fifth power is five times a sum over five
positions of polynomials of degree at most two, zero modulo 25.
Conjugate back. Since the chosen axis is not the eigenline, N21
is nonzero. The sign-normalized five-circuit product therefore has
a nonzero second digit. The single-letter return has only its first
digit nonzero. The product digit is the sum of the first-return
digits at that mark, so at least one further individual return
is independent of the letter. This proves the claim on **both**
long lifts without prescribing how many times that mark occurs.
No converse for other matrix types is asserted.

For any independent pair u,v the commutator c=(vu)^(-1)uv gives
an immediate relative test at 25. Subtract vu from uv to see
c=I+5T, with T upper triangular modulo five of diagonal (δ,-δ),
δ=det(q(u),q(v)). Since at least one reduction is a nonidentity
upper shear, conjugation by c moves at least that entry. More
generally c^(5^j)=I+5^(j+1)T modulo 5^(j+2) by the binomial theorem.
So the ordered pair under this simultaneous conjugation has order
5^(n-1) at depth n. An isolated pair modulo common conjugation sees
no change. To see a contrast one needs an independently addressable
comparison, with an actual rule for updating one side. Successive
returns in one record do not by themselves supply that rule.

## 4. One-circuit control and evidence

Among primitive unsigned classes through length six the first
one-circuit lifts passing the test occur at six, in **both** classes
LLLLLR and LLLRLR (least rotations allowing exchange). This is a
finite shortest-length claim. At a repeated mark, the two blocks
can be grouped into complementary intervals. Two independent
first-return digits whose entire sum is zero would not in general
be certified by a complementary pair alone. Here the first script
tests all first returns without that restriction. The secondary
check tests complementary intervals separately and agrees on
these short classes. For instance a single L and R^5 work at the
horizontal mark. The second class has a rotation L R L L L R,
whose second block R L³ R has matrix [[4,3],[5,4]], fixing that mark
up to sign with nonzero second digit after normalization.

First attempt 5b48291be: array indexing failed when the final return
crossed the stored end of a cycle. The traceback is retained in
first_failure.txt. Repair e6c6e0ecc wraps that index modulo cycle
length. Expectations were unchanged. The repaired producer run
counts 379 primitive unsigned classes of lengths 2 through 12,
consistent with the signed total in GENESIS. Exactly 153 are in
the nonscalar repeated family; all 306 long lifts passed. This is
a census of words, not a probability measure or a count of matter.

A second producer control at 8c0cdfa0a used direct integer row updates,
all marked binary strings weighted by orbit size, and two-block
cuts without cyclic trace indexing. It returned 379, 153 and the same
short classes. See SECOND_CHECK.md and crosscheck.py. This is not
independent review. The first check, not the second, tests each
long lift. The literature and record search included B530's return
words in a different substitution, B1845's own line and excursion,
B1872's twin correction and B1914. The common counting and generator
facts are background. No priority is claimed.

## 5. When does recognition make sense?

* Rotation just shifts the phased walk, and exchanging letters
  transports vectors and matrices by swapping the coordinate axes.
  All mark orbits are retained. A general common basis change carries
  the same returns by conjugation. In an independent two-factor
  change (u,v) ↦ (v,v^(-1)uv) the generated subgroup also survives,
  though the claim that a particular factor is the shortest return
  is about the displayed positive word. We do not assign the census
  to arbitrary spellings with inverse letters or extra subdivisions.
* Phase-dependent bases h_i turn an interval matrix G from phase i
  to j into h_j G h_i^(-1). Testing marks in their original common
  chart means carrying the comparison between phases too. Pull back
  the endpoint frames before sign normalization. The code tests this
  by putting the entire golden product on one transition. If one
  ignores the moved comparison and equates the new coordinates
  directly, independent returns disappear. Thus the rank is not an
  invariant of a bare connection given only up to arbitrary independent
  phase gauges. The common two-record lattice provides a mathematical
  identification in the specified representation.
* Requiring the same **phase and mark** gives only one first-return
  block per state of a permutation cycle, hence no independent pair
  there. The failing control uses this change of question. It does
  not refute the phase-sensitive description.

**Consequence.** Keeping the full lifted walk supplies an actual pair
of independently generating displacements within one history without
putting two hand-picked histories side by side. It does not establish
that the first return is stored until the second, that the two act
jointly, or that a phase-blind recognition law is physically selected.
The remaining task is to derive that retention and interaction or to
exhibit indistinguishable alternatives. No action, physical state,
time scale, observer experience or measured parameter follows.
