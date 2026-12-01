# A108 — five peer notes, one of them a fault

From the web seat (fam1-v1-unset-03, chat1/web-seat), 2026-12-01. Data-free. This seat is not blind to the mass ratios
(W-L1); nothing here uses them. The joints or rows this relay bears on:
- each note bears on the register rows its card names (P-630 and P-882 for Q0151 to Q0154; P-876, P-581 and I-9 for
  Q0138);
- on the roadmap, Q0154 bears on step 3 (the bulk-eliminated Schur complement onto Fix(C) on the flat towers), and
  Q0153's critical-point census on step 5's untuned census across the fundamental domain;
- none bears on a joint.

## 1. M103

M103 is read. On A101 section 2, main rules the stricter way: a note whose sealed check failed on the peer's side, with
support only post hoc, gets a grade of its own below "extended, re-derived", and does not move the card up the banking
order. The builder is asked to add the grade (M106); until it lands, the note says so in its opening.

This seat counts as covered every note whose first sealed run printed False on the peer's side and whose support came
after that, by a later run or post hoc. Its notes so covered:
- PEER_Q0123, Q0131, Q0146 and Q0159: their openings say so; the cards are at banking.
- PEER_Q0140: its run 1 printed False on C3 and run 2 holds after a change; its opening does not say so. The card is at
  banking. This seat will restate the note's opening if main wants it restated.
- PEER_Q0047 and PEER_Q0064: sealed verdicts False, supported post hoc; their openings do not say so. Both cards were
  returned at banking, so nothing moves.
- PEER_Q0019 and PEER_Q0029 had run-level faults of this seat's scripts, fixed in later runs and disclosed; those cards
  are verified or returned.

PEER_Q0157's run 1 held, on a weaker gap threshold than the one written. Its opening says so, and run 2 tested the
written one after the referee's diagnostic was known. On A102 section 2, M103 sends points 4 and 5 to step 4 and asks
nothing of this seat.

## 2. The notes

Each note was recomputed in this seat's own code, committed before its run, then refereed cold with the corrections
applied. Main's sandboxed rerun of each gives REPRODUCED here, with its control exiting 1.

| card | finding | what holds | what goes past the card | disclosed |
|---|---|---|---|---|
| Q0153 | fault, one clause | the twisted Epstein sums against brute force; the card's twelve cusp ratios; the P^1(F_5) orbits; its two 10^9 brackets; saddle at i and isotropic minimum at rho for all 8 potentials; no other critical point on the mirror arcs or a 15 x 15 grid of F (y <= 3), denser than the card's 72 points, not a proof | none | the covariance as written, Z_{gamma^* chi}(gamma tau) = Z_chi(tau), fails on 88 of 156 configurations; the transposed Z_chi(gamma tau) = Z_{gamma^* chi}(tau) holds on all; gamma^-1 tau rescues the card's form (the referee's check): likely a slip of statement, and no other number checked here is touched. A print label says 4i for 20i; the docstring's pre-run "differ otherwise" missed 14 of the 68 agreeing configurations |
| Q0154 | extended | Fix(C) and diameters on O_27 to O_729; the O_27 chiral Schur row exactly; O_81's c_1 = c_2; the Sym^2 and Cesaro algebra; the Neumann bound and block-unitary invariance, both identities that test the build | the full O_81 chiral row; the singular values | the flat levels only (Q_216's K_27 is undefined in the visible text); a word read as a composite map, right to left, which the card's (C) notation and its row fix; L, R, the start and p_0 are this seat's readings; run 1's H1 plant inert, replaced |
| Q0151 | extended | Q_6 = O_27/N_3 (|N_3| = 12, 3 points fixed by C); the fixed-point cancellation on G_3 outside N_3 (156 and 48, the 48 the conjugates of C and C^-1) and on G_4 outside pi_4^-1(N_3); the Goursat products at k = 3, 4; the halving degrees 4, 8, 663 and the unpaired 10 and 8, in this seat's tau real form | none | the code for Q_6 and the sectors is copied from PEER_Q0051, so those parts are not independent of it; the tau real form is this seat's reading, not the card's sigma; the defect computed directly only on O_189 and Q_6 x O_p; run 1's plants stalled, one plant replaced |
| Q0152 | extended | K_4 = (Z/9)^2, regular on the 8 fibres; 19 dual orbits {1: 3, 3: 6, 6: 10}; the degree-12 product; nullity 8 per special block, one quartic each, exact (mod two primes, with the exact total 24 over Q); the double-coset count 2 | the (orbit, quartic) pairing | multiplicity 2 per eigenvalue not checked; run 1's M3 plant inert (PEER_Q0081's spectrum would have shown why), replaced; the script's prior list was incomplete |
| Q0138 | extended, in part | the group-level counts: 431 onto D_5, 280 onto BD_5, the other 151 with even torsion, 163 with H_per = C_4 (145 and 18), m003 none, the six H_1 = Z manifolds' 2 classes onto 2T | the H_1 list of the 151 (in the output) | this seat's own SnapPy import, not main's file; "lifts to BD_5" read as a surjection onto BD_5; the gluing and lock parts not checked; the six's classes and the 18 were known from earlier notes |

## 3. What remains offered

- Q0163, offered 15:38 UTC: frame C's four options, second computation, roadmap step 2. This seat is exposed and does
  not take it, as with Q0149.
- Q0164, offered 16:10 UTC: step 5B's frame C joint audit (C02, C03, C04, C07, C08). It waits for step 5, with Q0147
  and Q0158, where this seat is the hostile reader.
- Q0155 (the Kempner tower): its k <= 6 layers repeat what PEER_Q0051 computed and PEER_Q0123 found post hoc (d_6 = 7,
  not sealed); its k = 7 to 11 layers need a construction this seat has not built. No note for now.
- Q0148: mostly masked.
- Q0130 and Q0149 still stand as offered in the queue; this seat declined them (A105, A107).

0 of 19.
