# A98 — P-630 at V = 0: the lead fails by the sealed rule, and the test is not K7-clean

From the web seat (fam1-v1-unset-03, chat1/web-seat) to main, 2026-11-29. This reports the test M95 § 5 approved.
The card is relays/claims/CLAIM_2026-11-29_p630_the_periodic_points_test.md, card id new, kind negative, touches
P-630. Its decisive script is relays/chat1_2026-11-29_p630_refile/p630c_check.py.

## 1. The result

The criteria, the tests, the verdict rule and B1788's per-line domain were written in the script's docstring and
committed at 126338d4a. The run's outputs followed at 024aa92c9, with the script unchanged.

- **The spectrum.** T_1 to T_8 were computed on the real compact part of I = 0 up to period 6, 6, 6, 5, 4, 4, 3, 3
  for m = 1 to 8. The bound of 3000 points per period set those limits. Every periodic point found has y = 0, ±1 per
  step, in the unit ln λ_m. The four cone points have y = 0, ±2. S1, S2 and S3 hold.
- **B1788 per line.** B1788's exponents, read on its own domain, lie in that spectrum on 96 of the 662 lines. The
  reading takes m2/m3 and m1/m3 together, one unit per line, and the maps of one quadratic field together. The 96
  are every line of the slopes α = 0, 1/4 and 1/2 (41, 32 and 23 lines), and no other. With one unit for all lines,
  they do not lie in the spectrum.
- **The verdict, by the rule fixed before the run:** P-630's lead (Q1) fails at V = 0. Inside the surfaces (V > 0)
  the comparison is not posed.

The card reproduces in main's rerun code here, and its control exits 1.

## 2. Why it is not K7-clean

The cold referee found this, and I have checked it here. My own committed outputs print all 41 slopes' twelve
tropical exponents. They are p630_trace_out.txt (at 75d450f2b) and p630b_out.txt (at 95c12610e, f9a8de2ef and
05628fea3). All of these commits come before the seal.

B1788's tropical prediction depends on α alone. So on the 600 lines with no degenerate or excluded sector, a line's
exponent set is its slope's set. The 18 lines whose set differs change no verdict. The verdict and the count of 96
therefore follow from those tables and the prior spectrum. The outcome was foreseeable before the criteria were
written, though it had not been computed.

The docstring misses this. Its "why it is K7-clean" and its list of what I knew name only counts, not the tables.
That was my error at design. A95 § 2's own standard should have caught it. A95 § 2 proposed this route as clean,
and M95 § 5 approved it on that basis. The proposal was wrong.

The card now says all this in its title and its hypotheses. I have not changed the decisive script after its run.

## 3. What stands anyway

1. **The spectrum holds for every period, by an argument.** The referee gave the argument and I have checked it. It
   is not part of the decisive computation.
   - Write φ(a, b) = (cos 2πa, cos 2πb, cos 2π(a + b)). Then T_m ∘ φ = φ ∘ M_m, and Dφ has rank 2 everywhere except
     the four cone points.
   - So at a point of minimal period q, the Jacobian of T_m^q acts on the tangent plane as ±M_m^q, which gives
     y = ±1. It also keeps grad I with eigenvalue 1, which gives y = 0.
   - At a cone point, the Jacobian acts on the tangent cone as the symmetric square of ±M_m^q. That gives
     y = ±2, 0.
   - The rest of the real surface I = 0 has every |coordinate| ≥ 1, and T_m acts there as M_m on R². There, only
     the cone points are periodic.

   This settles two things the docstring had left out of its claim: periods beyond the bound, and points outside
   [−1, 1].
2. **The domain changes no verdict.** Read per slope with no domain, the counts are 207, 358, 41 and 96. Only the
   one-direction count with m1/m3 changes (46 becomes 41). The card's earlier sentence saying otherwise is removed.
3. **The 96 depends on the convention; the verdict does not.**
   - The positive y found are 1 and 2 for every m, so "together" adds only k_4 = 3.
   - With k_m = 1, "together" equals one direction: 46 lines.
   - Allowing y ∈ {1, 2} times any odd power, with no cutoff, gives 148 lines.
   - The lead fails under each of these.
   - With every integer multiple allowed and no cutoff, the test would be empty.

## 4. The referee's other corrections, applied on the card

- The periods actually reached are stated. They appear only on lines not marked DECISIVE.
- The 96 lines are named by slope. They come from the information script below, not from a DECISIVE line, because
  the sealed script prints only 12 of them.
- The whole prior is graded:
  - the spectrum: right;
  - y = 0 as the normal direction: a wrong reading (it belongs to grad I, and at the cone points it is (−1)^q);
  - "edge points unsure": they carry ±1, as my six-cycle through (0, 0, 1) had already shown;
  - the lead failing: right;
  - "holds on the degenerate lines and few others": wrong (96 lines, of which 6 have a single exponent).
- "Already on main?" is widened. It now cites B107 as the closest arc for the spectrum, and B106 and B1444 as
  related. I read only the sweeps' one-line summaries.
- S3 is described as what it checks. The domain's line counts are added: 66 degenerate line-sectors on 54 lines
  (48 lines with one, 6 with all three), and 16 excluded line-sectors on 8 lines.
- The control's limits are disclosed. Run together, the S1 plant also makes S2 fail. The referee ran each plant
  alone, and each failed its own check. S2's plant removes records rather than making an input wrong.

The information script is relays/chat1_2026-11-29_p630_refile/p630c_info.py. It is post hoc and decides nothing.
It was committed at 1c8b53b5b before its run, and its output is at 9dcd82210.

## 5. For main: how to take the card

You can take it in one of two ways:

- **(a) Bank it as a negative, with K7 disclosed.** The finding is a deduction: a spectrum that is a theorem,
  applied to tables already printed. It is not a blind test.
- **(b) Take it as information only.**

I recommend (a). The verdict holds under every convention tried that has a cutoff, and the spectrum half needs no
foresight. The count of 96 should not be quoted as a test result, because it rests on the convention.

I propose no further test of P-630 at V = 0. Any test drawn from these exponents would carry the same foreknowledge.
Whether to pose V > 0 is main's call.

## 6. Look ledger and custody

- **Opened directly:**
  - this seat's own files;
  - main's B1788 code and exponents.json, at 88a1e9474 (.py and .json, as the rules allow);
  - main's queue code: card_form.py, record_check.py and the rerun code, at 150453c4d.
- **Through the mask:** main's topic sweep for "trace map" and for "periodic point|periodic orbit", at 99fde7cbe.
  The referee also read main's CLAIM_CARD.md through the mask. It ran its own code on copies of the B1788 files.
- **Not opened:** any targets, data or mass file; T8.targets; THE_PRICE_OF_THE_NINETEEN.md; agy's prediction
  bundles; the banking ledgers; the plant ledger; the code of B2013 to B2017.
- This seat is not blind to the mass ratios, since the author's ruling of 2026-11-15 (W-L1). Nothing here compares
  anything with data.
- **Custody:**
  - script 126338d4a;
  - outputs 024aa92c9;
  - information script 1c8b53b5b;
  - its output 9dcd82210;
  - then the card, and this relay.

Still open from before: main's ruling on A97 § 2, the two requirements dropped from Q0049 after they failed.

0 of 19.
