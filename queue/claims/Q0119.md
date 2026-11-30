# CLAIM CARD — Row 1's census (A94): under thirteen orderings of descriptions and objects, m004 is first and alone only with restrictions on eleven, "a knot complement in S^3" rescuing each of them, applied or built in, and under no subset of the five restrictions on two (D3, the Alexander polynomial's Mahler measure; M7, Dehn-filling complexity ranked fewest first); no restriction is dated before: the deciding commit for m004 is main's oldest root commit, an import that already holds every restriction's first match, so the dating test is empty

- card id: refiles Q0110
- seat code: fam1-v1-unset-03
- seat, branch, commit: fam1-v1-unset-03, chat1/web-seat, 978a44f0e15a901fdb7961606ff4da03fb88d1e9
- kind: computation
- touches: P-886 (THE_CHAIN_STATUS row 1, registered by main's M95)
- effect: conditions — P-886, THE_CHAIN_STATUS row 1: its population of size one at the first steps holds, among A94's
  thirteen orderings, with no restriction beyond the ordering's own on M4 and M8 only; with a set of the five
  restrictions on D1, D2, D4, D5, M1, M2, M3, M5 and M6; and under none on D3 and M7. "A knot complement in S^3"
  rescues each of the nine alone or with its built-in "orientable"; "orientable" alone also rescues D1 and D2, and
  "the sign" with "orientable" rescues D5. The verdict by A94 § 6 is "unrescued on D3 and M7", and the rest reads
  conditional: every restriction is stated after by the dating rule, because the rule has nothing older to date against
- scope: frame: none (SnapPy 3.3.2's census and tables, snappy_manifolds 1.4, and A94's orderings); object: m004's
  place, tie class and first step under A94's thirteen orderings and every subset of its applicable restrictions;
  reach: class; hypotheses: A94's definitions, domains, restrictions, pass rule and dating rule, sealed at
  dd9b784d8b0d1b3f2b2ff981a81bec142d2be759 before any run, with A94 § 9's defaults as the verdict of record; each
  ordering's domain conditions (A94 § 3, § 4.5); D4's verdict only within |χ| ≤ 2; SnapPy's numbers numerical and
  unverified; data-free. Given D3, "robust" was foreclosed by the design (A94 § 7)
- identifications: none
- definitions: A94 § 2 to § 6. The orderings: D1 total image length of primitive substitutions on two and three
  letters; D2 the Perron-Frobenius eigenvalue of primitive non-negative matrices; D3 the Mahler measure of the
  Alexander polynomial of hyperbolic knots to 12 crossings; D4 the dilatation on the once-punctured torus (both
  determinants) and the literature's minima on the genus-two surface and the four-punctured sphere; D5 word length in
  S and T; M1 tetrahedra; M2 volume; M3 maximal cusp volume; M4 crossing number; M5 SnapPy's simplified presentation;
  M6 |d_K| of arithmetic members; M7 the number of exceptional slopes among those of length at most 6, fewest first;
  M8 genus-one fibred. The objects are the cusped census to 5 tetrahedra (C5) and the knots (K), merged by isometry
  signature; a description stands for the punctured-torus bundle of its matrix, or for none. The restrictions:
  orientable, a knot complement in S^3, unimodular, two letters, the sign. A restriction applies where it removes a
  member; "orientable" is built into D5, M6, M7 and "a knot complement in S^3" into D3, M4, M8. The deciding commit for
  "m004 taken in hand" is the earlier of the first arc whose claim names m004 and the first code adding "m004"; a
  restriction is before if its first match in main's history at 150453c4d is strictly older
- imports: none computed; the literature A94 § 8 names: Cao–Meyerhoff, Adams, Lackenby–Meyerhoff and the 6-theorem;
  Cho–Ham and the three-braid minimum; the (−2, 3, 7) pretzel knot's Lehmer dilatation; Reid, Neumann–Reid,
  Maclachlan–Reid; Gordon–Luecke; the classification of genus-one fibred knots; the uniqueness of the fibration of a
  hyperbolic knot complement
- premises on main: none read as premises; main's history at 150453c4d is read only by the dating rule
- decisive script: relays/chat1_2026-11-29_row1_census/census.py, SHA-256 b7d6e898efb29edc, depends on the
  standard library, run as python3 relays/chat1_2026-11-29_row1_census/census.py, output SHA-256 2f73254c68283e8e
- decisive lines: 16 lines marked "DECISIVE:", SHA-256 940ce4539d714cf6
- failing control: python3 relays/chat1_2026-11-29_row1_census/census.py --control
- second computation: none that shares no code. The decisive script reads the extraction's files (out/, written by
  extract.py, committed before its runs) and checks them: K1, exactly the seven torus knots removed (K3a1, K5a2, K7a7,
  K8n3, K9a41, K10n21, K11a367), with their Alexander polynomials; K2, every bundle's orientability and H_1 agree with
  its name, and every orientable name's class is recovered from its matrix; K3, the bounds are not binding at m004's
  values; K4, m004 meets every predicate defined for it; K5, the dating scan's proxies were found. All hold. A cold
  referee recomputed D3's 2977 Alexander polynomials from the knot diagrams in its own code, with no disagreement, and
  spot-checked M2, D4, M6, M7 and D5
- already on main?: topic_sweep.py at 150453c4d, "robustness census|row 1's census|row-1 census": no arc, no row;
  "CHAIN_STATUS|chain status": B1339 (the chain status adopted) and P-318, neither a census of row 1. Main's B1323
  holds a criterion census (U2, K1 to K9) on the number side, which A91 § 3 says this census does not repeat
- what would make it fail: a consistency check failing (K1 to K5); a rerun of the extraction giving other SnapPy
  numbers. The control plants seven inputs, each caught: m004's crossing number made 99 (M4 then unrescued), one
  restriction's first match moved across the deciding date (its mark flips), a torus knot's polynomial (K1), a
  bundle's orientability flag (K2), m004's best D1 value at the bound (K3), a description of m004 of determinant 2
  (K4), a missing code proxy (K5). Disclosed with the runs. (1) Run 1 stopped at a missing key before printing
  anything (fixed at 570e79091). (2) Run 2's K2 failed as written: a bundle's monodromy is defined up to inverse, and
  at determinant −1, tr(A^−1) = −tr(A), so each determinant −1 class holds names of both signs; K2 was corrected at
  c049d2db9, which commits the fixed script with run 2's output. The same commit reads "the sign" on those classes as
  "some monodromy of the class has positive trace": a reading decided after run 2. Under run 2's reading, D4's "the
  sign" row has 42 members with the genus-two minimum first; under this one, 84 with the Gieseking bundle first; no
  outcome differs. (3) A forced deviation, decided before any run: M6 polishes at 2100 bits and runs LLL on the values
  cut to 700 bits, testing each relation at 2100 bits against 10^−600. (4) The first dating scan used path-limited
  logs without full history, so git's simplification dropped the side of main's two-root history that holds the older
  root. It dated m004 to the newer root, 12.7 hours later, and run 3 marked every restriction before. A cold referee
  found this. The rescan, with full history, dates m004 to the older root, first by date of the 349 commits (348
  non-merge): 249 of the 254 arcs naming m004 enter there, and every restriction's first match is in the same commit,
  so all are after. The extraction's fix was committed at 18:28 before the rescan ran (18:55); those commits, and a
  first run 4 on the rescan's raw output (its decisive lines the same as the committed runs'), were dropped before any
  push and remade at 18:57, so that the raw output, which carried main's text beyond the matches, is not in the pushed
  history; the remade commits therefore postdate the rescan. redact_dates.py keeps 120 characters on each side of each
  match; in 4 of the 27 entries (unimodular's first among them) the match lay beyond the 600 characters the rescan
  stored, so those keep the line's first 240 characters without the match. The first matches of "a knot complement in
  S^3", "unimodular" and "the sign" sit in other contexts (a knot exterior's fixed points, a quasi-invariant measure, a
  trace norm); "orientable"'s ("the orientable member", a choice of the orientation double cover's sheet) may sit in
  the selection's own context. The rule decides regardless. Runs 4 and 5 differ only in information lines and in the
  control's K5 plant, which in run 4 forced the check false and in run 5 removes the code proxy. (5) M7's test
  can count a hyperbolic filling as exceptional; m004's count, 10, is the literature's, so 283rd is m004's best
  possible place, and the reversed reading's tie of m004 with m007, m009 and m030 at 10 is not used. (6) D4's rescue
  holds within |χ| ≤ 2 only: under "a knot complement in S^3", the (−2, 3, 7) pretzel knot's monodromy dilatation,
  Lehmer's number, about 1.17628, lies below φ² (literature, not computed); its fibre has genus 5 and |χ| = 9, so
  under the normalised λ^|χ| (information) it is about 4.31, above m004's 2.618. (7) Under the cover map, the
  information reading, D1 and D4 both give m004 first and alone with no restriction
