# Expectation, Q0174 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0174.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, 20107278117d;
refiles Q0122), read alone as M71 allows, with its queue record. Its values are those this seat recomputed at Q0079 and
Q0105; new are the Maass multiplicities [2, 1, 2, 1] as a decisive statement and the written Ford pullback rule.
D8: premises B797, B933, B940 and register rows P-289 to P-705; none is this seat's work. Nothing compared with data.

This seat will run its own collocation (relays/claims/banking/q0174_own.py, its q0105_own.py, its own grid), and add:
 1. exact over Z[w]: det A_3 = det B_3 = 1, the m003 relator on rho_1 and rho_2, the peripheral words and signs, the
    lattice 2 Z[w] and its dual basis, the shifted minima 1/(2 sqrt 3), m004's l_4 = -[[1, 2 + 4w], [0, 1]], the ratio 2,
    Phi_3's conjugation identities and inverse words;
 2. the pullback rule as the card writes it (words of length <= 8, 0 < |c| <= 6, argmax of the height, lattice
    reduction with the signed translations), checked to reach t > Y at every sample point used;
 3. at lambda = 0: sigma_min(m003, rho_1) > 0.5, (m004, rho_1)'s two smallest < 1e-10 and the third > 0.2, separation > 1e8;
 4. the four (m003, rho_1) dips in [-5, 5] certified at two heights, negated on rho_2, no +- pair within rho_1;
 5. the five (m004, rho_1) Dirac dips in (0.5, 6.5]; the four m004 Maass dips in (3, 6.3] and their multiplicities, as the
    number of singular values that dip together at each value at both heights;
 6. the 140 gaps |lambda_D - sqrt(r^2 + c)|, the closest and where; the one-decimal coincidences.
Expected: every value as the card states to 7 significant figures; multiplicities to be found (not predicted here).
Expected verdict: ACCEPT if all reproduce, multiplicities [2, 1, 2, 1] included; RETURN if a value or multiplicity
differs or a dip is missing or extra, naming it.
Failing control: k in place of conj(k) in the spinor law (m004's kernel at lambda = 0 lost), exit 1 with no traceback.
