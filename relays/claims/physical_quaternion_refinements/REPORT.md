# Which returns leave a record? A test across all powers of five

Physical seat · 2026-12-13 · plan b90b278ea, stages 2–4. Producer
derivation and finite check only. No empirical input or comparison.
No physical joint discharged. Zero of nineteen.

A word can be the identity on the entire level-five matrix image and
move every state of a finer receiver. Even there, the final distribution
alone can be exactly unchanged. For the test below, the resource that
makes the difference readable is a correlation with an available
reference. Symmetry fixes how to copy a given fine state deterministically
in this class. It does not give a second system or make copying happen.

## 1. What is being retained

Use the integral determinant-one shear image from GENESIS §§2–3 and
B1600. L and R add the second coordinate to the first and the first
to the second, respectively, on columns. Products act from the rightmost
letter first. We take conjugation by these matrices and their inverses,
with the *same word* acting at every resolution. We do not assume that
the full based word can be recovered from an integral matrix.

At depth n ≥ 1 write G_n = SL(2,Z/5^n). Write t for the compatible
root of t² = -1 reducing to 2. The next digit is unique since 2t is
a unit. Set

    i = diag(t,-t),     j = L R^(-1) L = [[0,1],[-1,0]],    k = ij.
    Q_n = {±I, ±i, ±j, ±k},      X_n = {g Q_n g^(-1) : g in G_n}.

These matrices satisfy the quaternion relations. Choosing the other
root changes two signs and leaves the set untouched. A support means
this subgroup without an ordering. The probe studies this orbit.
It does not need a classification of arbitrary representations.

All G_n are reached. A unimodular column over this local ring has a
unit entry. Using j if needed, elementary row additions clear the lower
entry and then the upper off-diagonal one. Diagonal units are generated
too, since w(u)=L^u R^(-1/u) L^u has rows (0,u),(-1/u,0) and
w(u)j^(-1)=diag(u,1/u). Exponents denote integer representatives.
This also proves reduction is onto. Simultaneous integral basis changes
of determinant -1 act by the same conjugations as determinant-one
changes at each depth, by multiplying the change of basis by t.
The move and comparison must travel with the basis.

This is an available refinement of the matrix image. The finite
triangle-group ladder in docs/THE_WEAVE.md does not require 25 as a
further rung. Neither resolution nor physical access is assumed forced.

## 2. Sizes and the missing choices of resolution

G_1 has 24 possible first columns and five second columns for each.
Each reduction from r+1 to r has kernel I+5^r V, with
V = sl₂(F5), the 125 trace-zero matrices. This follows by expanding
the determinant. Multiplication adds these digits.

The normalizer N_n of Q_n has size 24 at every depth. At depth 1
a normalizer element sends i to one of six roots. Its centralizer in
G_1 has just four elements (diagonal units). This bounds the size
by 24. At any depth the quaternion unit (I+i+j+k)/2 has determinant
one and cycles i,j,k by conjugation, by multiplying out. Together with
Q_n it gives at least 24 elements. An element of N_n reducing to I
must fix each quaternion element individually, since their reductions
are distinct. Commuting with i and j makes it scalar, hence ±I by
the determinant, and only I reduces to I. Thus N_n maps isomorphically
to N_1. Consequently

    |X_n| = 5 · 125^(n-1).

Every parent in X_r has 125 children in X_(r+1). The kernel acts
freely by the normalizer argument and transitively by the count.
There is no distinguished child. The space of displacements is V,
even though no zero child has been chosen.

In V the three axes i,j,k are a basis. Conjugation by Q_1 changes
two signs at a time. Averaging the identity and conjugation by i
projects onto its axis, and likewise for j,k. A nonzero invariant
subspace therefore contains an axis and, by cycling, all three. This
is irreducibility under the *normalizer alone*.

**All deterministic equivariant quotients of one X_n are reductions
to X_m (1 ≤ m ≤ n) or a point, up to relabeling the image.** Here
equivariance means for all shear moves. To see this, write K_r for
the kernel to G_r inside G_n, including K_n = 1. The stabilizer B
of the image of Q_n contains N_n, and determines the quotient G_n/B.
Its reduction modulo five is N_1 or G_1 by prime index. For r<n,
the image of B ∩ K_r in K_r/K_(r+1) is N_1-invariant, hence zero
or all of V. A nonzero layer forces all deeper layers because

    (I+5^r D)^5 = I+5^(r+1) D   modulo 5^(r+2),   r ≥ 1.

Counting the successive layers then gives B ∩ K_1 = K_m at the
first nonzero layer m, with m=n if there is none. If the image is
N_1, we get B=N_n K_m, the full preimage of N_m, as required.
If it is G_1 and n≥2, take A in B reducing to L. For A=L+5D,

    A^5 = L^5 + 5 sum_{a=0}^4 L^a D L^(4-a)   modulo 25.

Each entry of the sum vanishes modulo five since it sums a polynomial
of degree at most two over F5. Thus A^5 = I+5E12 modulo 25 and m=1.
This gives B=G_n. For n=1 prime index alone suffices.
The layer and fifth-power arguments are standard, compare
[Rapinchuk, proof for SL₂ following Proposition 6.3, p. 26](https://uva.theopenscholar.com/files/andrei-rapinchuk/files/lyon.pdf#page=26).
The smaller normalizer action is important for the intermediate cases.

This classification concerns deterministic **single-support** quotients.
It imposes no lower bound of 125 on a binary comparison of two supports.

## 3. Precisely which resets can be read

If a move is ±I modulo 5^r, choose its sign to write it as
I+5^r D at the next depth. On every parent it translates every child
by X = D mod 5. Nonzero X fixes none. To decode the change between two
children, match their six noncentral roots by their distinct reductions
modulo five. Matched roots a,a' agree modulo 5^r and satisfy

    (a' - a)/5^r = [X, a mod 5]   in V.

There is exactly one solution. Existence is transitivity, and the
difference of two solutions commutes with all three axes, hence is
scalar and traceless, thus zero. The recovered vector conjugates under
a common basis change. Equality is invariant. On composing translations
in the same fibre the vectors add, and the reversed move erases the
change. The word L^5 is already the identity modulo five, moves all
625 supports modulo 25 and returns after five repetitions there.
More generally L^(5^r) has period 5^(n-r) on each support for n>r,
since a nontrivial lower power has a first nonzero digit above r.

The kernel on *all* of X_n is ±I. At depth one, L has order five
and cannot normalize any support. It cycles all five. The kernel
lies in N_1, and its image modulo ±I is normal in N_1/{±I} = A4
(the four sign changes cycled by the order-three action). Any
nontrivial such subgroup contains the four sign changes: conjugating
a nonidentity sign change cycles the three, and commuting an element
of order three with a suitable sign change gives a nonidentity sign
change. The kernel would then contain Q_1, and by normality also
every conjugate Q_1. But N_1 contains just one such subgroup, since
any group of order eight in N_1 maps trivially to N_1/Q_1 of order
three. This contradicts the five conjugates. At higher depths, a
first nonzero digit after a scalar reduction would move every child.
Thus the entire tower separates integral matrices up to sign, by
divisibility at every depth. A single starting support can have a
larger stabilizer. A word with exact matrix ±I remains invisible here.

### A witness inside the primitive cyclic state class

L^5 alone is a move, not a primitive two-letter state in GENESIS §3.
In fact every finite image element admits such a state representative:
replace inverses by positive powers using the finite orders, then
append L^M R^M with M a multiple of the modulus longer than the entire
prefix. This does not change the image. The cyclic word has a unique
longest L run so it cannot be a proper power. A choice of cut gives
the matrix. Rotation without that cut retains only its conjugacy data.

More sharply, take d=5^r and M=5d. Compare the positive words

    A = L^M R^M,               B = L R^d L^(M-1) R^(M-d).

Both are primitive by the same longest-run test. Both have exactly
M copies of each letter. They differ even up to rotation and swap
by the number of runs. Both reduce to I modulo d. Modulo M, A is I
and B reduces to the commutator L R^d L^(-1) R^(-d). Since M divides
d², this is

    I + d (L E21 L^(-1) - E21) = I + d [[1,-1],[0,-1]]  modulo M.

The digit is nonzero. Thus at r=1 two length-50 states with identical
letter totals and identical level-five action yield respectively all
625 and zero fixed supports at 25. This test uses no chosen cut:
rotation conjugates the digit, the letter swap conjugates by P and
the central sign acts trivially. The two words need not agree on
other observables, such as the integral trace. The argument is exact
at every depth. The finite script covers the displayed translation
as one of all 125, without enumerating cyclic words.

## 4. The price of reading a difference

Fix a parent. Its stabilizer contains every translation and acts on
differences by the conjugate of N_1. Statements here use this common
action, with no extra mark. A uniform child is the only invariant
probability on one fibre by transitivity. There is no equivariant
deterministic choice of a child from the parent. Conversely, given
one child, the only equivariant deterministic assignment of a second
child over that parent is equality. In fact their difference must be
constant under translations and fixed by N_1, hence zero.

With ordered pairs (reference, active), every invariant probability
is obtained by first taking a uniform reference and then drawing
the difference from any N_1-invariant probability p on V, independently
of that reference. Common translations act transitively at fixed
difference, which proves both directions. There are 15 orbits of
differences: in the 12-element effective group the identity fixes 125,
three sign flips each fix five, and eight signed cycles each fix five
(the signs multiply to +1). The mean fixed count is 15 by counting
incident fixed pairs. The possible laws form a simplex of dimension
14. This counts mathematical preparation freedom within this class.

Apply a translation T to the active member alone. The agreement
probability is p(-T), and both single-member marginals stay uniform.
For a fixed nonzero T:

| Preparation | Before | After |
|---|---:|---:|
| Same child twice | 1 | 0 |
| Independent uniform children | 1/125 | 1/125 |

A shared shift preserves agreement exactly. With independent uniform
children even the entire joint law survives a shift on just one.
With equal children any nonzero shift is perfectly detectable by a
single equality comparison. Thus equal single-member statistics
can conceal sharply different responses. No hypothesis here supplies
a preparation or a frequency interpretation.

There is a further restriction. Any deterministic equivariant update
of the ordered pair within this fibre, with no move or other input,
fixes every diagonal pair pointwise: each of its two output coordinates
restricted to the diagonal is the deterministic assignment just proved.
A reversible such update cannot even move an unequal pair onto the
diagonal. In particular, preparing two equal states and then shifting
one requires something beyond that autonomous two-support rule. A
specified relative word supplies it. The family of shifts is covariant
when the word travels too. Holding a particular nonzero vector fixed
under all rebasing would violate that condition.

## 5. Evidence and limits

Source check against main accc41a68, the other seat records and the
earlier lift work. The October 18 FAITHFUL_LIFTED_REGISTER_TOWER.md
in reports/physical_bridge_2026_09_05/word_architecture_audit_2026_10_17
already retains distinctions in compatible finite quotients of a
larger based group. We reuse the question. The particular subgroup
orbit, its intermediate quotients, displacement and paired response
are derived here from the matrices, without relying on pending cards.
No priority claim.

The sealed check.py enumerates the shear image at 25, conjugates the
subgroup, checks every lift of L and every translation on every child,
decodes all 78125 changes, spans each nonzero orbit and counts the two
preparations at all five parents. See EXPECTATIONS.md and producer.txt.
The projection control failed at one observed child instead of 125 as
required. General depth and the quotient classification rest on proof.

The price is a choice of support representation and resolution, two
accessible registers, correlation, a relative operation and a later
comparison. Neither the three axes nor the count of children supplies
a particle roster. No action, time scale, physical state, value in
units, observer experience or measured parameter follows. The next
test is whether a further *generated* relation can supply a relative
move and a later response without specifying that move by hand.
An externally fixed direction would simply reintroduce the choice.
