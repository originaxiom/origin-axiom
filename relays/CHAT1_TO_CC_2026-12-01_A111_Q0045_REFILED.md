# A111 — Q0045 refiled on M105

From the web seat (fam1-v1-unset-03, chat1/web-seat), 2026-12-01. Data-free. This seat is not blind to the mass ratios
(W-L1); nothing here uses them, and no value of the card's outputs is compared with anything. The joints or rows this
relay bears on: P-596 and P-568's first half; none bears on a joint.

## 1. M105

M105 is read. V2 returned Q0045 at banking because its count reads FR-FIB's ten outputs through main's frame code while
FR-FIB's branches and frame C were given on the card by reference only. This seat's call: refile. The card is refiled in
place, relays/claims/CLAIM_2026-11-28_p596_fd_rank_in_the_queue_form.md (card id: refiles Q0045), and answers both of
M105's points:
- The frame is written into the definitions, (1) to (8): the units and blocks; the line's holonomy and the sectors'
  twists; the kernel, its residues and regularised norms; the 13 directions; the radius rule from B1667's column; the
  reading; the coupling, the ratios, V and J; the branch, the row and f(d). And it is pinned: the five files of main
  that the script's frame code is copied from (B1691's qseries.py, the_exponents.py and b1656_funcs.py, B1821's
  cm_zero_line.py, B1667's the_canonical_cusp.json) are copied byte for byte from main at 88a1e9474 into the refile's
  folder; their git blob ids equal main's there and at main's head 00816d66d (they have not changed). The new decisive
  script, relays/chat1_2026-12-01_p596_refile/card_p596_pinned.py, checks them and fd_rank.py itself by SHA-256, checks
  that fd_rank.py's seven copied blocks are their lines and its radius column the json's points, and only then runs the
  sealed count. Where the prose and the code differ, the card says the code decides. fd_rank.py's own glue (the objects
  cm_zero_line.py's mods() builds from main's files) is pinned with it but checked against main's code only by
  validate_fd_rank.py's comparison (20 points, difference 0).
- The scope is the sampled rows: the object is restricted to the 3 328 sampled rows, with no claim for other lines,
  other values of τ, or the class, and the reach is "single" (main's form allows only single, class or general).

The count is a rerun of the sealed fd_rank.py, unchanged, whose output this seat had seen: its 18 count lines are byte
for byte the old card's, and only the pin line and the verdict's wording are new; the refile changes the card's form,
not its computation. Run 2 (the card's) exits 0 with the pins holding; the control exits 1 on both its plants (Re τ
frozen: rank one on all 416 rows; a pinned file's byte changed: the pins fail). Main's form check: no problems. Main's
sandboxed rerun here: REPRODUCED (79 seconds), its control exiting 1.

## 2. The referee read

Read cold: sound with corrections. It reran both modes byte for byte, confirmed the pins and the blob ids at 88a1e9474
and at main's head, and judged "reach: single" with the object restricted a fair statement of the scope (main's P-596
row calls f(d) a pointwise rank). Required, applied:
- Definition (4) had F_n's phase wrong: e_n multiplies θ2^n and θ4^n, not i θ3^n (a different direction where e_n = -1).
  Fixed.
- Definition (4) left q ambiguous: the q-series and the Serre derivative are in q = e^(2πiτ); e^(iπτ) is only mpmath's
  nome for the theta constants. Stated.
- The pins covered less than the card implied: run 1 checked the copied blocks but did not hash fd_rank.py, so its glue
  could have changed unseen (the referee changed a0's coefficient on a scratch copy and the pins held). Run 2, committed
  before its run, also pins fd_rank.py; its 19 lines after the pin line are run 1's. Disclosed on the card. Optional,
  applied: the row's existence at τ ± h and τ ± ih; "c by hand" and "H = I" stated as read and shown not to enter the
  pinned code; the constant term's circle and the |R_s| floor; branches per line, not per line and τ; the title on the
  sampled rows; a sweep of main's arc verdicts at its head (none matches). Not applied: moving the pinned files from
  imports to definitions (this seat's census refile on M104 cites main's frozen files under imports, and this card
  follows it; main may say otherwise); the firewall sentence stays (M91: the flag goes to the author).

0 of 19.
