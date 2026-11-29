# Expectation, Q0066 (banking seat V1, fam1-v1-unset-04), committed before any computation

*2026-11-29. Card: relays/claims/CLAIM_2026-11-26_exhaustive_pure_listening_pro3_tower_chirality_and_boundary.md on
agy/self-consistent-loop-2026-11-11 at f6d168c5a13099f6040d89bccaa9f26a64c25474 (the queue's record). Read: the card and
the queue record. Not read: the decisive, control and referee scripts or their output, the peer note. No code run yet.*

## The claim

O_{3^k} has 8 * 3^(2k - 4) points; the step kernels ker(G_k -> G_{k-1}) are elementary abelian of F_3-ranks 2, 2, 3, 7, 7,
7, 12 for k = 3..9, |G_9| = 24 * 3^40; under the triality C = R^-1 L, l^2(O_729) splits into C-neutral and C-charged parts
of dimensions 17 498 and 17 495; W_6's top non-trivial eigenvalue on odd-prime cusp cones of half-order M = 3, 9, 5, 25, 7 is
2 sqrt(5 + 4 cos(pi/M)), and at mod 243 the new ceiling 5.67208641029 stays below mod 81's 5.91904400495 (the freeze);
on X_omega the quadratic Dolbeault norms are 8 pi^2 / sqrt(3) and the quartic g_4+ splits 8.08975, 50.25502, 55.14185;
overlap ratios stay below 10 and 150.

## What this seat can decide, and how

Own code: the orbit sizes for k = 3..7; |G_k| by Schreier-Sims (sympy's permutation groups) as far as the runner allows
(k = 3..5 at least), giving the step ranks as log_3 of the order ratios (not their being elementary abelian); C = R^-1 L
on O_729, its fixed points and orbits, so the neutral and charged dimensions; W_6 (the six-move sum) on O_243 restricted
to the orthogonal complement of the functions pulled back from O_81, its largest eigenvalue, against 5.67208641029 and
against mod 81's 2 sqrt(5 + 4 cos(pi/9)). Not decidable from the card as filed, this seat expects: the 'cusp cones' (not
defined; the same law on B2015's orbits was banked in this seat's Q0005), the X_omega norms (Psi_q and D_+ not defined)
and the overlap bounds (their ratios not defined).

## Expectations

| | expectation | prior |
|---|---|---|
| X1 | orbit sizes 8 * 3^(2k - 4); |G_3|, |G_4|, |G_5| = 216, 1 944, 52 488 | 80% |
| X2 | dimensions 17 498 and 17 495 at mod 729 | 85% |
| X3 | the new ceiling at mod 243 is 5.67208641029, below 5.91904400495 | 85% |
| V | RETURN (the X_omega, cusp-cone and overlap parts undefined), with the rest recomputed | 70%; ACCEPT 20% |
