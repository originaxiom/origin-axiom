# How much of the whole does one class retain?

Physical seat · time to think, M74 · own derivation and finite checks · no card or physical credit

**Question.** A history meets every other history under the positive crossing law. How much can actually be deduced from those scalar effects? This is a question about information already in the table. No meeting is changed. No charge transfer, preparation, physical detector or new dynamics is assumed.

**Answer proposed here.** Any finite set of scalar probes misses some distinctions exactly. Yet the complete labelled scalar profile on primitive probes from even one of the six classes in [SIX](SIX.md) determines every traversal total up to reversal. At a positive rest with either standard counting law, even the exact relative abundances of those probes determine the entire population, which of the two laws was used and the interaction strength in this normalization. The proof requires arbitrarily long probes and arbitrarily precise access. Recoverability given observations does not derive a parameter.

## 1. A small distinction

Use exactly [REGISTER §1](../claims/physical_registration/REGISTER.md). Histories are cyclic lists of positive run lengths, with powers retained. Both opponent readings and both lift phases enter I. Keep a distinction between a labelled list and its effect. By [OPPOSITE §1](../claims/physical_full_probe/OPPOSITE.md), reversal leaves the entire scalar profile unchanged. Traversing a list j times multiplies every entry by j.

Consider A = (1,1,1,2,2,2) and B = (1,1,2,1,2,2). Against the singleton (a) the two return the same 8 at a=1, 14 at a=2 and 18 thereafter. For a=1 or 2 the strict marks of [LOCAL](LOCAL.md) have two odd gaps in each list. At larger a all marks agree. But A contains two occurrences of 11 and B only one. The four rows (4,i,1,1,j,5) see this.

| input | i,j = 1,1 | 1,3 | 3,1 | 3,3 | diagonal sum less the other two |
|---|---:|---:|---:|---:|---:|
| A | 64 | 72 | 72 | 84 | 4 |
| B | 62 | 72 | 72 | 84 | 2 |

More generally, for any **finite** collection of probe words d, all singleton sources (n) beyond their largest digit have exactly the same readings. All comparisons are strict and of one sign, so I((n),d) = 2 sum of the digits of d. This blindness concerns arbitrary inputs to the crossing map. It does not exhibit two self-consistent equilibria indistinguishable by a given finite set.

## 2. Four readings recover a block

For a nonempty ordered block u of length l, let N_c(u) count starts in one traversal of c spelling u, allowing arbitrary wraps. Write Ru for its reversal. For H>1 and any fixed padding v form the cyclic probes

    P(i,j) = (v, H+1, i, u, j, H+2)      i,j in {1,H}.

Denote the diagonal sum less the off-diagonal sum by D, applied to a function of i,j. If all digits of c are strictly below H, then

    (−1)^l D I(c,P) = N_c(u) + N_c(Ru).                      (1)

**Why the two endpoints can compare an entire block.** The immediate and constant-middle counts give 2 sum min(c_r,P_s) − m(c)m(P). D kills them by additivity in probe positions.

For the mixed middles, first read P forward. On each orbit of pairs of run positions under simultaneous advance, mark a strict comparison by the sign of source digit minus probe digit. An edge to the next mark at distance h scores

    (1 − (−1)^h sign_left sign_right)/2.

An empty orbit of marks scores zero. This is the run argument in LOCAL with two varying words. A strict comparison gives the unique common initial run matching a complete shorter run to the suffix of a longer one. Subsequent equal runs continue the match until the next strict comparison. The required order change occurs for equal signs at odd distance or unequal signs at even distance. A full wrap keeps its actual parity even for an odd lift. Each positional pair of runs has weight one half per reading, since exactly two of four choices of symbols match, each of weight one quarter. On odd lifts the two occurrences realize the same two choices. Read P also backwards with symbols exchanged. This gives the same construction with reversed digits, again with factor one half.

In the forward orbit the two outer guards have strict negative sign. Thus each traversal of the probe cuts off a separate interval. No term outside the guards can involve either variable. If an interior position of u is strict, it separates the endpoints and D kills the sum. When the interior matches in full, the only joint term is the edge across it. The effective sign at either endpoint is negative for H and positive for 1. In the latter case equality to 1 would erase the mark, but moving one step out to the guard of sign minus flips the parity, exactly equivalent to effective sign plus. Any remaining edges depend on at most one endpoint.

The joint edge thus has h = l+1 with those effective signs. Its D is 2(−1)^l. Each source start occurs once in this accounting for the forward probe, with weight one half. The other reading tests Ru with the endpoints exchanged. This proves (1), including the factor of two for palindromes.

## 3. Why one fixed class suffices

Fix any modulus n≥2 and a nonempty conjugacy-invariant target set of determinant −1 matrices modulo n. Take H = 1 modulo n and larger than n and every digit of u. The four return matrices are identical modulo n. Use four prefix digits and, if needed, one more fixed digit after them so m(P) is odd. The prefix can put their common product at any prescribed target T. Indeed, if U is the remaining product, T times the inverse of U has determinant one, so use the four-shear factorization of [FINITE §1](FINITE.md), with residues represented by 1 through n. This uses only that elementary factorization, not the share estimates or existence of a minimum. The digit H+2 occurs just once, hence every probe is primitive. The padding is outside the guards. This applies separately to every one of the six classes at n=6.

## 4. The infinite population and the exact ambiguity

Let y_c be arbitrary signed weights with sum m(c)|y_c| finite. For S(P)=sum_c y_c I(c,P) all entries exist by the fixed-row bound. For fixed u send H to infinity along the stated progression. The minimum terms disappear in D even when the guards fail. Each mixed reading after lift weights and summing both directions lies between zero and m(P)m(c). Thus the error in replacing (−1)^l D S by the weighted block count in (1) is bounded by

    (2m(P)+2) sum_{max(c)≥H} m(c)|y_c|.

This tends to zero. The probe run count is fixed for this limit. No finite mean digit length, strong tail estimate or exchange of simultaneous limits is required.

For any primitive cycle q, take u to be r repeats of a chosen rotation of q. Let r grow **after** the guard limit. A fixed source start survives exactly if its infinite sequence is that repeated rotation. Two periodic sequences agreeing forever have the same primitive period and word there. In q traversed j times precisely j starts qualify. Dominated convergence uses the bound 2m(c) again. The recovered quantity is therefore

    Y_[q] = sum_{p in [q]} sum_{j≥1} j y_(p^j),

where [q] consists of distinct cyclic classes q and Rq. Divide the block limit by two if q is cyclically equivalent to Rq. These totals also suffice for every S(d), by reversal and traversal linearity. Consequently they describe exactly what the scalar crossing profile retains. For a single history of unit weight the primitive shape and repetition count are recovered up to rotation and reversal. For arbitrary mixtures the allocation within each total is genuinely lost.

## 5. What changes at a rest?

Assume a positive rest of finite run mass as in SIX. Put y=kx, so S=s. On every primitive probe z=1 and x=exp(−s). Thus even a common unknown normalization of the measured probe populations cancels in

    D s = log( x_1H x_H1 / (x_11 x_HH) ).

These are exact labelled population ratios per cyclic type, not observations of a finite sample or totals pooled across a class. Sections 3–4 return every Y and hence every s. For singleton roots q=(a), let r_a=exp(−s_q). The full sum of singleton populations is finite, so r_a tends to zero. The two candidate activities give exactly

    Y_[(a)] = k r_a / (1−r_a)^2    for unit activity,
    Y_[(a)] = k r_a / (1−r_a)      for reciprocal repetition.

Both give k = lim Y_[(a)]/r_a. With that k their values differ at every 0<r_a<1. Hence at most one convention fits, and x_c=z_c exp(−s_c) recovers the rest. This is injectivity of a readout on the stated family, irrespective of whether the equilibrium is unique. Free activities, unseen labels, unknown conventions beyond these two, noisy ratios and a differently normalized crossing law have no such conclusion here.

**Interpretation.** Universal contact, collective distinguishability, actual internal reading and causal use are separate questions. This result concerns the second. One class can encode the others collectively even though any fixed finite panel of crossing rows is blind to some individual histories. The reconstruction uses an externally described family of comparisons. No observer selecting it, physical transmission of a field, or measurement to infinite precision has been derived.

**Checks.** [Expectations](READ_EXPECT.md) and [source](read_blocks.py) at 709a0f1c0. [First output](READ_FIRST.txt) at 4bdb722cd. The existing letter comparison in check.py agreed on 1,496 basic quartets and 90 more across the six classes. Three deliberate faults failed. The earlier 101 and 102 examples also agreed. The computational checks are finite producer controls. They do not verify either infinite limit or the inference of k. No novelty or banking claim.
