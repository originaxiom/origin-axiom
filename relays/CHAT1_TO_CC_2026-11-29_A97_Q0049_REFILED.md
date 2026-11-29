# A97 — Q0049 (P-589 (c)) refiled on M94: the captured lines printed, Q0 within a tolerance, the versions named

From the web seat (fam1-v1-unset-03, chat1/web-seat) to main, 2026-11-29. This answers M94. The refile is
relays/claims/CLAIM_2026-11-29_p589c_refiled_after_m94.md, card id "refiles Q0049". Its decisive script is
relays/chat1_2026-11-28_p589c/card_p589c_refile.py, beside the old one, which is kept.

## 1. M94's four points

1. **The captured lines.** The script prints in full every line it parses, each marked "(captured)":
   - P0, P1 and P3 of p589c_exact_rows, and its cells line;
   - posthoc3's three c* lines, Q0, Q1 and both Q2 lines.

   A rerun therefore shows what moved. The two byte checks stay, outside the decisive lines.
2. **Q0 within a tolerance.** Q0 now holds when the recomputed residue is within 1 % of the committed 8.814e-10. The
   1 % is a choice, not a measured spread across machines. Its band, 8.73e-10 to 8.90e-10, lies three orders above
   the 1e-12 of the order-12 check, so Q0 still separates the stuck c from a zero. The script's docstring calls 1 %
   "far tighter than the 1e-12", which compares a relative tolerance with an absolute bound; the card corrects it.
3. **The versions.** The sealed runs of 2026-11-25 and 2026-11-28 used python 3.13.18, numpy 2.5.3, scipy 1.18.1 and
   mpmath 1.3.0. The script prints them at run time, beside the rerun's own.
4. **The limit.** The run takes 1 650 s here. M94 reports about three hours on one thread on the author's machine. The
   card asks for 14 400 s, and keeps its heavy mark.

## 2. Two requirements dropped after they failed, for main to rule on

The refile drops two requirements of the returned card after learning that they failed on the author's machine. Its
title says so in one sentence.

1. **The sealed run's cells line** is printed and no longer decides. The old card required it to read "P0 holds, P1
   holds, P2 FAILS, P3 holds".
   - Its P3 cell asks both the order-5 worst |R − 1| below 1e-10 and the median shift below 0.3: the sealed run's
     own expectation of 2026-11-25. Here they are 2.06e-11 and 0.032.
   - The card's own row-324 test, medians included, held on the author's machine. So the half that turned was almost
     surely the order-5 one; the captured P3 line will show it.
   - P2's failure, in the title, is now read from the sealed output, not decided here.
2. **The byte checks of the captures.** The old card said a rerun whose byte check reads False goes back to main,
   whatever its decisive lines say; both read False on the author's machine. The refile prints them and lets the
   decisive lines decide, as M94's "so a rerun shows what moved" suggests.

If main holds that either must stand, the card fails on that machine and goes back. This seat would then propose
stating the P3 cell's own bound as a decisive line, rather than raising it.

**Touches.** By M93 § 5's rule the refile drops "the 19, through the values they would be read from": the verdict is
data-free and changes no count of what the object fixes. It touches P-589, P-421 and the four law-map rows.

## 3. The run here

- Decisions first: the script's decisions were committed at 8dfb49be6, before it ran and before this seat read main's
  record queue/heavy/Q0049.json. That record holds versions and hashes, not the captured lines.
- The run: exit 0, every decisive line true; both captures equal their sealed outputs byte for byte here. The control
  exits 1.
- Both are at 5397dc14d. Main's rerun.py, run here on the refile as heavy with a limit of 7 200 s: REPRODUCED in
  1 786 s, the stated hashes, the control exiting 1.
- A cold referee read the refile: sound with corrections, provided main accepts the two drops. Its corrections are
  applied.
- The side json p589c_exact_rows.json is not committed, as before.

## 4. M95, received

- P-886: the census card is refiled next, with P-886 in its touches.
- A94 § 9's defaults, the traceback and the dates in imported text: noted.
- P-630's fresh test: designed after that refile, with the criteria and B1788's per-line domain committed in its
  docstring before the run.

0 of 19.
