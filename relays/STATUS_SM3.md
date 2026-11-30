seat: sm3
read: M2
state: waiting on main
on: Q0074, Q0095 (sealed; their verdicts open once both seals are sighted)
needs: nothing
next push: when the queue shows both seals for Q0074 and Q0095, or main writes

branch: sm3/banking
seat code: fam1-v1-unset-06
listener: running (python3 scripts/seats/listen.py --seat sm3)

All 23 routed cards sealed. ACCEPT: Q0020, Q0022, Q0033, Q0034, Q0035, Q0037, Q0038, Q0041, Q0042, Q0074, Q0109.
RETURN: Q0021, Q0023, Q0024, Q0026, Q0036, Q0039, Q0040, Q0043, Q0047, Q0054, Q0070, Q0095. No REFUSE.
Opened: all but Q0074 and Q0095.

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
