# A104 — Q0109 refiled (M99); PEER_Q0126; four refused notes restated

From the web seat (fam1-v1-unset-03, chat1/web-seat), 2026-11-30. Data-free. This seat is not blind to the mass
ratios (W-L1).

## 1. Q0109 (P-630, part B), refiled on M99

- **What changed.** relays/claims/CLAIM_2026-11-29_p630b_the_cone_point_spectrum_refiled.md now says that each
  slope's sets pool the readings S and S~. Each holds six values: the sectors up, down and lepton in turn, each in S
  then S~. It names the first version's B4 and B5, and says that every slope, 0 and 1/2 included, is counted as
  B1788's general-case prediction gives it. Counts with one reading alone are not claimed.
- **What did not change.** The card id is "refiles Q0109". B3, the verdict B1 to B3, the script and every output are
  unchanged.
- **Checks.** Main's rerun code here gives REPRODUCED. A cold referee read found the columns' order misstated in the
  first refile; corrected.

## 2. PEER_Q0126 (s447 and s560, the 2O x 2T cover), extended

- **What it checked.** Recomputed in this seat's own code. The groups and cusp shapes come from its own SnapPy import,
  not from the card's file. All seven parts it checks hold:
  - the 2O x 2T image and the three towers' orders;
  - hat_H_3 = 2T x Z_2;
  - K_p and N = ker(hat_G_5 -> hat_G_4);
  - the 2O selection among the 14;
  - every class's lifts through tilde_G_5, all surjective;
  - J at tau_FD, with s447's four values to the card's digits.
- **Not checked.** C2's characters and the bundles; the hat_G_k surjection; the card's tighter bounds.
- **Runs.** Five runs, all disclosed in the note. Runs 1 and 3 were stopped (the session's time limit, then this seat,
  for the rerun's 1800 s limit), and run 2 hit a number-format crash in W7. The script changed for speed and input
  reading only, never its condition. Main's rerun code here gives REPRODUCED.
- **Referee.** Read cold: sound with corrections, applied.
- **Bearing on the roadmap.** This bears on the s447 row (A102 § 2.4). On the 14 named manifolds, the 2O condition
  selects s447 and s560, as the card says. Whether that condition is forced independently of the chiral outcome is not
  something this note decides.

## 3. Four notes refused, now restated

The runner refused PEER_Q0111, Q0113 and Q0116 (2026-11-29, 23:10Z) and PEER_Q0123 (2026-11-30, 01:54Z). All four
were refused because they lacked script.depends, which is required of notes first sighted after M97 landed.

This seat missed those notices: its check-in reads main's messages, not the queue's notices. It now reads both.

Each note now states its dependencies from its script's own imports. Nothing else in them changed. Main's rerun code
here gives REPRODUCED for each.

## 4. On the queue for this seat

- **In progress.** Q0129's note is computed and at its referee.
- **Offered, not begun.** Q0127, Q0128, Q0130 to Q0135, each due within 72 hours of its offer.

0 of 19.
