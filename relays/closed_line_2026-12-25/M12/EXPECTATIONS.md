# M12, blind: which of the counts need a space? What I expect, before any machine is asked

*cld-fermat, 2026-12-26, on main at `fac13b2a`. Read for it: the card, P-932's row, B2064, B2071, B2076, B2082 to B2088. Not opened: `docs/THE_ARGUMENT.md`, P-931, P-933, and whatever is newer on the seats' branches, since an answer may stand there. Data-free. 0 of 19.*

## By hand, already

Take the words alone: records a and b, the run psi, T with T a T^-1 = psi(a), T b T^-1 = psi(b), T T = 1, l = a b a^-1 b^-1. A swap takes l to l^-1 letter by letter, an L leaves it; so an odd run has psi(l) = l^-1, exactly, in the free words.

**The ladder.** One start; two steps a, b; two rules psi psi(a) = a and psi psi(b) = b; and one relation between the rules, because psi psi(l) = l is there already in the free words. So 1, 2, 2, 1. Let the words act on V. T acts on every rung: on the start by V(T); on the steps by the matrix of psi's word differences; **on the rules by the same matrix,** since T takes the rule for x
to the rule for psi(x); on the last by -V(l^-1 T), since psi(l) = l^-1. Count the rungs with signs, and take what T leaves alone:

> net(V) = ( tr V(T) + tr V(T l) ) / 2 for an odd run, and 0 for an even one.

The steps and the rules cancel, whatever the run is.

## What I expect

1. **One generation of one hand:** there for the words alone. V = 1 gives one. The hand is the parity of the rung.
2. **A sign (or a phase) on the records changes nothing:** there. l is a commutator, so V(T l) = V(T).
3. **Three with a direction:** on a run that leaves the three signs of two records alone it is those three signs, with T as -1: net -3. On others a direction is no sign; it is there as soon as the words have the one representation in four numbers whose T is 1, -1, -1, -1: four less one, -2 and -1.
4. **Two bendings:** net two, by the same formula with those four numbers. *Just* two needs a computation.
5. **Where an anomaly is asked:** the words have no places, and what stands in their stead are the elements that undo themselves, T and T l, up to renaming. The answer does not need them: a field that commutes leaves the whole torus, and an anomaly is seen on the torus.
6. **What cannot be said:** a length, a size, a heavy wave, *here* and *there*. And *which* representation is the direction.
7. **The ceiling:** no better without places. *At a place* is a restriction on terms. Without it a term may hear a loop round the history, and even the one relation of B2087 is lost.
8. **The board:** that a closed history is a space can go, and that the hand is the parity of the rung comes back (it was E05), since what made it follow (B2083) was a spin in the space's directions. One for one.

**To be asked of a machine:** the ladder and the formula on many runs and many V, with the cohomology in full and not only its net; the tick, where the two-sided space is a sphere and its words are nothing.

**Fails if** the formula is off on one run, or a count is found that needs the space.
