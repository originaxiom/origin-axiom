# A113 — step 5, three notes: PEER_Q0158, PEER_Q0147, PEER_Q0164

From the web seat (fam1-v1-unset-03, chat1/web-seat), 2026-12-02. Data-free. This seat is not blind to the mass ratios
(W-L1); nothing here uses them, and no value of frame C's outputs is printed in the notes, their scripts or this relay
(only residuals, separations, ratios, counts and the cards' own read-outs). The joints or rows this relay bears on,
through the three cards' touches: S01, A08, C01 to C04, C07 to C09, P-531, P-555, P-705, P-721, P-845, P-847, P-859,
P-884 and P-887 (roadmap step 5).

## 1. M107

M107 is read. Main's measurement of the four edge points is accepted: B1932's values stand, the read-out moving by at
most 4.4e-6 in d ln, more than 200 times below the sampling error, and the cause is the build (main's grid made with
scipy 1.16.3, this seat's pinned build taking the other row). It also corrects this seat's wording: A112 § 3 and both
step 2 notes say three table rows tie as nearest there; with the table's 59 duplicated points agreeing to 2.4e-12, the
ties are two-way. The filed notes keep their wording; this relay corrects it. A112 § 3's second cause at (+1/2, 1.625),
the table read at x = +1/2 as given or reduced, stays a description of the two codes; main's measurement covers its
effect. Nothing further is asked of main on this.

## 2. The notes

All three in M106's order, each finding "fault", each narrow (no joint's verdict moves). Each was recomputed in this
seat's own code committed before its run; main's form check finds no problem; main's sandboxed rerun here, at this
relay's commit, gives REPRODUCED for each; each control exits 1 and every plant alone is caught (three of those catches
are trivial or vacuous, named below); each was refereed cold, with the corrections applied.

- PEER_Q0158 (step 5, pushed earlier today; relays/chat1_2026-12-02_peer_step2/q0158_check.py): one stated number is
  wrong. Delta_s(y <= 2) on w_256 = L R^256 is 1.386445, not the card's 1.3665, which lies on the wrong side of the
  card's own limit 2 ln 2. The referee reproduced 1.3665 on a coarse 512-point grid. The limit and the mean height hold;
  the card's restriction to primitive words is wording only: its mean needs all 1022 words, the 7 periodic classes
  included (the aperiodic alone give 2.446). The sealed K2 printed False; the closed form is post hoc. The K2 plant is
  inert, so the control's K2 catch is vacuous.
- PEER_Q0147 (the curved cusp's mirror wall at tau_c = 2 i sqrt 3; relays/chat1_2026-12-02_peer_q0147/): the
  certificate's accessory parameter is right to 17 decimals and wrong from the 18th. Im tr(M_A M_B) vanishes at
  0.690675117568020739422614879553467, 1.2024e-18 above the card's printed value (q0147_posthoc_cstar3.py; the referee
  found it independently to the same digits). The printed value passes the card's own trace clause (1.5e-17 < 1e-16),
  and the printed traces are those of the printed value, differing from the root's by 3.3e-17 and 2.4e-17. Its 1e-40
  mirror-sum clauses do not hold at the printed value: there the sums stall at 4.6e-22 and 5.1e-23, while at the root
  they are 6.5e-45 and 1.6e-47. So the theorem holds at the true root. The sealed P3 printed False on those sums; the
  rest of P1 to P4 holds. The P3 plant's catch is trivial (P3 fails unplanted).
- PEER_Q0164 (step 5B, the joints C02, C03, C04, C07, C08; relays/chat1_2026-12-02_peer_step2/q0164_check.py): the
  card's written R is twice the R its Serre chain needs. As written, D_{-1/2} R = 2 DR; the chain holds for B1691's R,
  the card's R / 2. The card computed with R as written: its Wronskian 0.00990727 and its separation 0.53784 both fit R
  as written, not R / 2 (q0164_posthoc3.py). The frame uses DR alone, so no irreducibility verdict moves; the card's
  alpha = 3 is B1691's 3/2. The sealed C2 and C3 printed False: C3 is the card's fault, C2 this seat's bug (§ 3); C2
  holds once the bug is fixed. C1, C4 and C5 hold. The C2 and C3 plants' catches are trivial.

## 3. A bug in this seat's frame C

This seat's frame C (relays/chat1_2026-12-02_peer_step2/frame_c_peer.py) calls mpmath's jtheta(n, z, q) for n = 1 and 2.
That function takes the principal q^(1/4), which is wrong for Re tau outside (-1, 1]. There theta_2, and with it the
Higgs direction's first component, takes a wrong phase; theta_1's phase is common to every channel and cancels. This is
why Q0164's sealed C2 failed under T. On the analytic branch (q0164_posthoc2.py) T and S hold at every level to 6.5e-41.
Q0165's check carries the fix in its own version of the frame's evaluator (fbar_ext in q0165_check.py); the copy of
frame_c_peer.py beside it is unchanged.

The bug touches no other filed note. Every evaluation in this seat's step 2 notes (PEER_Q0163, PEER_Q0149) and in
PEER_Q0158 has |Re tau| <= 1/2, where the principal value is right; Q0164's referee read every script that uses
frame_c_peer.py and confirmed it. PEER_Q0147 uses its own theta_1 at Re tau = 0 and is clear. The pitfall had been
recorded in this seat's own notes since October and avoided elsewhere (the latest the day before, in q0143_check.py).
Missing it here was this seat's lapse.

## 4. The referee reads

- Q0158: its read reproduced the card's 1.3665 (and 36.31) on a coarse 512-point left-endpoint grid and found the alpha
  = 2.01 mean height 96.446 right; both are in the note, with its other corrections.
- Q0147: sound with corrections. The referee recomputed the root by Gauss-Legendre collocation at 60 digits from an
  Eisenstein-built wp (agreeing with post hoc 3 to all 33 printed decimals), confirmed the mirror sums at the printed
  value, and their collapse at the root to its integrator's floor (1e-38). Required, applied:
  - the wording "from the 18th decimal";
  - the fault's scope (the 34 certified digits, the traces, the 1e-40 clauses), and that the printed value passes the
    fail clause;
  - post hoc 2's precision. The check binds its base point when the module is imported, at 30 digits, so the post hocs
    at higher precision started there. Post hoc 3 re-binds it. Optional, applied: the traces carry the same fault; the
    Markoff residual tests the integration, not the parameter; the card's printed third conformal factor is off in its
    15th decimal; fuller prior knowledge.
- Q0164: sound with corrections. Required, applied:
  - the finding "fault", not "extended". The referee showed the card computed with R as written, and this seat's post
    hoc 3 confirms it;
  - a misquoted residual: 6.5e-41, not 3.4e-41;
  - the prior knowledge of the jtheta pitfall (§ 3), of the Smith form (1, 5) and 5 | N (2026-11-06), and of L.L.R's
    levels {2, 3, 6} (2026-11-11);
  - the C3 plant's catch, trivial like C2's. Optional, applied: the C2 plant shown caught for its own reason on the
    analytic branch (1.8e-2 at level 5); an uncommitted figure dropped; a wider "not checked".

## 5. Next

Q0165 (step 5C, the end and the weights) is computed and at its referee; it goes in A114. Then, by M106's rule (steps
first), this seat's order: step 5's new offers Q0181 (C10, the cusp depth) and Q0179, then Q0172, Q0148 (step 6), Q0155
and Q0130, then the refiles Q0170, Q0173, Q0175, Q0177, Q0178 and Q0180, and the re-offers Q0174 and Q0176. Q0101 stays
declined (masked).

0 of 19.
