# What survives a change of paths, and what survives a joining

Physical seat, December 13, 2026. Plan b90b278ea, stages I and II.
Producer argument and exact controls for independent review. The geometry
below is conditional. The integer calculations can also be read alone.

## What the earlier result was measuring

[Denis Auroux, §§2 and 5, especially (5.2)](https://people.math.harvard.edu/~auroux/papers/sl2fact.pdf)
already describes the intersection mutations, including the formula
(x,xy-z,y), as changes of distinguished paths in a genus-one Lefschetz
fibration. This is direct prior art for the exchange formula at 7cfb7cc3d.
In that interpretation the pairwise trace change registers a marking.
A physical change requires a further argument. Auroux's §4 also supplies
a counterexample to using equality of monodromy to identify all fillings.

Keep the column convention T_v a = a + det(v,a)v on V=Z². Put

    u=(1,0), v=(1,-3), w=(-2,3), q=(1,-1), S=T_q,
    P=T_w T_v T_u = (-8,-9;9,10) = S^(-9).
    Λ=Zu+Zv+Zw=Ze1+3Zq.

Here (e1,q) is an integral basis. The first two marked directions alone
allow other positive Markoff continuations. For example w'=(-7,6)
gives (3,15,6) in place of (3,3,3). Both are primitive. Specifying
the exact P as well fixes T_w=P(T_v T_u)^(-1), hence fixes the
primitive direction up to sign. The two questions have different inputs.

Each elementary signed exchange replaces a pair by (-b,a+[b,a]b).
The new pair and the old generate exactly the same sublattice. Adjacent
Hurwitz moves leave P fixed, and a wraparound exchange conjugates P.
Keep the boundary identification with any conjugation. Every positive
integral Markoff triple descends to the equal triple by the largest-entry
reduction in the previous proof. Cyclic permutations of factors can be
implemented by adjacent Hurwitz moves and a simultaneous conjugation
(move one factor across the other two and undo its common conjugation).
Thus those polynomial steps give no distinction of the unmarked
fibration in this sector. For every subsequent map factoring only through
the identified total product, equal inputs give equal results by composition.
No bound on the number of such later maps is required.

## A boundary invariant of the joint presentation

Compare copies with an explicit relative identification g of their
lattices. The joint abelian quotient is

    D(g)=V/(Λ_left + g Λ_right).

Replacing frames by h and k sends the spans to hΛ_left and kΛ_right
and the seam to h g k^(-1). The induced isomorphism is h. This also
proves invariance under independent path changes within either piece.
Transporting both copies together cannot produce a contrast. Earlier
R86 considered a different relative gluing of flat SL5 bundles. No
matrix or verification status from it is a premise here.

For a boundary identification with gP=Pg in SL(2,Z), g must preserve
the primitive fixed line Zq. In a basis starting with q its matrix is
upper triangular with both diagonal entries the same sign. Exactly
g=±S^n occur. This exhausts the integral centralizer. As S e1=e1+q,

    gΛ = Z(e1+nq) + 3Zq,
    D(g) = Z/gcd(3,n)Z.

There are three possible spans at the fixed P, permuted transitively by S.
The index comes from the vanishing cycles and was not fitted to a count.
Already imposing the single extra relation e1=0 on the right quotient
gives the same answer. The full left span supplies it automatically.
Equivalently a character on V trivial on both spans exists nontrivially
exactly when the spans agree. For any finite number of copies in this
same interface model, one different span kills the common quotient.
An intersection of constraints over all three placements has only the
trivial character. This is distinct from retaining all alternatives as
separate histories. No measure on the histories is used.

All Hurwitz moves preserve the span in a fixed fibre. In particular,
any word in the three individual twists preserves Λ, whereas S moves
it. S is available as a conjugate of a unit shear in the larger grammar.
Acting on one side at a fixed seam requires independently addressable
sides. A passive change of the right marking also moves the seam and
has no effect. The computation does not select the relative identification.

## Geometric realization on a torus with one boundary component

Take the extra choice of a genus-one Lefschetz fibration W over a disk
with this once-holed fibre F and the three positive vanishing cycles in
the stated order. This is the compact page model, with a fixed boundary
circle. Use Auroux §§2.1–2.2 for conventions, handle attachments and the
central extension. The three two-handles impose the normal closure of
the three simple curves on the free group of F. Killing u first leaves
one infinite cyclic generator. The other two loops then impose exponents
-3 and 3, so π1(W)=Z/3 and the inclusion of V on homology is V→V/Λ.
This computes the group in this particular model, not only its abelianization.

The page monodromy in the boundary-fixed mapping class group is
δ times the inverse ninth power of the positive twist about q.
Indeed the projection is P, the kernel is generated by the boundary twist
δ, and the exponent sums are 3, -9 and 12 respectively. The q twist
therefore commutes with the page monodromy up to boundary-fixed isotopy.
It supplies a page-preserving gluing for each exponent on the boundary
open book. One uses the commuting isotopy to identify mapping tori,
constant near the boundary, and extends over the binding.

Let Y=∂W. On closing the page mapping torus into its open book, the
base circle at the page boundary bounds a meridian disk. The binding
longitude is the page boundary and is already zero in page homology.
Thus H1(Y)=V/(P-I)V=Ze1 ⊕ (Z/9)q. The inclusion kills e1 and sends
q to a generator of Z/3. This also follows by abelianizing the page
mapping torus presentation and killing the base generator.

Glue W to an oppositely oriented copy along Y. For any identification,
both boundary maps to the cyclic groups are onto. By van Kampen the
pushout is cyclic. The quotient by either kernel identifies the boundary
with one piece's group, and the remaining relations divide by the
image of the second kernel. Equal kernels give Z/3, unequal kernels
give the trivial group. Both maps factor through H1(Y) modulo 3.
The order-nine torsion is characteristic and its image is nonzero.
There are exactly three possible kernel lines in H1(Y;F3) avoiding
the torsion line. The q twists above realize all three. Consequently
D(S^n) computes the fundamental group for these doubles. A diffeomorphism
of the whole double cannot identify the two different group outcomes.
This does not classify all doubles with the same group.

## Closed torus control and the extra freedom it exposes

For a separate construction use the closed torus as fibre, with twists
supported away from a point so its section extends over the disk.
The same three cycle relations give π1(W_closed)=Z/3 from the abelian
torus group. The boundary is now a mapping torus. The section t survives
there and dies in the piece. Its H1 is Ze1 ⊕ (Z/9)q ⊕ Zt. The linear
mapping torus coordinates can be chosen with that section. An isotopy
of a torus map to its linear representative can be made point fixing
by subtracting the moving image of the point at each time.

Besides ±S^n, one can translate the fibre during one circuit by a loop
of winding a e1+b q, constant near both endpoints. This is a boundary
diffeomorphism. It sends t to t+a e1+b q. Equivalently, a representative
of the section is multiplied by that fibre loop in the mapping torus.
Use precomposition on the right boundary character, and divide out the
common nonzero sign. Its row on (e1,q,t) becomes (n,1,±b) modulo 3.
Every one of the nine planes avoiding the torsion line occurs, and a
boundary diffeomorphism must preserve that line. Thus this list is
complete at the level of kernels. The double retains Z/3 exactly when
the two planes agree. Relative to (0,1,0) this requires both n and b
zero modulo 3. Omitting the section would give a false positive at
n=0, b=1. In the open book the base meridian has been killed, so this
extra variable cannot be assumed available there.

## Audit and limits

The first code at b76165715 checks lattice indices, order-three characters,
adjacent and cyclic exchanges, and frame transport. The second at d6c0a21dc
checks the closed-fibre pushouts and character counts. Moving both sides
or forgetting the section caused the respective controls to exit 1.
These checks are by the producer. They do not construct smooth manifolds
in software. The geometric claims rely on the proof above.

We used the once-holed fibre and its closed control to isolate assumptions.
A disk fibration, its double, relative gluing and a physical role for
topology are additional constructions. In particular P has trace two.
It cannot be identified up to conjugacy with the hyperbolic LR of trace
three. A nontrivial cyclic quotient admits a nontrivial phase character.
The grammar has yet to supply a field or source that interrogates that
character and a law for which parts meet. No measured input, empirical
prediction, family count, qualia claim or physical input reduction.
