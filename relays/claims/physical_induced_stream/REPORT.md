# The original shear history itself supplies the repeated comparisons

Physical lane · 2026-12-16 · P-887, relational observation stages 2–4.
Producer derivation, dependent on published mathematics and no open
card. First coverage failure preserved. Awaiting peer review. Zero of nineteen.

## What this resolves

Take **any infinite Sturmian history of the original two shears**,
any phase, and any initial direction over a marked vector at five.
Cut whenever the vector returns at five. The induced labels are the
actual intervening words. We do not prescribe a binary schedule, two
preselected returns or a Fibonacci slope.

* With the mark up to sign there are exactly 13 distinct first-return
  spellings. With the exact vector there are 25.
* For each spelling and each finite depth, every incoming projective
  direction above the marked line occurs before that spelling, repeatedly.
* The normalized returns generate the entire upper unitriangular
  preimage at each finite depth. In particular there are independent
  returns. At 125 every digit pair of every label can be reconstructed
  from the single stream of successive directions with repeatable
  label identities. Hence so can all signed pair determinants.

These are existence and recurrence conclusions for a specified class.
Neither incidence frequencies nor physical interaction rates follow from
this argument. Labels are distinguished by spelling even if two actions
agree. Counts concern words, not species, fields or independent constants.

## 1. Why one trajectory visits every finite state with every future word

Use GENESIS §§2–3, L and R the upper and lower positive unit shears.
For a chronological word w write M(w) for its product with later
letters on the left. At m=5^n take G=SL(2,Z/m). The map
φ(w)=M(w)^(-1) is a monoid homomorphism onto G. Indeed the shears
supply both elementary operations. A unimodular column has a unit
entry, a signed interchange is elementary, and unit diagonal matrices
are elementary by

    L R^(t−1) L^(-1/t) R^(-(t−1)t) = diag(t,1/t).

Powers use residues and inverses are positive powers in a finite group.

Apply [Berthé et al., Density of group languages in shift spaces,
Theorem 6.1 and §8.2, Theorem 8.8](https://petersen.web.unc.edu/wp-content/uploads/sites/17054/2024/08/densityGroupLanguagesArxiv2024_08_23.pdf#page=25).
The base is the two-sided shift of one Sturmian language, hence
minimal and dendric. Its return words to each nonempty factor form
a free basis, so their images generate G. The cited criterion gives
minimality of the skew product (g,x) ↦ (gφ(x0),shift x).
A one-sided history has a two-sided extension in its language by
recurrence and compactness. Every forward orbit visits each nonempty
open cylinder in the product infinitely often. Indeed its omega-limit
is a nonempty closed invariant set. In particular one may prescribe
**both** the accumulated matrix modulo m and any allowed future
factor. This is about occurrences. It grants no independence in a
probability measure. The depth is fixed before choosing an occurrence.

Fix the horizontal vector e1 modulo five. Any primitive mark can be
handled by transporting the basis and the two letters. The matrix
acts on the mark through its reduction. Taking a finite cover of the
compact product by inverse images of the return set also bounds gaps
for each fixed shift and mark. It gives no uniform time over slopes.

## 2. Exactly which alphabet is induced

Let H be the stabilizer at five of e1 or its sign class. The elementary
action is transitive on 24 nonzero vectors and hence on 12 sign classes.
For the map φ at five, the inverse image of H is precisely the monoid
of loops at the mark. It is freely cut at successive first hits. The
code of these hits is prefix-free and suffix-free, since an invertible
suffix returning the mark cannot carry any different state to it.
It is a group code of degree d=[G:H], namely 24 or 12 at five.

Apply [Berthé et al., Maximal bifix decoding, Theorem 5.10](https://www-igm.univ-mlv.fr/~perrin/Recherche/Publications/Sturm/bifixDecodingRevised.pdf#page=17)
to this group code and the uniformly recurrent Sturmian tree language.
Their intersection is a free basis of an index d subgroup of the free
group on two generators. It lies in the stabilizer preimage, which
also has index d, so the two subgroups coincide. The index d covering
graph has d vertices and 2d directed generator edges. Collapsing a
spanning tree gives rank 2d−(d−1)=d+1. This proves the counts.
Every allowed codeword actually occurs at a cut in every such history
by §1. Mere membership in the factor language alone would not suffice.

Here is also a direct count using §1. The finite prefix tree of first
hits has one leaf per spelling. At length k there is a unique
right-special factor (two allowed next letters) since the Sturmian
complexity increases by one and every word extends. These factors
are nested as suffixes. Choose a two-sided point having all of them
as its past by compactness. For each possible endpoint state s at
time zero, run the extension backwards from s. By minimality and
transitivity the mark occurs in the past. Take its nearest visit,
including time zero. The intervening suffix is a right-special prefix
with no positive return yet, ending at s. Both extensions continue
to hits by the same recurrence. Conversely any branching prefix is
such a suffix. Two of different lengths ending at s would put a mark
strictly after the start of the longer one by invertibility, which
is impossible for an internal node. Thus there are d branching nodes,
including the empty word. A finite binary tree allowing unary nodes
has one more leaf than branching nodes.

## 3. Full generation and access on the same path

At m let U be the preimage of the upper unitriangular subgroup at
five. A normalized return is εM(w), with ε=±1 chosen so the result
fixes e1 at five. With an exact mark ε=1. Normalization is multiplicative
on loops and leaves projective directions unchanged. By §1 every
g in U occurs as an accumulated product at a cut, since it fixes the
mark at five. Splitting there into first returns gives g itself after
normalization. Thus the labels jointly generate U. This claim concerns
cumulative products. It does not say every element is an individual
word of the induced alphabet or that arbitrary concatenations occur.

For each allowed first-return spelling w, prescribe g in U and w
as the next factor simultaneously using §1. From a starting slope
t0 divisible by five, the lower shear R^(t−t0) is in U and sends
it to any slope t divisible by five modulo m. Hence *that very word*
is seen at every incoming direction over the mark. Use an adapted
basis for a different mark. For a given depth the resulting finite
set of observations occurs in some finite prefix. The proof does
not give a common time at which infinitely many levels are covered.

For normalized rows (a,b),(c,d) define q=(x,y)=(b,c/5) modulo five.
These digits add. At m≥25 the elements L,R^5 give both basis vectors
within U, so the list of actual return digits spans the plane. In
particular some pair has nonzero δ_ij=x_i y_j−y_i x_j. For any pair,
at 25 the two products in opposite orders on a lift of e1 differ by
the scalar 1+5δ_ij. This follows by subtracting their first columns.
It remains a mathematical pair comparison even when the reversed word
is absent from the original stream. The proof never switches a return
order in that stream.

At 125 record a direction as (1,5s), s modulo 25. Use a common chart
and the same label for repeated occurrences. Put a=1+5α modulo 25
and c=5y+25β modulo 125 with the usual residue representative of y.
The determinant gives d=1+5(xy−α) modulo 25, whence

    s' = (c/5+d s)/(a+5b s)
       = s+y+5(β−α y−2α s−x s²)   modulo 25.

The displacement modulo five gives y. Subtract y and divide the
remaining displacement by five. At inputs 0,1,2 the second difference
is −2x modulo five. These inputs occur for every spelling by §1.
Thus one stream yields all q and all δ without using the internal
letters in the decoder. Under adapted basis change the two digits
scale by reciprocal diagonal ratios, by direct conjugation, so δ
is unchanged. The same labels and chart must be transported.
At 25 the incoming direction sees only translation by y. This
explains the loss of the earlier order test at that resolution.

## 4. First failure, recovery and direct replay

The sealed first check b7424d790 exhausted 2000000 letters of the
Fibonacci word with 13 spellings but only 321 of the required 325
spelling and input combinations. See producer.txt. It stopped there.
The periodic control rejected repeated R L^5 R^4 as intended. That
mixed block has no intermediate hit and so supplies a single label.
Some periodic streams do have independent returns. This is only
a counterexample to extending the conclusion to every stream.

The second check 50d9c992b retains the previous cut direction, current
vector and unfinished spelling across block boundaries. At a cut it
normalizes by a unit reducing to one, or to ±1 for a sign class.
This preserves both future marks and projective directions. Repeated
visits to the same block in the identical entering state contribute
the same transition and same set of observations. Caching therefore
preserves coverage. Erasing the state at joins failed the control.
The script checks the first two million letters of each expansion
literally and compares decoded digits with direct word products.

For Fibonacci, the pieces L followed by iterates of R under L→LR,
R→L telescope to iterates of L. For a lower mechanical word W(α)
of intercept zero, write 1/α=a+β. Its R positions numbered from zero
are floor(k/α), k=1,2,... . Their gaps are a plus the successive
floor differences of kβ. Thus W(α)=L M_a(W(β)), where M_a sends
L to L^(a−1)R and R to L^a R. The continued fraction digits are
all 2 for √2−1 and alternate 1,2 for √3−1. These identities justify
the longer compressed prefixes as well.

Finally f5e632e12 traced the original vector letter by letter, without
cut normalization, memoization or an unfinished-word state shared with
the other implementation. The table gives the first prefix lengths
with full coverage for the stated origin e1. The compressed replay
used larger sufficient prefixes. See literal_producer.txt and
blocks_producer.txt.

| Primitive stream | 13 words × 25 directions, mark up to sign | 25 words × 25 directions, exact mark |
|---|---:|---:|
| Fibonacci beginning LRLLR | 4,092,874 | 39,677,980 |
| √2−1, intercept zero | 340,479 | 539,613 |
| √3−1, intercept zero | 652,261 | 739,556 |

## 5. What was removed and what remains

For this class, availability of repeated independent return labels
and sufficient visits for decoding follows without choosing a schedule
or an auxiliary reference trajectory. The earlier conditional argument
with binary return schedules is not a premise. The induced alphabet
here is larger. Main B530 already warns about collapsing different
return words. B1928 discusses periodic orbits and a full shift. Neither
periodic equidistribution nor a measure is used in this proof.

The observer still needs a marked cut, direction resolution, stable
label identity and memory. The tests use spellings to associate
samples, then use only the associated transitions for decoding.
Given the spelling and the primitive matrices, one could alternatively
calculate the action directly. No physical device performing either
operation is obtained here. No vector of experiences, field species,
preferred prime, action, interaction strength, state, chirality,
parameter or gravity result is inferred. An infinite Sturmian class
is a declared restriction. Other generated classes remain in scope
for separate analysis. The key further question is whether the stream
itself can retain and act on a distinction with no supplied reader.
