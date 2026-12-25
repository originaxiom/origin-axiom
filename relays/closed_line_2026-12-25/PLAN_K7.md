# K7, added after the first delivery: the three parities on a closed space where nothing is free

*The session of the branch `cld/intelligent-fermat-4en5k8`, 2026-12-25. An addition to `PLAN.md`, which is left as it was
committed. This page is committed before the package's runs. It follows the question that `THOUGHT.md` (section 2) left
open. Data-free: nothing is compared with a measured value. 0 of 19.*

## The question

On a run that leaves the cube unturned, closed with no axis, the two-sided closed space N has first homology with two
even cyclic factors (K2's table), so its homology modulo 2 has three classes besides zero. They are the three parities
of the two records: the classes of a, of b and of a b. Where N is hyperbolic nothing in it is free (K2), so each class
has a shortest closed geodesic of a definite length. **What are the three lengths, run by run, and when are they
equal?**

Why it is asked: P-904 leaves two roads to a three, and the second is matter that carries a direction, "fields on the
three parities count 3 on an unturned run". On three ticks the three directions come with three lengths that are free
(K2, K3). On the hyperbolic closings they cannot be free. This asks what they are there.

## Explored before this page (unsealed; it shaped the expectations)

- The unturned runs of up to twelve adds: 13 classes (3, 7, 9, 9, 9, 9 and seven of 11 adds). Two of the 13 are
  neither their own reverse nor a power: F F F L F L L L F L L and F F F L L F L L L F L, each the other's reverse.
- SnapPy's length spectrum, on the two closings where its Dirichlet domain could be built: (L L F) three times gives
  0.533736 three times; L F F L F F F F F gives 0.550048, 0.550048, 1.386878.
- A second route, words of up to ten letters in the holonomy matrices, gives the same two triples and, on the others,
  upper bounds: F F L F L F F L L 0.264114, 0.621884, 0.621884; nine ticks 1.0969 three times (to four places);
  F F F L F L L L F L L 0.344619, 0.503094, 1.400180, and its reverse the same to three places; F F F F L L L F L L L
  0.259123, 0.259123, 0.748978; F F L L F L F L F L L 0.383811, 0.383811, 1.620543; F F F F L F L F L F L 0.7313,
  0.7313, 0.948819. Several of these were found at the longest words tried, so they may come down.
- Two further closings of 11 adds are not hyperbolic by SnapPy's volume: F F F L L L L L L L L and F F L L L L F L L L L.

## Expected

1. On every hyperbolic closing of an unturned run of up to eleven adds the three lengths are well defined, and the two
   routes agree to 1e-5 once the second is made complete.
2. They are all equal where the run is the third power of a run that turns the cube by a third (that run is then a
   symmetry of the space which turns the three classes in a ring): (L L F) three times, nine ticks.
3. Two are equal and one differs where the run is its own reverse and not such a power.
4. All three differ on the two runs that are neither, and those two share one triple.
5. Which class is the odd one on a reversible run is not expected to follow a rule that can be said in advance. It is
   recorded: the class of a, of b, or of a b.

## Fails if

- two lengths agree to 1e-6 on a run that is neither its own reverse nor a power; or
- all three differ on a run that is its own reverse; or
- the two routes differ by more than 1e-5 on a length after both are complete.

## What is not claimed, whatever comes out

That matter carries a direction, that these lengths are sizes of anything, or that a ratio of them means something.
They are lengths of closed curves on spaces the record's own road builds, in units of the curvature. No number here
is laid beside a measured one.
