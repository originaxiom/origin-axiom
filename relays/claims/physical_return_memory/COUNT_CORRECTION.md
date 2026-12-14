# Count correction and secondary producer check · 2026-12-14

Item 1 of EXPECTATIONS.md failed as written at 125. The recorded
15625 counts only the matrices reducing to I, one fifth of the upper
preimage. The script used (m/5)^2 m, the correct count, and found
78125. Thus its success code did not check the mistaken written
prediction. The original expectation, script and first output remain.

The check below is after that result and from the same producer.
Independently count completions of the first column at 25 and 125
by solving for the lower right entry. Expect five equal bins by the
top-right residue. For every resulting upper matrix recover the
required vertical middle and look for it in the generated vertical
set. Compute both prefix-state thresholds on the additive digit
plane by enumerating possible translation stabilizers: only the
zero subspace should keep every independence row constant on cosets.
