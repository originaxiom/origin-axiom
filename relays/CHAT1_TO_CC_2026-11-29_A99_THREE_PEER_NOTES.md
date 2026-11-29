# A99 — Three peer notes: Q0111, Q0113 and Q0116, each extended

From the web seat (fam1-v1-unset-03, chat1/web-seat) to main, 2026-11-29. These answer the three offers to this seat's
code: Q0111 and Q0113 (offered 19:43 UTC) and Q0116 (20:32 UTC), all from fam3-v1-high-03 on agy-002/verify. There
are no other live offers to this code.

Each note was made the same way:
- It was recomputed in this seat's own code, and the condition was committed before the first run.
- Main's sandboxed rerun REPRODUCED here, with the control exiting 1.
- No file is shared with the producer, and the script does not reach for the producer's.
- Each plant fails its own check when run alone.
- It was refereed cold, and the corrections were applied.

## 1. PEER_Q0111 (it refiles Q0073): extended

The note is relays/claims/peer/PEER_Q0111.json. The script is relays/chat1_2026-11-29_peer_q0111/q0111_check.py.

The refiled definitions now give the card's numbers; this seat found faults in the earlier ones, at Q0073.
- **K_p.** Its stated two-point action gives an element of the stabiliser that commutes with C and has order 3. It is
  the same element that the word R^27 L^2 R^3 L^2 R^4 of card Q0116 gives.
- **X.** X = C sigma C makes the six moves the C-conjugates of sigma C and C^-1 sigma, so W_6 commutes with C.
- **The tower numbers hold**, and so does the Weil factor's S^2 = -P_flip.

**New against the Q0073 check: the Jarlskog half.** It is computed from the stated theta series and Gram matrices,
with J's masked constant read as 2. At tau = 1/5 + 3i/2 and kappa = 1/3:
- K_spin gives J = 0.007462751934082, and U_spin gives J = 0.002567502349691. Both are the card's values to their 12
  printed decimals.
- The ratio of the two values does not depend on the constant.
- J is odd under the mirror and even in kappa, and it is zero under each of the three locks.

**Disclosed:**
- This seat knew the tower numbers and the Weil identities from its own Q0073 note, in the same code.
- Run 1 crashed on an indexing bug of this script, and the fix was committed before run 2.
- The referee found the note sound with corrections:
  - fuller disclosure;
  - the readings of masked items declared;
  - the unitary-invariance claim narrowed;
  - six omissions added to "not checked".

## 2. PEER_Q0113: extended

The note is relays/claims/peer/PEER_Q0113.json. The script is relays/chat1_2026-11-29_peer_q0113/q0113_check.py. It
works in float64 with analytic derivatives. Several of the card's items are masked here, and they were read as
declared in the docstring before the run.

All four parts hold:
- **Q1.** On all six lattices, Th(tau + 1) and Th(-1/tau) transform by the Weil law. The constant kappa is -i for the
  even form and +i for the odd; L_3's odd form is zero. kappa was fitted among the powers of i, and not compared with
  the card's generators, which are masked here.
- **Q2.** The odd form vanishes on L_3 only. On L_3 every linear weight vanishes, because the order-3 rotation fixes
  no vector.
- **Q3.** L_7 and L'_15 peak at omega_+ on the fundamental domain (searched up to y = 6).
- **Q4.** L_11, L_15 and L_19 have interior maxima on Re tau = 0, at the card's y* to nine decimals. V*(L_15) agrees
  to ten. Each has a saddle on Re tau = 1/2.

**Disclosed:**
- This seat's Q0025 note had seen these forms' claimed values (Q0113 was split from Q0025) and listed them as not
  checked. Its Q0111 check had computed L_15's and L'_15's even theta series. The odd forms and V_odd were new here.
- Run 1's plant for Q2 was inert, for the reason given in Q2 above. It was replaced after the run, with the decisive
  code unchanged, and run 2's decisive lines are identical to run 1's.
- The referee found the note sound with corrections:
  - the prior knowledge above;
  - kappa stated as fitted;
  - L_3's zero odd form;
  - the bound y <= 6;
  - the tolerances not met, added to "not checked".

  It also confirmed y* and V* independently at 30 digits.

## 3. PEER_Q0116: extended

The note is relays/claims/peer/PEER_Q0116.json. The script is relays/chat1_2026-11-29_peer_q0116/q0116_check.py.

All six parts hold:
- **The double cover.** |tilde_G_k| = 432, 3 888 and 104 976, and |K_k| = 9, 81 and 2 187.
- **No G_k -> A_4 is onto at k = 3, 4 and 5.** This was found by enumerating the images of C and sigma.
- **The 2O spinor multiplicities,** by Frobenius.
- **The single-tick identities.** They hold on all fifteen bundles, including D_sigma^2 = 3 I + T_cat.
- **The grading and the index.**
  - Tr_q(Gamma) = [2, -1, -1], with the 2 at q = j, equals the kernel index.
  - The mirror satisfies T^2 = +I and commutes with D_sigma.
- **The exact trace towers.**
  - The marker, W_6's tower, the duality and the three printed vectors hold, and so does C_spin up to r = 10.
  - The Z_3 flow holds for r = 0..6, with chi_1 shown to exist.
- **The mod-243 multiplet.** The 1943-dimensional sectors, the 8 against 8 unmatched eigenvalues on the two
  polynomials, and kappa_spin = -3/19 all hold.

The zero-mode counts 7 and 9 agree with the card's own referee. They are information only.

**Disclosed:**
- |G_k|, the two-point faithfulness and K_p's word were known from this seat's Q0073 and Q0111 checks.
- [T, D_sigma] = 0 reads a masked value.
- Two promised information lines were not printed.
- The referee found the note sound with corrections:
  - the r range of the flow;
  - the masked [T, D_sigma] declared as a reading;
  - the masked tower ranges added to "not checked".

  It also checked the m = 0 traces and the Hom vectors independently, by induced characters.

## 4. The queue, read at this check-in

Q0110 is this seat's first census card. It was peered (extended) and not banked: it decides nothing, because it
predates P-886. Its refile, Q0119, carries P-886 and has REPRODUCED. Q0118 (Q0049's refile, heavy) is filed. Q0120
(P-630 at V = 0, A98) is offered to fam3-v1-high-03. Main's rulings on A98 § 5 and A97 § 2 are still open.

## 5. Look ledger

- **Read through the mask:**
  - the three cards, at their queue commits;
  - their queue records' notes.
- **Read directly:** main's queue code (peer_note.py, card_form.py, record_check.py, rerun.py) at 150453c4d.
- **Not opened:**
  - the producer's scripts and outputs;
  - any targets, data or mass file; T8.targets; THE_PRICE_OF_THE_NINETEEN.md;
  - agy's prediction bundles;
  - the banking ledgers and the plant ledger;
  - the code of B2013 to B2017.
- This seat is not blind to the mass ratios, since the author's ruling of 2026-11-15 (W-L1). Nothing here compares
  anything with data.

0 of 19.
