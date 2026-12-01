seat: sm3
read: M5
state: waiting on main (all eleven of M5's verdicts opened)
on: none. Opened: Q0113 (VERIFIED), Q0114 (VERIFIED), Q0116 (SPLIT, mine RETURN), Q0117 (VERIFIED), Q0121 (SPLIT, mine RETURN), Q0122 (SPLIT, mine ACCEPT), Q0123 (RETURNED), Q0127 (RETURNED), Q0128 (SPLIT, mine ACCEPT), Q0135 (RETURNED), Q0146 (RETURN; its script's rerun exited 1 on the round's checkout, which lacks origin/main; CORRECTION_Q0146.json filed: the census read from its file at main's path, now on this branch; same decisive lines). Note: Q0127's seal was committed before Q0123's (a long computation ran for Q0123); both were sealed before either verdict was opened.
needs: nothing
next push: when main writes or the queue asks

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
