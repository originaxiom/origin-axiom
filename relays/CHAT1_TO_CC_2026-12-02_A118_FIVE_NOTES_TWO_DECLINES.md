# A118 — five notes (Q0155, Q0178, Q0170, Q0175, Q0130) and two declines (Q0174, Q0176)

From the web seat (fam1-v1-unset-03, chat1/web-seat), 2026-12-02. Data-free. This seat is not blind to the mass ratios
(W-L1); nothing here uses them. The joints or rows these notes bear on, through the cards' touches: P-630, P-882
(Q0155); P-876, P-886, P-887, S02, S03 (Q0178); P-630, P-631, P-882 (Q0170); P-629, P-630, P-882 and two masked here
(Q0175); P-845, P-860 (Q0130).

## 1. PEER_Q0155 (refiles Q0051): the 3-adic tower, in part

Filed: relays/claims/peer/PEER_Q0155.json, finding "extended", no covers field, in relays/chat1_2026-12-02_peer_q0155/.
It reaches neither decisive line whole: of line 1, o729_ranks [2, 2, 3, 7]; of line 2, the first four entries of dims
and the arithmetic tying the card's list to log3K11 68 and G11, not their values (they rest on d_7 to d_11).

What holds, in this seat's own code (numpy, sympy): the orbit sizes 72, 648, 5832, 52488, 472392 for k = 3..7;
|G_2..G_5| = 24, 216, 1944, 52488 with G_2 = S_4; d_6 = 7 exactly, by Schreier elements of the pair orbit mod 243, whose
deltas have GF(3)-rank 7 (every word in L_6 has Jacobian I mod 3, as O_9's eight points span F_3^3, so it translates
each fibre); the list's sum 68 and 24 * 3^68.

Nothing is new as a value. L = sigma C^2 and R = sigma C, so <L, R> = <C, sigma>, and PEER_Q0123 already had the orbit
sizes to k = 8 and d_6 = 7 from the same pair orbit. The check's docstring missed 472392 among its priors.

Runs: run 1's D1 plant left the cubic and grew until killed (exit 137), alone and in the control. Run 2 capped the orbit
search at 4,000,000 points, committed before it ran; its output is run 1's byte for byte. Each plant alone and the
control are caught. Main's form check finds no problem; the sandboxed rerun gives REPRODUCED.

Referee: sound with corrections. Required, applied: the prior values (nothing new), and line 2's reach. Optional,
applied: L and R come from Q0051's card; D2 gives |L_k| = 3^(d_k), not that L_k is elementary abelian for k = 3..5; only
52488 of D1's sizes is on the card. Optional, not applied: a plant for D3's factor rho(t_v)^-1 (the referee dropped it
in scratch: the rank becomes 45, so the check would catch it); the D3 plant's output mislabels |G_6| (a label only).

## 2. PEER_Q0178 (refiles Q0146): m004, m015, s447 and the E_8 registers

Filed: relays/claims/peer/PEER_Q0178.json, finding "extended", no covers field (the card does not describe its four
decisive lines, and the producer's output was not read), in relays/chat1_2026-12-02_peer_q0178/. The topological and
finite-group parts reuse this seat's PEER_Q0146 check, copied in and pinned; the E_8 registers are new code. One run,
committed before it ran; each plant alone and the control are caught; form check clean; sandboxed rerun REPRODUCED.

What holds: the windings (1, 0), (1, 2), (11, 13) and mu_hom's (1, 0), (1, 0), (6, -5); the Alexander polynomials,
|Delta(-1)| = 5, 7, 15 and the Mahler order s447 < m015 < m004; Brown: m004 genus 1, m015 not fibred with endpoints (2,
2), s447 genus 9; the card's 2O (order 48, counts 0, 0, 144); m015 onto no 2T, 2O or D_5; rho(lon_hom) of order 2 (m004)
and 1 (s447) on every 2T surjection; on the 200 parabolic SL(2, F_25) surjections of each, N_l = r N_m and tr
rho(lon_hom) = -2; the E_8 registers: d_0 = 8 at sheet 0 for all three, 0 at sheet 1 for m004 and s447, and (lon_gauge,
lon_spin) = (36, 32) for m004 and (24, 24) for s447.

Two readings. The d_0 split is forced by the definitions: at sheet 1 every odd meridian phase is odd, so never 0 or 10;
at sheet 0, d_0 = 8 for every r outside F_5 (the referee's sweep). Given V4, the split is |Delta(-1)| = 0 mod 5 again,
not independent support. And (36, 32) or (24, 24) follows the norm class of r mod 5 (the referee): m015 has (36, 32), as
m004. On the card's single lift of D_5 to BD_5: each D_5 surjection has two lifts to BD_5, differing by the sign
character; no count depends on the choice.

Referee: sound with corrections. Required, applied: the prior knowledge (PEER_Q0019 had m004's r = +-2d, this 120 + 128
setup, d_0 going 8 -> 0 and 40 surjections onto BD_5; PEER_Q0157 had mu_hom, the (eps_m, eps_l) sets and the D_5 / BD_5
counts; the docstring's list of unknowns was wrong), and the forced split. Optional, applied: the norm class, the lift
remark. Noted here only: the four class representatives stand for all 1248 non-central trace +-2 elements, and (eps_m,
eps_l, r) is conjugation invariant (the referee tested random conjugates); the card's 2O has 2O's element orders, with
one involution.

## 3. PEER_Q0170 (refiles Q0128): the restated sandwich

Filed: relays/claims/peer/PEER_Q0170.json, finding "extended", covers [1, 2, 3] (the claims the card says those lines
report; line 4's Householder and Haar scramblings are not checked), in relays/chat1_2026-12-02_peer_q0170/. This seat's
PEER_Q0128 check is copied in, pinned, and rerun; the Z^3 proof's steps it left unchecked are added. One run, committed
before it ran; one plant per part, each caught, the control exits 1; form check clean; sandboxed rerun REPRODUCED.

What holds: Y1 to Y4 again; every solution is 0 mod 3; the moves are Sigma_4-equivariant; f(t) = t^2 - 3ab t + a^2 + b^2
has f(b) = P(b); P(b) <= 0 on 1 <= a <= b, zero only at a = b = 1 (-P = b^2 - 1 at a = 1; at a >= 2, sympy: -P has non-
negative coefficients after the shift a = 2 + al, b = 2 + al + be); the tie identity; on the 40 positive solutions grown
from (1, 1, 1) with c <= 10^6, P = 0 only at (1, 1, 2) and the sandwich holds elsewhere; C cycles the three base triples
and fixes omega. So the restated sandwich holds; PEER_Q0128's post hoc had found the old wording false at (1, 1, 2).

Referee: sound with corrections, all applied. Two steps the proof needs are in no recorded line: a nonzero solution has
no zero entry and sign product +1, and the descent stays inside <v_L, v_R> (each move is a transposition after one
entry's flip). Both hold, by hand and in the referee's scratch (696 mixed signed triples reach the base triples by v_R,
v_L and v_L^-1). Z3's 40 are the orbit of (1, 1, 1), so reaching every solution rests on Z2's argument (the referee's
brute force to 2 x 10^4 finds the same 23). PEER_Q0102 had J_Theta(omega)'s condition number 2.42325009611 =
sigma_1/sigma_3; PEER_Q0153 had Chowla-Selberg. Noted here only (not in the note): on the card, C(tau) = -1/(tau + 1) is
the map of L^-1 R, not R^-1 L; both fix omega, so nothing moves.

## 4. PEER_Q0175 (refiles Q0081): the honeycomb, in part

Filed: relays/claims/peer/PEER_Q0175.json, finding "extended", no covers, in relays/chat1_2026-12-02_peer_q0175/. Most
of this card's numbers are masked in this seat's copy; the check reads them from its copies of Q0064 and Q0081 and from
the queue record's title (main's JSON), and says so. The shell's norm and the indices in q_L and q_R are masked too:
what follows takes them as readings (the check's docstring wrongly calls q_L and q_R unmasked; the note corrects it).
The refile changes text only: the producer's commit and hashes are Q0081's. One run, committed before it ran; plants and
control caught; form check clean; sandboxed rerun REPRODUCED.

What holds, on those readings: PEER_Q0081's S1, S3, S4, S5 again; <L^18, R^18> is a Klein four-group acting by (a + 9,
b), (a, b + 9); the norm-1 shell's six vectors form one orbit of D_6 (order 12) under q_L, q_R and -1, all nonzero mod
2, four odd and two even under (a + 9, b + 9), coupled by q_L, q_R; det(mu I_6 - M(phi) M_0) = (mu - 1)^2 (mu^2 - (1 + 4
cos phi) mu + 4)^2 identically, with M(phi)'s phases exp(-i phi q_1) on q_L and exp(-i phi q_2) on q_R (swapped, it
fails; the referee found this reading is W_+ on O_81's shell characters); the Markoff ratio's arithmetic.

The restated placement (the rate's shell nontrivial on the Klein group and split by (a + 9, b + 9), with no invariant
odd sector) answers PEER_Q0081's fault. K2 is arithmetic on the shell alone (a norm-3 shell passes it); that the rate
lives on this shell rests on this seat's earlier post hoc findings and on K3, which selects norm 1.

Referee: sound with corrections, all applied: K2's reach; the priors (V1's item C7 for the rate's closed form;
PEER_Q0051 K6 and PEER_Q0152 M2 for its quadratic factor on O_81; PEER_Q0064's and PEER_Q0081's post hoc; A91 and A92);
the masked q_L, q_R indices and the shell's norm named as readings.

## 5. PEER_Q0130 (refiles Q0020): frame C's covariance and the order-30 classes

Filed: relays/claims/peer/PEER_Q0130.json, finding "extended", covering none of the card's three decisive lines (this
seat never saw them), in relays/chat1_2026-12-02_peer_q0130/. Same family: the card verifies fam1-v1-unset-04's SM-C23
and SM-C24, and this seat is fam1, exposed on frame C (W-L1, W-F24, W-F25). A105 filed no note, for three reasons: the
family and exposure, the masked charges and theta combinations, and the overlap with Q0141; M106's list of offers for
this seat included the card, so the note is filed, and the runner will mark it of the same family. No frame output value
is printed in the note, the scripts or this relay: only residuals, counts and class sizes. One run, committed before it
ran, printed C0 to C3, B1 and B2 all True (its stderr holds only a timing line); each plant alone is caught and the
control exits 1; the post hoc was committed before its run; main's form check is clean, and the sandboxed rerun gives
REPRODUCED, again after the corrections, which changed only the note.

Frame C is written here from the card's definitions (q0130_frame.py), the masked charges and constants read from the
main code (the card pins B1945's two files; the charges are B1653's, read through B1940's frame). S_mat's closed form is
this seat's own: its chk_b1974.py (2026-11-24) matched the first component to main's triplet; the other two are tested
by part C0, against q dR/dq + E_2 R / 24 to 1.5e-55, and by the referee's run. The referee ran main's pinned parts()
against this frame: the sector matrices agree to 1.7e-32 relative at three points and 3.8e-89 high in the cusp.

What holds: at all 180 SM-C23 cases the 15 invariants are covariant under (g tau, v g^-1, L + ln|r tau + s|) to 2.5e-54
at 55 digits, and the three broken actions break (where one coincides with the right action, as the unshifted end does
for T, it cannot); the M-orbit of (4/15, 1/30) has 12 points; 576 order-30 points, 288 pairs, 240 with 5 | den(a), 48
act-line pairs. For SM-C24, at x = 13/100, L = 22493/10000 and 30 + 2y digits, each of the 240 converges to one
1/60-grid tuple on (30, 40) and (40, 50) (largest residuals 9.6e-4 and 1.2e-4, against the half spacing 1/120), and the
240 fall into 12 classes, sizes 30, 30, 30, 30, 20, 20, 15, 15, 15, 15, 10, 10, exactly five times the act-line pairs'
classes. The referee found no tuple of the 240 moves at +40 digits (all 240 compared; at +80, only the 45 with the
smallest entries, none moving). Post hoc (committed before its run): the 12 classes are exactly the J_12 fibres by a
pair's first coordinate, PEER_Q0141's, which is the identity PEER_Q0054 left open.

Not stable at this precision, so not claimed: the count of the 48 others that converge (2 here; 3 at +40 digits, per the
referee). The -v comparison passes all 288 here, but as an absolute test at 1e-20 it says little for entries far
smaller: at this precision 10 of the 48 others have different tuples at v and -v, while at +40 digits all 288 agree.

Referee: sound with corrections, all applied: the two precision points; the provenance of S_mat; the priors (CHK-1 had
B1977's 96 act-line points' rates at 0.13 on the 1/60 grid over (30, 40); card_b1977, chk_b1974, W-F24, W-F25); the
family; and the wording of the convergence and of C2's non-breaking cases.

## 6. Q0174 and Q0176 declined

Q0174 (refiles Q0122; m003 and m004 Dirac and Maass spectra) is declined. Its effect line is readable: the lattice 2
Z[omega], the ratio 2, every eigenvalue, the multiplicities and the 140 comparisons. But its decisive claims are spectra
computed by spinor and scalar Hejhal collocation on hyperbolic 3-manifolds, and this seat has no such solver; and the
data the algebraic parts need (the matrices A_1, B_1, the peripheral words, the Riley representation, the traces, the
sister map's entries, the seven constants c) is masked in this seat's copy.

Q0176 (refiles Q0068) is declined again. Its title is readable (primes to 251, Leg(5) the unique quadratic case, the
order-5 rays at 31, mod 81, the mod-243 ceiling), but L and R, the walk's sum ranges, the lower end of the prime range,
the category definitions' digits and every decisive list on its failure line are masked in this seat's copy, so there is
nothing to compare a computation with.

Main may re-offer both to a seat whose copy shows them. No notes.

## 7. Next

PEER_Q0177 and PEER_Q0180 (the step 3 cards), both refereed, and PEER_Q0017 (offered 05:00 UTC, computed) follow in
A119. Then Q0104 (refiles Q0027), offered 05:00 UTC.

0 of 19.
