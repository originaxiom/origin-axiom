# Two live records with autonomous order feedback

Physical lane · 2026-12-16 · P-887 · one construction and its sharp
precision cost · producer proof, pending independent review · 0 of 19.

## Result

There is a reversible integer update on two co-evolving return matrices
whose order digit controls the transition and whose sequence of chosen
moves is never eventually periodic on an entire forward-invariant cone
of finite seeds. There is no initial tape, reset, blank, supplied sequence
of moves or third state. One additional base-five digit of input precision
per step suffices. Zero extra digits cannot work for any deterministic
law in the congruence-compatible class defined below.

The update is **constructed**. The original shears by themselves do not
specify it. It admits unbounded integers and a digit transfer which
does not descend to any fixed congruence level. This is the price of
the result. Minimality here refers to the precision loss per step for
an order digit at a fixed level, with the pair required to form that
digit. No claim about arbitrary encodings or shortest programs.

## 1. State and the one law

Use the upper and lower positive unit shears L,R of GENESIS §§2–3.
Put M(z)=L R^(5z). The state is the **ordered** pair

    A=M(x),   B=M(x+D),     x,D integers.

We also allow any simultaneous integral change of basis of this pair.
The forward result uses x≥1, D≥5. For example start with M(1),M(7).
These are composite positive returns. No first-hit condition is imposed.

For a return with entries (a,b;c,e) put q=(b,c/5) modulo five in the
displayed shear frame. Here q(A)=(1,x), q(B)=(1,x+D). Their determinant
is d=D mod 5. This digit really measures a difference of orders. Indeed

    AB − BA = 5D [ 1 −1 ]
                 [ 0 −1 ].

Applied to any vector reducing to the horizontal mark, AB and BA
therefore differ by the scalar factor 1+5d modulo 25. The oriented
quantity D is also (tr B−tr A)/5 in this family. It can be formed
without applying either order to an auxiliary vector. The latter
trace identity is specific to the chosen family.

In one simultaneous update, write D=5k+d with 0≤d≤4 and set

    x' = k
    D' = 5(x + d k) + d + k
    (A',B') = (M(x'), M(x'+D')).

There is just one time-independent map. The term x+d k applies d
unit upper shears to (x,k). The new gap packs the result with the
old digit and adds the transferred quotient k. Thus the number of
shears is a function of the present relation. Neither map selection
nor the next quotient comes from outside the state. The arithmetic
description of a step is a combinational formula, with no phase
counter. The same rule is applied even for d=0.

For a coordinate-free implementation on the forward cone, compute
x=(tr A−2)/5 and D as above. Put N=(A^(-1)B−I)/D. In the displayed
frame N=5 E21. Then

    A' = A (I+(k−x)N),       B' = A' (I+D'N).

Thus both outputs are formed from the input pair alone. Division is
exact on the domain. Under any simultaneous basis change N and both
outputs transform by the same conjugation. No fixed matrix outside
the pair is needed as a comparison. The alphabet, ordered family,
radix, representative 0 through 4, and the arithmetic rule are supplied
structure. In particular this is not a word map built from multiplications
and inversions alone.

## 2. Retention, use and the intervention

The law on the signed coordinate plane is bijective. From (u,v)=(x',D')
take (m,d)=divmod(v−u,5). Recover

    D=5u+d,       x=m−d u.

This is a two-sided inverse. On the positive cone the inverse recovers
every predecessor in the image. We do not claim surjectivity of the
restriction onto the entire cone. At D=0 the signed formula remains
valid in the chosen frame, without dividing by D. The matrix-only
implementation and its covariance claim use D≥5.

The previous choice d is retained exactly as (D'−x') mod 5. Its
active effect is testable even when the immediately visible next
choice agrees. At (1,6) remove only the term d k from the first
transition and then resume the full rule.

| experiment | after one step | next choice | choice one step later |
|---|---|---:|---:|
| full | (1,12) | 2 | 4 |
| one cut | (1,7) | 2 | 3 |
| full from (2,6) | (1,17) | 2 | 0 |

In general, d'=(d+k) mod 5. Removing d k changes D' by 5d k,
hence changes d'' by d k modulo five while preserving d'. Changing
only x by one changes d'' by one at fixed D. Thus the other record
also contributes. The selected action affects a later selection
through the evolving state even after its immediate digit is matched.
The cut is an intervention on the rule, never part of the live system.
It tests that edge, without claiming that all other sources of
aperiodicity vanish when that edge is disabled.

## 3. The active moves themselves cannot settle into a cycle

First, x≥1 and D≥5 imply k≥1 and D'≥6. In this cone

    (5x'+D') − (5x+D) = (1+5d) k > 0.

This excludes repeated states. A growing counter with a periodic
choice sequence would also pass this test. We exclude that possibility
by a separate argument.

Within a given digit d the step is affine. On differences of states
using the same digit the matrix is

    A_d = [ 0       1/5     ]
          [ 5    (1+5d)/5  ].

For **any** nonempty word of n digits let P be the chronological
product of these linear parts. Then det P=(−1)^n. Every 5 A_d reduces
modulo five to the same idempotent matrix with rows (0,1),(0,1).
Therefore 5^n tr P is an integer equal to 1 modulo five, and the
reduced denominator of tr P is exactly 5^n.

The characteristic polynomial of P is irreducible over the rationals.
If its roots were rational, the product ±1 and the trace denominator
would force their absolute values to be 5^n and 5^(−n). Indeed write
one root as a/b in lowest terms. The other is ±b/a and the denominator
of their sum is |ab|, with no cancellation. Coprimality gives the
claim. But in the norm max(10|x|,|D|) the two row bounds on A_d are
2 and 5/10+21/5=47/10. Hence the spectral radius of P is at most
(47/10)^n < 5^n. This proves irreducibility for every word length.

Suppose now that the live digit sequence repeats a period of length
n after some time. Sample the state at period boundaries thereafter,
writing the states as s_j. Each period uses the same affine map.
For w=s_1−s_0, strict growth gives w≠0, and every P^j w=s_(j+1)−s_j
is integral. The subgroup generated by these differences lies in Z²
and has rank two, since w and P w are rationally independent by
irreducibility. It is a lattice preserved into itself by P. In a
lattice basis P consequently has integer entries, so its trace is
an integer. This contradicts the exact denominator 5^n.

Thus **every finite integer seed in the cone gives a non-eventually-
periodic sequence of actual shear choices**. No infinite initial
condition, probabilistic assumption or claim of randomness is needed.

## 4. The sharp boundary

Say a law costs r extra digits if, for each m≥1, its state modulo
5^m after one step is determined by the input modulo 5^(m+r).
Use the two integer coordinates above. In the fixed shear frame they
are equivalent to the displayed matrix pair one level deeper, because
the lower entries are 5x and 5(x+D). The cost is relative to that
specific tower and observation d, not arbitrary recodings.

At r=0 the state at the digit level is a closed finite deterministic
system. Its forward orbit eventually cycles. If that reduced map is
a permutation the orbit cycles from the start. The same argument
applies to any fixed finite level and any fixed finite number of
additional finite internal registers. Cancellation or noninvertibility
alone does not escape eventual periodicity. An infinite compatible
tower can have an aperiodic full orbit while each fixed-level choice
is periodic or eventually periodic. This distinction matters here.

Our rule has r≤1 by division with remainder. The loss is essential
at every depth. Start two states with the same x and gaps differing
by 5^r for any r≥1. While the digits agree, a difference (a,b)
updates to (b/5, 5a+(1+5d)b/5). At step i≤r the gap difference
is 5^(r−i) times a unit congruent to one modulo five, and the first
coordinate difference is divisible by 5^(r−i). This follows by
induction from (0,5^r). Thus the first differing choice is exactly
at step r, counting from zero. No fixed truncation suffices forever.
One digit of transfer per step is both sufficient and the least
positive uniform cost that can escape this finite-level trap.

The need for precision is real. A long finite move prefix could be
encoded by selecting the starting gap digits. In fact for fixed x the
first r choices biject with D modulo 5^r, by the same first-difference
calculation with an arbitrary nonzero leading difference. That is
why the all-seed proof and a small explicit seed matter. No desired
prefix is fitted or used as a seed here.

## 5. What this construction establishes

The result supplies a mathematical existence example of closed use
and retention with a sharp cost. The construction does not derive
this update from the mere availability of the two shears. Its key
extra operation is access to the quotient on division by five, coupled
back into the next gap. The proof leaves other costs, choices of
algebra and notions of minimality open.

The main record and lane were searched for digit transfer, congruence
compatibility, residue-class affine rules and feedback. The lane's
PREDICTIVE_REGISTER_AND_COMPOSITION.md, equations (4)–(6), feeds a
register into supplied probabilities. Here there is no probability
law. The preceding return cards supply context only. The order
calculation is derived from the displayed pair in §1.

For congruence compatibility see [Anashin, Theorem 2.1](https://arxiv.org/pdf/1112.5096#page=8).
For related residue-dependent affine dynamics see [A geometric
approach to divergent points of higher dimensional Collatz mappings,
§1](https://arxiv.org/pdf/1511.05893#page=2). That paper uses scalar
multipliers in its definition. The present branches are matrices.
The proof above imports no divergence or classification result
from either work. No priority claim.

The seal a958ce650 fixed check.py, its intervention and EXPECTATIONS.md.
The exact producer run is in producer.txt. It includes all 97655
nonempty branch products through length seven, direct matrix transport,
signed inverse checks and finite depth checks. These are corroboration.
The all-length conclusion rests on §3. The test with --cut-feedback
fails at the predicted delayed effect. Independent review remains open.
