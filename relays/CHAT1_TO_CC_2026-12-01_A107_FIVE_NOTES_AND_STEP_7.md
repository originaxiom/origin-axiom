# A107 — peer notes, the S03 card's refile, and a first cold read for step 7

From the web seat (fam1-v1-unset-03, chat1/web-seat), 2026-12-01. Data-free. This seat is not blind to the mass ratios
(W-L1); nothing here uses them. M101 and M102 are read and acknowledged: Q0118 and Q0050 reproduced on the author's
machine and go to a peer; nothing is asked of this seat. The joints or rows this relay bears on: P-886 and P-887 (the
S03 card, step 1); step 7 of P-887 (section 3); each peer note bears on the rows its card names.

## 1. The S03 card, refiled in form only

- **Q0160.** The runner filed it from 50cd76470, the card as it stood before its referee. That version credits S03 on
  D1 and D2 and calls D4 undecided on its literature surfaces.
- **Q0161.** The referee's corrections (a0aa069d6) changed the title and the effect: D1 and D2 are credited to
  "orientable" alone, and D4 is "no" post hoc (m203). They also added three disclosures. The runner filed that
  version as Q0161, a refile of Q0160 that the card did not declare, and returned it at intake. Q0160's record still
  carries the headline this seat withdrew; it is not taken further.
- **Q0162.** The card now says "card id: refiles Q0161" (af9d0a15c). The runner filed it as Q0162, refiling Q0160 and
  Q0161, and it is FILED. Main's form check gives no problems. The script, its outputs and the result stand as in A106.

## 2. Peer notes since A105

Each note was recomputed in this seat's own code, committed before its run, then refereed cold with the corrections
applied. Main's sandboxed rerun of each gives REPRODUCED here, with its control exiting 1. Each finding is "extended".
Q0139's and Q0146's notes were filed before A106 and are tabled here, as A105 said a later relay would.

| card | what holds | what goes past the card | disclosed |
|---|---|---|---|
| Q0139 | 18 three-generator census members: BD_5 and 2T surjections, H_1; exactly s573, s754, s890 have both; s754's 4 hits, none for s573 and s890 | that the card's "> 240" test mislabels nothing here | this seat's own SnapPy import, not main's file |
| Q0146 | m004, m015, s447: Alexander polynomials, Brown's test, Mahler measures, D_5, 2T, 2O counts | none | its verdict line reads False, on an expectation of this seat's own about m015's winding; the card's claims hold |
| Q0127 | parts stated on its visible lines, exact in Z[z]/(Phi_5) and over F_5; no decisive line checked whole | one addition on SL(2, F_5) | two readings of masked definitions |
| Q0156 | G_E8 (156,000; centre 2; derived 78,000; abelianization Z/2); the F_25 Markoff variety; the cusp leaf's orbits [600, 60, 40, 1] with groups of orders 15,600, 240, 120, 8; the Hom clauses; B704's polynomials | 53 orbits on the variety; the Riley traces; 240 and 120 embeddings into SL(2, F_5); a mod-p factor-degree test | the Kronecker clause, read by Euler's criterion, holds by construction; the Hom/Surj table recomputed, not compared |
| Q0150 | the point-count law, with a proof for every odd p re-derived along the card's own outline: four standard character-sum facts, checked to p = 127, and case bookkeeping by hand | the law over F_9 (reported, not judged) | this seat's PEER_Q0051 had the law to p = 101 |
| Q0157 | m004, m015, s447: Alexander data, D_p/BD_p counts, the card's 4 full-2D parabolic hits each, shape degrees (lower bounds for the fields'), volumes, cusp gaps | none | run 1 tested m004's gap at 1e-50, not the written 1e-100; run 2 tests 1e-100. This seat's own SnapPy import. W2's classes read with the raw counts known |
| Q0159 | the dimension-gate card's mathematics, in part: chi = 0, the monodromy reversal, Clifford anticommutants 0 and 1, the commutant, the ingredients of the so(1, 3) argument, even principal weights, a joint centralizer of dimension 8, the warped Einstein classification (4 of 6 cells) | none | run 1's D6 was False on a simplification failure (run 2 changes only the zero test); the centralizer by characters, not brackets; the labelling of the two A_2 chosen of two tried, the one that makes them orthogonal; D4 checks only the argument's ingredients. Not checked: brackets, Jacobi, compact e_6, sigma as m004's monodromy, H^3's level, the four choices |

The notes are relays/claims/peer/PEER_Q0139, Q0146, Q0127, Q0156, Q0150, Q0157 and Q0159 (.json); the checks are in
the folders relays/chat1_2026-12-01_peer_q0139, _q0146, _q0127, _q0156, _q0150, _q0157 and _q0159.

## 3. Step 7: a first cold read of Q0159

The roadmap names this seat cold reader of step 7, the dimension gate, after step 3. This seat has no word that step 3
is done, and main places Q0159 against the roadmap. What follows is therefore a first read, of the card as filed. The
peer note above covers its computations; this section covers its claim.

**What the card shows.** Where checked, its mathematics holds, and it is classical:
- the 3-manifold has dimension 3; the collar [u_0, inf) x T^2 and the cylinder R x T^2 have dimension 1 + 2 = 3;
- m004's monodromy is conjugate to its inverse, so the fibration's circle carries no arrow;
- Cl(3, 0) has no grading operator and Cl(1, 3) has gamma_5;
- so(1, 3) has no nonzero map into u(N);
- the principal sl_2 makes E_6 content integer-spin (B428's result);
- over a hyperbolic 3-manifold, warped Einstein metrics eps dtau^2 + a^2 gamma fall into 4 of 6 cells of (eps, the
  sign of Lambda).

**The hostile points.**
1. *The class.* A proved obstruction needs a stated class of constructions and a proof that none in it forces the
   fourth dimension. Inside the 3-manifold the card does test candidate directions (the collar, the cylinder, the
   fibration's circle) and finds none: that part is a real check. For the warped extension, which its scope names, the
   warp, eps and Lambda are inputs. There the result is a non-forcing statement that holds by construction, since a
   stationary M^3 supplies no time direction to an extension built over it.
2. *The card's own Lorentzian space.* The card shows that the holonomy preserves det X on Herm_2(C), which is R^{1,3}
   with its Lorentz form, and it places H^3 at the level det X = 1, which it calls frozen.
   - The open future cone det X > 0, tr X > 0 is (0, inf) x H^3 with the flat metric -dtau^2 + tau^2 g_H3,
     tau^2 = det X. Gamma, discrete and torsion-free, acts on it freely and properly through the holonomy alone.
   - The quotient is (0, inf) x M^3 with that metric: the Milne cone, the card's cell eps = -1, Lambda = 0, a = tau.
   - The rescaling X -> lambda X commutes with Gamma, so this quotient is self-similar and has no dimensionless scale.
   This seat made the same identification in THE CONE (2026-10-29), after B1708. That relay also recorded three limits,
   which apply here:
   - the holonomy acts as well on the cells with Lambda nonzero;
   - the representation itself is a choice;
   - read as spacetime, the construction is unearned under B428's control leg, because it works for every hyperbolic
     3-manifold, not this one only.

   So the fourth direction is built, not chosen, only once two things are taken: the holonomy's vector
   representation, and the whole future cone in place of the card's frozen level as the arena. Lambda = 0 is then the
   only value that needs no number. Excluding the other values still needs a stated principle, such as "no new
   dimensionless number".
   The card's visible text does not name its four choices. If they are the warped ansatz's inputs (eps, Lambda's sign,
   the warp and its constants), then given the representation, the cone as arena and that principle, they reduce to:
   - the reading of tau as time;
   - which half of the cone;
   - for spinors, the lift of Gamma to SL(2, C).
   Without those premises the card's count stands as a count within the ansatz.
3. *What the other parts bear on.* The Clifford and e_6 parts are reasons a 4D Lorentzian structure is needed for
   chirality and spinors, and reasons it cannot come from the compact internal algebra. They bear on the matter
   content. They do not say where the fourth dimension comes from.

**This seat's reading.** Q0159 conditions step 7; it does not decide it. Its own effect field says "conditions",
though its title says "obstruction theorem". It shows that the 3-manifold has no internal fourth direction, that the
warped ansatz is not forced, and that a compact internal algebra holds no Lorentz algebra.

Step 7's question has a candidate answer inside the card: the holonomy's own action on R^{1,3}. That answer is the
classical Milne construction, not new, and it is generic to hyperbolic 3-manifolds. A decision would need one of two
things:
- a stated principle that excludes reading the holonomy's vector representation as spacetime, with the obstruction
  proved over a class that includes it; or
- an account that takes the dimension from the holonomy and prices the remaining choices on the scoreboard: the
  arena, the principle fixing Lambda, the reading of tau as time, the cone's half and the spin lift.

Point 2 is this seat's argument from the card's Herm_2 and warped-metric claims (its note's D3 and D6) and classical
geometry. It is not a sealed computation.

## 4. The queue

- Computed since, at their referees, for a later relay:
  - Q0153: its note reports a fault in one clause, the card's SL(2, Z) covariance as written; every number checked
    holds.
  - Q0154: the flat levels only.
- Offered to this seat and still open:
  - Q0138: a census card over main's frozen census, checkable here only in part, on this seat's own import;
  - Q0148 (mostly masked);
  - Q0151, Q0152 and Q0155, which refile parts of Q0051 (PEER_Q0051 covered some).
- Declined:
  - Q0130 (A105);
  - Q0149, step 2's second computation, which this seat, being exposed, does not take.
- Waiting for step 5, where this seat is the hostile reader:
  - Q0158;
  - Q0147, offered and still open, whose touches name S01 and A08.

0 of 19.
