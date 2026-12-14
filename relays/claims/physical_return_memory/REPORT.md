# What a first return must retain, and what the final product forgets

Physical lane · 2026-12-14 · plan b90b278ea, stages 2–4.
Producer proof and finite controls. A written count failed and was
corrected below. No pending submission used. Zero of nineteen.

A primitive history can have the same total matrix at the given
resolution, the same number of each letter, and the same two return
times as another history, yet only one has independent returns.
The full product at that resolution is therefore too little for this
question. Seven possible records of the first return suffice for the
binary test, or 25 if the record must itself update by a group action.
This prices a requested reading. It does not force a physical writer.

## 1. Class and coordinates

Use GENESIS §§2–3. Take the positive unit shears L and R (upper
and lower). Strings in the code list letters in chronological order,
so the later matrix multiplies on the left. Fix m=5^n, n≥2 and
recognize the horizontal vector e1 up to sign modulo five across
phases, using the same two-record lattice. A first return has no
earlier nonempty prefix returning this mark. We will use only first
returns taking e1 to +e1 at five. Thus the counterexample needs no
orientation choice at the intermediate event.

Let U be the preimage in SL(2,Z/m) of the upper unitriangular group
at five. For g with entries (a,b;c,d) define

    q(g) = (b mod 5, c/5 mod 5) in F5².

It adds under multiplication. Independence means det(q(u),q(v)) ≠ 0
for first and second factors u,v. This is equivalent to generation
of U. Indeed L and R^5 generate: for s divisible by five, t=1+s,
L R^s L^(-1/t) R^(-st) = diag(t,1/t). Powers are integer residues.
Elimination using a unit top pivot and these elementary operations
suffices. The generators map to a basis. In a finite five-group a
proper subgroup lies in a normal subgroup of index five: the
normalizer of a proper subgroup is larger by counting fixed cosets
modulo five, so a maximal subgroup is normal with simple five-group
quotient. Every homomorphism to additive F5 factors through q by
the two generators. This proves the criterion. The order is
m(m/5)², by the free choices of a,b,c with a=1 and c=0 modulo five
and d then unique. In an adapted basis change preserving the line
modulo five, the two q components scale by reciprocal units, so the
rank test is invariant. Transport the marked cut too.

## 2. Every element is a single first return

Let D=L^4 R take e1 to e2 at five and E=R^4 L take e2 to e1.
The four interior steps at either end never prematurely hit ±e1.
At e2 both R and L^5 are loops that avoid ±e1, including their
interiors. Their positive products exhaust the lower unitriangular
preimage V by §1 with axes exchanged, since inverses in a finite
group are positive powers. For every g in U the matrix E^(-1)gD^(-1)
is in V. Thus

    B(X)=E X D,   X in V,

spells any element of U by a positive first return. The actual
spelling at the middle matters. It must use the safe loops.
Any ordered pair can therefore occur consecutively. If a primitive
mixed cyclic representative is required, insert an identity power
L^(km) bracketed by R^m inside a middle, longer than the rest of
the word. This creates a unique longest cyclic L run, preserves the
matrix modulo m and creates no spurious cut. The same second word can
follow two proposed first words by taking the padding long enough
in the first words. Thus the continuation test below is not using
impossible suffixes.

## 3. Matched primitive histories at every declared resolution

Set S=D E in V. Choose spellings by safe loops for S and S^(-1).
Do not use D E itself as a spelling since it visits the mark. Put
Y=L^5, Z=R^5, use R^(m-5) for Z^(-1) and let X have image R,
padded as in §2 so there is one uniquely longest run of L longer
than any run of R. The displayed expressions below are matrix
products, not chronological strings.

| History | First block | Second block |
|---|---|---|
| I | B(S^(-1) Z^(-1) Z S X) | B(Y) |
| II | B(S^(-1) Z^(-1) Y S X) | B(Z) |

Both products reduce to E Y S X D modulo m. The two histories merely
interchange two length-five pieces. They have equal duration at
each cut, identical global letter counts, exactly the same horizontal
return events and the same final matrix. They are primitive by the
distinguished longest run. Rotation must align that run, after
which the exchanged pieces differ. Letter exchange is impossible by
the run lengths. Both therefore qualify as distinct cyclic states.

Directly E D=(6,5;25,21) has q=0. Conjugation by E gives
q(B(R))=(-1,0), q(B(Y))=(0,-1), q(B(Z))=(0,0). Thus I generates U
and II does not. Their common total reduces to a nonidentity upper
shear, so the chosen eigenline is unique for both at the marked cut.
This is a statement at each finite resolution with witnesses allowed
to depend on m. It does not claim identical integral matrices, full
intermediate mark traces or equality of the entire inverse limit.

## 4. Exact memory of the first factor

Specify a deterministic two-input task. After receiving u the reader
retains only its state. Then it sees v and must answer exactly for
every pair. There is no retained transcript, extra counter or external
copy of u. We count states required **between** the inputs. We do
not charge the interface to the current second block as part of this
count. The lower bound uses distinguishable continuations, compare
[the standard automaton argument](https://cs.stanford.edu/people/trevisan/cs154-12/notemindfa.pdf#page=3).

* **Independence:** q=0 has a constantly false row. For nonzero q,
  the false suffixes are exactly the vectors on its line. All six
  lines occur and are pairwise distinguishable by a suffix on one of
  them. Exactly seven states are necessary and sufficient.
* **Oriented determinant:** all 25 vectors have distinct rows by
  nondegeneracy. Storing q attains 25.
* **Compositional first record:** suppose the state is obtained by
  an action of U on a blank, so r(hu)=h.r(u). The stabilizer of
  the blank must lie in ker q, since a nonzero vector has a different
  binary row from zero. Its orbit has size at least 25. Translation
  on F5² by q attains this bound, provided the reader can compare
  with the incoming second factor before discarding the boundary.
* **Final state alone:** any such action from the same initial state
  returns the same answer on the matched total in §3 if the only
  readout is after both updates and cannot see their boundary.
  Increasing its number of states does not fix that. A read at the
  boundary, a separate register, or an update not factoring through
  this product is needed for this particular observable.

The seven-state coding need not be a group action. The 25-state
coding forgets order. Neither result is the minimal size of a
general order-sensitive receiver. Noncommutative matrix multiplication
can preserve order information without preserving the above rank bit.

## 5. Evidence, discrepancy and price

Written expectation 1 at 583234f4b incorrectly said 15625 elements at
125. The script correctly used m(m/5)² and obtained **78125**. The
error was counting a single residue above identity at five, leaving
out the other four. The zero exit does not validate the incorrect
sentence. See the original EXPECTATIONS.md and producer.txt.
The post-observation count_check.py at f476d8fc5 separately enumerated
determinant-one column completions, recovered the required middle by
inversion and checked all five residue bins. It found five bins each
of 125 at 25 and five each of 15625 at 125. The only additive period
of all independence rows was zero. This is a second producer check.

The direct letter walk verifies all first returns at the two tested
moduli. Matched durations were (296,15) and (981,15) with the chosen
spellings. The product-only control missed the distinction as required.
General statements use the proof. The record search on main accc41a68
and the physical lane included prior return, order, finite memory
and word-area arguments. This test is for first-return observations,
not a replacement for the full based record.

Keeping only the final matrix is a lawful continuation if no rank
question is posed. The history offers successive controls and the
test tells us what reading them costs. No physical law yet requires
this reading, its activation, common clock or memory apparatus.
