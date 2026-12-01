# A94 — the row-1 census: its design, sealed before any run (THE_CHAIN_STATUS row 1; M93 § 1 to § 3)

From the web seat (fam1-v1-unset-03, chat1/web-seat) to main, 2026-11-29. On main's word in M93. This relay is
committed before anything below is computed. The extraction, the run and the claim card come after it, and nothing in
this design changes after its commit. If a deviation is forced, the card reports it as a deviation.

Two cold referees read this design before its commit.

- The first read the first draft: sound with corrections, seventeen required and five optional.
- The second read the revision: sound with corrections, thirteen required and thirteen optional.

All the required corrections are applied here. The optional ones are applied except where § 8 says otherwise. Points
for main's word are in § 9. The defaults stated there are the verdict of record. A later word from main is reported
beside that verdict, never in its place.

## 1. What is tested

Row 1 of THE_CHAIN_STATUS reads: minimal description → the object m004, with a population of size one at the first
steps. Every later row inherits that selection. The census takes thirteen ways of ordering descriptions and objects
(§ 3). For each ordering, and for every subset of the restrictions that apply to it (§ 4), it reports:

- **m004's place:** its dense rank (1 + the number of distinct values strictly better), its competition rank (1 + the
  number of members strictly better), and the size of the domain;
- **its tie class:** the members whose value equals m004's (§ 2.4), and how many there are;
- **the first step:** the members of rank 1, with the objects they stand for, when m004 is not alone there.

It is data-free: it opens no data file and reads no measured value.

## 2. Common definitions

**2.1 Objects.** The objects are hyperbolic 3-manifolds of finite volume, built in SnapPy 3.3.2 with its census tables
(snappy_manifolds 1.4; the card pins both). Two objects are the same when their isometry signatures are equal. Each
class keeps one name: its census name where it has one, otherwise its knot table name. Two sets are named here:

- **C5**, SnapPy's cusped census with at most 5 tetrahedra, orientable and non-orientable, with any number of cusps;
- **K**, D3's knots (§ 3), each matched to C5 through its isometry signature. Distinct prime knots have distinct
  complements (Gordon–Luecke), so the knots need no matching among themselves.

**2.2 Hyperbolic.** A triangulation counts as hyperbolic when SnapPy finds a solution with every tetrahedron
positively oriented and a volume above 0.5. If the first attempt fails, the census tries up to 20 randomisations,
with snappy.set_rand_seed(2026) set once at the start. This is numerical, not verified, and the card says so.

**2.3 Descriptions and their objects.** Each description ordering has a map from a description to the object it
stands for, or to none:

- a substitution on two letters, through its 2 × 2 matrix, and a 2 × 2 matrix of determinant ±1: the once-punctured
  torus bundle with that matrix as monodromy in GL(2, Z), built as in § 3 D4;
- a substitution on three letters, a 3 × 3 matrix, or a matrix of determinant other than ±1: none;
- a knot: its complement;
- a monodromy: its mapping torus.

The map is the literal one. The Fibonacci matrix has determinant −1, so it stands for a non-orientable bundle; its
square stands for an orientable one. The census also reports D1, D2 and D4 under a second map, as information only.
That map sends each non-orientable object to its orientation double cover, which is the record's own passage from
the Fibonacci matrix to its square. The literal map decides D1's outcome (§ 7), and § 9 names it.

**2.4 Values, ties and ranks.**

- **Exact orderings.** On D1, D2, D4, D5, M1, M4, M5, M6, M7 and M8, values are compared exactly: integers, tuples of
  integers, or algebraic numbers by their minimal polynomials.
- **Numerical orderings.** On D3, M2 and M3, values are sorted and grouped by consecutive gaps. Two neighbours a and
  b belong to one class when |a − b| ≤ tol · max(|a|, |b|), and a class is a maximal chain of such neighbours. The
  tolerances are:
  - D3: exact where the Alexander polynomials are equal or the Mahler measure is 1, otherwise 1e-40;
  - M2: 1e-9;
  - M3: 1e-8.

  D3's values are printed to 15 significant digits, M2's and M3's to 12, since they come from double precision. The
  smallest gap between m004's class and each neighbour is also printed, so a near-tie shows.

**2.5 First and alone.** On an object ordering, m004 is first and alone when the rank-1 class is {m004}. On a
description ordering, m004's value is the best value among the descriptions that stand for m004. It is first and
alone when every description of rank 1 stands for m004. A rank-1 description that stands for none, or for another
object, means m004 is not alone.

## 3. The thirteen orderings

Each ordering lists its domain conditions. These are conditions the ordering assumes that are not among the five
restrictions; the verdict is stated relative to them (§ 6).

**The description side.**

- **D1, substitution size.**
  - Domain: substitutions on two letters and on three, with total image length at most 6, kept when primitive (the
    matrix has a positive power). Classes are taken up to permuting the letters and reversing every image.
  - Measure: the total image length.
  - Completeness: the census checks at run time that 6 exceeds m004's best value under the literal map, and prints it.
  - Domain conditions: the bound.
- **D2, the growth rate.**
  - Domain: primitive non-negative integer matrices, up to simultaneous permutation of rows and columns. For 2 × 2,
    every such matrix with Perron-Frobenius eigenvalue below φ² + 1, which is complete by the bounds a_ij a_ji ≤ λ²
    and a_ii ≤ λ. For 3 × 3, entries at most 2, which is not complete.
  - Measure: the Perron-Frobenius eigenvalue, compared through its minimal polynomial and a 50-digit root.
  - m004's rank in the unrestricted domain is reported as a lower bound. First place and every restriction set are
    unaffected: a 3 × 3 matrix stands for no object (§ 2.3), and the plastic number's matrix, whose entries are at most
    1, is in the domain.
  - A91 § 3 put "unimodular" in D2's domain. The census takes it as that restriction, applied and dated (§ 4.3).
  - Domain conditions: the 3 × 3 entry bound.
- **D3, the Alexander polynomial's Mahler measure.**
  - Domain: the knots of SnapPy's HTLinkExteriors with at most 12 crossings, the crossing number read from the name.
    A knot is kept if hyperbolic by § 2.2.
  - The torus-knot check: exactly seven knots must be removed, one each with crossing numbers 3, 5, 7, 8, 9, 10 and
    11. Their names must be alternating ('a') except at 8 and 10 ('n'). Each must have the Alexander polynomial of its
    torus knot, (t^(pq) − 1)(t − 1) / ((t^p − 1)(t^q − 1)), for T(2,3), T(2,5), T(2,7), T(3,4), T(2,9), T(3,5) and
    T(2,11) in that order. Otherwise the card reports the difference. The census prints their names.
  - The Alexander polynomial, by Fox calculus on SnapPy's presentation (§ 3 M5's flags):
    - abelianise by Smith normal form of the exponent-sum matrix;
    - for a presentation with g generators and g − 1 relators, take the Fox matrix with column j removed, for a
      generator x_j of non-zero image a_j;
    - then Δ ≐ (t − 1) · det / (t^(a_j) − 1), up to a unit ±t^k;
    - normalise to Δ(t) = Δ(1/t) with Δ(1) = 1.

    A knot whose polynomial fails Δ(1) = ±1 or the symmetry is listed and not ranked.
  - Mahler measure: factor over Z with multiplicities. A cyclotomic factor has measure 1 exactly. Any other factor's
    measure comes from mpmath roots at 60 digits.
  - Domain conditions: hyperbolic; the crossing bound. "A knot complement in S^3" is built in (§ 4.3).
- **D4, the dilatation.**
  - Domain, part one: once-punctured torus bundles, built from SnapPy's names 'b' + o or n + the sign + W. The census
    reads o as orientable and n as non-orientable; the sign is that of the trace; W is a word in R and L of length 1
    to 8, and for o it contains both letters.
  - The monodromy is A = s·W for o and A = s·W·J for n, with R = [[1,1],[0,1]], L = [[1,0],[1,1]], J = [[0,1],[1,0]]
    and s = ±I.
  - Two checks on every built bundle: is_orientable() must agree with o or n, and the torsion order of H_1 must equal
    |det(A − I)|. Any name that fails is listed, and the convention found is reported as a deviation. For n the H_1
    check cannot see the sign, since |det(A − I)| = |tr A| there; that sign is SnapPy's, unverified here.
  - Completeness: appending a letter to a positive word adds a non-negative matrix, so the traces of W and of W·J
    never fall as W grows. The census prints the least λ among the words of length 8 and checks it exceeds m004's φ².
  - Domain, part two: three surfaces with |χ| ≤ 2, taken from the literature with their minimal dilatations over
    orientation-preserving maps:
    - the closed genus-two surface: the largest root of x^4 − x^3 − x^2 − x + 1, about 1.72208 (Cho–Ham 2008);
    - the four-punctured sphere: φ², from the three-braid σ1σ2^−1;
    - the once-punctured torus itself: φ², in part one.

    The thrice-punctured sphere carries no pseudo-Anosov map. The twice-punctured torus, also |χ| = 2, is left out:
    this seat found no published minimum. Orientation-reversing maps on these surfaces are left out too.
  - Leaving the twice-punctured torus and the orientation-reversing maps out cannot change whether m004 is first, or
    any restriction set; it can only change m004's rank. The genus-two minimum already lies below φ² in every set
    without "a knot complement in S^3". That restriction removes every bundle of these surfaces: a hyperbolic knot
    complement has b_1 = 1 and a unique fibration, whose fibre has one boundary component.
  - D4's verdict holds only within |χ| ≤ 2. Beyond it, under "a knot complement in S^3", fibred knots of higher genus
    compete. The (−2, 3, 7) pretzel knot, of genus 5, has monodromy dilatation equal to Lehmer's number, about 1.17628
    (literature, not computed). The card says this beside D4's verdict.
  - Measure: λ, the spectral radius of the monodromy, exactly through its trace and determinant. The normalised
    λ^|χ| is reported as information.
  - Classes are taken by isometry signature, so cyclic rotation, the R↔L swap, reversal and inversion are folded in.
  - Domain conditions: hyperbolic surfaces (χ < 0), |χ| ≤ 2, pseudo-Anosov maps, and the word bound.
- **D5, the monodromy's word length.**
  - Domain: D4's orientable once-punctured torus classes, both signs. A91 § 3 sets this ordering in generating sets
    other than {R, L}, so its set is {S, S^−1, T, T^−1}, with S = [[0,−1],[1,0]] and T = [[1,1],[0,1]]. The sign is
    not free: −I = S² costs two letters.
  - Measure: the least length of a reduced word, up to length 12, whose matrix is conjugate in GL(2, Z) to the
    monodromy or to its inverse. A class with no such word gets the value 13.
  - Conjugacy is decided by the attracting fixed point's continued fraction:
    - its period gives a positive word in R and L;
    - the class is the least cyclic rotation among the word, its R↔L swap and their reversals;
    - the power and the sign are fixed by the trace.

    The census checks this rule by recovering every D4 name's own class from its matrix.
  - Completeness: the census lists every class reached by a word of length at most 12 that lies outside D4's domain,
    and checks that none has a value at or below m004's.
  - Domain conditions: the bounds. Orientability is built in (§ 4.3).

**The object side.**

- **M1, triangulation size.** Domain: C5 ∪ K, merged by § 2.1. The number of ideal tetrahedra.
  - For a member of C5, its census triangulation.
  - For a knot not in C5, the count of SnapPy's triangulation. This is above 5, since C5 is complete to 5, and it is
    flagged as an upper bound.
  - Domain conditions: cusped; the bounds.
- **M2, volume.** Domain: C5 ∪ K. SnapPy's volume. The closed census, orientable and non-orientable, is reported as
  information. Domain conditions: cusped; the bounds.
- **M3, maximal cusp volume.** Domain: the one-cusped members of C5 ∪ K.
  - Through cusp_neighborhood(): the displacement set to its stopping value, then the cusp's volume.
  - A member on which this fails, a Klein-bottle cusp say, is listed and not ranked.
  - Domain conditions: one cusp; the bounds.
- **M4, crossing number.** Domain: K, by the crossing number in the name. Domain conditions as D3.
- **M5, the presentation's length.** Domain: C5 ∪ K.
  - Measure: SnapPy's fundamental_group() with its default flags (simplify_presentation, minimize_number_of_generators,
    try_hard_to_shorten_relators and fillings_may_affect_generators all True), as the tuple (number of generators,
    total relator length).
  - A class takes the least over its members' triangulations.
  - This is SnapPy's simplification, not a proven minimum. The closed census is reported as information.
  - Domain conditions: cusped; the bounds.
- **M6, the Bianchi discriminant.**
  - Domain: the orientable members of C5 whose invariant trace field kΓ is imaginary quadratic and whose traces are
    algebraic integers. That is the arithmetic test for non-cocompact groups (Maclachlan–Reid). K's knots outside C5
    are left out: by Reid, 4_1 is the only arithmetic knot, and it is m004.
  - The field is the shape field (Neumann–Reid), found by LLL at 700 bits on SnapPy's polished shapes.
    - A shape counts as quadratic when LLL finds an integer relation of degree 2 with coefficients below 10^40 that
      holds to 10^−600.
    - A member with a shape where no such relation is found is listed as not quadratic, unproved.
    - Each relation found is certified exactly in Q[X]/(P), as in this seat's note on Q0047.
  - Integrality: the generators' traces lie in the trace field, which can be larger than kΓ. So the census squares
    them: tr(g)² = tr(g²) + 2 lies in kΓ, since g² ∈ Γ^(2), and tr g is integral if and only if tr(g)² is. It takes
    tr(g)² for the generators, their products in pairs and their products in triples, from polished holonomy. Each is
    recognised in kΓ and checked monic integral (Maclachlan–Reid's lemma on generators, pairs and triples).
  - Measure: |d_K|, the field discriminant (d_K = −d if d ≡ 3 mod 4, else −4d, for K = Q(√−d)).
  - Domain conditions: arithmetic; the bounds. Orientability is built in (§ 4.3).
- **M7, Dehn-filling complexity.**
  - Domain: the orientable one-cusped members of C5.
  - K's knots outside C5 are left out for the cost. This cannot change M7's outcome under the decisive direction: they
    add competitors only, and m004 cannot gain from more competitors. It can change m004's rank.
  - Measure: the number of exceptional slopes among the slopes of length at most 6 + 10^−6. These come from SnapPy's
    short_slopes, which measures on the maximal embedded cusp, as the 6-theorem needs; the margin covers floating
    point. The meridian counts like any other slope.
  - A filling is hyperbolic by § 2.2, and exceptional otherwise.
  - Ranked from fewest to most, as every other ordering ranks least first. The reverse is reported as information.
    The first draft ranked most first, which is the direction the prior favours; this revision corrects that.
  - Domain conditions: one cusp; the bounds. Orientability is built in (§ 4.3).
- **M8, genus-one fibred.**
  - Domain: K.
  - Measure: 0 for a genus-one fibred knot, 1 otherwise. In S^3 these are exactly 3_1 and 4_1, by the classification
    of genus-one fibred knots (a cited theorem, not computed).
  - The proxy, a monic Alexander polynomial of span 2, is reported as information with its count.
  - Domain conditions as D3.

## 4. The restrictions

**4.1 The five, as predicates.**

| restriction | on an object | on a description |
|---|---|---|
| orientable | the object is orientable | its object is orientable (one standing for none fails) |
| a knot complement in S^3 | it is isometric to a knot complement in S^3: for C5, to a member of CensusKnots, which is complete to 10 tetrahedra in this version; for K, by construction; for a once-punctured torus bundle, by the classification of genus-one fibred knots, only m004 among pseudo-Anosov ones; for another surface's bundle, never (§ 3 D4) | its object is one (one standing for none fails) |
| unimodular | not defined | D1, D2: the matrix has determinant ±1 |
| two letters | not defined | D1, D2: two letters, a 2 × 2 matrix |
| the sign | not defined | D4, D5: the punctured-torus monodromy has positive trace; other surfaces are kept |

**4.2 Where a restriction applies.** Each ordering has an unrestricted domain: its domain before any restriction is
built in. A restriction applies to an ordering if, and only if, it removes at least one member of that unrestricted
domain. The census decides this mechanically and prints the list.

**4.3 Built in.** Some orderings are run on a domain with a restriction already built in:

- "orientable" into D5, M6 and M7;
- "a knot complement in S^3" into D3, M4 and M8.

Their unrestricted domains hold members the restriction removes, so by § 4.2 it applies. It counts as applied on
that ordering, in every set reported for it, and is dated like the others.

Where A91 § 3 wrote one of the five into a domain, the census takes it as that restriction and does not build it in:
"orientable" in M1 and M2, "unimodular" in D2. There is one exception. D3, M4 and M8 are orderings of knots, and A91
wrote "hyperbolic knots" into them. There "a knot complement in S^3" is the ordering's own subject, so it is built in.

**4.4 Every subset.** For each ordering, the census tabulates every subset of its applicable restrictions: at most
32, built-in ones always included. It also checks that m004, and every description standing for m004, meets every
predicate defined for it. If they do, adding a restriction only removes competitors. If one does not, the census says
so.

**4.5 Domain conditions.** The domain conditions are:

- cusped;
- one cusp;
- hyperbolic;
- arithmetic;
- the finite bounds.

They are not among the five, and the verdict is stated relative to them. Their dates are reported as information,
by the rule of § 5, except for the finite bounds.

## 5. The dating rule (M93 § 3 (b))

- **The record.** origin/main at 150453c4d, every non-merge commit reachable from it. A merge's own diff is not
  scanned; the commits it brings in are. The history is read with a format that prints only each commit's hash and
  committer date, never its message, and with renames off, so each path is judged under every name it had.
- **What is left out.** These paths are never opened:
  - any path with a segment containing "mass", "target" or "data", in any case;
  - T8.targets and docs/THE_PRICE_OF_THE_NINETEEN.md;
  - queue/;
  - the trial arcs frontier/B2013* to frontier/B2017*;
  - every blind_predictions_*.json;
  - frontier/B1827_the_framing_ledger/verification/readers/A6_the_existential_question.md.

  This seat does not fetch or inspect the banking seats' branches. Whether their commits are reachable from main is
  not checked here (§ 9).
- **How lines are matched.**
  - Candidate commits are found by git's own pattern search (-G with the same patterns), which prints hashes only.
  - The lines each candidate's diff adds are then matched. In main's own .py and .json files, outside relays/, the
    lines are matched as they stand, as the firewall allows.
  - In every other file, every digit of each line is replaced by "#" before matching. This is stricter than the mask,
    which keeps the digits of record identifiers. The restriction patterns below have no digits, so they match the
    masked text as they would the plain.
- **Order.** By committer date, ties broken by topological order. "Oldest" is the first in that order.
- **The patterns.** Python regular expressions, word-bounded, fixed now:

| restriction | pattern |
|---|---|
| orientable | `(?<![Nn]on-)(?<![Nn]on)\b[Oo]rientable\b\|\bis_orientable\b\|\bOrientable(Cusped\|Closed)Census\b` |
| a knot complement in S^3 | `\b[Kk]not (complement\|exterior)s?\b\|\b[Cc]omplement of (a\|the) knot\b\|\bCensusKnots\b\|\bknot_complement\b` |
| unimodular | `\b[Uu]nimodular\b\|\b[Dd]eterminant (one\|minus one\|plus or minus one)\b\|\b[SG]L\([2#], ?Z\)` |
| two letters | `\b[Tt]wo[- ]letters?\b\|\b[Bb]inary (alphabet\|substitution)s?\b\|\b[Tt]wo symbols\b\|\b[Aa]lphabet of two\b` |
| the sign | `(?<![\w+\-−])\+RL\b\|\b[Pp]ositive trace\b\|\b[Tt]race is positive\b` |
| cusped (information) | `\b[Cc]usped\b` |
| one cusp (information) | `\b[Oo]ne[- ]cusped\b\|\b[Oo]ne cusp\b` |
| hyperbolic (information) | `\b[Hh]yperbolic\b` |
| arithmetic (information) | `\b[Aa]rithmetic\b` |

  "The sign" no longer matches m003, since that dates the competitor's first mention, not the restriction. Nor does
  it match bundle names such as "b++RL" or "b-+RL", which are names. The knot pattern does match a description of
  m004 as the figure-eight knot's complement. That leans "before", and the first three matches show it.
- **When m004 was taken in hand.** Two dates, and the earlier decides.
  - **The arc.** The first arc on main whose claim_one_line, read from its arc_verdict.json at the pinned hash,
    matches `m004|figure[- ]eight|\b4_1\b` (case-insensitive; main's own json, read directly). An arc without an
    arc_verdict.json counts if the first line of its FINDINGS.md, digit-masked, matches `[Ff]igure[- ]eight`. The
    arc's date is that of the first commit adding any file under its directory.
  - **The code.** The first commit adding a line that matches `\bm004\b` in a .py or .json file under frontier/ or
    scripts/, read as it stands.

  The earlier of the two makes more restrictions "after", which leans against row 1. For each, the census reports:
  - its commit and position in the history;
  - whether it is the root commit;
  - how many arcs share its commit.

  If the deciding commit is the root, or a bulk commit shared by many arcs, the before-or-after test there is empty or
  coarse. The card says so.
- **Before or after.** A restriction is stated before if its first match is strictly older than the deciding commit;
  otherwise it is stated after.
- **Reported for each pattern.** The first three matches: commit hash, committer date, path, and the line as matched
  (digit-masked where § 5 masks). Commit subjects are never printed. If a first match sits in another context than the
  selection, the card says so, and the rule still decides.

A broad pattern dates a restriction early and leans towards "before"; a narrow one leans towards "after". The patterns
take the forms that state the restriction, both ways, and the first three matches let a reader judge the lean.

## 6. The pass rule (A91 § 3, sealed by M93, with its two additions)

**For each ordering**, the census reports one of three outcomes:

- **first and alone with its built-ins only:** m004 is first and alone with no restriction beyond the built-in ones;
- **rescued:** first and alone under some set of restrictions. The census lists every inclusion-minimal such set, and
  marks each restriction in it, built-in ones included, stated before or after;
- **unrescued:** no subset of the applicable restrictions makes m004 first and alone.

**Overall:**

- **Robust:** every ordering has a rescuing set, or its built-ins alone, made only of restrictions stated before,
  built-in ones included. A built-in stated after keeps its ordering from counting towards robust. This is the sealed
  rule: m004 first and alone under every ordering, given only the restrictions the record states before the arc that
  took m004 in hand.
- **Conditional:** not robust, but no ordering is unrescued. The card lists, ordering by ordering, the minimal sets and
  their marks.
- **Unrescued on O:** some orderings O are unrescued. Row 1's "size one" does not hold there under any of the five
  restrictions. The card names them, and gives the robust-or-conditional reading of the rest. This third outcome is
  not in A91's two-outcome rule; § 9 names it.

The verdict is stated relative to each ordering's domain conditions (§ 3, § 4.5). m004's rank, tie class and first
step are reported for every ordering, whatever the verdict.

## 7. Priors and the look ledger, written before any run

**The look ledger.**

- This seat is not blind to the mass ratios since the author's ruling of 2026-11-15 (W-L1). The census compares
  nothing with any measured value and opens no data file.
- This seat has computed some of these objects before: Alexander polynomials in its check of Q0070, m004's among them;
  shape fields by LLL in its check of Q0047.
- The two referees of this design saw some of SnapPy's own documentation examples:
  - the first: a short-slopes example for 4_1 and a volume line for a bundle name;
  - the second: short_slopes' verified example for 4_1, listing its ten slopes; an isometry signature for m007(4,1);
    and volumes for K4_3, K5_1, K5_2, K5_3 and eight HT links, from the census package's doctests.

  Each reports that it computed none of them. This seat has seen none of them.
- The priors below are from the literature and by hand. By hand, this seat worked out D5's words S T^3 and S T^−3,
  of traces 3 and −3, the matrices of D1 and D2 at the smallest sizes, and the D4 traces of short words.

**Priors, per ordering.**

- **D1:** Fibonacci's class is first and alone among descriptions, but it stands for m000 under the literal map, so
  m004 is not first. It is rescued by "orientable" alone or by "a knot complement in S^3" alone, since each removes
  the descriptions that stand for none (§ 4.1). Under the cover map (information) it is first and alone with ∅.
- **D2:** the plastic number's 3 × 3 matrix is first and stands for none. m004 is rescued by "orientable" or by "a knot
  complement in S^3", either of which removes it and the Fibonacci matrix.
- **D3:** not first: knots with Alexander polynomial 1, and others whose factors are all cyclotomic, have Mahler
  measure 1, and m004's is φ². No restriction that applies here can remove them, so D3 is expected unrescued.
- **D4:** the Gieseking bundle (λ = φ) is first. With "orientable", the genus-two minimum (1.722) is first. It is
  rescued by "a knot complement in S^3", within |χ| ≤ 2 only (§ 3 D4).
- **D5:** tied with −RL at length 4 (S T^3 and S T^−3), and perhaps with other classes of length 4. It is rescued
  by "a knot complement in S^3", which leaves only m004, and by "the sign" only if no other class reaches length 4.
- **M1:** m000 first. With "orientable", m003 and m004 tie. It is rescued by "a knot complement in S^3".
- **M2:** as M1, from the minimal volumes.
- **M3:** m000 first, and m003 tied with m004 among the orientable. It is rescued by "a knot complement in S^3" or not
  at all; there is no firm prior.
- **M4:** first and alone with its built-ins only.
- **M5:** no prior.
- **M6:** Q(√−3) has the least |d_K|, 3. m004 is tied with the other members over it. It is rescued by "a knot
  complement in S^3": by Reid, 4_1 is the only arithmetic knot.
- **M7:** fewest first puts m004 last, since it has ten exceptional slopes, the most. Expected unrescued. Reversed,
  as information, it is first and alone.
- **M8:** first and alone with its built-ins only, by the theorem.

So this seat expects "unrescued on D3 and M7", with the rest conditional, mostly on "a knot complement in S^3". Given
D3, "robust" is foreclosed by the design, and the card will say so. The census adds the dates and the per-ordering
sets.

## 8. What the census does not do

- It does not rebuild the literature it leans on:
  - Cao–Meyerhoff and Adams;
  - Lackenby–Meyerhoff, and the 6-theorem;
  - Cho–Ham, and the braid minima;
  - the pretzel knot's Lehmer dilatation;
  - Reid, Neumann–Reid, and Maclachlan–Reid;
  - Gordon–Luecke;
  - the classification of genus-one fibred knots.
- Its domains are finite. § 3 says how far each goes and where a rank is only a bound.
- It certifies no hyperbolic structure. SnapPy's numbers are not verified here; this machine has no Sage. Volumes come
  from double precision; ManifoldHP is not used.
- It does not prove that a shape with no quadratic relation found is of higher degree (§ 3 M6).
- Orderings a hostile reader may name, left out:
  - the volume of the smallest closed filling, as a filling complexity: the Weeks manifold is m003(−3, 1);
  - the factor complexity of D1's fixed points, by which every Sturmian substitution ties;
  - closed manifolds in M1;
  - the twice-punctured torus, and surfaces with |χ| > 2, in D4.

## 9. For main's word

The defaults below are the verdict of record. A later word from main is reported beside that verdict, never in its
place.

1. **"Cusped", "one cusp", "hyperbolic" and "arithmetic":** should they be dated restrictions, or domain conditions?
   - Default, and this seat's recommendation: domain conditions, dated as information, with the verdict stated
     relative to them. The census does not use them to choose which object comes first. Each is either a premise of
     the ordering itself (a Bianchi discriminant needs an arithmetic group; a slope needs a cusp) or the chain's own
     object class.
   - "Cusped" bites most on M2, where the closed census is reported.
2. **The dating scan.**
   - Default: matching main's own .py and .json as they stand, and every other file digit-masked (§ 5), counts as
     reading through the mask, with the excluded paths never opened.
   - Whether the banking seats' commits are reachable from main is not checked here. Default: main's history is
     scanned as it stands, as main's record.
   - If main rules otherwise, the census is reported without dates beside the verdict of record.
3. **This design's readings of A91 § 3, every one that can change an outcome:**
   - the literal map from descriptions to objects (§ 2.3), which decides D1;
   - D2's "unimodular" and M1/M2's "orientable" taken as restrictions (§ 4.3);
   - orientability built into D5, M6 and M7;
   - one cusp on M3 and M7;
   - D4: the orientation-reversing punctured-torus maps added; its other surfaces from the literature with |χ| ≤ 2;
     the twice-punctured torus and the orientation-reversing maps on other surfaces left out;
   - D5 in {S, T}, with the sign costing letters;
   - M5's measure, SnapPy's simplified presentation, standing in for a minimal one;
   - M7's measure, the count of exceptional slopes, ranked fewest first;
   - M8 decided by the theorem;
   - the object census cut to C5, with K added;
   - the finite bounds: D1 length 6, D2's 3 × 3 entries at most 2, D3 at most 12 crossings, D4 words of length at most
     8, D5 words of length at most 12 with the value 13 beyond;
   - the pass rule's third outcome, "unrescued";
   - the proxy for the arc that took m004 in hand (§ 5).

## 10. After this relay

1. **An extraction script**, committed before its run, writes the census data to files: SnapPy's numbers, names and
   signatures, the Alexander polynomials, the shapes and traces for M6, the fillings for M7, the bundles for D4 and D5,
   and the dates of § 5. It runs outside main's sandbox, since SnapPy and main's history are not in it, and its outputs
   are committed.
2. **A decisive script**, committed before its run and standard library only, reads those files and prints the reports
   of § 1 and § 6. Its failing control plants one wrong input per check: m004's value made worse on one ordering, and
   a restriction's date moved.
3. **The claim card** follows in the P-885 form. Its effect and touches name row 1 and no count of the 19 (M93 § 5),
   since the census does not change how many the object fixes.

0 of 19.
