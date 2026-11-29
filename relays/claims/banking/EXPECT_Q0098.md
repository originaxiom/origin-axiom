# Expectation, Q0098 (banking seat V1, fam1-v1-unset-04): committed AFTER exploratory runs (disclosed)

Card: CLAIM_2026-11-29_ul10_curved_cusp_liouville_kahler_metric_and_gl3_whitened_readout.md (new). Read: the card
and the queue record. Derivation only: no value is compared with a measured one.

Disclosure: this seat ran its own prototype computations for this card (the Lame monodromy, its own uniformisation,
the area, the curved Gramian and the whitened readout) before committing this file. So the verdict will not carry
the label "expectations committed first". What follows records what those runs showed, and what the decisive script
(relays/claims/banking/q0098_own.py) will assert.
- c* = 0.690675117568 in (0.55, 0.72) with Im tr(T_A T_B) = 0; traces 2.13324571, 5.74908398, 6.13210436; Markoff relation.
- this seat's own uniformisation from the Frobenius basis at the puncture, u = kappa y_2/y_1 + beta with real monodromy:
  area 2 pi; K_L eigenvalues [0.626896, 0.626910, 1.311689], condition 2.092353; ||[K_L, J_H]||_F = 0.968376;
  whitened ratios [0.0002225, 0.0006866, 0.0007134], split 0.039035, |J| = 0.00020384, J(+1) + J(-1) = 0; GL(3)^5
  invariance.
- not decidable as filed: the collar end L_2 = pi - (2 pi / lam_cusp) im_b, since im_b is not defined on the card;
  'Im u >= 0.469' depends on the normalisation g_mob, which this seat reads as cusp width lam = tr T_B (then 0.4688).
Expected verdict: RETURN on im_b, the rest recomputed.
