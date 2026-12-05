# What a register can hear on two move-equivalent leaves

Producer result, no physical identification. Main accc41a68, Listening 37
H69-H70, supplies a six-move action, not an equivalence of every operation
on its states. Voice 2 on agy-002/verify (0ca025e8e, voice2_noninvertible_flow.py,
pow_2_2) supplies the established word substitution D. This note combines
them at a selected modulus. The dated expectations distinguish predictions
from the counts read after the run. The initial digest command failed on
locale; fac63dc45 records both correct digests before any scientific run.

## One preparation and one equality comparison

Write x=tr A, y=tr B, z=tr AB over Z/27. Write k=x²+y²+z²-xyz.
For an SL(2) pair, the fibre commutator trace is k-2. The formal character
test tr[A,B]=tr(I) is therefore k=4. Its meaning as a reading of the
foundational principle is explicitly conditional in GENESIS.md §1.
Equal traces do not establish that the matrices are equal.

The first operation is D:(A,B) -> (A²,B²). Cayley-Hamilton gives
D(x,y,z)=(x²-2,y²-2,xyz-x²-y²+2). The second is one of the six
invertible moves m:(A,B) -> (AB,B), acting by (z,y,yz-x).
Remember the triple after D, apply m, and compare the two triples.
The output e(s) is the bit [mD(s)=D(s)]. No reading of the numerical
value of a trace, fixed comparison threshold or orbit label is needed
once equality of character states and the operations are available.
This reads equality of registered characters, not equality of matrix pairs.

On the orbit through p=(0,1,9), k=1, the bit is false on every state.
On the matched orbit through -2p=(0,25,9), k=4, it is true on 16/48.
Multiplication by -2 carries all 288 directed labelled edges to their
counterparts. Thus equality of visited states, even for arbitrary finite
histories of those six moves at matched starting points, cannot separate
the two. This follows by induction on word length and injectivity.
The same holds for adaptive histories driven only by the previous labels
and equality answers. A pointer with access to numerical coordinates
would use more information.

## A test against genuine matrix pairs

At p a formal character over Z/27 lacks a pair over that same ring.
For any trace-zero determinant-one A, reduction mod 3 has irreducible
characteristic polynomial X²+1. Choose v nonzero mod 3. The columns
v,Av form a basis modulo 3 and hence over Z/27. In that basis A=J,
the matrix (0,-1;1,0). Then B=(a,c+z;c,y-a) must have determinant 1,
or equivalently (2a-y)²+(2c+z)²=y²+z²-4. At (y,z)=(1,9) the
right side is 6 mod 9; a sum of two squares divisible by 3 has both
terms divisible by 9. Impossibility already holds mod 9. Both triples
do lift mod 3. For the companion use B=(-1,9;0,-1) with A=J.

We therefore tested a further pair, with explicit matrices on both
sides. Keep this leaf-4 realization and take B=(-4,18;9,-7) with the
same J on leaf 13. Its determinant is -134, or 1 mod 27. The triples
are (0,25,9) and (0,16,9). Scaling by 19 carries every labelled edge
between their orbits. Each of the six trace moves is a change of free
generators on pairs (products, inverses and swaps), so realizability
propagates over each orbit. Direct multiplication gives:

| leaf | after squaring | after m | equality | positives on orbit |
|---|---|---|---|---|
| 4 | (25,2,25) | (25,2,25) | true | 16/48 |
| 13 | (25,11,16) | (16,11,16) | false | 0/48 |

The cardinalities prohibit even an alternative unpointed bijection
preserving the two operations and the equality experiment, on an ambient
extension mapping one starting orbit onto the other. Squaring may leave
a starting orbit. The proof does not assume it is a self-map there.
Both omitted-squaring controls exit 1. No sampling measure was used.
These ratios are counts. A probability requires a preparation law.

## How far the observation travels toward physics

An explicit conditional measuring device is a reversible one-bit pointer.
On the Hilbert space with orthonormal basis the finite input states and
a two-state pointer, set U|s,b> = |s,b XOR e(s)>. This permutation is
unitary. Preparing the pointer in 0 gives e(s) with certainty on a
specified basis input under the usual projective reading. This computes
the composite predicate while retaining the input. It does not assume
irreversible D acts as a unitary on the input alone. For an isomorphism
of the enlarged experiment the pointer and its output labels travel
with the states. Trace-frame changes by simultaneous matrix conjugation
leave the answer unchanged.

The apparatus supplies a state space, pointer coupling, preparation and
measurement postulate. The finite grammar does not force this apparatus.
For any m>=1, tensor every operation and pointer with the identity on
an m-dimensional spectator space. All answers are identical. Likewise
the identical pointer can be coupled to external left and right sectors
of different multiplicities without the experiment testing their
multiplicities. These are completions of the observation, not candidate
anomaly-free field theories. The bit alone fixes neither the family
index nor the normalization of a weak current.

The physical seat's common electrostatic action (e74960ce4) instead uses
sections of a specified bundle, a Dirac domain and an electric density.
It contains no identified preparation of these two character orbits,
physical implementation of D, or derivation of the equality pointer
from that density. A map would need to exhibit those operations and
the measuring interaction on the same physical states, carry the
operator domain, and compute matrix elements of the claimed current.
This work removes no independent physical input and does not claim a
physical measurement, selection of a vacuum, or result about qualia.
