# B2062 — The hand at every finite state (the builder's): a state is silent exactly when a line through it is flipped by every turning run; in two dimensions the whole list; and of 847 orbits only the common point stands alone with room for a wave

**Verdict: PROVED** (two theorems, and a list computed to order 96; data-free). The builder's, 2026-12-24, from its own proposal; the proofs read by main step by step, the theorem on two dimensions checked by main's own code another way, and four orders of the list made again. A weave result: no run is picked. **0 of 19.**

## The question

B2053 answers for the common point, the one state every move keeps. The moves permute the other states with a finite image in finite orbits. **For each of them: which closed runs that bring the state back, with an odd number of swaps, carry a one-handed wave? And does anything in the list single the common point out?**

## What is put in

- What B2053 puts in: the tick as an act, a wave with spin, and the premises for reading a hand as the hand of matter, which this page does not use.
- One order to go through the states in: by the order of the group their image makes, all groups of each order, up to 96. No orbit is left out and none is picked.

## Seen first

- **Swept:** `VERDICT topic-sweep /finite (orbit|image|state).{0,80}(wave|hand|zero mode)|every finite state/: 0 of 1802 arcs on main match (none); 1 register rows match (QUEUED 1)`.
- **What it stands on:** the index of the mirror for every closed run (T-MIRRORS-INDEX-EVERY-RUN, B2053): with W the part of the state on which the loop round the puncture is -1, and X the lift of a turning run on W, the net hand is -S/2, S the sum of the signs of the imaginary parts of X's eigenvalues, turned by the free phase. If W is 0 there is no wave.
- **Literature** (one web search, 2026-12-24; extracts only): a representation of a free group with a finite orbit under its automorphisms has a finite image (Biswas, Koberda, Mj and Santharoubane, arXiv:1702.03622), so the states this page lists are all the states with a finite orbit under the moves and the conjugations by the group itself; and in SL(2, C) the finite orbits of the mapping class group are classified, with
  genus one apart (Biswas, Gupta, Mj and Whang, arXiv:1707.00071). Nothing was found on waves over such states.

## 1. When a state is silent

**No turning run carries a net wave at any phase, if and only if W has an operator J with J J = 1 that commutes with the lifts of all even runs and anticommutes with those of all turning ones. It is enough that tr X = 0 on W for every turning X.**

*Proof (the builder's).* The mean of S S over the phase is (8/pi^2) times the sum over odd m of |tr X^m|^2 / m^2. So silence of all turning runs gives tr X = 0 for each. Let H be the group of the lifts of the even runs, g one turning lift, and W the sum of V_i x C^(m_i) under H. g permutes the i, in pairs or fixing them, since g g is in H. On a fixed i it acts as g_i x c_i,
with c_i c_i a number. By the independence of the matrix entries of different V_i, tr(g h) = 0 for all h asks tr c_i = 0 on each fixed i: c_i has two opposite eigenvalues equally often, and J exchanges their eigenspaces. On a pair that is exchanged J is 1 on one and -1 on the other. Conversely, with J every odd power of X is minus its own conjugate, so its trace is 0, and S, which only jumps,
is 0 wherever it is read. QED

So a silent state is one with a line drawn through it that every turning run flips. The mean of |tr X|^2 over the turning lifts is a whole number; in the list it is 0 for the silent orbits and 1 or 2 for the rest.

## 2. Two dimensions, every order

In two dimensions there is room for a wave only if the loop is -1, and then the state is the common point times a character of the counts; signs of the character do not matter. So there is one orbit for each n, the points of exact order n on a torus.

| n | states | which turning runs that come back carry a wave |
|---|---|---|
| **1, the common point** | **1** | B2053's table: on all, half, a third or none of the circle; 5/18 in the mean |
| odd | 8, 24, 48, 72, ... | the same table |
| 2, 6, 10, ... | 3, 24, 72, ... | **none: silent, all of them** |
| 4, 8, 12, ... | 12, 48, 96, ... | half or all of the circle on 3 of 8, none on the rest; 1/4 in the mean |

The proof is the builder's (its page, theorem 2). *Checked by main another way* (`verification/dimension_two.py`): no list of groups, every matrix modulo 4n made from the moves, the lift of each from its class modulo 4 and the parity it owes; for n = 1 to 10 and 12 the sizes and the shares are the table's.

## 3. The list

847 orbits with an image of order up to 96; 63 have room for a wave; on 60 of them a turning run comes back; **24 carry waves and 36 are silent.** The rule of section 1 agrees with the computed hands on 60 of 60. Shares beyond B2053's occur (2/3, first in three dimensions), and once a net hand of size 2 (in seven, order 56). **The common point is the only orbit of one state with room for a wave**;
in two dimensions that is proved for every order.

*Made again by main:* the builder's reading of its list gives its page's numbers here; and the list itself, for the orders 8, 24, 36 and 56, made again with the group program on this machine, gives the same orbits and the same hands *(that run had not been kept; run once more for Review 100, `verification/four_orders_again/`, orbit for orbit the builder's)*.

## What the builder expected, and what came

Written before any code (`verification/the_builders/EXPECTATIONS.md`). That four in five of the orbits with room would have waves: **wrong**, 24 of 60. That some orbits are silent: right, but they are the majority. That the common point is the only orbit of one state with room, to order 96, given seven in ten: right. That new shares and larger hands occur: right. By the marks it had set, the list says
something: the common point is singled out, and the silent orbits are told by a rule that needs no list.

## What it means

The common point is singled out by standing still, and not by having a wave: the orbits of odd order have the same table. And a wave is not what one gets for free. Where there is room, more states are silent than not, and what silences them is a line through the state that every turning run flips.

## Not claimed

- Anything on orders above 96 outside two dimensions, or that the order of the list means anything.
- That these hands are the hand of matter (B2053's premises), or any number of nature.

## Singled out a second time (the builder's, added 2026-12-24, harvest row 2186)

Let the states of an orbit carry the moves exactly, as in B2063. What is then left of the phase is a character of the group of runs that bring a state back; for the orbit of order n in two dimensions that is the group of matrices that keep a vector of order n. Its first homology has no free part for n = 1 to 8 and 10, one free circle for n = 9 and 11, two for 12 and 13, and it does not stop. So at the common
point the quarter is not a choice, and from order nine on (ten apart) it is one among a circle of them. The common point stands still, and it leaves nothing continuous to choose; that second mark it shares with eight other orbits. *(Finite choices, signs and roots of unity, are not counted here; and "it does not stop" is seen to order 13. Review 100.)* *Checked by main:* the free ranks for n = 1 to 13, by another road (`verification/free_circles.py`), the same.

## What it leaves

Whether the common point is the only state alone with room for a wave at every order. What the line of section 1 is on the older roads' states.
