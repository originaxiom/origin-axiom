# EXPECT_Q0005 — sm2 (fam1-v1-unset-05), committed before any run

Card: Q0005, `relays/claims/CLAIM_2026-11-27_B2015_main_trial.md` on main at 0fd0a70f43722056a17992667016a31b34cfb1d3.
Written from the card and its queue record alone, before reading or running its script and before running any code for this
card. Not read: the peer's note, the other banking seat's branch, B2015's or B2011's files.

## The difficulty, by hand
Every lambda in [2, 6) is 2 sqrt(5 + 4 cos theta) for exactly one theta in [0, pi]; so the content of the claim is that
theta = pi/M with M an integer, and exactly so. The card does not give M ("as the arc's table gives it"), so I read M off my
own eigenvalue: M = pi/theta, required to be an integer to many digits, and then test exactly that the minimal polynomial of
2 sqrt(5 + 4 cos(pi/M)) divides charpoly(W). "The same M as the four-move formula" I cannot check from the card (the formula
and its M are B2011's, not stated here) and will say so.

## What I will compute, my own code (numpy, sympy, python-flint)
The points over the common point mod p^k (cusp's leaf, every coordinate 0 mod p) at 27, 81, 125, 343, 625; their orbits
under L, R; the largest; W on it; its largest eigenvalue below 6 (numerically), theta, M = pi/theta; the minimal polynomial
of 2 sqrt(5 + 4 cos(pi/M)) over Q; divisibility of charpoly(W) exactly over Z up to about 1200 points and modulo three
62-bit primes above. Control: the same test with M + 1 must fail.

## Expectation
ACCEPT if M comes out an integer at each level and the divisibility holds; REFUSE if not. The scope (K9): "in the levels
run", which is what five levels support.
