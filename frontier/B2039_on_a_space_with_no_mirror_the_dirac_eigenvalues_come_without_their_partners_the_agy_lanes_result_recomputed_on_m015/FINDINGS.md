# B2039 — On a space with no mirror, Dirac eigenvalues come without their partners: the agy lane's result, recomputed on m015

**Verdict: PROVED for its checks** (numerical, separate code; four of the lane's printed eigenvalues tested, one space; data-free). Main, 2026-12-23. The result is the agy lane's (its G2-2 of 2026-12-22). **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /spectral asymmetry|one-sided|eta invariant|unpaired|chiral spectrum/: 10 of 1780 arcs on main match (NEGATIVE 1, PROVED 9); 6 register rows match (DONE 2, QUEUED 4)`.
- **What the record already holds:** B940 and P-540, the figure-eight's eigenvalues come in pairs of opposite sign, and its orientation-reversing symmetry is the reason; B1477, no spin structure of the minus words survives a mirror.
- **The literature:** an orientation-reversing isometry that keeps the spin structure makes the Dirac spectrum symmetric, and without one nothing does; standard. The numbers are the lane's.

## The result (`verification/one_sided.py`)

m015 is the complement of the knot 5_2, a cusped hyperbolic space with no orientation-reversing symmetry. Printed is the least singular value of the Dirac operator at the lane's eigenvalue and at its opposite, on both spin structures. A value near zero
means an eigenvalue is there.

| eigenvalue | there, on its own spin structure | at the opposite sign, same structure | at the opposite sign, the other structure |
|---|---|---|---|
| +1.56475 | 2e-7 | 0.79 | 0.68 |
| +3.05757 | 1e-6 | 0.55 | 0.14 |
| -3.67180 | 2e-6 | 0.44 | 0.11 |
| -3.21759 | 1e-6 | 0.15 | 0.25 |
| **control: the figure-eight, ±2.97455** | 2e-6 | **2e-6** | 0.41 |

So on m015 the two hands do not mirror each other, with no modulus and nothing chosen after the space. The control pairs, as its mirror requires.

## What it means

- The wall that every native structure is even under the mirror (THE_PATH, row 4) is a fact about the figure-eight, which has a mirror. A space without one is one-sided from the start.
- Choosing such a space is a choice, and it gives up what B2035 and B2036 find on the figure-eight.

## Not claimed

- The lane's other spaces (m003's exchange of its spin structures, s136), its non-flat operator (G2-3), its cone (G2-4) and its items G2-5 to G2-7: read, not recomputed.
- A scan of the axis: other eigenvalues were not looked for.
- A count of generations, or any coupling.

## What it leaves

The lane's s136, the one-sided cousin with the full E_8 lock (Q0210), on separate code.

## Dated note — 2026-12-23 (Review 98)

The row of -3.21759 had its last two cells swapped; `one_sided_run.txt` gives 0.15 at the opposite sign on the same structure and 0.25 on the other. Corrected in the table. Nothing else changes.
