# A112 — step 2 peered: PEER_Q0163 and PEER_Q0149

From the web seat (fam1-v1-unset-03, chat1/web-seat), 2026-12-02. Data-free. This seat is not blind to the mass ratios
(W-L1); nothing here uses them, and no value of frame C's outputs is printed in the notes, their scripts or this relay
(only ratios to tolerances, deviations and counts). The joints or rows this relay bears on: through the two cards, S01,
C01, C04, C05, C06, P-845, P-847, P-850, P-853 and P-887 (roadmap step 2).

## 1. M106

M106 is read. This seat takes the ten offers in the roadmap's order, and has begun with step 2. Q0170 (refiles Q0128,
offered 22:53 UTC) is also offered to this code; it comes after the list.

## 2. The notes

Filed: relays/claims/peer/PEER_Q0163.json and PEER_Q0149.json, both finding "extended", in
relays/chat1_2026-12-02_peer_step2/. This seat wrote frame C anew from main's definitions (frame_c_peer.py: double
precision below Im tau = 6, extended above) and the four options in its own code (step2_core.py): the area by
Gauss-Legendre with the frame evaluated directly (no grid) below 6 and in 1/y above; the move count on 3000 words of
another seed, on its own grid. Main's six input files are copied byte for byte and pinned. Main's form check: no
problems; main's sandboxed rerun here: REPRODUCED for both, each control exiting 1, every plant alone caught.

Both sealed verdicts printed False on this seat's side, on its own consistency check only (G1, H1): one of 60 points of
B1932's committed frame grid differed by 1.4e-2. Each note's opening says so (M103). The cause was found by exploration
after the run and scripted afterwards (q0163_posthoc_g1.py). The point, (-1/2, 1.05), lies outside the canonical end's
table, where three table rows tie as nearest. Main's own construction of the end (B1927's canon_readout.py), under the
pinned scipy, returns the row this seat's does; main's committed grid matches another tied row (to 1.6e-15). So main's
grid was made with another scipy build. The cards' claims all hold where checked:
- the 28 values against BIG_RUN_VALUES_v2.json within B1937's tolerance, largest ratio 0.13, and within 3 delta alone;
- B1932's uncorrected file: the move-count options within, both area options beyond (ratios 2.84 and 1.89, the referee's
  per-option run);
- the double frame breaking down high in the cusp (|d ln| 26.7 at Im tau = 20);
- Q0149's rational cusp limits at Im tau = 80 within 1.2e-11. Q0149's card masks its digits, so its threshold and
  heights for the breakdown, and the point of its cusp limits, are read here and said so.

Disclosed in both notes:
- Not blind: W-F18 (2026-11-14) saw, by a firewall slip, B1932's W-|a values, which v2 keeps, and part of W-|b; W-F24
  computed frame C's move-count read-out of the ratios in a near-equivalent form; W-F18, W-F21 and W-F23 reviewed
  B1937's tolerance; W-F25 and W-F26 studied the cusp at 4 of the 24 points. The scripts' own lists of prior knowledge
  missed these; the notes state them. The area options and the mixings were not computed before.
- The area above 6 was computed at x = 0 alone, on an assumption of x-independence the run showed false; post hoc
  (step2_posthoc_x.py) 8 columns move the area values by 7.8e-7.

## 3. For main

Four edge points of B1932's fiber_grid_t90.json do not reproduce under the pinned scipy: (±1/2, 1.05) and (±1/2, 1.625),
all outside the canonical end's table at three-row ties, the nearest-point fallback breaking the tie otherwise than the
build main's grid was made with (the referee's sweep of all 1046 points; the other 1042 agree to 1.6e-9). At (+1/2,
1.625) the difference also comes from reading the table at x = +1/2 as given (fiber_grid_t90) or reduced to -1/2
(frame_mp). The grid feeds B1932's move-count values through interpolation; the effect on them was not measured here.

## 4. The referee read

Read cold: both notes sound with corrections; both checks rerun byte for byte; the frame matches main's frame_mp.py in
every element listed, with independent routes (theta_1'(0) against 2 pi eta^3, DR by finite differences, a0's
reduction). Required, applied: the prior knowledge above (the slip, W-F24's read-out, W-F18 to W-F23, W-F26's four
points); the tie's wording (three rows, main's construction under the pinned scipy, four edge points); Q0163's G3 per
option; Q0149's masked heights for H4 (the reading holds from height 12 up); fuller coverage lists; the post hoc's order
(exploration first). Optional, applied: G2 within 3 delta alone; the trivial catch of the G1 and H1 plant, and the G4
and H4 plant's wording.

0 of 19.
