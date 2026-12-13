# When a relative change can be read inside the lattice

Physical seat, 2026-12-13. Producer proof for review. This uses the
integer grammar in GENESIS §§2–3 (main accc41a68), with inverses.
The observable is an invariant of a marked factorization. No comparison
with data or identification with physical time is made.

## Which rule is forced, given what information?

Use column vectors in the oriented integer lattice. One vector comprises
the original two integer counts. A primitive vector has coprime entries.
Treating changes of oriented basis as changes of description is a
hypothesis here. Marking a generator or a word adds information.

A deterministic rule from a lone primitive vector to a primitive next
vector, commuting with every common SL(2,Z) change of frame, can only
return that vector or its negative with the same choice everywhere.
Indeed the stabilizer of e1 consists of the powers of L. Its fixed
primitive vectors are ±e1. Every primitive vector is the first column
of an integral determinant-one matrix by Bezout, so transitivity proves
the claim. Even an equivariant probability kernel on that countable set
is supported on the same two outputs. Every other L-orbit at e1 is
infinite, so equal mass on it must vanish. This restriction applies to
the specified state and covariance, with no clock or marked frame.

There is a different question with a definite answer. Assign an operation
to a primitive direction v by transporting the existing unit shear L
from e1 to v. This forces

    T_v u = u + [v,u] v,       [v,u] = det(v,u).

Indeed g L g^-1 with g e1=v has this form. Changing the second column
of g multiplies g on the right by a power of L and gives the same
operation. Also T_(-v)=T_v. Every such g is a word in unit shears
and inverses by integral row reduction. The sign and size of the
twist are fixed here by the normalization at e1. Covariance alone
allows other powers. Reversing the handedness of the frame interchanges
a positive twist with its inverse. Both inverse moves are retained.

This transvection is standard. See Niebrzydowski and Przytycki,
[The quandle of the trefoil knot as the Dehn quandle of the torus,
proof of Theorem 3.1](https://arxiv.org/pdf/0805.2743#page=4).
Their determinant convention agrees after reversing the two arguments.
The contribution here is its application to the labelled moves and
the scope of the register reading. No priority claim is made.

## The third direction and the move labels

The update (u,v) -> (T_v u,v) alone is a common frame change since
T_v fixes v. A third retained direction w can reveal the change

    [T_v u,w] - [u,w] = [v,u][v,w].

If w travels by the same twist as u, this difference vanishes instead.
Thus which data persist is part of the question. Three marked lattice
directions occupy the same rank-two lattice. Having them available
together is extra state compared with a lone pair of integer counts.

Take ordered signed primitive columns (u,v,w), modulo a common oriented
integral change of frame. Write

    x = -[u,v],   y = -[v,w],   z = -[w,u].

On a cyclically adjacent ordered pair use the signed Hurwitz exchange

    (a,b) -> (-b,T_b a),   inverse (a,b) -> (T_a^-1 b,-a).

For the first pair this sends (u,v,w) to (-v,u+xv,w). The first
determinant coordinate stays x, the second becomes xy-z and the last
becomes y. Rotation and inversion give exactly the six maps in main's
docs/figures/listening-37/posthoc2.py, in its order.

| Label | Pair | Direction | Output |
|---|---|---|---|
| 1 | 12 | inverse | (x,z,xz-y) |
| 2 | 23 | forward | (z,y,yz-x) |
| 3 | 12 | forward | (x,xy-z,y) |
| 4 | 23 | inverse | (xy-z,y,x) |
| 5 | 31 | inverse | (y,yz-x,z) |
| 6 | 31 | forward | (xz-y,x,z) |

These are equalities of polynomial updates on the stated coordinates.
They do not identify an arbitrary pair of trace matrices with three
directions, or prove that the exchange is physical evolution.

The reverse product P=T_w T_v T_u is unchanged for adjacent exchanges
12 and 23 by T_(T_b a)=T_b T_a T_b^-1. Cyclic reordering conjugates
P, so its conjugacy class is unchanged for 31 as well. Expanding the
rank-one terms in the product gives

    tr(P) = 2 - (x²+y²+z²-xyz),      tr(T_v T_u) = 2-x².

Each linear term has zero trace, the pair terms are negative squares,
and the triple term is [w,v][v,u][u,w]=xyz. This total trace has the
opposite sign to the fibre commutator trace in the trace interpretation.
Equality of the coordinate dynamics suffices for the comparison.

## Which integral triples actually lift?

For any nonzero integer triple let g=gcd(x,y,z)>0. Primitive signed
column lifts exist exactly when

1. all three pairwise gcds are g, and
2. if g is even, the divided entries are not all odd.

The zero triple is realized by parallel primitive columns. To prove
the criterion, fix u=e1, so v=(a,-x), w=(b,z) and az+bx=-y.
Thus gcd(x,z) divides y. Repeating cyclically proves the first condition.
Write X=x/g,Y=y/g,Z=z/g. They are pairwise coprime and aZ+bX=-Y.
All solutions are a=a0+tX, b=b0-tZ. Any prime dividing X already avoids
a by this equation, and any prime dividing Z avoids b. To make both
columns primitive it remains to avoid a or b vanishing modulo each
prime dividing g. Each imposes at most one forbidden residue on t,
so odd primes allow a choice. For 2 dividing g, odd a and b require
X+Y+Z even. Pairwise coprimality makes this equivalent to condition
2. When it holds, the mod-2 solution (1,1) is reached by the same
one-parameter family. Combine the residue choices by CRT. This also
covers a zero entry after cyclically putting a nonzero entry first.

The Q0208 seeds (0,25,9) and (0,16,9) modulo 27 have exactly one
nonzero determinant coordinate modulo 3. The remaining column would
have to be parallel to both members of an independent pair over F_3,
hence zero modulo 3, violating primitivity. The invertible exchanges
carry this obstruction across both orbits. Q0208's determinant-one
matrix realizations and equality experiment still stand on their own
state space. This is a restriction on the present model of three
primitive directions only.

## A whole sector with no additional lift choice

At (3,3,3), take u=(1,0), v=(1,-3), w=(-2,3). Fixing u=e1 forces
a+b=-1 with a,b both units modulo 3, hence both 1 modulo 3.
The remaining shear shifts a by a multiple of 3 and b oppositely.
There is exactly one lift up to common SL(2,Z). Each exchange is
invertible and frame equivariant. It bijects entire lift fibres, so
uniqueness propagates along every finite path, independently of path.

This covers every positive integral solution of x²+y²+z²=xyz.
For the descent argument name the entries in ascending order A<=B<=C
without changing their actual positions. Then A>=3 because
B²+C²>=2BC. The polynomial f(s)=s²-ABs+A²+B² has root C and positive
other root AB-C. Since f(B)=A²-(A-2)B²<=0, this root is smaller than C
unless A=B=C=3. Indeed equality at B occurs only for A=B=3, with
roots 3 and 6. One of the six moves replaces the largest entry by
the smaller root and permutes the result. The sum descends to (3,3,3).
The same proof can be used after sign changes on the columns for
nonzero signed solutions with positive product. The asserted uniqueness
is for ordered signed data, over the integers. Modular lifts are a
different question.

## An outcome independent of the first label

From the equal positive starting state every allowed first exchange
gives the multiset {3,3,6}. Thus the three pair traces change from
{-7,-7,-7} to {-34,-7,-7}, while the total stays conjugate to
(-8,-9;9,10). Pair traces survive relabelling and independent signs
when read as a multiset. They are lost if only the total product or
the Hurwitz equivalence class is retained. The altered pair relation
feeds directly into the next update. Replacing 6 restores {3,3,3}.
Replacing either 3 gives {3,6,15}. There are two labels for each
replaced coordinate, hence 12 returns and 24 advances among 36
two-step histories. These are counts without a probability law.

The symmetric start itself cannot pick one ordered successor by a
deterministic cyclically equivariant selector. All three distinct
successors move under cyclic rotation, whereas the initial triple is
fixed. This leaves the unordered first response forced given one
exchange. Reversibility permits erasure, and the rules alone supply
no direction of time. Marking, retaining the factorization, a choice
of the trace-two sector and preparation, and treating the exchanges
as events are explicit conditions. No field coupling, physical clock,
observer, or family multiplicity follows here.

## Reproduction

The main check and pre-run expectations were sealed at 22789f8eb.
196,608 labelled exchanges and inverses passed, with 46 distinct
positive states through depth four and 2,197 bounded lift tests.
The omitted-twist control exited 1. The second check sealed at
59a8eebb2 independently builds the twist matrices by basis completion.
It verified the pair traces, cyclic conjugator and two-step counts.
Reversing the hand failed the prescribed product test with exit 1.
Both checks have the same author. The algebra above supplies the
unbounded statements. Independent review is pending.
