# Does registration have to be distributed?

Read with REGISTER.md. Use “registration” operationally. A change is registered in a set of records if, with the specified background law held fixed, those records cannot all stay unchanged. A stronger demand is that the change be separately recoverable. A third asks for a nonvanishing paid effect at a specified scale. None of these defines subjective experience.

## 1. Which implication is earned

The joint action of the two additions can retain and use order on two records. For example on \((u,v)\) the two orders LR and RL yield \((2u+v,u+v)\) and \((u+v,u+2v)\). Each new entry contributes to a subsequent addition. All finite words are possible on this same pair, with no population count involved. As a control allowing one autonomous branch, on positive unequal inputs do L if the first entry is smaller and R if the second is smaller. The smaller becomes the larger. On the image, which entry is larger tells which inverse to apply. For instance the two order outputs on (1,2) choose opposite subsequent moves. This is a reversible-on-image feedback example using a supplied comparison, with no claim that its alternating continuation realizes the whole ledger. The law of available words and the rule for choosing a future are different questions.

Genesis §1 does not postulate a population size, independent realizations, a metric on them or a price per observation. Extending the ledger by a local record or by multiple identical records can leave the ledger itself unchanged. B1988 asks which trace values are returned by every move under a specified feedback. It does not assign a contact to a second copy. There is no deduction here of the existence of the population from PF1 together with PF2. That is a missing interpretation, not a theorem that no extension can work.

Once the folded positive crossing cost is adopted, every mixed history contributes to every other size. More strongly, REGISTER §3 proves that the complementary population must carry arbitrarily many independent changes even after feedback. In a finite differentiable realization any factorization through r real state coordinates with differentiable output map needs \(r\ge N\) at the stated nonsingular equilibrium, by rank of the derivative. This conclusion concerns the state at a given return. Repeated measurements over time can exchange space for time. A sufficiently large nonlinear alphabet can store many discrete names. No universal hardware bound is implied.

## 2. The same return through one encounter per tick

Here is an exact counterexample to inferring simultaneous degree from the complete linear reading. For any finite integer contact matrix C of §2 of REGISTER, place a resident integer \(p_i\) and one travelling integer \(v_i\) bearing its home i at each of N sites. Permit *any* directed cycle through the sites. One rule at every tick:

1. At site i with packet \((j,v)\), when \(i=j\) replace v by \(v+p_i\).
2. Replace the resident by \(p_i+C_{ij}v\) using the current packet.
3. Route each packet to the next site.

Invert by undoing the route, the second shear and then the home shear. Every site has exactly one encounter per tick. No zero value, reset, external measurement, or scheduled change of law is required. All the packets start at home, with arbitrary values. After one circuit,
\[
 v'=v+p,\qquad p'=p+C v'.
\]
The packets are home again, so the next circuit uses the response. Every cycle order gives that same return, and the dense update written directly on the right gives identical observations at home. This uses the integer shear operations, with a supplied routing cycle, home labels, contact multiplicities and aligned initial locations. The update can be defined on the union of all cycles, equivariant under joint relabelling. It is a realization of the contact readout, not an implementation of the entropy equilibrium or a claim that the routing emerges from the grammar.

In the opposite direction, if information can cross at most d incoming records per tick including retention, a single scalar output after h ticks can depend on at most \(d^h\) initial scalars, by induction on the dependency graph. A row with N nonzero independent inputs forces \(d^h\ge N\). Thus a single-tick requirement forces a large fan-in. Paying only for simultaneous contacts would need that extra clock assumption.

## 3. What relabelling and consistency on restriction buy

Suppose J co-present copies and a tagged actor. Let D be its number of *distinct other copies reached*, without counting the actor. In this paragraph only, let J equal the number of copies. If the other copies have identical full context, and the chosen subset is deterministic and commutes with all their permutations, transitivity implies D is zero or J−1. With types, this applies separately to each orbit under the actor stabilizer. One can have D small by reaching only a small orbit. Also, if every internal state is copied identically, an equivariant evolution leaves the copies equal. Multiplicity alone cannot distinguish them.

Permutation invariance in distribution is weaker. Choose a uniformly random cycle and use its successor. Every tagged actor reaches exactly one other copy in one tick. Every pair has probability \(1/(J-1)\). This construction is invariant under relabelling but restriction to fewer actors does not reproduce their cycle law.

Now require the law of contacts among any retained copies to be the same as in a smaller population, *without reconnecting, reweighting or resampling* (projective consistency). Then the probability p of a particular directed edge is independent of J and \(\mathbb E D=p(J-1)\). There is a sharper statement requiring no independence. Let \(q_m\) be the probability of zero other contacts on m actors and suppose \(q_m\to0\). For J≥m, sample m−1 of the other actors without replacement. Conditional on \(D\le\delta(J-1)\) the chance that the sample meets a neighbor is at most \((m-1)\delta\) by the union bound. Therefore
\[
 \Pr(D\le\delta(J-1))\le q_m/[1-(m-1)\delta],\qquad (m-1)\delta<1.
\]
For arbitrarily high confidence the degree is bounded below by a positive fraction (chosen for that confidence) uniformly for large J. If zero contacts are forbidden already at m=2, then every pair is present almost surely. Requiring one in every *subpopulation* already answers the question by assumption.

The grammar's common action is not this deletion law. At a fixed list of occupations, the fact of a positive crossing persists under deletion. Its normalized price k/J changes with J, and the stationary occupations change when other types leave. Thus the unweighted contact relation has a property the physical response need not have.

## 4. Exact cost threshold. The length of the register matters as well as its population

Restore J to its role as population scale. For a tagged run of length n, let \(\mu_n(d)\) count available registrations on d in units of \(1/J\), weighted by any paid fraction. Allow any dependence on n, including a different J at each n. Suppose \(\sum_d \mu_n(d)m(d)\le C<\infty\) uniformly. Divide the total price paid by the tagged actor by k times its diagonal contact:
\[
 f_n=\frac{\sum_d\mu_n(d)I((n),d)}{2n-1},\qquad
 M_n=\sum_d\mu_n(d)\sum_{a\in d}\min(1,a/n).
\]
From the elementary run bounds in REGISTER §1,
\[
 (2n M_n-C)/(2n-1)\le f_n\le 2n M_n/(2n-1).
\]
Consequently the following are equivalent:

* \(\liminf f_n>0\).
* There exist fixed \(\delta,\eta>0\) such that for all sufficiently large n,
\[
 \sum_d\mu_n(d)\#\{a\in d:a\ge\delta n\}\ge\eta .
\]

Indeed the long digits contribute at least \(\min(1,\delta)\eta\). Conversely the smaller digits contribute at most \(C\delta\). For bounded run count per witness and bounded weight per individual in units \(1/J\), a number proportional to J of long witnesses is necessary. Without those qualifications this is only a demand on total weighted run incidence. One large record carrying many long runs can count many times.

This answers the pricing question in the proposal more precisely. For r identical copies at strength k/J the **tagged marginal** contact coefficient is \(k(r-1)/J\). Sharing the unordered pair energy equally gives **half** this per copy. When the witnesses differ, having r proportional to J is insufficient. For \(\mu_n\) dominated by one fixed finite-run-mass population x, the mass in the displayed long tail tends to zero. This includes the entire bath \(\mu_n=x\) and every choice of subsets from it. It also covers a sequence of finite baths uniformly tight in run mass. In particular \(n_d=\lfloor Jx_d\rfloor\) from any such x eventually includes every fixed type, with \(\sum n_d/J\to\sum x_d\) by domination. Even *all* of these copies in contact cannot supply a permanent fraction of self contact in the large-n limit.

For example, at fixed k the scale of the return of a population with \(b_h=\sum_d x_d R_h(d)\sim1/(kh)\) would be \(2k\sum_{h\le n} b_h+O(1)\sim2\log n\), while \(I((n),(n))=2n-1\). This example is conditional and unnecessary to the threshold. The vanishing fraction does not mean a vanishing response. It excludes only the proposed fixed linear self price via this route. It does not rule out weaker costs, a different normalization, correlations changing how many encounters are paid, or another kind of dynamics.

## 5. Decision for the next question

The crossing measurements already have unbounded independent content. One must distinguish this from the number of paid encounters available to one tagged run within a physical time. Simply demanding all-to-all contact again cannot repair the price in a fixed bath. The remaining possibilities include making the contact depend on the participant's history, stretching the duration of registration, or letting a registering record change its own complexity. All three require a reason. An internal test would have to derive the updates, the clock, the cost of access and the resolved signal together, including the response of the register. Neither an observer nor experience has been obtained.
