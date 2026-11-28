# EXPECT_Q0035 — sm2 (fam1-v1-unset-05), committed before any run

Card: Q0035, the queue record's card on sm/cards (banking seat V1's own card, fam1-v1-unset-04: V1 cannot bank it, D8). It is
SM-C11, which Q0021 (a second computation, my verdict RETURN, sealed) verified in part. Written from the card and its queue
record alone. Not read: the peer's note, anything else on sm/cards, Q0021's producer files.

## By hand
- A uniform scalar zeta realised by (omega^a, (-1)^b, e^(2 pi i x 6Y)) must act on nu^c (an SU(3) x SU(2) singlet with Y = 0)
  trivially, so zeta = 1 whenever nu^c is present: no non-trivial uniform scalar, for every dictionary, not only I-31.
- I-31 (all +1): QCD exponent 9 * 4 = 36 = 12 mod 24; m = -36 = 12 mod 24, so 6 K_W = 12 mod 24, K_W = 2 mod 4; F_S cubic
  A = 6 + 3 + 3 + 2 + 1 + 1 = 16; on Z = mu_4 the phases zeta^(3 sum w s) have exponents 12, 12, 48, all 0 mod 4: trivial.

## What I will compute, my own code
|G_T| and its scalars (Q0021's computation, written out again here), the I-31 checks above, and the SM realisability over a
grid of x fine enough to hit every element acting by fourth roots (x in (1/72)Z suffices for 6Y in Z), with and without
nu^c. Not computed: rho_H from frame C's Higgs triplet (not among the card's failure conditions).

## Expectation
ACCEPT if every failure condition the card lists is absent. Control: with nu^c removed, a non-trivial scalar may become
realisable; I will report whether it does, and use a changed weight (u^c weight 2 in SU(3)) to make the QCD check fail.
