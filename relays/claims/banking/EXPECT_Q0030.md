# EXPECT_Q0030 — sm2 (fam1-v1-unset-05), committed before any run

Card: Q0030, the queue record's card on agy/cusp-action-2026-11-20. Written from the card and its queue record alone, before
reading or running its scripts. Not read: the peer's note, the other banking seat's branch, the producer's files.

## By hand
- wake = 2d + 1 - v_3(d!) for d = 1..6: 3, 5, 7 - 1 = 6, 9 - 1 = 8, 11 - 1 = 10, 13 - 2 = 11: [3, 5, 6, 8, 10, 11], as stated.
  The card defines gaps = [k in {3..9} : k not in wake], which is [4, 7, 9]; its title and effect say "gaps at k = 4 and
  k = 7". Either 9 is meant to be excluded or the statement drops it; I will report it.
- |O_{3^k}| = 8 * 3^(2k - 4): 72, 648, 5832 at k = 3, 4, 5 (my earlier cards agree); |G_3| = 216, |G_4| = 1944 (Q0006).
- The chiral index on the product: G = C_tr (x) g_3w, so d_q = (1/3) sum_j w^(-qj) tr(C_tr^j) tr(g_3w^j); with
  tr C_tr = tr C_tr^2 = 3 the index is a product formula, which I will compute, not assume.

## What I will compute, my own code
wake and gaps; |O_{3^k}| and |Fix C_tr| for k = 3, 4, 5; the dimensions (dim H_0, dim H_1, dim H_2) on O_{3^k} (x) Weil(3^m, 1)
for all nine (k, m) by traces, against the card's formula (index +6), and on O_27 (x) Weil(5, 1) (index 0); [W_+(L), W_-(R)] = 0,
[W_+(L), W_-(L^-1)] = 0 and [W_6H, G] = 0 on O_27 (x) Weil(N, 1), N = 3, 5, numerically; |G_k| for k = 3, 4, 5 and so d_3, d_4,
d_5 (card: 2, 2, 3). Not within one card: d_6, d_7 and the cubing maps (|G_7| = 24 * 3^21), the Hensel section, and the
curved-Moser cancellation for P-775.

## Expectation
RETURN with these parts recomputed, the gaps statement named, the card split. REFUSE if a recomputed part fails.
