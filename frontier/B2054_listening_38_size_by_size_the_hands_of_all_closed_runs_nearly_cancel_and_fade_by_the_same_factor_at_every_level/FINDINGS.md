# B2054 — Listening 38: size by size, the hands of all closed runs nearly cancel, and they fade by the same factor at every level

**Verdict: PROVED** (three theorems and their checks; data-free). Main, 2026-12-24. A weave result: every closed run, none chosen. Section 3 attacked and
confirmed by agy-002 (M115, harvest row 2157: 25 orbits of its own, no exception possible). It says what the runs of one size do together. **With each run weighed by its own length the hands do not cancel: B2055.** **0 of 19.**

## What is put in

The moves L, R and the swap P on two records, and nothing else. A closed run is counted once, or by the number of readings it leaves in place, which the
moves give themselves. One premise is assumed; the next paragraph says which *[2026-12-24, Review 99]*. Two signs are free and touch no comparison: one for P,
one for L and R together.

**The premise, put right 2026-12-24 (S308a).** No bare swap is used: in every run each swap follows an add, so the runs are words in L and the tick F = L P, add then exchange. That the tick is an act is carried in GENESIS since v1.65 (the author's word of 2026-11-11, P-771), and that an act may be undone is adopted there (GM5b, v1.48); together they give the swap itself, P = L^-1 F. So what is assumed is the tick as an act, which is the principle's own rule a -> ab, b -> a. *[Corrected the same day, agy-002's M117, harvest row 2161: this does not close GM5c. Its status there is OPEN and both branches are carried; this line stands on the branch in which the tick is an act. The seat also shows that every run of the family is, up to exchanging L with R, a positive word in L and F with an odd number of F.]*

## Seen first

- **Swept:** `VERDICT topic-sweep /common point.{0,120}(wave|zero mode|hand|spin|doublet|dirac)|(sum|all).{0,30}(closed runs|hands)|sqrt\(?3\)?/2.{0,60}per move/: 2 of 1793 arcs on main match (PROVED 2); 2 register rows match (DONE 1, QUEUED 1)`.
  No arc adds the hands of all runs.
- **What the listening line had heard:** the moves act on the common point as the cube's 24 rotations (B1687, B1984); the unfolding L + R keeps the constant and
  an alternation and lets the rest fade, at rates that depend on the level (B1986, B1987, B1996); the mirror locks the charged pair (B2008); "an
  orientation is the ingredient the whole does not supply" (B2014). All of that is on readings, where a full turn is nothing. This is the side where a
  full turn is -1.
- **Literature** (one web search, 2026-12-24; extracts only): sums of a finite representation over all words of a length are the standard tool for how
  walks spread over a finite group (for example arXiv:math/0703532). Nothing was found on the signs of the traces. No claim of novelty is made.

## The setting

By B2053 a closed run with an odd number of swaps carries at the common point a wave of one hand, or none. Written with its starting point it is w P, w
a word of n letters L, R, since P L = R P. The moves lift to the binary octahedral group, u_L, u_R = u_P u_L u_P^-1 and u_P, so the sign of
tr(u_w u_P) compares the hands of any two runs of one size.

## 1. Each run counted once

Let N(n) be right minus left over all 2^n runs of size n. Then

  **N(n) = -[ (5 + 3 sqrt2)/6 Im (sqrt2 + i)^n + (5 - 3 sqrt2)/6 Im (-sqrt2 + i)^n + (1/3) Im i^n ].**

*Proof.* The sign of the trace is a class function on the binary octahedral group, odd under -1, so it is a sum of the three spin characters, of dimensions 2, 2,
4, with the coefficients (5 + 3 sqrt2)/12, (5 - 3 sqrt2)/12, -1/6. The sum over all words is the trace of (L + R)^n times P in each. L + R has the
eigenvalues sqrt2 +- i, -sqrt2 +- i, and +-i twice; P commutes with it and is +-i. QED

So N(n)/2^n shrinks by **sqrt3/2 with every move** and swings by **arctan(1/sqrt2) = 35.264 degrees**, a full swing in 10.2 moves. The first
values are 2, 4, 8, 8, 2 to one side, then 20, 72, 112, 158, 44 to the other, then 328, 920, 2082, 2236, 1208 back again.

## 2. Each run counted by what it leaves in place

A reading is a triple (x, y, z) modulo N on a leaf. L, R and P permute the readings. Let W = L + R act on readings times the doublet. Then the sum over
all runs w P of size n of (the readings w P fixes) times tr(u_w u_P) is the trace of W^n times P: no weight is put in.

**At a fixed size, neither hand can lead for good.** On this side P P = -1, so the space splits into two parts, P = i and P = -i, which W keeps. The doublet has an
antilinear symmetry J that commutes with u_L, u_R, u_P. J carries P = i to P = -i and W to itself, so **the two parts have complex conjugate
spectra**, and the sum over the runs of size n is -2 times the imaginary part of one part's trace. A rate that is real cancels out of it; one that is not
real swings. QED

## 3. The slowest rate is the same at every level

**On every orbit of readings, on every leaf, modulo every N, W* W has only the eigenvalues 0 and 3** (on a reading that L^-1 R fixes, only 3: M115)**.** So W is sqrt3 times a partial isometry, its slowest
rate per move is exactly sqrt3/2, and the reading that is constant on the orbit, which every orbit has, carries it, with the turn of section 1.

*Proof.* W* W = 2 + K + K*, with K the action of L^-1 R. As a matrix L^-1 R has cube -1: on readings that is nothing, and on the doublet it is -1. So
K K K = -1, the eigenvalues of K are -1 and e(+-1/6), and K + K* is -2 or 1. The constant reading times the doublet has the eigenvalues sqrt2 +- i, of
modulus sqrt3. QED

Without the doublet the same steps give K K K = 1 and W* W in {1, 4}: there the constant is not damped at all, and the rates below it move with the level (B1996). The
hand fades by the same factor everywhere. On the tower of 3 the alternation of B1987 times the doublet gives -(sqrt2 +- i), just as slow.

## Checked

| check | result |
|---|---|
| section 1's formula against an exact count of all runs (`verification/sum_of_hands.py`) | sizes 1 to 30, to rounding |
| section 2 (`verification/spin_unfolding.py`) | 14 levels: 3, 9, 27, 81, 243, 5, 25, 7, 49, 11, 13, 17, 19, 23; the two parts conjugate; the slowest rate sqrt3/2 on all |
| section 3 (`verification/stretch.py`) | ten orbits on several leaves: eigenvalues 0 and 3 to 1e-14 |

## What it means

Each closed run with an odd number of swaps can have a hand. Taken size by size, each run counted once or by what it leaves in place, they nearly cancel: the
balance swings from one side to the other, a little less at every move, at a rate and a rhythm that no level changes. This is a statement about that way
of counting. A first draft said that the whole settles on neither hand; that is too strong, and B2055 shows it: weighed by its own length, each run
counts less the longer it is, and what is left has a definite size.

## Not claimed

That the readings are states of anything, or that a move is a step of time. Nothing about sizes, particles or numbers of nature. That counting runs by
size is the natural count: B2055 counts by length, which the runs also carry themselves, and finds a hand.

## What it leaves

What stands on this side besides the constant.
