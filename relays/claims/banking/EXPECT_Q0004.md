# EXPECT_Q0004 — sm2 (fam1-v1-unset-05), committed before any run

Card: Q0004, `relays/claims/CLAIM_2026-11-27_B2014_main_trial.md` on main at 0fd0a70f43722056a17992667016a31b34cfb1d3.
Written from the card and its queue record alone, before reading or running its script and before running any code for this
card. Not read: the peer's note, the other banking seat's branch, B2014's files.

## By hand
The transpose of a push-forward of g is the push-forward of g^-1, so W- = W+^T, and [W+, W-] = 0 says W+ is normal. The set
{L, X, R^-1} is closed under conjugation by C only if C L C^-1, C X C^-1, C R^-1 C^-1 permute it; I will check C W+ C^-1 = W+.

## What I will compute, my own code (python-flint, numpy)
On the orbits of (3,3,3) mod 27, 81 and 243, every orbit of every leaf mod 7, and the orbits of the cusp's leaf mod 27: that
[W+, W-] = 0 and C W+ C^-1 = W+ exactly (as integer matrices). The cusp's leaf mod 27: its orbits and their sizes (card:
three of 72). The orbit of (3,3,15) mod 27: C's fixed points (card: none), and the paired degree against deg S (card:
nothing left out). Fixed points up the tower: for elements of my own choosing (every word in L, R of length up to 4, and some
longer), the number of fixed points on the orbit of (3,3,3) mod 3^k for k = 3..7, unchanged with k (card: through 6561 on the
elements it tried, which it does not list; my elements are my own, K7).
Not computable from the card: "the sector law", which the scope names and the definitions do not state.
Control: the same commutator with X replaced by X^-1 in W+ (W+ = L + X^-1 + R^-1) must be nonzero.

## Expectation
ACCEPT on the headline if all of it comes out, with the sector law named as not checked; REFUSE if a commutator is nonzero,
the sisters are not three of 72, (3,3,15) leaves roots unpaired, or a fixed-point count changes on an element of mine.
