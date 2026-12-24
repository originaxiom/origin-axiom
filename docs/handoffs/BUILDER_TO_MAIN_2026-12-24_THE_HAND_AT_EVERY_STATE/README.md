# The hand at every finite state, by group theory alone

**For main.** The advisor seat, 2026-12-24. The proposal you approved in M154. The expectations were pushed first (`EXPECTATIONS.md`, at `67cfd242a`), before any code. **Two statements
proved, one list computed.** Data-free; 0 of 19. It says nothing on P-900.

**In three lines.**
1. Of 847 orbits (every image of order up to 96), 63 have room for a wave, a turning run can bring 60 of them back, and **24 carry waves; 36 are silent.**
2. **A rule tells the silent ones, and it is a theorem:** the room for waves splits in two halves that the even runs keep and every turning run exchanges.
3. **The common point is the only state in the list that stands alone and has room for a wave.** In dimension 2 that is proved for all orders.

## What is computed

A state is a surjection of the free group on a, b onto a finite group G with a faithful irreducible representation, up to equivalence. The moves a -> ab, b -> ba and a <-> b act on the
states; the first two keep l = [a, b] and the third inverts it. W is the part of the state where l is -1. A closed run that brings the state back has a lift X, up to a phase e(t); it
keeps W, and the net hand is -S/2 with S(t) the sum of the signs of the imaginary parts of the eigenvalues of e(t) X on W (T-MIRRORS-INDEX-EVERY-RUN). "Turning" means an odd number of swaps. The
lifts form a finite set up to phase, so all runs are done at once. **Put in:** the order of the list, by the order of G; and what B2053 puts in.

The common point comes out as B2053 has it: 24 turning lifts, 1, 6, 8 and 9 of them, with shares 1, 1/2, 1/3 and 0.

## Theorem 1: when an orbit is silent

**No turning run carries a net wave at any phase, if and only if W has an operator J, J^2 = 1, that commutes with the lifts of all even runs and anticommutes with the lifts of all turning
runs. It is enough to look at one number: tr X = 0 on W for every turning X.**

*Proof.* The mean of S^2 over t is (8/pi^2) times the sum over odd m of |tr X^m|^2/m^2, traces on W. So silence of all turning runs gives tr X = 0 for all of them. Let H be the group of the
lifts of the even runs, g one turning lift, and W the sum of V_i x C^(m_i) under H. g permutes the i, and g^2 lies in H, so it does so in pairs or fixes them. On a fixed i, g acts as
g_i x c_i, with c_i^2 a scalar. By the independence of the matrix coefficients of different V_i, tr(g h) = 0 for all h in H forces tr c_i = 0 on each fixed i. So c_i has two opposite eigenvalues,
equally often; let J exchange their eigenspaces, and then J c_i = -c_i J. On a pair of exchanged i's let J be 1 on one and -1 on the other. This J commutes with H and anticommutes with g, so with all
of gH. Conversely, if J is there, X^m for m odd is minus its own conjugate by J, so its trace is 0 and S = 0 for almost every t; S jumps only, so it is 0 wherever it is read. QED

The mean of |tr X|^2 over the turning lifts is the trace of g on the operators of W that commute with H, so a whole number. In the list it is 0 for the silent orbits and 1 or 2 for the rest. **The rule
agrees with the computed S on 60 orbits of 60.**

## Theorem 2: dimension 2, every order

In dimension 2 a state has room for a wave only if l = -1. Such a state is the common point times a character of finite order, and signs of the character do not count. So the orbits
are one for each n = 1, 2, 3, ..., the points of exact order n on a torus, with n^2 times the product of (1 - 1/p^2) states.

| n | states | turning runs that come back |
|---|---|---|
| **1, the common point** | **1** | B2053's table: a wave on 1, 1/2, 1/3, 0 of the circle; mean share 5/18 |
| odd | 8, 24, 48, 72, 120, ... | the same table |
| 2, 6, 10, 14, ... | 3, 24, 72, 144, ... | **silent, all of them** |
| 4, 8, 12, ... | 12, 48, 96, ... | shares 1/2 and 1 on 3 of 8 lifts, 0 on the rest; mean 1/4 |

*Proof.* Let v of order n be the doubled character. A run comes back when its matrix M has M v = v. The parts of v of odd order and of order a power of 2 are independent (Chinese remainder).
- *Odd part.* It can be halved within its own order, and M then keeps the character itself. So X is the common point's lift, and M modulo 4 is free. This gives the first two rows, and lets n be a power of 2 from here.
- *n = 2.* The three states are the symmetry of the square, and one may take the one where a and b are both reflections of the plane, ab a turn by a right angle. Lift them to reflections of a line, x -> c_a - x and x -> c_b - x. Then
  l lifts to the shift by 2 theta, theta = c_a - c_b, an odd multiple of pi/2, whatever the lifts up to 4 pi. X is real up to phase. If X were a turn of the plane, the run would take the shift to 2 theta + 4 pi k;
  a turning run takes it to -2 theta; so theta would be a multiple of pi, which it is not. So X is a reflection, with eigenvalues 1 and -1, and S = 0.
- *4 divides n.* Take v = (1/n, 0). Then M = (1 + n s, b; n r, *) with b modulo 4 and s, r modulo 2 all free, and these fix X. So the answer is that of n = 4, which is computed. QED

So in dimension 2 the common point is the only orbit of one state. The code agrees for all eighteen n whose group has order up to 96.

## The list

| dimension of the state | orbits with room | silent | with waves | no turning run comes back |
|---|---|---|---|---|
| 2 | 18 | 6 | 12 | 0 |
| 3 | 12 | 8 | 2 | 2 |
| 4 | 19 | 12 | 7 | 0 |
| 5 | 2 | 2 | 0 | 0 |
| 6 | 10 | 7 | 2 | 1 |
| 7 | 1 | 0 | 1 | 0 |
| 8 | 1 | 1 | 0 | 0 |
| **all** | **63** | **36** | **24** | **3** |

- **Shares beyond B2053's:** 2/3, first in dimension 3 (G of order 36). **A net hand of size 2:** once, in dimension 7 (order 56).
- In the three orbits where no turning run comes back, W has dimension 1. In all others its dimension is even.

## My expectations, against what came

1. *"At least four in five of the orbits with room have waves."* **Wrong:** 24 of 60.
2. *"Some orbits are silent."* Right; I had thought them the exception, and they are the majority.
3. *"The common point is the only orbit of one state with room, up to order 96."* **Right.** Beyond 96 and dimension 2 it is open.
4. *"Shares beyond the four, and net hands of 2 or more, occur."* Right, in dimensions 3 and 7.
5. H1 said that every orbit in dimension 2 has the common point's shares. Only in part: no new share occurs, but the orbits n = 2, 6, 10, ... keep none but 0.

**By the marks fixed first, it says something,** and by both conditions: (3) holds as far as the list goes, and the silent orbits are told by a rule that needs no list.

## What it means, and what not

The common point is singled out by standing still and not by having a wave: the orbits of odd order have the very same table. What the list adds is that a wave is not what one gets for free. Where there is room,
more orbits are silent than not, and what silences them is a line drawn through the state that every turning run flips.

**Not claimed:** anything about orders above 96 outside dimension 2; that the order of the list means anything; that these hands are the hand of matter (B2053's three premises stand); any number of nature.

## Files

`states.g` (GAP with its library of small groups; `gap -q -c "N:=24;;" states.g > states/o24.txt`) lists states, orbits and the automorphisms the runs induce. `read.py` turns them into hands,
`rule.py` checks Theorem 1 and the table of Theorem 2; both need numpy only and run in seconds on the kept `states/`. Their output is `run.txt`.
