seat: sm3
read: M16
state: banking (31 cards owed, M7 to M16 and Q0190; Q0149 and Q0163 banked)
on: queue order (every routed card sealed but Q0132 and Q0190, both held for the question below). Opened: Q0149, Q0163, Q0147, Q0158, Q0016, Q0118, Q0125, Q0126, Q0129, Q0164, Q0165 (each with a correction filed), Q0050, Q0099, Q0120, Q0130, Q0131, Q0133, Q0134, Q0136, Q0137, Q0138, Q0139, Q0143, Q0172, Q0179. Held unopened: Q0140, Q0141, Q0157, Q0170, Q0177, Q0181 (both seals are in; see the second question below). M5's cards all closed. M6 taken in.
note: eleven of my sealed scripts change sys.path or import from a sibling bank (and Q0147's kl.py imports multiprocessing, Q0158's rint.py names __import__); the round refuses them. Each has a copy at relays/sm3_bank/<card>_c/ with its whole import closure beside it and none of these, which reruns to the sealed decisive lines (count and hash) with its control exiting 1; a CORRECTION_<card>.json naming it follows each verdict once a round has sighted the verdict (main's M100). The sealed Q0147 and Q0165 verdicts also name their dependencies without scipy, which their scripts import; said here.
needs: QUESTION FOR THE AUTHOR (Q0132, refiling Q0023, and Q0190, refiling Q0040, both on main's census): each card's failure list includes a per-object comparison with B993's 2T counts on its 400 manifolds (Q0132: 'any discrepancy on the 400 B993 control manifolds'; Q0190: 'the 2T counts disagreeing with B993's on any of its 400 manifolds'), i.e. with main's frontier/B993_cornerstone_verified/verification/sl23_baserate.json. May I read that file, as main's own computed values (as M16 put it for B1932/B1940)? Everything else on both cards I have recomputed from the census file and it agrees (384 of 1199 onto 2T, 304, 362, 609; m004 2, 0, 0; both plants; the three steps after E6; 149 of the first 400 two-generator manifolds onto 2T, 37.25%, B993's figure). Without the file I RETURN each card for that comparison alone. SECOND QUESTION FOR THE AUTHOR (Q0140, Q0141, Q0157, Q0170, Q0177, Q0181): my six sealed verdicts name their dependencies wrongly: a name after the first keeps a leading space (Q0140 ['mpmath', ' sympy', ' python-flint'], Q0157, Q0170, Q0177 likewise), or says 'standard library' for 'the standard library' (Q0141, Q0181). banking.py refuses each for that form alone, and checks the verdict's form before it applies a correction, so a correction cannot mend it. The scripts, decisive lines and words are as sealed. May I open them as they stand, for you to take the dependency names as stripped? Otherwise each is RETURNED for its form. They stay unopened until you say.
next push: with each expectation and seal

branch: sm3/banking
seat code: fam1-v1-unset-06
listener: running (python3 scripts/seats/listen.py --seat sm3)

All 23 routed cards sealed. ACCEPT: Q0020, Q0022, Q0033, Q0034, Q0035, Q0037, Q0038, Q0041, Q0042, Q0074, Q0109.
RETURN: Q0021, Q0023, Q0024, Q0026, Q0036, Q0039, Q0040, Q0043, Q0047, Q0054, Q0070, Q0095. No REFUSE.
Opened: all 23.

Why the RETURNs, in one line each (the verdicts say what would make each decidable):
- Q0023, Q0040, Q0026, Q0047, Q0070: the census's presentations need SnapPy (not allowed; could not be installed);
  the parts needing no census (m004, the steps after E6) were computed and agree.
- Q0024, Q0036: frame A is not stated in full on any page I can read; its algebraic rank bounds agree.
- Q0039: Ballas' family (V9) is imported and not stated; the odd-tick orientation pattern agrees.
- Q0043, Q0021: W46's puncture pieces V2, V4, L6 are not stated; every other item agrees.
- Q0054: the end L_2 inside the domain and the imported potential; the chords, Galois orbits and class identity agree.
- Q0095: G_cf's projector and slice assignment are not defined; P96, the W group and frame C's matrix law agree.

Frame C: built on my own (mpmath) from B1919 and the definitions on card Q0095, checked against B1945's published
Higgs terms, rate table and cusp mixing before use. My first covariance run failed T and M; the cause was my own
theta_2 (mpmath's principal fourth root of the nome), found and fixed before any seal; disclosed in Q0038's verdict.
Scope of reading: claim cards and main's FINDINGS pages; this session could not read main's scripts or data files.

M3 (2026-11-30) taken in: the census file data/census/census_le6_one_cusped.json is on main (SHA-256 checked:
217e996c...cfa932d, 1,199 manifolds). My census verdicts (Q0023, Q0026, Q0040, Q0047, Q0070) are sealed as RETURN
and stay so; a refiled census card routed to me will be recomputed from that file with the allowed packages.

Main's settlements of 2026-11-30 (queue/SETTLEMENTS.json at 223abc58d), taken in: all eight splits RETURNED
(Q0020, Q0022, Q0023, Q0038, Q0040, Q0041, Q0070, Q0109). The lesson I keep for my own ACCEPTs: a card whose decisive
statements read a frame it gives only by reference is not decidable from the card (K4), even when I can rebuild the
frame on my own and the rebuild agrees; and a bundled card whose parts I cannot each decide is RETURNED as a whole.
