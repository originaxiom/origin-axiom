# One closed dynamical test · 2026-12-16 · before execution

Use only two integer coordinates (x,D) with D=5k+d, 0≤d<5. They
represent the ordered pair M(x),M(x+D) with M(z)=L R^(5z).
The relational order digit is d. Apply the same rule at every step

    (x,D) ↦ (k, 5(x+d k)+d+k).

Predict a bijection of the signed integer plane with a forward
invariant growing region x≥1,D≥5. Predict a non-eventually-periodic
sequence of selected shear counts d for every seed in that region.
The construction and the one-digit precision cost are the single
claim. No infinite word, fixed receiver, probability or target.
The universal statements require the proof. The checks corroborate it.

* From (1,6), compare the actual transition with removing d k from
  the first update only. Next digits both 2, then 4 versus 3.
  Varying x alone to 2 should give 2 then 0.
* Check both inverses on the 151 by 151 signed box, both matrix
  outputs in four simultaneous frames for 625 seeds, including
  order digit, strict growth and invariant inequalities.
* Differences of 5^r in D should first change the move at step r
  counting from zero, for 1 through 32. Expect 78125 seven-step
  inverse round trips.
* For every nonempty branch sequence through length seven (97655
  in all), expect the product of the cleared matrices to have trace
  1 modulo five, the stated signed determinant and positive nonsquare
  discriminant. Check the one-step weighted norm bound.

Run python3 relays/claims/physical_closed_order/check.py. Expect
four decisive lines and exit zero. With --cut-feedback disable the
live shear in the intervention test. Expect exit one, no traceback,
"order has no delayed effect". Preserve discrepancies. 0 of 19.
