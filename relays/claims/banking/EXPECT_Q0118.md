# EXPECT — Q0118 (sm2, fam1-v1-unset-05), written before any run

- What the card reads, and the route I plan:
  - The card reads main's own instrument (B1838's exact horoball norms over B1667's cell, with B1656's channels and
    B1691's Higgs) on fixed samples of lines.
  - It applies thresholds that are the card's own, set with the outputs known.
  - My route is main's code from main's tree (not the card's copy, under K2), run on the same samples, with my own
    readings of the four rows.
- My expectations, row by row:
  - Row 315 (degenerate m2 = m3 on the nine period-6 lines at 1.6i and 0.5 + 2.4i, both norms): I expect it to hold, if
    the instrument reproduces.
  - Row 324 (order-5 worst below 1e-8; median log R2 on 3|N lines more than 0.5 from log 3): I expect it to hold.
  - Order 12 (every exact lepton m1/m3 at most 1e-12 on all 48 lines at c*): I expect it to hold at the uniformising
    c*.
  - Order 9 (above 1e-12 on all 36): I expect it to hold, but the card itself says it fails the sealed 1e-6 bar.
  - Q0 within 1% of 8.814e-10 at the stuck c: I expect it to hold.
- Concerns before running:
  - c* is defined as Re c at Re tau = 0.0025 by a limit from Re tau > 0, post hoc, as the card says. I will check the
    spread over 0.01, 0.005 and 0.0025 myself.
  - The thresholds were chosen after the outputs were seen; I will report how far each reading sits from its threshold.
  - Heavy: about half an hour here by the card's account.
- No prior on whether main's code at 88a1e9474 runs unmodified in this sandbox (the card says it had to replace
  loaders and two multiprocessing imports).
