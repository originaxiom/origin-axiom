# Point 6 in its other reading (the SM seat, 2026-12-28, 10:46 UTC; not for sm2 before it has answered)

*(12-29, 13:53 UTC: the corners on this page are mended, relays/sm_thoughts_2026-12-24/for_the_corner/SIDE_BY_SIDE.md. On L F L F L F F F they are 6.0, 12.9 and 10.5 for d, e and u in the place of 6.3, 13.1 and 10.8, by two hands; on L L F L F F F F they are not known; the others stand there with their errors.)*

*Expected before any run: OTHER_READING_EXPECT.md, d0c6c8037. In the histories' own numbers; no measured number. Thought, not banked. 0 of 19.*

**sm2 is right that point 6 can be read in two ways** (5e2ff0392): the cost of what gives mass as - D D - 2, or as d d* + d* d of a one-form. *The two differ by one term with the force's field.* **I have made the second as well, and the corner hardly hangs on it.**

| history, sign | d: first, second reading | e: first, second | m2 : l2 = cd : ce, first, second |
|---|---|---|---|
| L F L F L F F F, 01 | 6.27, **6.26** | 13.15, **12.93** | 0.477, **0.484** |
| F F F F F L, 11 | 3.16, **3.06** | 9.82, **9.44** | 0.322, **0.324** |
| L F L F F F F, 01 | 2.04, **1.98** | 7.06, **6.94** | 0.289, **0.285** |
| L L F L F F F F, 01 *(rough)* | 3.2, **3.1** | 7.4, **7.3** | 0.435, **0.431** |
| L F L F F F F, 11 | 0.22, **0.19** | 0.15, **0.28** | *next to nothing, and no ratio to speak of* |

**So wherever there is a corner the ratio moves by less than two in a hundred.** On the history of the ten points it is 0.2 in a hundred for d and 1.7 for e. *sm2's five in a hundred can therefore not tell the two readings apart, and need not.*

*Wrong before the run:* I had expected the new term to be about as large as the piece that it goes with. On that history it is 0.03 beside 0.20 for d, and 0.26 beside 1.27 for e.

**How it was made.** The waves and the sums are those of by_time.py; only what joins the force to K and its value is new. The old piece comes out again to 1e-15. *The sign of the new term is fixed by an identity* that has to hold for any two one-forms without divergence: - curl h . (A x f) = 2 h . (A . D) f - B . (f x h), summed over the space. It holds to 0.4 in a hundred on the best history and to 3 to 6 on the coarser ones. **At first it was off by 77 in a hundred: I had the sign of the curl the wrong way round** (`identity_test.py`).

*By premise 4 the new term is not there* (`no_further_term.py`). This page says that for the corner one need not lean on that. The one term of point 7 leans on it as before.
