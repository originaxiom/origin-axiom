# Does changing the reference force a write?

Physical lane · 2026-12-14 · plan b90b278ea, stages 1–4.
Producer argument and finite checks only. No pending submission is a
premise. No empirical inputs. Zero of nineteen.

**Answer.** Consistent relabeling by itself still permits a passive
receiver. Identifying a specific four-letter act with the relabeling
on even the prepared coincidence pattern would force a write, but
that identification has physical content. Moreover, on general
noncommuting differences the proposed active law and the passive
change of reference need different frames.

There is a way to tell when this difference is largest. The grammar
contains a pair of elementary excursions that generates the full
relative group. Precisely the generating pairs have the longest
relative return after a three-cycle loop. A source and a blank alone
never reach them under the specified updates. This is a reason to
study the joining of histories, not evidence that such a join occurs.

## 1. Three points and two meanings of a cycle

Use a finite odd-order group U acting freely and transitively on a
set of positions. Write three positions as (x,u.x,v.x). A passive
cyclic relabeling (x,y,z) ↦ (y,z,x) gives the new differences

    D(u,v) = (v u^(-1), u^(-1)),       D³ = 1.

For comparison take the L and inverse R register gates in a frame
where common exterior motion is removed,

    A(u,v)=(vu,v),   B(u,v)=(u,u^(-1)v),   C=ABAB.

Read products rightmost first. These gates obey ABA=BAB by substitution.
They are a candidate action. When U is additive and abelian, D and C
both have rows (-1,1),(-1,0). In a general group, multiplication gives

    C(u,v)=(u^(-2) v u, u^(-1)) = Ad_(u^(-2)) D(u,v),
    C³(u,v) = Ad_c (u,v),             c=u^(-1)v^(-1)uv.

Ad acts on both entries. The three successive comparison factors
along the passive cycle multiply in order to
u^(-2) (v u^(-1))^(-2) v² = c, proving the second identity. Also
A and B preserve c exactly. The exterior matrix (LR^(-1))^6 is I.
The inner action in the last formula is the boundary twist already
discussed on main in B1634. Its dated correction matters: legal
inverses do not give arbitrary inner transformations as native moves.

**One change in a fixed relative frame.** C=D on a pair exactly
when u² commutes with v, equivalently u commutes with v since the
order of u is odd. After three changes the two answers coincide
exactly when c centralizes both u and v. These are different tests.

## 2. What identifying the presentations costs

Require an equivalence of ordered differences that is stable under
the passive change D and identifies C(t) with D(t) for every pair t.
The smallest such equivalence at (a,b) is

    {(h a h^(-1), h b h^(-1)) : h in H=<a,b>}.

Indeed D is onto. For (a,b)=D(t) the identification requires
simultaneous conjugation by b², hence by b after repetition since
b has odd order. Apply the same rule to D(a,b) whose second entry
is a^(-1), then return by D². This gives conjugation by a as well.
Repeated changes generate the entire displayed orbit: at a pair
already conjugated by h the available generators are conjugated
by h, giving products h a and h b. Conversely the orbit relation
suffices since D preserves H and commutes with simultaneous
conjugation. So do A and B. Its size is |H/Z(H)| by orbit-stabilizer.

This is an extra choice of what to forget. It is neither independent
conjugation of each entry nor necessarily the full ambient U orbit.
The familiar simultaneous conjugation of free-group representations
is discussed in [Goldman et al., §3.1](https://arxiv.org/pdf/1509.03790#page=22).
No trace or complex character-variety quotient is assumed here.

**A shared comparison.** Take another relative register w initially
equal to u. If the first pair alone undergoes C³, the comparison to
w changes exactly when c does not commute with u. If w travels by
the same Ad_c, equality is preserved. For a change moving only v
take w=v instead. A common transformation of the entire apparatus
does not change either test. The same distinction can be expressed
by comparing the inputs with the two paths C³ and D³ acting on them.

In particular, the isolated-pair equivalence above does not extend
to a rule that allows local changes on an overlapping pair while
keeping *all* equality comparisons with the rest fixed. At a named
overlap, the shared value must also be transformed, or it must lie
in the fixed set of the comparison. A relative intervention needs a
second occurrence or reproducible reference, a rule addressing one
side, and a later comparison. The conjugation itself is not a signal
to a receiver transported with it.

## 3. Can the joining condition decide activity?

Allow an unknown response instead. A control t acts by a permutation
a_t on the same set U with a_e=1 and a_(tw)=a_t a_w. Write

    A(u,v)=(a_v(u),v),    B(u,v)=(u,a_u^(-1)(v)),    ABA=BAB.

The identity response a_t=1 for all t respects these equations.
It also admits arbitrary passive changes of presentation with every
operator transported by conjugation: the transport of an identity
operator remains identity. Covariance alone has not required that
the word C actually implement D.

For a sharper test, demand that C(u,e) have equal output differences
for every u, as D(u,e) does. This one *directed* coincidence is
sufficient to recover the full active law. Put g(u)=a_u^(-1)(e).
The braid gives C=A²BA, so the condition says

    a_[g(u)]²(u) = g(u).

If g(u) is known, this equation recovers u uniquely by two inverse
permutations. Thus g is injective and hence onto. Every point is
in the orbit of e, and the action is free since U is finite and acts
on |U| points. Now J=ABA=BAB sends (u,e) to (a_[g(u)](u),g(u)).
This output is fixed by B since the initial A fixes (u,e) and
BAB=B(AB). Freeness makes the first output e. Hence C=A J gives
(a_[g(u)](e),g(u)). The directed coincidence and surjectivity force
a_t(e)=t for every t. Composition gives a_t(z)=a_t(a_z(e))=tz.

Conversely this active law gives the required coincidence, so the
requirement is equivalent to the active law within the stated class.
The weaker requirement that *some* two labels coincide need not
exclude passivity. Demanding literal C=D for every pair also forces
the active law but then requires U abelian by §1. On a nonabelian U
that stronger specification is inconsistent. Joining modulo §2 can
repair the mismatch only with its declared loss of information.

## 4. Which differences do the shears supply?

Use GENESIS §2's L=I+E12 and R=I+E21. Choose the direction fixed by
L modulo five. At depth n let U_n consist of determinant-one matrices
modulo 5^n reducing to upper unitriangular matrices at five. Thus
U_n fixes the chosen vector modulo five, not just its line. The least
positive power of R returning that line is R^5. The excursions L
and R^5 are available from the two letters. Their product LR^5 is a
primitive two-letter-type cyclic word (a single L), but preserving
the two factors and making them simultaneous controls is additional.

For clarity this U_n acts regularly on the support orbit used here.
If t²=-1 with t=2 modulo five (lift by the unit 2t), put i=diag(t,-t),
j=LR^(-1)L and k=ij. The orbit is that of {±I,±i,±j,±k} by conjugation
in SL(2,Z/5^n). Its stabilizer at five has size at most 24 by six
images of i and four diagonal centralizers. The element (I+i+j+k)/2
cycles the axes and has determinant one, giving at least 24 together
with the subgroup. Reduction on the stabilizer is injective since an
element reducing to I fixes each quaternion element by distinct
reduction and hence is scalar, so I. The ambient group has order
120·125^(n-1) and U_n has order 5·125^(n-1), by counting first
columns and completions at five and using the traceless kernel digit.
Reduction is onto by lifting a primitive column and using a unit
entry to complete the determinant. Coprimality with 24 gives freeness
and the sizes give transitivity. Nothing in this construction picks
the initial triple or obliges it to interact.

The generators L and R^5 and the two generator coordinates below are
the rank-one situation of [Cornut and Ray, Theorem 2.4.1 and the
Frattini quotient](https://webusers.imj-prg.fr/~christophe.cornut/papers/article_Iwahori_CR.pdf).
We give the finite argument. All upper shears and all lower shears
with lower entry divisible by five are available. For a=1+s with
5 dividing s,

    diag(a,1/a) = L R^s L^(-1/a) R^(-s a).

Exponents are integer representatives. A unit top-left entry permits
elimination with just these lower and upper shears and this diagonal.
Thus the two excursions generate U_n. For n≥2 write

    q(g) = (g12 mod 5, (g21/5) mod 5),
    δ(u,v) = det(q(u),q(v)) in F5.

The subscripts denote matrix entries. Multiplication adds the two
digits since both diagonal entries reduce to 1. The two generators
map to the standard basis. Independence is **equivalent** to generation:
a proper subgroup is contained in a maximal subgroup of this finite
five-group. Every such maximal subgroup is normal of index five.
Indeed the normalizer of a proper subgroup strictly contains it, by
letting the subgroup act on its left cosets and counting fixed cosets
modulo five. Maximality therefore gives normality and the simple
five-group quotient has order five. Every map to the additive F5
factors through q since its values on the two generators determine
it. Thus a proper subgroup cannot have full q-image.

Both A and B of §1, and also D, preserve δ because their two rows
on the additive digits have determinant one. Reversing the ordered
pair changes its sign. Working in another basis adapted to the same
line does not affect δ: conjugation by a matrix upper triangular
modulo five multiplies the two digits by the ratio of its diagonal
entries and the reciprocal respectively, by matrix multiplication.
With a different line one must carry the basis and pair together.

## 5. Maximum closed relative order, all depths

**For n≥2, the order of C³ on a pair is at most 5^(n-1), with
equality precisely when the pair generates U_n.** Here order means
the number of repeated loops until the ordered differences return
in the same frame. This is not a physical time.

Indeed c=(vu)^(-1)uv reduces to I. Write c=I+5T. Modulo five T is
upper triangular with diagonal (δ,-δ). To see this, subtract vu
from uv modulo 25: the lower entry vanishes, the diagonal is
(5δ,-5δ), and multiplication by (vu)^(-1) leaves this diagonal
unchanged modulo 25. Successive binomial expansions give

    c^(5^j) = I + 5^(j+1) T   modulo 5^(j+2).

In particular the next-to-last candidate power j=n-2 centralizes
both entries modulo 5^n exactly when T commutes with both reductions
at five. If δ=0 it does. Otherwise at least one reduction is a
nonidentity upper shear and its commutator with T has upper entry
equal up to sign to 2δ times that shear entry, nonzero. The next
power is identity. This proves the assertion including n=2.

The pair (L,R^5) attains the maximum and its first component moves
at each nonfinal power of the loop for n≥2 by the same calculation
on L. By contrast an initialized pair (u,e) generates a cyclic group.
Every sequence of the specified register gates and their inverses
preserves the generated subgroup, since it is invertible by word
operations. A common exterior motion only conjugates it. Thus no
such scheduling, however long, turns the single source and its
blank into a generating pair. This is a restriction on that model,
not on a system admitting additional independent inputs or joins.

## 6. Census and what the result changes

At 25 there are 625 elements and 390625 ordered pairs. Each q-value
has 25 lifts. The 24·20 ordered bases give 300000 generating pairs.
For commuting pairs count centralizers: the kernel to five has 125
elements and is abelian, of which five (the upper digit) are central
in U_2. Its other 120 elements have centralizer of size 125, since
a nonzero upper shear fixes only upper traceless digits. Each of
the remaining 500 elements has centralizer size 25: five fixed
digits times a full order-five image generated by its own reduction.
Thus 5·625+120·125+500·25=30625 pairs commute.

| Pairs at 25 | Number | One change C=D | Three changes C³=1 on pair |
|---|---:|---|---|
| Commuting | 30625 | yes | yes |
| Noncommuting, dependent digits | 60000 | no | yes |
| Independent digits | 300000 | no | no |

The first row gives singleton classes in §2. In the second row the
commutator is central of order five, so modulo its center the generated
group has order 25: the two fifth powers are central by commutator
multiplication, and a nonabelian group cannot have cyclic central
quotient. In the third row the center has order five, giving class
size 125. Therefore the last two rows each give 2400 classes. These
are counting statements, not probabilities or a chosen measure.

The sealed script constructs the least relation directly from C,D
by equivalence closure including both further D images. It counts
all pairs at 25 and iterates the witness at 5,25,125,625. The held
comparison changes and moving it with the pair loses the contrast as
required. See EXPECTATIONS.md and producer.txt. General depth and
the unknown-response argument are by proof. Scope search on main
accc41a68 and the physical records included B1634's correction, frame
equivalence, simultaneous conjugation and the earlier blank and
carried-direction controls. No priority claim.

**Next dependency.** Determine whether two independent differences
can be prepared by a decomposition of one allowed history in a way
independent of cut, labels and path changes with the comparison
transported. Merely picking L and R^5 and calling them simultaneous
would supply the very join in question. There is no selection of
matter, observer experience, clock, action or physical parameters here.
