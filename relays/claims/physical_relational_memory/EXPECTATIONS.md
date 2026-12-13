# Reversible storage on five labels, 2026-12-13

P-887 steps 3 and 6, mathematical control only. Producer expectations
before execution. Use five letters, all 120 orderings and all even
permutations, independently of any pending geometric or transport card.
An ordered frame is its first label and an ordering of the four others.
A common target action permutes labels. A source basis change permutes
the last four slots. Mark neither a special source label nor an axis.

Classify deterministic reversible, source-preserving responses to one
source label, covariant for common even relabeling and commuting with
receiver slot changes. Exhaust the centralizers including the case of
an unframed receiver. Expect one bare response, three framed responses
(identity and a mutually inverse order-three pair), one framed response
if all permutations of the five labels are required. For a fixed source,
each active law should have 24 fixed frames and 32 cycles of length
three, with permutation eigenvalue multiplicities 56,32,32.

For both active choices try every aligned frame, every five-cycle used
on the first frame and every one of its five powers. Keep the second
frame fixed until the response. Undo the source motion. Expect all five
inputs distinct per known initial frame, two final classes under common
relabeling and slot changes, a common quaternion comparison with output
+2 for no departure or -2 for any departure, and exact return after two
left shears of the product pair only for no departure. Require both
choices to agree on this bit. Check that the active choices undo each
other, and that three equal interactions at fixed source erase the mark.
The --move-both control should preserve alignment and fail with exit 1
without traceback at the claimed departure contrast. Keep any first
failure. No measured target, preferred clock or physical unit.
