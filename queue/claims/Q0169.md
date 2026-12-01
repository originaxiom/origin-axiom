# CLAIM CARD — The root (roadmap step 1): with S02's "orientable", S03 (H_1 torsion-free) does the knot complement's work on D5, M1, M2, M3 and M5 (on D1 and D2 "orientable" alone does it), not on M6 (two two-cusped members tie); D4 printed undecided, and is no post hoc (m203)

- card id: refiles Q0162
- seat code: fam1-v1-unset-03
- seat, branch, commit: fam1-v1-unset-03, chat1/web-seat, f1e454d98b11935f043cca650bd87a22943952c0
- kind: computation
- touches: P-886, P-887 (the roadmap's root: S02, S03 and the restriction "a knot complement in S^3"; step 1)
- effect: conditions — P-886 and P-887's root entry. On row 1's census as refiled (the card refiling Q0119; its thirteen
  orderings, ranking and tie rule, unchanged), with "orientable" and S03 ("the act's first homology torsion-free", read
  as: the member's 3-manifold has torsion-free H_1) in place of "a knot complement in S^3", m004 is first and alone on
  D1, D2, D5, M1, M2, M3 and M5 (on D1 and D2 "orientable" alone does it); not on M6, where m202 and m203 (two cusps,
  H_1 = Z + Z, |d_K| = 3) tie with it; on D4 the run, by its pre-registered rule, printed "undecided" (first and alone
  with both literature surfaces dropped, not with both kept); post hoc, the four-punctured sphere's phi^2 member alone
  decides it: its mapping torus is m203 (SnapPy, s03_posthoc_d4.py), H_1 = Z + Z, which S03 keeps and which ties m004,
  so D4 is no; on M4 and M8 the question is moot (every member is a knot complement); D3 and M7 stay unrescued. So the
  restriction is inside S02 and S03 on those seven orderings only. S03 on the census's hyperbolic torus bundles selects
  exactly the classes of LR (m004) and LP (m000), as its own text says
- scope: frame: none (SnapPy 3.3.2's census and tables through the census's inputs, main's frozen data/census/row1/ at
  ccccefbf4, and this seat's SnapPy import of C5's H_1); object: m004's place under A94's orderings with "orientable"
  and S03; reach: class; hypotheses: the census's orderings, members, built-in restrictions, ranking and tie rule as
  sealed (A94) and run in its refile (census2.py, imported as census2_copy.py, changed only in its dates file's folder
  and its exit); S03 read as torsion-free H_1 of the member's 3-manifold, from SnapPy on C5, from |det(A - I)| = 1 on
  torus bundles outside C5, and as true on knot complements outside C5 (H_1 = Z); SnapPy's homology unverified;
  data-free
- identifications: none
- definitions: S02 and S03 as main's scoreboard states them (docs/total_inputs_scoreboard.json, shared_block): S02 "the
  orientation: the orientable, amphichiral member (SE2)", here its "orientable" part, as the roadmap's root line reads
  it on D1 and D2; S03 "the root: the act's first homology torsion-free (SE1), which selects the class of LR (m004) and
  that of LP (m000)". "S03 does the knot complement's work on an ordering": on the ordering's members under its own
  built-in restrictions, with "orientable" and S03 applied and the knot complement applied nowhere except where the
  ordering builds it in, m004 is first and alone by the census's ranking and tie rule. The pass rule and checks were
  written before any run, in s03_check.py's docstring (247de616c)
- imports: the census's inputs, main's frozen files in data/census/row1/ at ccccefbf4, read as this seat's out/ copies
  (byte for byte the same) through the refiled census's SHA-256 pins (listed on its card); and the census's dates,
  relays/chat1_2026-12-01_row1_refile/dates_full.json on this branch (SHA-256 a2e377da…, not frozen on main), which the
  census checks on import and S03 does not use; by hand only, in the prior: the genus-two minimum's homological action
  (Cho-Ham, Zhirov)
- premises on main: row 1's census as refiled (this seat's card refiling Q0119, CLAIM_2026-11-29_row1_census.md at
  03016c306b6c49433b03edb35932d5bb1b602db9, pushed before this card, REPRODUCED in the seat's local rerun); the
  scoreboard's S02 and S03
- decisive script: relays/chat1_2026-12-01_s03/s03_check.py, SHA-256 d5debe7d91fb976d, depends on the standard library,
  run as python3 relays/chat1_2026-12-01_s03/s03_check.py, output SHA-256 9d72d312438eaad1
- decisive lines: 16 lines marked "DECISIVE:", SHA-256 cd53a1ed9af6160f
- failing control: python3 relays/chat1_2026-12-01_s03/s03_check.py --control
- second computation: none that shares no code. The script imports the refiled census (census2_copy.py beside it:
  census2.py with two changes, its dates file's folder and its final exit only as a script; its inputs this seat's
  copies of main's frozen files through their SHA-256 pins, and dates_full.json, checked on import and not used here)
  and reads s03_snappy.json (s03_extract.py, run once with its output unread, hash pinned). Two checks guard it: K1,
  SnapPy's H_1 agrees with |det(A - I)| = 1 on all 26 C5 objects that are also census torus bundles; K2, S03 on the
  census's hyperbolic torus bundles selects exactly LR's and LP's classes. Both hold
- already on main?: the roadmap (docs/THE_ROADMAP_2026-12-01.md, § 3 "the root") and main's ledger draft
  (relays/THE_COUNT_2026-11-30_DRAFT.md, line 35) name this computation as owed by this seat; no arc or card computes it
- what would make it fail: K1 or K2 failing; another SnapPy giving other H_1. The control plants two inputs, each
  caught: m003's H_1 read as torsion-free (K1 fails: m003 is -LR, |det(A - I)| = 5) and S03 on bundles read as |det(A -
  I)| <= 5 (K2 fails). Disclosed: run 1 printed K2 False because its LR set took |trace| at determinant 1 and so held
  m003 beside m004; the selection tested was already exactly {m000, m004}; run 2 keeps the sign (one line), nothing else
  changed, the other fifteen decisive lines identical. Run 3 imports the census as a sibling copy, since main's rerun
  refuses importlib; it was tried once before its commit (the same decisive lines); all four runs print the same
  decisive lines but K2's in run 1 (whose verdict line and exit differ accordingly). Run 4 (the refile, on M104) imports
  the refiled census in place of the old one; nothing else changed but the docstrings, which record run 4, and its
  output is byte for byte run 3's (s03_out.txt is unchanged at f1e454d98, which adds run 3's copies). Its first try ran
  in python3's isolated mode, which leaves the script's folder off the import path, and stopped at the import before
  printing anything (s03_run4_isolated_err.txt); the card's command then ran it. The control's plants test K1 and K2
  only, not the outcome function. Reported, not judged: S03 without "orientable" leaves m000 first on D1, D2, D4, M1,
  M2, M3 and M5. Post hoc (s03_posthoc.py, its knot amphicheirality from s03_posthoc_extract.py): with S02 read whole
  (orientable and amphicheiral, by SnapPy), M7 is rescued (m004 alone); M6 is not (m203 is amphicheiral); D3 is not
  (K10a103, amphicheiral, has a smaller Mahler measure than m004); D4 is not (m203 again). Of D4's genus-two member, the
  cold referee found that of the minimum's two signs one gives H_1 = Z and the other Z + Z/3 (not computed here; D4 is
  decided by m203 either way). This seat is not blind to the mass ratios (W-L1); nothing here uses them
