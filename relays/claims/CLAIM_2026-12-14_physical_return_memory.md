# CLAIM CARD — Equal totals and return times can hide generation, with exact memory costs for reading the two returns

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, 583234f4bef905795a937985e0dd578d3f2b2711
- kind: theorem
- touches: none
- effect: none
- scope: frame: common two-record coordinates with a marked horizontal vector up to sign modulo five; object: sequential positive first returns modulo m=5^n, n at least two; reach: class; hypotheses: recognition across phases, positive returns fixing the vector, exact deterministic answer with no side channel and a separately available second input
- identifications: Time order of letters in code is chronological. A return is first at the horizontal mark. We count states between the two input blocks. No physical receiver assigned.
- definitions: U is the upper unitriangular preimage and q(g)=(g12 mod 5,g21/5 mod 5). Every U element is one first return. At each m two primitive histories have equal totals, letter counts and cut times but different independence of q on their two blocks. Seven first records are necessary and sufficient for independence, 25 for determinant or for a group-action first record answering independence. No final product-only action suffices. Proof in relays/claims/physical_return_memory/REPORT.md.
- imports: Elementary matrix operations, finite group actions and the distinguishable suffix argument.
- premises on main: GENESIS sections 2 and 3 for letters and primitive state conventions. No unverified card used.
- decisive script: relays/claims/physical_return_memory/check.py, SHA-256 999dc9ceab44b79b, depends on the standard library, run as python3 relays/claims/physical_return_memory/check.py, output SHA-256 2ab1b84f5a6b177b
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 2ab1b84f5a6b177b
- failing control: python3 relays/claims/physical_return_memory/check.py --total-only
- second computation: Producer only. Original prose expectation at 125 failed. The script used the correct formula. Count correction and secondary count_check.py at f476d8fc5 recover 78125 in five bins of 15625. Both original evidence and disclosure retained.
- already on main?: Searched accc41a68 and lane records for finite memory, return words, order and word area. Earlier cyclic lifts and additive registers do not decide the matched-total streaming task.
- what would make it fail: An unreachable group element, a premature cut, unequal totals or durations, coincident cyclic states, equal ranks in the matched construction or a smaller exact first record in the stated class.
