# The largest law preserving recovery differs from the ancestry law

Continuation of COMPOSITION.md, live relation only. One-step recovery
means the unordered output pair determines the entire unordered input
pair with no side memory. This is left invertibility of a relation,
not a requirement that each input have only one successor. The proof
below takes the two-record interface as given. No prediction of a
physical growth rate is intended.

## A sharp exception

Inputs are distinct equal-positive-height records x,y. Output two
distinct records from the union of O(x,y) and O(y,x), with no extra
parameter or retained state. Require a nonempty family at every
input, covariance under all R symmetries, and one-step recovery.

Let M(v)=v △ {e}. This partner is intrinsic, since e is singled out
by its unit response count and M(v) is the unique output in O(v,e).
At heights at least two, partners have the same height and ancestry.
Indeed each has a nonempty member already carrying e below it.
There is only one record of height one, so inputs have height at
least two.

**The largest such law under inclusion is unique.**

- For nonpartners it permits exactly the full reciprocal family, one
  output from each menu.
- For partners it permits **every** two-element subset of the union
  of the menus, including two from the same menu.

**Necessity.** Consider two outputs with highest direct member y, so
both came from O(x,y). Suppose x is not the partner of y. Swap the
records x and M(x), fix the other records through that height and
propagate by mapping contents memberwise at greater heights.
This is an involution preserving heights. It preserves R as follows.
Its transported row at any v is the image of the members, additionally
toggled at e precisely for v equal to x or M(x). It preserves ancestry
by induction, since the two exceptional rows already have e below a
nonempty member. In a legal triple the extra e toggle on the outer
difference can occur only when just one endpoint is in the exceptional
pair. In that case the actor cannot be e, since toggling e would take
the endpoint to its partner. Every nonempty actor has e in its strict
past. The extra difference is therefore legal, and the involution
gives the converse.

This symmetry fixes y. It fixes each of the two outputs, since their
only member at the input height is y. It changes the input pair.
Covariance would make those same outputs legal for a second input,
violating recovery. Exchanging roles covers the other side. The proof
requires the law to operate on the full domain without an external
mark or input-dependent auxiliary state.

**Sufficiency.** Each output has a unique highest member, recoverable
also as the unique highest element of its strict past. If the two
names differ, they give the input pair. If equal, say y, the input
must be {y,M(y)} under the displayed law. This decoder works
simultaneously for every included transition, so the whole family
is compatible. The upper bound is attained and respects transport.
For nonpartners transitivity from COMPOSITION.md forces all reciprocal
outputs even before maximality. For partners maximality is an extra
instruction to retain all mutually compatible options. It is not
entailed by losslessness.

## A fork with two different continuations

From p={u}, q={u,e} with u={e}, the two inputs are partners. In the
reciprocal law every next pair has distinct highest members and is
therefore a nonpartner pair. No later reciprocal step can restore
partnership. PAIR.md gives the per-record counts 4,8,32,128,...

An equally recoverable sublaw permits, for partner inputs, only
partner output pairs from a single menu, admitting both sides and
all such pairs. For other inputs keep the reciprocal law. Every
nonempty actor's menu is closed under toggling e. There is no
preferred side or endpoint. Partners have the same past. Whichever
side is used, the new partner pair's common past is the old one
plus that side's actor. Thus its per-record counts are 4,8,16,32,...
The omitted old name remains recoverable at each step, though it
is not in that combined past. Repeated decoding recovers the
unordered sequence. The decoder uses the law's restriction to partner
inputs for such outputs. It does not imply direct causal participation
of every old name.

Within the largest law both evolutions occur. Indeed a history can
stay in the partner class for any finite number of steps before
taking a reciprocal step, or stay forever. Any exit, including by
a same-side nonpartner output, is permanent. From the first
nonpartner pair onward only reciprocal steps are allowed. After one
such step the two records have one private ancestor apiece, so
subsequent steps multiply the response count by four. There is no
derived distribution or choice of exit time.

This isolates the question of registration. Ancestral presence and
the possibility of reconstruction agree on what is required away
from partners in this class, and diverge already at its first
canonical fork. Even whole-history uniqueness conditional on the
reciprocal rule does not select that rule.

## Checks and limits

Expectations sealed with recovery.py at 2c1501668. The script tests
14164 recoveries over 67 inputs for the two sublaws, the 120 ordered
nonpartner swaps including transport on all 256 sampled source pairs,
and both counts through the second update. The planted equivalence
fails. See recovery_producer.txt. The largest law and infinite
continuation statements are analytical consequences, not additional
enumeration results. No independent review claimed.

Reopen if the allowable interface marks a record, provides a third
register, limits the inputs, or uses an inverse that reads the whole
history. Those variants change the proof. The next empirical burden
is not a fit to either growth rate. It is to establish which properties
a proposed registering mechanism actually transports and why.
